#!/usr/bin/env python3
"""Render the BOOTJACK plot and decode the editor's TIFF export."""

import argparse
from pathlib import Path
import re

from PIL import Image, ImageDraw


def read_plot(data):
    lines = []
    rings = []
    absolute = None
    down = False
    for command, values in re.findall(r"(PA|PU|PD|CI)([-\d.,\s]*)", data):
        numbers = [float(value) for value in values.split(",") if value.strip()]
        if command == "CI":
            if numbers and absolute is not None:
                rings.append((absolute, abs(numbers[0])))
            continue
        if command != "PA":
            down = command == "PD"
        for point in zip(numbers[::2], numbers[1::2], strict=True):
            if down and absolute is not None and point != absolute:
                lines.append((absolute, point))
            absolute = point
    if not lines or not rings:
        raise ValueError("HP-GL file lacks drawn lines or circular holes.")
    return lines, rings


def plot_preview(source, target):
    lines, rings = read_plot(source.read_text(encoding="latin1"))
    points = [point for line in lines for point in line]
    for (x, y), r in rings:
        points.extend(((x - r, y - r), (x + r, y + r)))
    min_x = min(x for x, _ in points)
    max_x = max(x for x, _ in points)
    min_y = min(y for _, y in points)
    max_y = max(y for _, y in points)
    pad = 56
    scale = (2400 - 2 * pad) / (max_x - min_x)

    def xy(point):
        x, y = point
        return pad + (x - min_x) * scale, pad + (max_y - y) * scale

    height = round((max_y - min_y) * scale) + 2 * pad
    image = Image.new("RGB", (2400, height), "white")
    draw = ImageDraw.Draw(image)
    for line in lines:
        draw.line([xy(point) for point in line], width=3, fill="#252525")
    for (x, y), radius in rings:
        draw.ellipse([xy((x - radius, y + radius)), xy((x + radius, y - radius))],
                     outline="#252525", width=3)
    image.resize((1200, height // 2), Image.Resampling.LANCZOS).save(target)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("drawing_folder", type=Path)
    folder = parser.parse_args().drawing_folder
    plot_preview(folder / "BOOTJACK.PLT", folder / "BOOTJACK-plot.png")
    with Image.open(folder / "BOOTJACK.TIF") as raster:
        raster.convert("RGB").save(folder / "BOOTJACK-raster.png")


if __name__ == "__main__":
    main()
