#!/usr/bin/env python3
"""Cut the lossless capture and mix the timed workshop narration."""
import argparse
from bisect import bisect_right
from pathlib import Path
import re
import subprocess
import wave

parser = argparse.ArgumentParser()
parser.add_argument("take", type=Path)
parser.add_argument("output", type=Path)
parser.add_argument("--tail", type=Path, required=True, help="second recording")
parser.add_argument("--join", type=float, default=240, help="action clock time of the pickup")
args = parser.parse_args()


def ffmpeg(*command):
    subprocess.run(["ffmpeg", "-hide_banner", "-nostdin", "-y", "-loglevel", "error",
                    *map(str, command)], check=True)


with wave.open("narration/00.wav") as voice:
    channels, width, rate, *_ = voice.getparams()
duration = 352
audio = bytearray(duration * rate * channels * width)
last_end = 0
for index, line in enumerate(Path("script.tsv").read_text().splitlines()):
    seconds, _ = line.split("\t", 1)
    start = round(float(seconds) * rate) * channels * width
    with wave.open(f"narration/{index:02d}.wav") as voice:
        assert (voice.getnchannels(), voice.getsampwidth(), voice.getframerate()) == (channels, width, rate)
        frames = voice.readframes(voice.getnframes())
    end = start + len(frames)
    if start < last_end or end > len(audio):
        raise ValueError(f"Narration overlaps or runs beyond the film at cue {index}")
    audio[start:end] = frames
    last_end = end
with wave.open("voice.wav", "w") as voice:
    voice.setparams((channels, width, rate, 0, "NONE", "not compressed"))
    voice.writeframes(audio)

def capture_offset(take):
    capture_start = float(re.search(r"start: ([\d.]+)", (take / "capture.log").read_text())[1])
    clock = (take / "take.log").read_text()
    action_start = float(re.search(r"unix ([\d.]+)", clock)[1])
    return action_start - capture_start


full = "scale=1920:1440:flags=neighbor,scale=1440:1080:flags=area,pad=1920:1080:240:0:black"


def closeup(crop):
    return f"crop={crop},scale=1920:1080:force_original_aspect_ratio=decrease:force_divisible_by=2:flags=neighbor,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:black"


# The first two shots come from the finished kitchen later in the recording.
shots = [
    (292, 10, full),
    (270, 10, full),
    (0, 97, full),
    (97, 10, closeup("480:270:0:56")),
    (107, 117, full),
    (224, 8, closeup("544:306:80:144")),
]
shots.append((232, 100, full))
for index, (start, length, frame) in enumerate(shots):
    if start < args.join < start + length:
        shots[index:index + 1] = [
            (start, args.join - start, frame),
            (args.join, start + length - args.join, frame),
        ]
        break
assert sum(length for _, length, _ in shots) == duration

anchors = {"main": [], "tail": []}
for line in Path("timing.tsv").read_text().splitlines():
    if line and not line.startswith("#"):
        stage, timeline, source = line.split()
        anchors[stage].append((float(timeline), float(source)))


def source_time(stage, timeline):
    points = anchors[stage]
    index = min(len(points) - 2, bisect_right(points, (timeline, float("inf"))) - 1)
    start, source = points[index]
    next_time, next_source = points[index + 1]
    return source + (timeline - start) * (next_source - source) / (next_time - start)


edit_dir = Path("edit")
edit_dir.mkdir(exist_ok=True)
concat = []
for start, length, framing in shots:
    stage = "tail" if start >= args.join else "main"
    take = args.tail if stage == "tail" else args.take
    offset = capture_offset(take)
    end = start + length
    divisions = [start, *(time for time, _ in anchors[stage] if start < time < end), end]
    for begin, finish in zip(divisions, divisions[1:]):
        segment_length = finish - begin
        source_begin = source_time(stage, begin)
        source_finish = source_time(stage, finish)
        speed = (source_finish - source_begin) / segment_length
        piece = edit_dir / f"{len(concat):02d}.mp4"
        filters = (f"setpts=(PTS-STARTPTS)/{speed:.8f},fps=30,{framing},setsar=1,"
                   "scale=out_color_matrix=bt709")
        ffmpeg(
            "-ss", f"{offset + source_begin:.6f}", "-threads", 3, "-i", take / "take.mkv",
            "-an", "-vf", filters, "-filter_threads", 2, "-t", segment_length,
            "-c:v", "libx264", "-threads", 4, "-preset", "fast", "-crf", 17,
            "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709",
            "-colorspace", "bt709", piece,
        )
        concat.append(f"file '{piece.name}'")
(edit_dir / "concat.txt").write_text("\n".join(concat) + "\n")
ffmpeg(
    "-f", "concat", "-safe", 0, "-i", edit_dir / "concat.txt", "-i", "voice.wav",
    "-map", "0:v", "-map", "1:a", "-af", "loudnorm=I=-16.5:TP=-1.5:LRA=7",
    "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-ar", 48000,
    "-movflags", "+faststart", args.output,
)
