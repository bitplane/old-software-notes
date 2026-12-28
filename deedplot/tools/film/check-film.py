#!/usr/bin/env python3
"""Check the film streams, scan their decode, and make a sheet of cue frames."""
import argparse
import csv
import json
import math
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

from PIL import Image, ImageDraw, ImageFont

def run(*args):
    return subprocess.run(args, check=True, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

def check(film, timeline, output):
    probe = json.loads(run(
        "ffprobe", "-v", "error", "-show_streams", "-show_format", "-show_chapters",
        "-of", "json", str(film),
    ).stdout)
    video = next(s for s in probe["streams"] if s["codec_type"] == "video")
    audio = next(s for s in probe["streams"] if s["codec_type"] == "audio")
    assert (video["width"], video["height"], video["avg_frame_rate"]) == (1920, 1080, "30/1")
    assert (video["codec_name"], audio["codec_name"]) == ("h264", "aac")
    assert abs(float(video["duration"]) - float(audio["duration"])) < .04
    assert len(probe["chapters"]) == 6
    decoded = run(
        "ffmpeg", "-hide_banner", "-nostats", "-xerror", "-i", str(film),
        "-map", "0:v:0", "-map", "0:a:0", "-af", "ebur128=peak=true", "-f", "null", "-",
    )
    summary = decoded.stderr.rsplit("Summary:", 1)[-1]
    loud = re.search(r"I:\s+([\-\d.]+) LUFS", summary)
    peak = re.search(r"Peak:\s+([\-\d.]+) dBFS", summary)
    assert loud and abs(float(loud[1]) + 16.5) < .7, summary
    assert peak and float(peak[1]) <= -2.5, summary
    print(f"{video['nb_frames']} frames at {video['avg_frame_rate']} fps")
    print(f"Duration {video['duration']} s")
    print(summary.strip())

    with timeline.open() as source:
        rows = list(csv.DictReader(source, delimiter="\t"))
    assert abs(float(rows[-1]["end"]) - float(video["duration"])) < .04
    width, height, columns = 384, 243, 4
    sheet = Image.new("RGB", (width * columns, height * math.ceil(len(rows)/columns)), "#202020")
    labels = ImageDraw.Draw(sheet)
    font = ImageFont.truetype("DejaVuSansMono.ttf", size=14)
    with TemporaryDirectory(dir=output.parent) as folder:
        still = Path(folder) / "cue.png"
        for index, row in enumerate(rows):
            begin, end = float(row["start"]), float(row["end"])
            at = max(begin, end - (1 if index < len(rows) - 1 else .2))
            run("ffmpeg", "-v", "error", "-y", "-ss", str(at), "-i", str(film),
                "-frames:v", "1", "-vf", "scale=384:216", str(still))
            x, y = index % columns * width, index // columns * height
            sheet.paste(Image.open(still), (x, y))
            labels.text((x+8, y+218), f"{begin:06.2f}  {row['cue']}", fill="white", font=font)
    sheet.save(output)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("film", type=Path)
    parser.add_argument("timeline", type=Path)
    parser.add_argument("contact_sheet", type=Path)
    args = parser.parse_args()
    check(args.film, args.timeline, args.contact_sheet)
