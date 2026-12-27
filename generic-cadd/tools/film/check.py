#!/usr/bin/env python3
"""Check the finished streams and the native jig, and extract review stills."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path
import re
import subprocess
import sys

from PIL import Image, ImageDraw


def check_jig(reader, drawing):
    data = json.loads(subprocess.check_output(
        [sys.executable, reader, drawing, "--entities"], text=True,
    ))
    top = [item for item in data["entities"] if item["definition_depth"] == 0]
    expected = {2: 10, 10: 4, 20: 24, 24: 2, 62: 5, 102: 3}
    if Counter(item["type"] for item in top) != expected:
        raise ValueError("Native entity counts differ from the jig")
    centers = sorted((item["center"], item["radius"]) for item in top if item["type"] == 10)
    if centers != [([x, 1.125], .09375) for x in (1., 1.5, 4.5, 5.)]:
        raise ValueError("Hole centers or radii differ from the jig")
    outline = [(0, 0), (6, 0), (6, 1.875), (5.625, 2.25), (3.25, 2.25),
               (3, 2), (2.75, 2.25), (.375, 2.25), (0, 1.875), (0, 0)]
    lines = [(tuple(a), tuple(b)) for item in top if item["type"] == 2
             for a, b in [item["points"]]]
    if lines != [*zip(outline, outline[1:]), ((3, 0), (3, 2))]:
        raise ValueError("Outline or centerline differs from the jig")
    print(data["version_label"], "with four 3/16-inch holes, five dimensions and two text objects")


def check_film(film):
    info = json.loads(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", film],
        text=True,
    ))
    video, audio = info["streams"]
    if (video["width"], video["height"], video["avg_frame_rate"]) != (1920, 1080, "30/1"):
        raise ValueError("Expected 1920 × 1080 video at 30 frames per second")
    if not math.isclose(float(video["duration"]), float(audio["duration"]), abs_tol=.05):
        raise ValueError("Picture and narration end at different times")
    check = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-xerror", "-i", film,
         "-af", "ebur128=peak=true", "-f", "null", "-"],
        capture_output=True, text=True, check=True,
    )
    loudness = re.search(r"Integrated loudness:\s+I:\s+([\d.-]+) LUFS", check.stderr)
    peak = re.findall(r"Peak:\s+([\d.-]+) dBFS", check.stderr)
    if not loudness or not peak or not -17 <= float(loudness[1]) <= -16 or float(peak[-1]) > -1:
        raise ValueError("Narration level differs from the workshop reference")
    duration = float(video["duration"])
    print(f"{duration:.2f} s, {video['nb_frames']} frames, {loudness[1]} LUFS, {peak[-1]} dBTP")
    return duration


def contact_sheet(film, duration, review):
    review.mkdir(exist_ok=True)
    sheet = Image.new("RGB", (1280, 1000), "#242424")
    label = ImageDraw.Draw(sheet)
    for i in range(20):
        stamp = 4 + i * (duration - 9) / 19
        path = review / f"still-{i:02}.png"
        subprocess.run(
            ["ffmpeg", "-v", "error", "-nostdin", "-y", "-ss", f"{stamp:.2f}", "-i", film,
             "-frames:v", "1", "-vf", "scale=640:360", "-threads", "1", path], check=True,
        )
        with Image.open(path) as frame:
            x, y = i % 4 * 320, i // 4 * 200
            sheet.paste(frame.resize((320, 180), Image.Resampling.LANCZOS), (x, y))
            label.text((x + 6, y + 181), f"{int(stamp)//60}:{int(stamp)%60:02}", fill="white")
    sheet.save(review / "contact-sheet.png")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("film", type=Path)
    parser.add_argument("reader", type=Path)
    parser.add_argument("drawing", type=Path)
    parser.add_argument("review", type=Path)
    args = parser.parse_args()
    check_jig(args.reader, args.drawing)
    contact_sheet(args.film, check_film(args.film), args.review)
