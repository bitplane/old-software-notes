#!/usr/bin/env python3
"""Open the vector, print and text exports and save proof images."""
import csv
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from PIL import Image, ImageChops, ImageDraw, ImageFont

source = Path(sys.argv[1]).resolve()
proof = source / "images"
proof.mkdir(exist_ok=True)
scratch = Path("proof-render").resolve()
scratch.mkdir(exist_ok=True)
env = {key: value for key, value in os.environ.items() if key not in ("DISPLAY", "WAYLAND_DISPLAY")}
env["SAL_USE_VCLPLUGIN"] = "svp"
env["XDG_CACHE_HOME"] = str(scratch / "cache")
env["GSETTINGS_BACKEND"] = "memory"


def run(*command):
    subprocess.run(command, env=env, check=True)


def trim(input_path, output_path):
    page = Image.open(input_path).convert("RGB")
    bounds = ImageChops.difference(page, Image.new("RGB", page.size, "white")).getbbox()
    if bounds is None:
        raise ValueError(f"Empty rendered page: {input_path}")
    cropped = page.crop(bounds)
    image = Image.new("RGB", (cropped.width + 36, cropped.height + 36), "white")
    image.paste(cropped, (18, 18))
    image.save(output_path)


vector_files = [source / "SUMMER.DXF", source / "KITCH2D.WMF", source / "KITCH3D.WMF"]
run("libreoffice", f"-env:UserInstallation={(scratch / 'lo').as_uri()}",
    "--headless", "--convert-to", "pdf", "--outdir", scratch, *vector_files)
for vector in vector_files:
    rendered = scratch / vector.stem
    run("pdftoppm", "-png", "-singlefile", "-scale-to", "1900",
        rendered.with_suffix(".pdf"), rendered)
    trim(rendered.with_suffix(".png"), proof / f"{vector.name}.png")

postscript = (source / "SUMMER.PS").read_bytes().strip(b"\x04")
# On this workstation Ghostscript can open the small render copy in /tmp.
with TemporaryDirectory(prefix="oc-summer-ps-") as directory:
    print_copy = Path(directory) / "print.ps"
    print_image = Path(directory) / "print.png"
    print_copy.write_bytes(postscript)
    run("gs", "-q", "-dSAFER", "-dBATCH", "-dNOPAUSE", "-sDEVICE=png16m", "-r160",
        "-dFirstPage=1", "-dLastPage=1", f"-sOutputFile={print_image}", print_copy)
    trim(print_image, proof / "SUMMER.PS.png")

with (source / "SUMMER.TXT").open(newline="", encoding="ascii") as handle:
    rows = list(csv.reader(handle, dialect="excel-tab"))
columns = ("ID", "Size", "Item", "Count", "Unit", "Price")
assert rows and all(len(row) == len(columns) for row in rows)
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 18)
bold = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 18)
character_width = font.getlength("W")
widths = [max(len(value) for value in col) for col in zip(columns, *rows)]
row_height = 31
canvas = Image.new("RGB", (round((sum(widths) + 3 * len(columns)) * character_width) + 36,
                           (len(rows) + 1) * row_height + 36), "white")
draw = ImageDraw.Draw(canvas)
for line, row in enumerate((columns, *rows)):
    y = 18 + line * row_height
    if line % 2:
        draw.rectangle((12, y, canvas.width - 13, y + row_height), fill="#edf0f2")
    x = 18
    for field, column_width in zip(row, widths):
        draw.text((round(x), y + 4), field, fill="#202729", font=bold if line == 0 else font)
        x += (column_width + 3) * character_width
canvas.save(proof / "SUMMER.TXT.png")
