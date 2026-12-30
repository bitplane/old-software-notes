#!/usr/bin/env python3
"""Cut the single guest-window take against the narration at 30 fps."""
import argparse
from decimal import Decimal
from pathlib import Path
import subprocess

FILM = Path(__file__).resolve().parents[1]
FULL = (640, 480, 0, 0)
# Each tuple gives the scene, first and last seconds, then the crop in guest pixels.
# A missing last second keeps that view through the end of the film.
CLOSE_VIEWS = [
    ("door_options", 4.7, 13.1, (480, 360, 80, 30)),
    ("measure_area", 10.0, 14.2, (416, 312, 112, 90)),
    ("dim_width", 6.5, 8.9, (352, 264, 144, 90)),
    ("dim_width", 11.55, 13.45, (256, 192, 198, 178)),
    ("print", 12.3, None, (480, 360, 80, 90)),
]


def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *args], check=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("take", type=Path)
    parser.add_argument("clock", type=Path)
    parser.add_argument("work", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    raw_start, first_scene = args.clock.read_text().split()
    offset = round((Decimal(first_scene) - Decimal(raw_start) / 1_000_000) * 30)
    if not 0 <= offset < 360:
        raise ValueError(f"Unexpected recording lead-in of {offset} frames")

    scenes = {}
    total = 0
    for row in (args.work / "timing.tsv").read_text().splitlines():
        name, start, duration = row.split()
        scenes[name] = int(start)
        total = int(start) + int(duration)

    clips = []
    start = 0
    for scene, first, last, crop in CLOSE_VIEWS:
        first_frame = scenes[scene] + round(30 * first)
        last_frame = total if last is None else scenes[scene] + round(30 * last)
        clips.extend([(start, first_frame, FULL), (first_frame, last_frame, crop)])
        start = last_frame
    if start < total:
        clips.append((start, total, FULL))

    cuts = args.work / "cuts"
    cuts.mkdir(exist_ok=True)
    concat = []
    for index, (start, stop, crop) in enumerate(clips):
        target = cuts / f"{index:02d}.mp4"
        region = ":".join(map(str, crop))
        filters = (
            f"fps=30:start_time=0,crop={region},scale=1440:1080:flags=neighbor,"
            "pad=1920:1080:240:0:0x181a1e,setsar=1"
        )
        ffmpeg(
            "-ss", f"{(offset + start) / 30:.6f}", "-i", args.take,
            "-frames:v", str(stop - start), "-vf", filters, "-an",
            "-c:v", "libx264", "-crf", "17", "-preset", "fast", "-threads", "5",
            "-pix_fmt", "yuv420p", "-video_track_timescale", "30000", target,
        )
        concat.append(f"file '{target.name}'\nduration {(stop - start) / 30:.6f}\n")

    listing = cuts / "concat.txt"
    listing.write_text("".join(concat))
    ffmpeg(
        "-f", "concat", "-safe", "1", "-i", listing, "-i", args.work / "narration.wav",
        "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af",
        "loudnorm=I=-16.5:TP=-2:LRA=8", "-ar", "48000", "-c:a", "aac", "-b:a", "160k",
        "-t", f"{total / 30:.6f}", "-movflags", "+faststart", args.output,
    )
    print(f"{total} frames, {total / 30:.2f} seconds, {offset} frames skipped at the start")


if __name__ == "__main__":
    main()
