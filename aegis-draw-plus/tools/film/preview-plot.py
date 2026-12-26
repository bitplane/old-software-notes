#!/usr/bin/env python3
"""Trace absolute pen movements in the DRAW Plus plotter exports."""
import argparse
from pathlib import Path
import re

from PIL import Image, ImageDraw


DIALECTS = {
    ".epson": ("MA", "DA", "SP"),
    ".pixy": ("M", "D", "J"),
    ".dmp": ("AU", "AD", "P"),
}


def line_strokes(path):
    move, draw, select = DIALECTS[path.suffix]
    position = None
    pen = 1
    for command in path.read_text(encoding="ascii").splitlines():
        if command.startswith(select):
            pen = int(re.search(r"\d+", command).group())
        elif command.startswith((move, draw)):
            next_position = tuple(map(int, re.findall(r"-?\d+", command)))
            if len(next_position) != 2:
                raise ValueError(f"Expected an X and Y in {command!r}")
            if command.startswith(draw) and position is not None:
                yield pen, position, next_position
            position = next_position


def hpgl_strokes(path):
    position = None
    down = False
    pen = 0
    for command in path.read_text(encoding="ascii").split(";"):
        command = command.strip()
        operation, data = command[:2], command[2:].strip()
        if not operation or operation == "LT":
            continue
        if operation == "PU":
            down = False
        elif operation == "PD":
            down = True
        elif operation == "SP":
            pen = int(data or "0")
        elif operation == "PA":
            next_position = tuple(map(int, data.split(",")))
            if down and pen and position is not None:
                yield pen, position, next_position
            position = next_position
        else:
            raise ValueError(f"Unexpected HP 7475A command {operation}")


def preview(plot, target):
    trace = line_strokes if plot.suffix in DIALECTS else hpgl_strokes
    lines = list(trace(plot))
    xs, ys = zip(*(point for _, start, end in lines for point in (start, end)))
    xmin, xmax, ymin, ymax = min(xs), max(xs), min(ys), max(ys)
    width, margin = 1280, 32
    scale = (width - 2 * margin) / (xmax - xmin)
    image = Image.new("RGB", (width, round((ymax - ymin) * scale) + 2 * margin), "white")
    draw = ImageDraw.Draw(image)
    def pixel(point):
        return margin + round((point[0] - xmin) * scale), margin + round((ymax - point[1]) * scale)
    for pen, start, end in lines:
        draw.line((pixel(start), pixel(end)), fill="#00008f" if pen != 1 else "black",
                  width=2 if pen != 1 else 3)
    image.save(target)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("plot", type=Path)
    parser.add_argument("png", type=Path)
    args = parser.parse_args()
    preview(args.plot, args.png)
