#!/usr/bin/env python3
"""Check the encoding, loudness, and legibility at the film's main beats."""

import argparse
import json
from pathlib import Path
import re
import subprocess

from PIL import Image, ImageDraw, ImageFont

CUES = (
    (2, "Opening sheet"), (13, "Entrance preview"), (23, "Blank editor"),
    (33, "Drawing coordinates"), (45.5, "COM mode"), (55, "Macro selector"),
    (61, "Bottom and side"), (77.8, "Drawing the peak"), (81, "Roof profile"),
    (103, "Move the pen"), (120, "Circle command"), (126, "Entrance and center"),
    (152, "Screw macro"), (159, "Upper pilots"), (172, "Width arrows"), (177, "Height arrows"),
    (186, "Character size"), (197, "Heading"), (208.5, "Width label"), (212.5, "Height label"),
    (222.5, "Entrance notes"), (232.9, "Screw notes"), (238.5, "Save as"),
    (249.9, "Read image"), (256, "Reopened"), (266, "HP 7475 to disk"),
    (271, "Writing HPGL"), (281, "Whole sheet"), (286, "Lower-left datum"), (298, "Closing sheet"),
)


def run(*command):
    return subprocess.run(command, capture_output=True, check=True)


def sheet(film, checks):
    thumb_w, thumb_h = 384, 216
    font = ImageFont.load_default(size=15)
    tile_w, tile_h = 392, 245
    for group in range(0, len(CUES), 12):
        group_cues = CUES[group:group + 12]
        contact = Image.new("RGB", (tile_w * 3, tile_h * ((len(group_cues) + 2) // 3)), "#222222")
        labels = ImageDraw.Draw(contact)
        for index, (seconds, name) in enumerate(group_cues):
            frame = checks / f"frame-{group + index + 1:02d}.png"
            run("ffmpeg", "-v", "error", "-y", "-ss", str(seconds), "-i", str(film),
                "-frames:v", "1", "-vf", f"scale={thumb_w}:{thumb_h}", str(frame))
            x, y = tile_w * (index % 3) + 4, tile_h * (index // 3) + 4
            contact.paste(Image.open(frame), (x, y))
            labels.text((x + 3, y + thumb_h + 3), f"{seconds:5.1f} s   {name}", font=font, fill="white")
        contact.save(checks / f"sheet-{group // 12 + 1}.png")


def verify(film, checks):
    info = json.loads(run("ffprobe", "-v", "error", "-show_streams",
                          "-show_format", "-of", "json", str(film)).stdout)
    video, audio = info["streams"]
    assert (video["width"], video["height"], video["r_frame_rate"]) == (1920, 1080, "30/1")
    assert (audio["channels"], audio["sample_rate"]) == (2, "48000")
    assert abs(float(info["format"]["duration"]) - 301) < 0.2
    (checks / "probe.json").write_text(json.dumps(info, indent=2) + "\n")
    audio_log = run(
        "ffmpeg", "-hide_banner", "-i", str(film), "-vn", "-af",
        "ebur128=peak=true,silencedetect=n=-45dB:d=1.5", "-f", "null", "-"
    ).stderr.decode()
    (checks / "audio.log").write_text(audio_log)
    summary = re.findall(r"\bI:\s+(-?\d+\.\d+) LUFS", audio_log)
    assert summary and abs(float(summary[-1]) + 16.5) <= 0.8, summary[-1:]
    sheet(film, checks)
    print(f"{info['format']['duration']} s, 1920×1080 at 30 fps, {summary[-1]} LUFS")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("film", type=Path)
    parser.add_argument("checks", type=Path)
    args = parser.parse_args()
    args.checks.mkdir(parents=True, exist_ok=True)
    verify(args.film, args.checks)


if __name__ == "__main__":
    main()
