#!/usr/bin/env python3
"""Check the delivery streams and sample the application at each cue."""

import argparse
import csv
from fractions import Fraction
from io import BytesIO
import json
from pathlib import Path
import subprocess

from PIL import Image, ImageDraw


def run(*command):
    return subprocess.check_output(command)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("film", type=Path)
    parser.add_argument("sheet", type=Path)
    options = parser.parse_args()
    program = options.film
    probe = json.loads(run("ffprobe", "-v", "error", "-show_streams", "-show_chapters",
                           "-show_format", "-of", "json", program))
    streams = {stream["codec_type"]: stream for stream in probe["streams"]}
    video = streams["video"]
    audio = streams["audio"]
    if ((video["width"], video["height"]) != (1920, 1080)
            or Fraction(video["avg_frame_rate"]) != 30
            or Fraction(video["r_frame_rate"]) != 30):
        raise ValueError("Video must be 1920 × 1080 at 30 fps.")
    if video["codec_name"] != "h264" or audio["codec_name"] != "aac":
        raise ValueError("Expected H.264 video and AAC speech.")

    rows = list(csv.DictReader(program.with_name("timeline.tsv").open(), delimiter="\t"))
    end = float(rows[-1]["End (s)"])
    video_duration = int(video["nb_frames"]) / 30
    duration = float(probe["format"]["duration"])
    if abs(end - video_duration) > 0.001 or abs(duration - video_duration) > 0.05:
        raise ValueError("Film duration differs from the cue timeline.")
    print(f"{video['width']} × {video['height']} · {video['r_frame_rate']} · {duration:.2f}s")
    print(f"{video['nb_frames']} video frames and {len(probe['chapters'])} chapters")

    width, height = 480, 298
    columns = 4
    sheet = Image.new("RGB", (columns * width, ((len(rows) + 3) // 4) * height), "#191919")
    labels = ImageDraw.Draw(sheet)
    for i, row in enumerate(rows):
        start = float(row["Start (s)"])
        finish = float(row["End (s)"])
        moment = start + (finish - start) * 0.75
        still = run(
            "ffmpeg", "-v", "error", "-nostdin", "-ss", f"{moment:.3f}", "-i", program,
            "-frames:v", "1", "-vf", "scale=480:270:flags=area", "-f", "image2pipe",
            "-vcodec", "png", "-threads", "1", "-",
        )
        x, y = (i % columns) * width, (i // columns) * height
        sheet.paste(Image.open(BytesIO(still)), (x, y))
        labels.text((x + 9, y + 278),
                    f"{row['Cue']}  {moment:06.2f}s  {row['Chapter']}", fill="white")
    sheet.save(options.sheet)


if __name__ == "__main__":
    main()
