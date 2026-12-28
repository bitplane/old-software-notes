#!/usr/bin/env python3
"""Reopen unchanged Plans exports and make a picture of each."""

import argparse
import shutil
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageChops, ImageOps

AI_PROLOG = b"""/G {setgray} def
/j {setlinejoin} def
/J {setlinecap} def
/u {} def
/U {} def
/w {setlinewidth} def
/m {moveto} def
/l {lineto} def
/S {stroke} def
"""
PAPER = ["Footbridge.eps", "Footbridge.ai", "Footbridge.ps"]
SCREEN = ["Footbridge.iff", "Footbridge-wire.iff"]


def render_paper(source, scratch):
    ghostscript_input = scratch / source.name
    content = source.read_bytes()
    if source.suffix == ".ai":
        content = AI_PROLOG + content + b"\nshowpage\n"
    ghostscript_input.write_bytes(content)
    preview = scratch / "render.png"
    subprocess.run([
        "gs", "-q", "-dSAFER", "-sPAPERSIZE=letter", "-sDEVICE=pnggray", "-r144",
        "-o", str(preview), str(ghostscript_input),
    ], check=True)
    with Image.open(preview) as page:
        gray = page.convert("L")
        black_marks = ImageChops.invert(gray).getbbox()
        if black_marks is None:
            raise ValueError(f"Blank print from {source}")
        return ImageOps.expand(gray.crop(black_marks), 28, fill=255)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("exchange", type=Path)
    parser.add_argument("testdata", type=Path)
    args = parser.parse_args()
    reopened = args.testdata / "reopened"
    reopened.mkdir(parents=True, exist_ok=True)
    paper_names = PAPER.copy()
    if (args.exchange / "Footbridge-full.eps").is_file():
        paper_names.append("Footbridge-full.eps")
    with tempfile.TemporaryDirectory(prefix="plans-readback-", dir="/tmp") as work:
        paper = [render_paper(args.exchange / name, Path(work)) for name in paper_names]
    baseline = paper[0]
    for name, image in zip(paper_names, paper):
        matches = image.size == baseline.size and image.tobytes() == baseline.tobytes()
        print(f"{name}: {'matches' if matches else 'differs from'} the filmed EPS preview")
        image.save(reopened / (name + ".png"))
    for name in SCREEN:
        original = args.exchange / name
        if original.read_bytes()[8:12] != b"ILBM":
            raise ValueError(f"Missing ILBM header in {original}")
        subprocess.run([
            "ffmpeg", "-v", "error", "-nostdin", "-y", "-i", str(original),
            "-frames:v", "1", str(reopened / (name + ".png")),
        ], check=True)
    for name in paper_names + SCREEN:
        shutil.copyfile(args.exchange / name, args.testdata / name)


if __name__ == "__main__":
    main()
