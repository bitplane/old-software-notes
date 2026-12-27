#!/usr/bin/env python3
"""Decode the final film and save full and half-size inspection frames."""

import argparse
import csv
import json
from pathlib import Path
import re
import subprocess

from PIL import Image, ImageDraw


def run(*args):
    return subprocess.run(list(map(str, args)), check=True, text=True, capture_output=True)


def ff(*args):
    return run("ffmpeg", "-v", "info", "-nostdin", "-hide_banner", "-nostats", "-y", *args)


def check(film, timeline, directory):
    directory.mkdir(parents=True, exist_ok=True)
    info = json.loads(run("ffprobe", "-v", "error", "-show_streams", "-show_format",
                          "-of", "json", film).stdout)
    video, audio = info["streams"]
    assert (video["width"], video["height"], video["r_frame_rate"], video["avg_frame_rate"]) == (
        1920, 1080, "30/1", "30/1")
    assert (audio["channels"], audio["sample_rate"]) == (2, "48000")
    with timeline.open() as file:
        rows = list(csv.DictReader(file, delimiter="\t"))
    assert abs(float(rows[-1]["end"])-float(info["format"]["duration"])) < .09
    print(f"{info['format']['duration']} seconds, 1920 × 1080, 30 fps, stereo 48 kHz")
    log = ff("-threads", 4, "-i", film, "-vn", "-af",
             "ebur128=peak=true,silencedetect=n=-44dB:d=1.5", "-f", "null", "-").stderr
    (directory / "audio.log").write_text(log)
    loudness = float(re.findall(r"\bI:\s*(-?[\d.]+) LUFS", log)[-1])
    peak = float(re.findall(r"Peak:\s*(-?[\d.]+) dBFS", log)[-1])
    assert -17.2 <= loudness <= -15.8 and peak <= -1
    gaps = list(map(float, re.findall(r"silence_duration:\s*([\d.]+)", log)))
    print(f"{loudness:.1f} LUFS, {peak:.1f} dBTP, longest pause {max(gaps, default=0):.2f} s")

    for fraction in (.32, .76):
        frames = []
        for row in rows:
            start, end = map(float, (row["start"], row["end"]))
            frames.append(round(30*(start+(end-start)*fraction)))
        select = "+".join(f"eq(n\\,{frame})" for frame in frames)
        suffix = str(round(fraction*100))
        ff("-threads", 4, "-i", film, "-an", "-vf", f"select={select},scale=352:198",
           "-fps_mode", "vfr", "-q:v", 2, directory / f"{suffix}-%02d.jpg")
        canvas = Image.new("RGB", (4*360, ((len(rows)+3)//4)*222), "#18191d")
        pen = ImageDraw.Draw(canvas)
        for index, (row, frame) in enumerate(zip(rows, frames), 1):
            x, y = ((index-1)%4)*360, ((index-1)//4)*222
            with Image.open(directory / f"{suffix}-{index:02d}.jpg") as still:
                canvas.paste(still, (x+4, y+2))
            pen.text((x+8, y+202), f"{row['cue']}   {frame/30:6.2f}s", fill="#f0f2f5")
        canvas.save(directory / f"contact-{suffix}.jpg", quality=90)

    for cue in ("diameter", "short-profile", "edit", "new-profile", "body-hole", "spout-edge", "page"):
        row = next(row for row in rows if row["cue"] == cue)
        position = float(row["start"])*.32+float(row["end"])*.68
        ff("-ss", f"{position:.3f}", "-i", film, "-frames:v", 1,
           directory / f"{cue}-full.png")
        ff("-ss", f"{position:.3f}", "-i", film, "-vf", "scale=960:540",
           "-frames:v", 1, directory / f"{cue}-half.png")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("film", type=Path)
    parser.add_argument("timeline", type=Path)
    parser.add_argument("check_directory", type=Path)
    args = parser.parse_args()
    check(args.film, args.timeline, args.check_directory)
