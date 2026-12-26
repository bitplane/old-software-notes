#!/usr/bin/env python3
"""Frame the recorded Amiga screen, fit the narration and assemble the MP4."""
import argparse
from dataclasses import dataclass
import json
from pathlib import Path
import re
import subprocess
import wave

FPS = 30
BASE = ["nice", "ffmpeg", "-y", "-nostdin", "-hide_banner", "-loglevel", "error",
        "-filter_threads", "2", "-filter_complex_threads", "2"]
WIDE = (860, 536, 50, 16)
CROPS = {
    "wide": WIDE,
    "format": (464, 284, 54, 86),
    "snap": (554, 338, 352, 16),
    "tools": (586, 398, 52, 16),
    "fork": (272, 158, 157, 213),
    "group": (532, 384, 52, 16),
    "setup": (804, 458, 52, 16),
    "pitch": (610, 344, 175, 127),
    "title": (658, 368, 52, 16),
    "head": (470, 454, 52, 16),
    "heads": (510, 286, 126, 223),
    "save": (674, 434, 52, 16),
}
# Frame changes within a take. Dialogs open at the overview before the tighter edit.
REFRAME = {"07": (3.35, "wide", "format"),
           "28": (9.1, "setup", "heads")}
# Keep the menu selections, filename and settled views. Shorten the redraws
# and omit the default floppy prompt in the cold reopen.
EDIT_RANGES = {
    "30": [(0, 8), (-4.5, None)],
    "31": [(0, 8), (-4.5, None)],
    "33": [(0, 3.88), (11.5, 19.0), (-5.8, None)],
}
VOICE_LEAD = {"31": 3.6, "32": 1.1, "33": .7}
VOICE_PAUSE = {"29": (5.5, 2.4), "33": (5.65, 2.4)}


@dataclass
class Take:
    source: Path
    number: str
    framing: str
    start: float
    end: float

    @property
    def source_frames(self):
        return round(self.end * FPS) - round(self.start * FPS)

    def keep(self):
        def offset(seconds):
            if seconds is None:
                return self.source_frames
            count = round(seconds * FPS)
            return count if count >= 0 else self.source_frames + count
        return [(offset(first), offset(last))
                for first, last in EDIT_RANGES.get(self.number, [(0, None)])]

    @property
    def frames(self):
        return sum(last - first for first, last in self.keep())


def takes(work):
    selected = {}
    for index in sorted(work.glob("*.tsv")):
        source = index.with_suffix(".mkv")
        if not source.exists():
            continue
        for row in index.read_text().splitlines():
            number, framing, start, end = row.split("\t")
            selected[number] = Take(source, number, framing, float(start), float(end))
    yield from (selected[number] for number in sorted(selected))


def ff(*args, **kwargs):
    subprocess.run([*BASE, *map(str, args)], check=True, **kwargs)


def frame(view):
    width, height, x, y = CROPS[view]
    return (f"crop={width}:{height}:{x}:{y},"
            "scale=1920:1080:force_original_aspect_ratio=decrease:force_divisible_by=2:"
            "flags=lanczos:out_color_matrix=bt709,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,"
            "setsar=1")


def zoom():
    eased = "((1-cos(PI*min(on/56,1)))/2)"
    return (f"crop=860:536:50:16,pad=954:536:47:0:black,"
            f"scale=1908:1072:flags=lanczos,zoompan=z='1+0.87*{eased}':"
            f"x='244*{eased}':y='452*{eased}':d=1:s=1920x1080:fps={FPS},"
            "scale=1920:1080:out_color_matrix=bt709,setsar=1")


def encode(take, dest):
    input_args = ["-ss", f"{round(take.start * FPS) / FPS:.6f}", "-i", take.source]
    video_args = ["-frames:v", take.frames, "-an", "-r", FPS, "-c:v", "libx264", "-threads", "3",
                  "-preset", "veryfast", "-crf", "16", "-g", "60", "-bf", "0",
                  "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
                  "-color_trc", "bt709", "-map_metadata", "-1", dest]
    if take.number == "02":
        ff(*input_args, "-vf", zoom(), *video_args)
    elif take.number in EDIT_RANGES:
        ranges = take.keep()
        sources = "".join(f"[source{i}]" for i in range(len(ranges)))
        cuts = [f"[source{i}]trim=start_frame={first}:end_frame={last},"
                f"setpts=PTS-STARTPTS[cut{i}]" for i, (first, last) in enumerate(ranges)]
        kept = "".join(f"[cut{i}]" for i in range(len(ranges)))
        chain = ";".join([f"[0:v]split={len(ranges)}{sources}", *cuts,
                          f"{kept}concat=n={len(ranges)}:v=1:a=0,{frame(take.framing)}"])
        ff(*input_args, "-filter_complex", chain, *video_args)
    elif take.number in REFRAME:
        seconds, first, second = REFRAME[take.number]
        chain = (f"[0:v]split[a][b];[a]trim=end={seconds},setpts=PTS-STARTPTS,{frame(first)}[left];"
                 f"[b]trim=start={seconds}:end={take.frames/FPS + .1:.5f},setpts=PTS-STARTPTS,"
                 f"{frame(second)}[right];[left][right]concat=v=1:a=0")
        ff(*input_args, "-filter_complex", chain, *video_args)
    else:
        ff(*input_args, "-vf", frame(take.framing), *video_args)


