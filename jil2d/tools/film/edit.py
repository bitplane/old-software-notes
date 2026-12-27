#!/usr/bin/env python3
"""Cut and level the JIL2D screen take using the recorded cue times."""
import argparse
import json
from pathlib import Path
import subprocess
import wave

FPS = 30
TITLE_HOLD = 17.7
SPLIT_CUES = {21: (2.6, 10.4), 22: (4.6, 9.6), 23: (0.9, 7.4)}
SCALE = "scale=1728:1080:flags=neighbor,pad=1920:1080:96:0:black"


def voice_track(work, marks, seconds):
    target = work / "narration.wav"
    with wave.open(str(work / "voice" / "01.wav"), "rb") as first:
        channels, sample_width, rate, _, compression, _ = first.getparams()
    if (channels, sample_width, compression) != (1, 2, "NONE"):
        raise ValueError("Expected mono 16-bit PCM narration")
    track = bytearray(round(seconds * rate) * sample_width)
    previous_end = 0
    for mark in marks:
        cue = mark["cue"]
        if cue in SPLIT_CUES:
            first, second = SPLIT_CUES[cue]
            phrases = [(f"{cue:02}-a", first), (f"{cue:02}-b", second)]
        else:
            phrases = [(f"{cue:02}", 0.23)]
        for filename, delay in phrases:
            with wave.open(str(work / "voice" / f"{filename}.wav"), "rb") as clip:
                if (clip.getnchannels(), clip.getsampwidth(), clip.getframerate()) != (1, 2, rate):
                    raise ValueError("Narration clips have different PCM formats")
                offset = max(0, round((mark["start"] + delay) * rate)) * sample_width
                content = clip.readframes(clip.getnframes())
                end = offset + len(content)
                if offset < previous_end or end > len(track):
                    raise ValueError(f"Narration cue {cue} does not fit")
                track[offset:end] = content
                previous_end = end
    with wave.open(str(target), "wb") as mix:
        mix.setparams((1, 2, rate, 0, "NONE", "not compressed"))
        mix.writeframes(track)
    return target


def normalize(audio):
    spec = "loudnorm=I=-16.5:TP=-1.5:LRA=8"
    check = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", str(audio),
         "-af", spec + ":print_format=json", "-f", "null", "-"],
        capture_output=True, text=True, check=True)
    first_pass, _ = json.JSONDecoder().raw_decode(check.stderr[check.stderr.rfind("{"):])
    return (spec + f":measured_I={first_pass['input_i']}"
            f":measured_TP={first_pass['input_tp']}"
            f":measured_LRA={first_pass['input_lra']}"
            f":measured_thresh={first_pass['input_thresh']}"
            f":offset={first_pass['target_offset']}:linear=true")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--continuation", metavar="NAME", action="append", default=[],
                        help="join another capture at its first cue")
    args = parser.parse_args()
    work = args.work.resolve()
    names = ["take", *args.continuation]
    timelines = [
        json.loads((work / ("timeline.json" if name == "take" else f"{name}.json")).read_text())
        for name in names
    ]
    inputs, parts, marks = [], [], []
    seconds = 0.0
    for index, (name, timeline) in enumerate(zip(names, timelines)):
        filename = work / f"{name}.mkv"
        start = round(timeline[0]["start"] * FPS) / FPS
        if index + 1 < len(timelines):
            cutoff = timelines[index + 1][0]["cue"]
            overlap = next((mark["start"] for mark in timeline if mark.get("cue") == cutoff), None)
            if overlap is None:
                duration = subprocess.check_output(
                    ["ffprobe", "-v", "error", "-show_entries", "format=duration",
                     "-of", "csv=p=0", str(filename)], text=True)
                overlap = float(duration) - 0.10
            stop = overlap
        else:
            cutoff, stop = 25, timeline[-1]["end"]
        duration = int((stop - start) * FPS) / FPS
        inputs += ["-ss", str(start), "-i", str(filename)]
        parts.append(f"[{index}:v]fps={FPS},trim=duration={duration},setpts=PTS-STARTPTS[p{index}];")
        marks += [{"cue": mark["cue"], "start": mark["start"] - start + seconds}
                  for mark in timeline if mark.get("cue", 99) < cutoff]
        seconds += duration
    if [mark["cue"] for mark in marks] != list(range(1, 25)):
        raise ValueError("The screen take is incomplete")
    list_parts = "".join(f"[p{i}]" for i in range(len(parts)))
    base = "".join(parts) + f"{list_parts}concat=n={len(parts)}:v=1:a=0[base];"
    opener_index = len(parts)
    narrator = voice_track(work, marks, seconds)
    loudness = normalize(narrator)
    font_dir = "/usr/share/fonts/truetype/dejavu"
    title = (f"drawtext=fontfile={font_dir}/DejaVuSans-Bold.ttf:"
             "text=A feed-grinder wrench:x=197:y=157:fontsize=52:fontcolor=0x151515:"
             "enable='lt(t,9.5)'")
    subtitle = (f"drawtext=fontfile={font_dir}/DejaVuSans.ttf:"
                "text=JIL2D 1b   |   ATARI ST (1988):x=200:y=222:fontsize=25:fontcolor=0x282828:"
                "enable='lt(t,9.5)'")
    picture = (base + f"[base]{SCALE}[take];"
               f"[{opener_index}:v]{SCALE},{title},{subtitle}[opening];"
               f"[take][opening]overlay=enable='lt(t,{TITLE_HOLD})',"
               f"fade=t=out:st={seconds-0.9:.3f}:d=0.85,format=yuv420p[v]")
    subprocess.run(
        ["nice", "ffmpeg", "-y", "-nostdin", "-hide_banner", "-loglevel", "warning",
         "-filter_complex_threads", "2", *inputs, "-loop", "1", "-framerate", str(FPS), "-i", str(work / "take-shots/reopened-dwg.png"),
         "-i", str(narrator), "-filter_complex", picture, "-map", "[v]", "-map", f"{opener_index + 1}:a:0",
         "-af", loudness, "-t", str(seconds),
         "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-threads", "4",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-movflags", "+faststart",
         "-metadata", "title=A feed-grinder wrench in JIL2D 1b (Atari ST, 1988)",
         str(args.output)], check=True)


if __name__ == "__main__":
    main()
