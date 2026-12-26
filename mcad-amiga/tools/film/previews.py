#!/usr/bin/env python3
"""Inspect the vane's native records and render the two device streams."""
import argparse
from collections import Counter
import math
from pathlib import Path
import re
import sys

from PIL import Image, ImageDraw, ImageFont

PLOT_SIZE = 10000
ONE_PEN = "0123456789ABCDEF"
PEN_COLORS = {4: "#27231d", 5: "#2420a1"}
INK = PEN_COLORS[4]
PAPER = "#f5eee1"


def plot_paths(path, single_pen=None):
    pen, dash, position = None, False, None
    data = re.sub(rb"\x1b\.[^:]*:", b"", path.read_bytes())
    for command in data.split(b";"):
        command = command.strip()
        code, args = command[:2], command[2:]
        if code == b"SP":
            pen = (single_pen or int(args)) if args.strip() else None
        elif code == b"LT":
            dash = bool(args.strip())
        elif code in {b"PU", b"PD"} and args.strip():
            values = list(map(int, re.findall(rb"-?\d+", args)))
            if len(values) % 2:
                raise ValueError(f"{path.name} has an incomplete point pair")
            points = list(zip(values[0::2], values[1::2]))
            if code == b"PD":
                if pen is None or position is None:
                    raise ValueError(f"{path.name} draws without a pen or starting point")
                yield [position, *points], pen, dash
            position = points[-1]


def draw_plot(paths, size):
    result = Image.new("RGB", (size, size), PAPER)
    painter = ImageDraw.Draw(result)
    for points, pen, dash in paths:
        points = [(x * size / PLOT_SIZE, (PLOT_SIZE - y) * size / PLOT_SIZE) for x, y in points]
        color = PEN_COLORS.get(pen, INK)
        width = max(1, round(size / 630))
        if dash:
            for (x, y), (tx, ty) in zip(points, points[1:]):
                length = math.hypot(tx - x, ty - y)
                step = size / 80
                for offset in range(math.ceil(length / step)):
                    start, end = offset * step / length, min((offset + .58) * step / length, 1)
                    painter.line(
                        ((x + (tx - x) * start, y + (ty - y) * start),
                         (x + (tx - x) * end, y + (ty - y) * end)),
                        fill=color, width=width,
                    )
        else:
            painter.line(points, fill=color, width=width)
    return result


def printer_raster(path):
    raw = path.read_bytes()
    setup, prefix, suffix, end = (bytes.fromhex(s) for s in
                                  ("1b401b231b3c1b4108", "1b4cc003", "0d0a", "0c1b40"))
    if len(raw) != 94680 or not raw.startswith(setup) or not raw.endswith(end):
        raise ValueError("Unexpected Epson stream length or job controls")
    raster = Image.new("1", (960, 784), 255)
    pix = raster.load()
    for band in range(98):
        start = len(setup) + 966 * band
        if raw[start:start + 4] != prefix or raw[start + 964:start + 966] != suffix:
            raise ValueError(f"Malformed Epson raster band {band}")
        for x, mask in enumerate(raw[start + 4:start + 964]):
            for bit in range(8):
                if mask & (0x80 >> bit):
                    pix[x, 8 * band + bit] = 0
    assert raster.getextrema() == (0, 255)
    return raster


def native_summary(vane, part, reader_dir):
    sys.path.insert(0, str(reader_dir))
    from read_mcad import read
    groups = read(vane).groups
    part_groups = read(part).groups
    geometry = [group for group in groups if group[0].color == 4]
    notes = [obj for group in groups for obj in group if obj.color == 5]
    assert [list(map(lambda obj: len(obj.points), group)) for group in geometry] == [
        [7], [37, 37], [37, 37],
    ]
    assert len(notes) == 93
    center = [obj for obj in notes if obj.line_type == 2]
    assert len(center) == 1
    assert all(math.dist(a, b) < .001 for a, b in zip(
        center[0].points, ((140, 380), (740, 380)), strict=True,
    ))
    assert len(part_groups) == 1 and len(part_groups[0]) == 2
    for part_obj, vane_obj in zip(part_groups[0], geometry[1]):
        assert part_obj.color == vane_obj.color
        assert len(part_obj.points) == len(vane_obj.points)
        assert all(math.dist(a, b) < .004 for a, b in zip(part_obj.points, vane_obj.points))
    outline = geometry[0][0]
    expected_outline = (
        (140.0, 440.0), (420.0, 440.0), (740.0, 540.0), (740.0, 220.0),
        (420.0, 320.0), (140.0, 320.0), (140.0, 440.0),
    )
    assert all(math.dist(a, b) < .001 for a, b in zip(outline.points, expected_outline, strict=True))
    print("Native outline", outline.points)
    for group in geometry[1:]:
        for circle in group:
            xs, ys = zip(*circle.points)
            assert circle.points[0] == circle.points[-1]
            center_x, center_y = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
            print(f"Hole center ({center_x:.4f}, {center_y:.4f})  "
                  f"diameter {(max(xs) - min(xs)) / 40:.4f} in")
    print(len(notes) - 1, "blue lettering strokes plus one dashed centerline")


def generate(files):
    full = list(plot_paths(files / "VANE.plt"))
    print("Full plot pen-down paths", dict(Counter(pen for _, pen, _ in full)))
    assert set(pen for _, pen, _ in full) == {4, 5}
    draw_plot(full, 1120).save(files / "VANE-plot.png")
    tile = 286
    font = ImageFont.truetype("DejaVuSans.ttf", 17)
    sheet = Image.new("RGB", (tile * 4, (tile + 30) * 4), "#eee5d6")
    text = ImageDraw.Draw(sheet)
    for number, suffix in enumerate(ONE_PEN):
        path = files / "one-pen" / f"VANE.plt{suffix}"
        paths = list(plot_paths(path, number))
        assert paths == [entry for entry in full if entry[1] == number]
        if number == 0:
            assert b"SC 0 10000 0 10000;" in path.read_bytes()
        col, row = number % 4, number // 4
        x, y = col * tile, row * (tile + 30)
        count = len(paths)
        label = f"Pen {suffix}  ·  {count} paths" if count else f"Pen {suffix}  ·  empty"
        if number == 0:
            label = "Pen 0  ·  initialization"
        text.text((x + 9, y + 5), label, font=font, fill=INK)
        sheet.paste(draw_plot(paths, tile - 2), (x + 1, y + 29))
    sheet.save(files / "one-pen" / "previews.png")
    printer_raster(files / "VANE.prn").save(files / "VANE-print.png")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", type=Path)
    parser.add_argument("--reader", type=Path, required=True, help="directory with read_mcad.py")
    args = parser.parse_args()
    native_summary(args.files / "VANE.cad", args.files / "strap-holes", args.reader)
    generate(args.files)


if __name__ == "__main__":
    main()
