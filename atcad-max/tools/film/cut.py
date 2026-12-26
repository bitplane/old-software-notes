#!/usr/bin/env python3
"""Frame the live takes, place the spoken cues, and render the 1080p film."""
import argparse
from dataclasses import dataclass
import json
from pathlib import Path
import re
import subprocess
import wave

from record import FPS, LEAD, SCRIPTS

FFMPEG = ["nice", "-n", "8", "ffmpeg", "-hide_banner", "-nostdin", "-loglevel", "error", "-y"]
ENCODE = ["-c:v", "libx264", "-preset", "veryfast", "-threads", "3", "-crf", "16",
          "-g", "60", "-pix_fmt", "yuv420p", "-color_range", "tv", "-colorspace", "bt709",
          "-color_primaries", "bt709", "-color_trc", "bt709", "-video_track_timescale", "30000",
          "-map_metadata", "-1"]
# Left, top, width, height in the original 1280 × 720 image.
CROPS = {
    "full": (0, 0, 1280, 720),
    "opening": (180, 81, 1024, 576),
    "grid": (256, 0, 1024, 576),
    "left": (0, 0, 704, 396),
    "seed": (460, 310, 448, 252),
    "request": (0, 0, 768, 432),
    "wheel": (160, 65, 1024, 576),
    "center-dialog": (354, 0, 800, 450),
    "diameter": (229, 319, 672, 378),
    "bore": (272, 208, 544, 306),
}
VOICE_LEAD = {"rotate-120": 0.65, "rotate-180": 1.15, "rotate-240": 1.15,
              "rotate-300": 1.80, "title": 2.00, "spacing": 2.65}


@dataclass
class Cue:
    name: str
    crop: str
    take: str
    first: int
    last: int


@dataclass
class Shot:
    first: int
    last: int
    crop: str

    @property
    def frames(self):
        return self.last - self.first


def ff(*args, **kwargs):
    return subprocess.run([*FFMPEG, *map(str, args)], check=True, **kwargs)


def seconds(frames):
    return f"{frames / FPS:.6f}"


def load(work):
    crops = dict(line.split("|")[:2] for line in (SCRIPTS / "script.tsv").read_text().splitlines()
                 if line and not line.startswith("#"))
    cues, marks = {}, {}
    for take in ("opening", "build", "continuation"):
        for line in (work / f"takes/{take}.tsv").read_text().splitlines():
            name, *times = line.split("\t")
            frames = [round(float(value) * FPS) for value in times]
            if name.startswith("@"):
                marks[name[1:]] = frames[0]
            else:
                cues[name] = Cue(name, crops[name], take, *frames)
    if list(cues) != list(crops):
        raise ValueError("The recording cue order differs from the narration script")
    return cues, marks


def framing(cue, marks):
    if cue.name in ("rotate-180", "rotate-240", "rotate-300"):
        angle = marks["angle-" + cue.name.removeprefix("rotate-")]
        # The file picker has already been shown in full at the first insertion.
        request = cue.first + round(2.4 * FPS)
        inserted = cue.first + round(5.1 * FPS)
        return [Shot(cue.first, request, "full"), Shot(inserted, angle, "full"),
                Shot(angle, cue.last, "wheel")]
    if cue.name == "reopen":
        result = marks["open-result"]
        return [Shot(cue.first, result, "request"), Shot(result, cue.last, "full")]
    return [Shot(cue.first, cue.last, cue.crop)]