def mix(work, scenes):
    path = work / "mix.wav"
    offset = 0
    with wave.open(str(work / "voice" / "01.wav")) as sample:
        params = sample.getparams()
    def silence(samples):
        return bytes(samples * params.sampwidth * params.nchannels)

    with wave.open(str(path), "wb") as output:
        output.setparams(params)
        for take in scenes:
            with wave.open(str(work / "voice" / f"{take.number}.wav")) as part:
                if part.getparams()[:3] != params[:3]:
                    raise ValueError(f"Unexpected WAV format in take {take.number}")
                narration = part.readframes(part.getnframes())
                samples = part.getnframes()
            if take.number in VOICE_PAUSE:
                at, wait = VOICE_PAUSE[take.number]
                split = round(at * params.framerate) * params.sampwidth * params.nchannels
                pause = round(wait * params.framerate)
                narration = narration[:split] + silence(pause) + narration[split:]
                samples += pause
            start = round(offset * params.framerate / FPS)
            offset += take.frames
            end = round(offset * params.framerate / FPS)
            lead = round(VOICE_LEAD.get(take.number, .24) * params.framerate)
            tail = end - start - lead - samples
            if tail < 0:
                raise ValueError(f"Narration exceeds the picture in take {take.number}")
            output.writeframesraw(silence(lead) + narration + silence(tail))
    return path


def loudness(path):
    base = "pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:TP=-3.6:LRA=6"
    probe = subprocess.run(["nice", "ffmpeg", "-nostdin", "-hide_banner", "-nostats",
                            "-i", path, "-af", base + ":print_format=json", "-f", "null", "-"],
                           capture_output=True, text=True, check=True)
    values = json.loads(re.findall(r"\{[^{}]+\}", probe.stderr)[-1])
    inputs = ("measured_I", "measured_TP", "measured_LRA", "measured_thresh", "offset")
    measured = ":".join(f"{key}={values[value]}"
                        for key, value in zip(inputs, ("input_i", "input_tp", "input_lra",
                                                       "input_thresh", "target_offset")))
    return base + ":" + measured + ":linear=true"


def cut(work, output):
    scenes = list(takes(work))
    if [take.number for take in scenes] != [f"{j:02}" for j in range(1, 35)]:
        raise ValueError("Capture must contain takes 01 through 34 in order")
    clips = work / "clips"
    clips.mkdir(exist_ok=True)
    sequence = []
    timeline = ["take\tstart\tend\tsource start\tsource end\tframing"]
    elapsed = 0
    for take in scenes:
        clip = clips / f"{take.number}.mp4"
        print(f"Cut {take.number} {take.frames / FPS:.2f}s", flush=True)
        encode(take, clip)
        timeline.append(f"{take.number}\t{elapsed/FPS:.3f}\t{(elapsed+take.frames)/FPS:.3f}"
                        f"\t{take.start:.3f}\t{take.end:.3f}\t{take.framing}")
        elapsed += take.frames
        sequence.append(f"file '{clip.name}'\n")
    (work / "timeline.tsv").write_text("\n".join(timeline) + "\n")
    join = clips / "join.txt"
    join.write_text("".join(sequence))
    mix(work, scenes)
    mux(work, output, elapsed / FPS)


def mux(work, output, duration):
    voice = work / "mix.wav"
    join = work / "clips" / "join.txt"
    ff("-f", "concat", "-safe", "1", "-i", join, "-i", voice,
       "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
       "-bsf:v", "setts=pts=N/(30*TB):dts=N/(30*TB):duration=1/(30*TB)",
       "-af", f"{loudness(voice)},atrim=duration={duration:.6f}",
       "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-map_metadata", "-1",
       "-movflags", "+faststart", output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    cut(args.work.resolve(), args.output.resolve())
