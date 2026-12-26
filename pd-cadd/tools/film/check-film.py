#!/usr/bin/env python3
"""Check the delivery format and extract a review sheet from the edited film."""
import argparse
import json
from pathlib import Path
import re
import subprocess

from PIL import Image, ImageDraw

CHECKS = [
    ("01a", 4.0, "Finished board and rim guides"),
    ("01b", 6.0, "Cut opening and pot rim"),
    ("02a", 4.4, "File menu"),
    ("02b", 4.4, "Clipped square blank"),
    ("03a", 11.3, "First drilled opening"),
    ("04a", 6.3, "Window around the circle centre"),
    ("04b", 7.5, "Horizontal offset entered"),
    ("04c", 4.9, "Two matching holes"),
    ("05a", 7.9, "Vertical offset entered"),
    ("05b", 4.8, "Four matching holes"),
    ("06a", 5.0, "Handhold before fillets"),
    ("06b", 9.4, "First rounded corner"),
    ("06c", 7.2, "Four rounded corners"),
    ("06e", 5.7, "Saving the reusable block"),
    ("07a", 6.3, "Rims on layer three"),
    ("08b", 7.5, "Snapping the second rim"),
    ("08c", 7.3, "24 mm clearance"),
    ("08d", 6.8, "Room between rows"),
    ("09a", 7.7, "Centre marks and sizes"),
    ("09b", 5.4, "Layer three hidden"),
    ("10a", 6.05, "Loading the saved drawing"),
    ("10b", 2.6, "Restoring the saved rim guides"),
    ("10c", 6.0, "Final cutting view"),
]


def check(film, timing, out):
    probe = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_streams", "-show_format", "-show_chapters",
        "-of", "json", film], text=True))
    streams = {stream["codec_type"]: stream for stream in probe["streams"]}
    video = streams["video"]
    assert (video["width"], video["height"], video["r_frame_rate"], video["pix_fmt"]) == (
        1920, 1080, "30/1", "yuv420p")
    assert streams["audio"]["codec_name"] == "aac"
    assert streams["subtitle"]["codec_name"] == "mov_text"
    assert len(probe["chapters"]) == 7
    beats = {beat["id"]: beat for beat in json.loads(timing.read_text())}
    duration = float(probe["format"]["duration"])
    assert abs(duration - beats["10c"]["end"]) < 0.12

    result = subprocess.run([
        "ffmpeg", "-hide_banner", "-nostats", "-i", film, "-vn",
        "-af", "ebur128=peak=true", "-f", "null", "-"],
        text=True, capture_output=True, check=True)
    loudness = float(re.findall(r"\bI:\s*(-?[\d.]+) LUFS", result.stderr)[-1])
    peak = float(re.findall(r"Peak:\s*(-?[\d.]+) dBFS", result.stderr)[-1])
    assert -17.5 <= loudness <= -15.5 and peak <= -1, (loudness, peak)
    print(f"{duration:.2f} s, 1920 × 1080, 30 fps, {loudness:g} LUFS, {peak:g} dBTP")
    subprocess.run(["ffmpeg", "-v", "error", "-xerror", "-i", film,
                    "-map", "0:v:0", "-map", "0:a:0", "-f", "null", "-"], check=True)

    out.mkdir(exist_ok=True, parents=True)
    columns, width, height = 4, 480, 296
    rows = (len(CHECKS) + columns - 1) // columns
    sheet = Image.new("RGB", (width * columns, height * rows), "#181818")
    title = ImageDraw.Draw(sheet)
    for index, (cue, offset, label) in enumerate(CHECKS):
        t = beats[cue]["voice_start"] + offset
        filename = out / f"{index + 1:02}-{cue}.png"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", film,
                        "-frames:v", "1", "-vf", "scale=480:270", filename], check=True)
        col, row = index % columns, index // columns
        x, y = col * width, row * height
        with Image.open(filename) as frame:
            sheet.paste(frame.convert("RGB"), (x, y))
        title.text((x + 12, y + 277), f"{t // 60:.0f}:{t % 60:04.1f}   {label}", fill="#eeeeee")
    sheet.save(out / "review.png")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("film", type=Path)
    parser.add_argument("timing", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    check(args.film, args.timing, args.output)
