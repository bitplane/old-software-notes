#!/usr/bin/env python3
"""Render CADD image and device files with the workshop readers and Ghostscript."""
import argparse
import io
from pathlib import Path
import subprocess
import sys

from PIL import Image, ImageChops

RASTER = ["PULLJIG.PCX", "PULLJIG.TIF", "PULLJIG.BMP", "PULLJIG.IMG", "JIGMSP1.MSP", "JIGMSP2.MSP"]


def gs_preview(source, dest):
    # Pipe bytes through Ghostscript in SAFER mode. The .DEV has showpage.
    # Ghostscript also emits the page at EOF for the EPS.
    result = subprocess.run(
        ["gs", "-q", "-dSAFER", "-dBATCH", "-dNOPAUSE", "-sDEVICE=pnggray",
         "-r144", "-dGraphicsAlphaBits=4", "-sOutputFile=%stdout", "-"], input=source.read_bytes(),
        capture_output=True, check=True,
    )
    image = Image.open(io.BytesIO(result.stdout)).convert("L")
    ink = ImageChops.invert(image).getbbox()
    if not ink:
        raise ValueError(f"No ink in {source.name}")
    x0, y0, x1, y1 = ink
    image = image.crop((max(0, x0 - 18), max(0, y0 - 18),
                        min(image.width, x1 + 18), min(image.height, y1 + 18)))
    image.save(dest)


def render(helpers, guest, pictures):
    work = guest / "c/WORK"
    devices = guest / "c/CADD6"
    pictures.mkdir(parents=True, exist_ok=True)
    expected = None
    for name in [*RASTER, "PULLJIG.PRF"]:
        source = devices / name if name.endswith(".PRF") else work / name
        dest = pictures / (name + ".png")
        subprocess.run([sys.executable, helpers / "render_exports.py", source, dest], check=True)
        if name in RASTER:
            image = Image.open(dest).convert("L")
            if image.size != (640, 480):
                raise ValueError(f"{name}: expected 640 × 480, got {image.size}")
            if expected is None:
                expected = image.tobytes()
                if not ImageChops.invert(image).getbbox():
                    raise ValueError("Empty raster")
            elif image.tobytes() != expected:
                raise ValueError(f"{name} differs from the decoded PCX pixels")
    subprocess.run([sys.executable, helpers / "show_hpgl.py", devices / "PULLJIG.DPF",
                    pictures / "PULLJIG.DPF.png"], check=True)
    for suffix in ["DEV", "EPS"]:
        name = f"PULLJIG.{suffix}"
        gs_preview(devices / name, pictures / (name + ".png"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("helpers", type=Path, help="Generic CADD new/notes/tools directory")
    parser.add_argument("guest", type=Path)
    parser.add_argument("pictures", type=Path)
    args = parser.parse_args()
    render(args.helpers, args.guest, args.pictures)
