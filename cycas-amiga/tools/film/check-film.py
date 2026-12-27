#!/usr/bin/env python3
"""Verify the encoded film and make a review sheet from its actual frames."""
import argparse
import json
from pathlib import Path
import subprocess

from PIL import Image, ImageDraw


def run(*args):
    return subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("film", type=Path)
    parser.add_argument("review", type=Path)
    args = parser.parse_args()
    info = json.loads(run("ffprobe", "-v", "error", "-show_streams",
                          "-show_format", "-of", "json", args.film).stdout)
    video, = [stream for stream in info["streams"] if stream["codec_type"] == "video"]
    audio, = [stream for stream in info["streams"] if stream["codec_type"] == "audio"]
    assert (video["width"], video["height"], video["avg_frame_rate"]) == (1920, 1080, "30/1")
    assert video["codec_name"] == "h264" and audio["codec_name"] == "aac"
    length = float(video["duration"])
    difference = abs(length - float(audio["duration"]))
    if difference > 0.10:
        raise ValueError(f"Audio/video endpoints differ by {difference:.3f} seconds")
    level = run("ffmpeg", "-hide_banner", "-nostats", "-i", args.film,
                "-af", "ebur128=peak=true", "-vn", "-f", "null", "-").stderr.decode()
    print(f"{length:.2f}s, {video['nb_frames']} frames, AAC {audio['sample_rate']} Hz")
    summary = level.rsplit("Summary:", 1)[1].split("[out#", 1)[0]
    print(summary.rstrip())
    args.review.mkdir(exist_ok=True, parents=True)
    for index, offset in enumerate([1.0, *[4 + (length - 8) * i / 21 for i in range(22)], length - 1.0]):
        frame = args.review / f"frame-{index:02}.png"
        run("ffmpeg", "-v", "error", "-y", "-ss", str(offset), "-i", args.film,
            "-frames:v", "1", "-vf", "scale=480:-1", frame)
        if index == 0:
            sheet = Image.new("RGB", (4 * 480, 6 * 294), "#172025")
            labels = ImageDraw.Draw(sheet)
        x, y = 480 * (index % 4), 294 * (index // 4)
        with Image.open(frame) as thumb:
            sheet.paste(thumb, (x, y))
        labels.text((x + 14, y + 274), f"{offset:.1f}s", fill="white")
    sheet.save(args.review / "contact-sheet.png")


if __name__ == "__main__":
    main()
