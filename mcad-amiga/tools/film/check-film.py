#!/usr/bin/env python3
"""Check the delivered stream and build a contact sheet of filmed cues."""
import argparse
import csv
import json
from pathlib import Path
import re
import subprocess

from PIL import Image, ImageDraw, ImageFont
import io


def check(film, timeline, sheet_path):
    probe = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_streams", "-show_format", "-show_chapters",
        "-of", "json", str(film),
    ]))
    video, = (s for s in probe["streams"] if s["codec_type"] == "video")
    audio, = (s for s in probe["streams"] if s["codec_type"] == "audio")
    duration = float(probe["format"]["duration"])
    assert video["codec_name"] == "h264"
    assert (video["width"], video["height"], video["r_frame_rate"]) == (1920, 1080, "30/1")
    assert video["pix_fmt"] == "yuv420p" and video["sample_aspect_ratio"] == "1:1"
    assert audio["codec_name"] == "aac" and audio["channels"] == 2
    assert abs(float(audio["duration"]) - float(video["duration"])) <= .05
    assert len(probe["chapters"]) == 7
    with timeline.open(newline="") as stream:
        scenes = list(csv.DictReader(stream, delimiter="\t"))
    assert abs(float(scenes[-1]["film end"]) - duration) <= .05
    print(f"{duration:.2f} seconds · {video['nb_frames']} frames · "
          f"{video['avg_frame_rate']} average fps · {len(probe['chapters'])} chapters")

    decoded = subprocess.run([
        "ffmpeg", "-v", "info", "-xerror", "-threads", "3", "-i", str(film),
        "-af", "ebur128=peak=true", "-f", "null", "-",
    ], check=True, text=True, capture_output=True)
    summary = decoded.stderr.rsplit("Summary:", 1)[-1]
    level = float(re.search(r"I:\s*(-?[\d.]+) LUFS", summary)[1])
    peak = float(re.search(r"Peak:\s*(-?[\d.]+) dBFS", summary)[1])
    assert -17.0 <= level <= -16.0
    assert peak <= -2.5
    print(f"{level:.1f} LUFS integrated · {peak:.1f} dBTP")

    # Sample picture across each cue, including input and result.
    sample = []
    for scene in scenes:
        start, stop = float(scene["film start"]), float(scene["film end"])
        for fraction in (.24, .52, .80):
            sample.append((scene["cue"], start + fraction * (stop - start)))
    cols, width, image_height, label_height = 6, 320, 180, 23
    rows = (len(sample) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * width, rows * (image_height + label_height)), "#242421")
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.truetype("DejaVuSans.ttf", 14)
    for i, (cue, position) in enumerate(sample):
        png = subprocess.check_output([
            "ffmpeg", "-v", "error", "-threads", "2", "-ss", str(position), "-i", str(film),
            "-frames:v", "1", "-vf", f"scale={width}:{image_height}", "-threads", "1",
            "-c:v", "png", "-f", "image2pipe", "-",
        ])
        with Image.open(io.BytesIO(png)) as frame:
            x, y = (i % cols) * width, (i // cols) * (image_height + label_height)
            sheet.paste(frame, (x, y))
            draw.text((x + 8, y + image_height + 3), f"{cue}  {position:.1f}s",
                      font=font, fill="#f5eee1")
    sheet.save(sheet_path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("film", type=Path)
    parser.add_argument("timeline", type=Path)
    parser.add_argument("sheet", type=Path)
    args = parser.parse_args()
    check(args.film, args.timeline, args.sheet)


if __name__ == "__main__":
    main()
