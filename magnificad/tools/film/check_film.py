#!/usr/bin/env python3
"""Check a film master and make a contact sheet from its narrated cues."""
import csv
from io import BytesIO
import json
from pathlib import Path
import subprocess
import sys

from PIL import Image, ImageDraw

film = Path(sys.argv[1])
timeline = Path(sys.argv[2])
sheet_file = Path(sys.argv[3])
probe = json.loads(subprocess.check_output([
    "ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", film
]))
video = next(stream for stream in probe["streams"] if stream["codec_type"] == "video")
audio = next(stream for stream in probe["streams"] if stream["codec_type"] == "audio")
assert (video["codec_name"], video["width"], video["height"], video["r_frame_rate"]) == (
    "h264", 1920, 1080, "30/1"
)
assert audio["codec_name"] == "aac" and abs(float(audio["duration"]) - float(video["duration"])) < 0.15
print(f'{float(video["duration"]):.2f} s, 1920 × 1080, 30 fps, H.264 and AAC')
with timeline.open(newline="") as source:
    cues = list(csv.DictReader(source, delimiter="\t"))

def seconds(stamp):
    minutes, remainder = stamp.split(":")
    return int(minutes) * 60 + float(remainder)

columns = 4
width, height = 396, 246
rows = (len(cues) + columns - 1) // columns
sheet = Image.new("RGB", (columns * width, rows * height), "#252a31")
labels = ImageDraw.Draw(sheet)
for i, cue in enumerate(cues):
    x, y = (i % columns) * width, (i // columns) * height
    stamp = seconds(cue["Start"]) * 0.48 + seconds(cue["End"]) * 0.52
    png = subprocess.check_output([
        "ffmpeg", "-v", "error", "-threads", "2", "-ss", f"{stamp:.3f}", "-i", film,
        "-frames:v", "1", "-filter_threads", "1", "-vf", "scale=384:216",
        "-c:v", "png", "-f", "image2pipe", "-"
    ])
    with Image.open(BytesIO(png)) as frame:
        sheet.paste(frame, (x + 6, y + 6))
    labels.text((x + 8, y + 225), f'{cue["Start"]}  {cue["Cue"]}', fill="white")
sheet.save(sheet_file)
