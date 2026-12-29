#!/usr/bin/env python3
"""Check the encoded streams and make cue contact sheets for visual inspection."""
import argparse
import csv
import json
from pathlib import Path
import re
import subprocess

from PIL import Image, ImageDraw


def run(*args):
    return subprocess.run(list(map(str, args)), check=True, capture_output=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("film", type=Path)
    parser.add_argument("output", type=Path, help="directory for check stills")
    args = parser.parse_args()
    film, folder = args.film, args.output
    folder.mkdir(parents=True, exist_ok=True)
    meta = json.loads(run("ffprobe", "-v", "error", "-show_streams", "-show_format",
                          "-of", "json", film).stdout)
    video, audio = meta["streams"]
    with film.with_name("timeline.tsv").open() as timing:
        cues = list(csv.DictReader(timing, delimiter="\t"))
    seconds = int(cues[-1]["end"])
    assert (video["codec_name"], video["width"], video["height"], video["r_frame_rate"],
            video["pix_fmt"], int(video["nb_frames"])) == ("h264", 1920, 1080, "30/1", "yuv420p", seconds * 30)
    assert (audio["codec_name"], audio["sample_rate"], audio["channels"]) == ("aac", "48000", 2)
    assert abs(float(meta["format"]["duration"]) - seconds) < .05

    loudness = run("ffmpeg", "-hide_banner", "-nostats", "-xerror", "-i", film, "-vn",
                   "-af", "ebur128=peak=true,silencedetect=n=-45dB:d=1.5",
                   "-f", "null", "-").stderr.decode()
    integrated = float(re.findall(r"\bI:\s*(-?[\d.]+) LUFS", loudness)[-1])
    peak = float(re.findall(r"\bPeak:\s*(-?[\d.]+) dBFS", loudness)[-1])
    longest = max(map(float, re.findall(r"silence_duration: ([\d.]+)", loudness)), default=0.0)
    assert abs(integrated + 16.5) <= 1, integrated
    assert peak < -1, peak
    print(f"1920 × 1080, 30 fps, {seconds} s, {video['nb_frames']} frames")
    print(f"Integrated {integrated} LUFS, true peak {peak} dBFS, longest quiet interval {longest:.2f} s")

    positions = []
    for cue in cues:
        lo, hi = int(cue["start"]), int(cue["end"])
        for fraction in (.35, .82):
            positions.append((cue["cue"], round((lo + (hi - lo) * fraction) * 30)))
    select = "+".join(f"eq(n\\,{frame})" for _, frame in positions)
    run("ffmpeg", "-v", "error", "-xerror", "-y", "-threads", "3", "-i", film, "-an",
        "-vf", f"select={select},scale=320:180:flags=lanczos", "-fps_mode", "vfr",
        folder / "still-%02d.png")
    for start in range(0, len(positions), 12):
        sheet = Image.new("RGB", (1280, 612), "#171717")
        labels = ImageDraw.Draw(sheet)
        for i, (cue, frame) in enumerate(positions[start:start + 12]):
            x, y = i % 4 * 320, i // 4 * 204
            with Image.open(folder / f"still-{start + i + 1:02d}.png") as still:
                sheet.paste(still, (x, y))
            labels.text((x + 8, y + 183), f"{cue}   {frame / 30:.1f} s", fill="white")
        sheet.save(folder / f"sheet-{start // 12 + 1}.png")


if __name__ == "__main__":
    main()
