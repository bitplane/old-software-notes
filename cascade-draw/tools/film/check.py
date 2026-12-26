#!/usr/bin/env python3
"""Verify the encoded streams and make a contact sheet of the edited cues."""
import argparse
import csv
import json
from pathlib import Path
import re
import subprocess

from PIL import Image, ImageDraw

from record import FPS


def check(film, work):
    output = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(film),
    ], text=True)
    data = json.loads(output)
    video, voice = data["streams"]
    cues = list(csv.DictReader((work / "timeline.tsv").open(), delimiter="\t"))
    expected = round(float(cues[-1]["end"]) * FPS)
    actual = int(video["nb_frames"])
    assert (video["width"], video["height"], video["r_frame_rate"]) == (1920, 1080, f"{FPS}/1")
    assert video["codec_name"] == "h264" and video["pix_fmt"] == "yuv420p"
    assert voice["codec_name"] == "aac" and voice["channels"] == 2
    assert actual == expected, (actual, expected)
    assert abs(float(voice["duration"]) - actual / FPS) < .05
    print(f"{actual} frames at {FPS} fps, {actual / FPS:.3f}s")
    verify = subprocess.run([
        "nice", "-n", "10", "ffmpeg", "-nostdin", "-hide_banner", "-nostats", "-xerror", "-threads", "2",
        "-i", str(film), "-map", "0:v:0", "-map", "0:a:0",
        "-vf", "blackdetect=d=0.067:pic_th=0.9995:pix_th=0.03",
        "-af", "loudnorm=print_format=json", "-f", "null", "-",
    ], capture_output=True, text=True, check=True, timeout=150)
    assert "black_start:" not in verify.stderr, verify.stderr
    levels = json.loads(re.findall(r"\{[^{}]+\}", verify.stderr)[-1])
    loudness = float(levels["input_i"])
    peak = float(levels["input_tp"])
    assert -17.5 < loudness < -15.5 and peak < -2.5, levels
    print(f"Narration {loudness:.2f} LUFS integrated, {peak:.2f} dBTP")
    sheet = Image.new("RGB", (1280, ((len(cues) + 3) // 4) * 205), "#171717")
    draw = ImageDraw.Draw(sheet)
    for index, cue in enumerate(cues):
        timestamp = 0.23 * float(cue["start"]) + 0.77 * float(cue["end"])
        bits = subprocess.check_output([
            "ffmpeg", "-nostdin", "-loglevel", "error", "-threads", "2", "-ss", f"{timestamp:.3f}",
            "-i", str(film), "-frames:v", "1", "-vf", "scale=320:180",
            "-f", "rawvideo", "-pix_fmt", "rgb24", "-",
        ], timeout=12)
        x, y = index % 4 * 320, index // 4 * 205
        sheet.paste(Image.frombytes("RGB", (320, 180), bits), (x, y))
        draw.text((x + 7, y + 184), f"{cue['cue']}  {cue['title']}", fill="white")
    sheet.save(work / "contact.png")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("film", type=Path)
    parser.add_argument("work", type=Path)
    args = parser.parse_args()
    check(args.film, args.work)
