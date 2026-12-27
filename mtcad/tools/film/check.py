#!/usr/bin/env python3
"""Decode and measure the finished film, then make a cue sheet for visual review."""
import argparse
from fractions import Fraction
import json
import os
from pathlib import Path
import subprocess as sp

from PIL import Image, ImageDraw, ImageFont

def run(*args):
    return sp.run(list(map(str, args)), check=True, capture_output=True, text=True)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("film", type=Path)
    parser.add_argument("--work", type=Path, default=Path(os.environ.get("MT_WORK", Path.cwd())))
    args = parser.parse_args()
    check_dir = args.work / "checks"
    check_dir.mkdir(exist_ok=True)
    metadata = json.loads(run("ffprobe", "-v", "error", "-show_streams", "-show_format",
                              "-show_chapters", "-of", "json", args.film).stdout)
    video = next(stream for stream in metadata["streams"] if stream["codec_type"] == "video")
    audio = next(stream for stream in metadata["streams"] if stream["codec_type"] == "audio")
    assert (video["width"], video["height"], Fraction(video["r_frame_rate"]), video["pix_fmt"]) == (
        1920, 1080, 30, "yuv420p")
    assert (audio["codec_name"], audio["sample_rate"], audio["channels"]) == ("aac", "48000", 1)
    assert abs(float(video["duration"]) - float(audio["duration"])) < .12
    run("ffmpeg", "-v", "error", "-xerror", "-i", args.film, "-map", "0:v:0", "-map", "0:a:0",
        "-f", "null", "-")
    loudness = run("ffmpeg", "-hide_banner", "-i", args.film, "-vn", "-af",
                   "ebur128=peak=true", "-f", "null", "-").stderr.rsplit("Summary:", 1)[1]
    print(f"{video['nb_frames']} frames · {float(video['duration']):.2f}s · 1920 × 1080 at 30 fps")
    print(loudness.strip())
    (check_dir / "ffprobe.json").write_text(json.dumps(metadata, indent=2) + "\n")

    cues = json.loads(Path(__file__).with_name("cues.json").read_text())
    take = json.loads((args.work / "cut/timeline.json").read_text())
    sheet = Image.new("RGB", (1920, 6 * 300), "#17202A")
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 16)
    clock = 0
    for index, (name, _, _, title, _, _) in enumerate(cues):
        span = take[name]["frames"] / 30
        local = min(span - .9, max(span * .55, take[name]["action_seconds"] - .1))
        at = clock + local
        frame = check_dir / f"{index:02d}-{name}.png"
        run("ffmpeg", "-v", "error", "-y", "-ss", f"{at:.3f}", "-i", args.film,
            "-frames:v", 1, "-vf", "scale=960:540", frame)
        left, top = (index % 4) * 480, (index // 4) * 300
        with Image.open(frame) as still:
            sheet.paste(still.resize((480, 270), Image.Resampling.LANCZOS), (left, top))
        draw.text((left + 9, top + 278), f"{int(at)//60:02d}:{int(at)%60:02d}  {title}",
                  font=font, fill="#F4F6F4")
        clock += span
    sheet.save(check_dir / "contact-sheet.png")

if __name__ == "__main__":
    main()
