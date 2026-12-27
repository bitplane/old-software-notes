#!/usr/bin/env python3
"""Render the move/draw records in the plot files exported for the film."""
import argparse
from pathlib import Path
import re

from PIL import Image, ImageDraw


PLOT_COMMANDS = {
    "HPGL": ("PU;PA", "PD;PA"),
    "apple": ("MA", "DA"),
    "epson": ("MA", "DA"),
    "dmp": ("AU", "AD"),
    "sp1200": ("AU", "AD"),
    "pixy": ("M", "D"),
    "cam3": ("M", "D"),
    "dxy": ("M", "D"),
}


def preview(source, destination):
    move, draw = PLOT_COMMANDS[source.suffix[1:]]
    command = re.compile(fr"^\s*({re.escape(move)}|{re.escape(draw)})\s*(-?\d+)\s*,\s*(-?\d+)", re.M)
    lines = []
    position = None
    for op, x, y in command.findall(source.read_text()):
        end = (int(x), int(y))
        if op == draw:
            if position is None:
                raise ValueError(f"{source.name}: drawing before initial move")
            lines.append((position, end))
        position = end
    if len(lines) < 100:
        raise ValueError(f"{source.name}: incomplete lid plot ({len(lines)} drawn strokes)")

    xs, ys = zip(*(point for segment in lines for point in segment))
    scale = min(1110 / (max(xs) - min(xs)), 696 / (max(ys) - min(ys)))
    size = (round((max(xs) - min(xs)) * scale + 90), round((max(ys) - min(ys)) * scale + 90))
    result = Image.new("RGB", size, "#faf9f6")
    canvas = ImageDraw.Draw(result)

    def pixel(point):
        x, y = point
        return (round(45 + (x - min(xs)) * scale), round(45 + (max(ys) - y) * scale))

    for start, end in lines:
        canvas.line([pixel(start), pixel(end)], fill="#26282c", width=2)
    result.save(destination)
    print(f"{source.name}: {len(lines)} drawn strokes", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("drawings", type=Path)
    args = parser.parse_args()
    pictures = args.drawings / "pictures"
    pictures.mkdir(exist_ok=True)
    for suffix in PLOT_COMMANDS:
        source = args.drawings / f"SAPLID.{suffix}"
        if source.is_file():
            preview(source, pictures / f"{source.name}.png")


if __name__ == "__main__":
    main()
