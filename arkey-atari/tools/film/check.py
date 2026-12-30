#!/usr/bin/env python3
"""Check the delivered movie and make a local contact sheet from its scene marks."""
import argparse
import json
from pathlib import Path
import subprocess

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("movie", type=Path)
parser.add_argument("timeline", type=Path)
parser.add_argument("work", type=Path)
args = parser.parse_args()
args.work.mkdir(parents=True, exist_ok=True)

info = json.loads(subprocess.check_output([
    "ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(args.movie)
]))
video, audio = info["streams"]
assert (video["codec_type"], video["width"], video["height"], video["r_frame_rate"]) == (
    "video", 1920, 1080, "30/1"
), video
assert video["pix_fmt"] == "yuv420p", video
assert (audio["codec_type"], audio["codec_name"], audio["sample_rate"]) == ("audio", "aac", "48000"), audio
assert abs(float(video["duration"]) - float(audio["duration"])) < 0.1, info
print(f"{info['format']['duration']} s; {video['nb_frames']} frames; {video['avg_frame_rate']} average fps")

volume = subprocess.run(
    ["ffmpeg", "-hide_banner", "-i", str(args.movie), "-vn", "-af", "volumedetect", "-f", "null", "-"],
    check=True, capture_output=True, text=True,
).stderr
for line in volume.splitlines():
    if "mean_volume" in line or "max_volume" in line:
        print(line)

scene_marks = json.loads(args.timeline.read_text())
origin = round(scene_marks[0]["start"] * 30) / 30
sheets = []
for index, scene in enumerate(scene_marks):
    start, end = scene["start"], scene["end"]
    position = start + (end - start) * 0.63 - origin
    thumb = args.work / f"{index + 1:02d}-{scene['scene']}.png"
    subprocess.run([
        "ffmpeg", "-v", "error", "-nostdin", "-y", "-ss", f"{position:.3f}", "-i", str(args.movie),
        "-frames:v", "1", "-vf", "scale=480:-2:flags=area", "-threads", "1", str(thumb),
    ], check=True)
    sheets.extend(["-label", f"{scene['scene']}  {position:.1f} s", str(thumb)])

subprocess.run([
    "montage", "-font", "DejaVu-Sans", "-pointsize", "18", *sheets,
    "-tile", "4x", "-geometry", "+3+9", str(args.work / "contact.png"),
], check=True)