def encode(work, cue, shot, destination):
    finish = "setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=0.14"
    matrix = "flags=lanczos:out_color_matrix=bt709"
    if shot.crop == "entry":
        # Keep the coordinate strip in context and enlarge it above the real field.
        filters = (
            f"[0:v]split[screen][readout];[screen]scale=1920:1080:{matrix}[wide];"
            f"[readout]crop=260:60:1020:660,scale=1040:240:{matrix},"
            "pad=1044:244:2:2:color=0x6c6f94[detail];"
            f"[wide][detail]overlay=828:744,{finish}[out]"
        )
        framing_args = ["-filter_complex_threads", "2", "-filter_complex", filters, "-map", "[out]"]
    else:
        x, y, width, height = CROPS[shot.crop]
        filters = f"crop={width}:{height}:{x}:{y},scale=1920:1080:{matrix},{finish}"
        framing_args = ["-filter_threads", "2", "-vf", filters]
    ff("-ss", seconds(shot.first), "-i", work / f"takes/{cue.take}.mkv",
       *framing_args, "-frames:v", shot.frames, "-an", *ENCODE, destination)


def make_voice(work, durations):
    with wave.open(str(work / f"wavs/{next(iter(durations))}.wav")) as first:
        params = first.getparams()
    rate = params.framerate
    stride = params.sampwidth * params.nchannels
    cursor = 0
    with wave.open(str(work / "voice.wav"), "wb") as out:
        out.setparams(params)
        for cue, frames in durations.items():
            with wave.open(str(work / f"wavs/{cue}.wav")) as wav:
                if wav.getparams()[:3] != params[:3]:
                    raise ValueError(f"Unexpected narration format for {cue}")
                count = wav.getnframes()
                speech = wav.readframes(count)
            size = round((cursor + frames) * rate / FPS) - round(cursor * rate / FPS)
            lead = round(rate * VOICE_LEAD.get(cue, LEAD))
            tail = size - lead - count
            if tail < 0:
                raise ValueError(f"Narration overruns the picture for {cue} by {-tail / rate:.2f}s")
            out.writeframesraw(bytes(lead * stride) + speech + bytes(tail * stride))
            cursor += frames


def normalize(voice):
    base = "pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:TP=-3.5:LRA=7"
    measured = subprocess.run([
        "ffmpeg", "-nostdin", "-hide_banner", "-nostats", "-i", str(voice), "-af",
        base + ":print_format=json", "-f", "null", "-"
    ], capture_output=True, text=True, check=True)
    m = json.loads(re.findall(r"\{[^{}]+\}", measured.stderr)[-1])
    return (f"{base}:measured_I={m['input_i']}:measured_LRA={m['input_lra']}:"
            f"measured_TP={m['input_tp']}:measured_thresh={m['input_thresh']}:"
            f"offset={m['target_offset']}:linear=true")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    work = args.work.resolve()
    cues, marks = load(work)
    clips = work / "clips"
    clips.mkdir(exist_ok=True)
    paths, durations = [], {}
    cursor = 0
    timeline = ["cue\tstart\tend\ttake\tcapture start\tcapture end\tframing"]
    for cue in cues.values():
        shots = framing(cue, marks)
        print(cue.name, flush=True)
        durations[cue.name] = sum(shot.frames for shot in shots)
        for index, shot in enumerate(shots):
            filename = f"{cue.name}-{index}.mp4"
            encode(work, cue, shot, clips / filename)
            paths.append((filename, shot.frames))
            timeline.append("\t".join((cue.name, seconds(cursor), seconds(cursor + shot.frames),
                                       cue.take, seconds(shot.first), seconds(shot.last), shot.crop)))
            cursor += shot.frames
    (work / "timeline.tsv").write_text("\n".join(timeline) + "\n")
    join = clips / "join.txt"
    # Supply exact frame-derived durations to the concat demuxer.
    join.write_text("ffconcat version 1.0\n" + "".join(
        f"file '{name}'\nduration {seconds(frames)}\n"
        for name, frames in paths))
    make_voice(work, durations)
    voice = work / "voice.wav"
    ff("-f", "concat", "-safe", "1", "-i", join, "-i", voice,
       "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", normalize(voice),
       "-c:a", "aac", "-ar", "48000", "-b:a", "160k", "-movflags", "+faststart",
       "-map_metadata", "-1", args.output)


if __name__ == "__main__":
    main()
