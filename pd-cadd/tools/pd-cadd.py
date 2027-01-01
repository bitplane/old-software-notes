#!/usr/bin/env python3
"""Read PD CADD 2.1A demo DWG, BLK and DO files, and render DWG and BLK as SVG."""
import argparse
from dataclasses import dataclass
import math
from pathlib import Path
import struct
import sys


PALETTE = (
    "#000000", "#0000aa", "#00aa00", "#00aaaa",
    "#aa0000", "#aa00aa", "#aa5500", "#aaaaaa",
    "#555555", "#5555ff", "#55ff55", "#55ffff",
    "#ff5555", "#ff55ff", "#ffff55", "#ffffff",
)


@dataclass
class Drawing:
    header: tuple[float, ...]
    unit: str
    lines: list
    strokes: list
    circles: list


def integer(value, label, low=0, high=None):
    if not math.isfinite(value) or value != int(value) or value < low or (
        high is not None and value > high
    ):
        raise ValueError(f"invalid {label}: {value}")
    return int(value)


def style(value):
    colour = int(value)
    fraction = round(value - colour, 5)
    if 1 <= colour <= 15 and fraction in (0, 0.204):
        return colour, fraction != 0
    raise ValueError(f"unknown line style {value:g}")


class FloatStream:
    def __init__(self, data):
        self.data = data
        self.offset = 0

    def take(self, count):
        start = self.offset
        end = start + 4 * count
        if end > len(self.data):
            raise ValueError(f"short data at 0x{start:x}, need {4 * count} bytes")
        values = struct.unpack_from(f"<{count}f", self.data, start)
        if not all(math.isfinite(value) for value in values):
            raise ValueError(f"non-finite float in data at 0x{start:x}")
        self.offset = end
        return values

    def records(self, count, fields):
        if self.offset + 4 * count * fields > len(self.data):
            raise ValueError(f"short record table at 0x{self.offset:x}")
        return list(zip(*(self.take(count) for _ in range(fields))))


def read_dwg(data):
    stream = FloatStream(data)
    header = stream.take(13)
    if header[:2] != (24000, 4) or header[2] not in (0, 1, 2, 3):
        raise ValueError(f"unknown header prefix {header[:3]}")
    line_count = integer(header[5], "line count")
    unit_count = integer(header[12], "unit label length")
    unit = "".join(chr(integer(value, "unit character", 32, 255))
                   for value in stream.take(unit_count))

    lines = stream.records(line_count, 6)
    for pen, _, _, _, _, layer in lines:
        style(pen)
        integer(abs(layer), "line layer", 1, 499)

    stroke_count = integer(stream.take(1)[0], "text stroke count")
    strokes = stream.records(stroke_count, 5)
    for _, _, _, _, layer in strokes:
        integer(abs(layer), "text stroke layer", 1, 499)

    circle_count = integer(stream.take(1)[0], "circle count")
    circles = stream.records(circle_count, 4)
    for _, _, radius, layer in circles:
        if radius < 0:
            raise ValueError(f"negative circle radius {radius:g}")
        integer(abs(layer), "circle layer", 1, 499)

    if stream.offset != len(data):
        raise ValueError(f"{len(data) - stream.offset} extra bytes at 0x{stream.offset:x}")
    return Drawing(header, unit, lines, strokes, circles)


def read_blk(data):
    if not data.endswith(b"\r\n"):
        raise ValueError("missing block line ending")
    rows = data[:-2].decode("ascii").split("\r\n")
    count = integer(float(rows[0]), "block line count")
    if len(rows) != 1 + 2 * count:
        raise ValueError(f"expected {count} block lines, found {len(rows) - 1} data rows")
    lines = []
    for index in range(1, len(rows), 2):
        pen = float(rows[index])
        points = tuple(map(float, rows[index + 1].split()))
        if not math.isfinite(pen) or len(points) != 4 or not all(map(math.isfinite, points)):
            raise ValueError(f"invalid block record on row {index + 1}")
        style(pen)
        # BLK has no layer field. Use layer 1 for display.
        lines.append((pen, *points, 1))
    return Drawing((), "", lines, [], [])


def read_do(data):
    """Data Out list: "OR x /y" (stored Y, downward), then offsets "dx  dy" (Y up)."""
    rows = [row.strip() for row in data.decode("ascii").split("\r\n") if row.strip()]
    if not rows or not rows[0].startswith("OR "):
        raise ValueError("no OR row")
    ox, oy = rows[0][3:].split("/")
    origin = (float(ox), float(oy))
    points = [tuple(map(float, row.split())) for row in rows[1:]]
    if any(len(point) != 2 for point in points):
        raise ValueError("bad offset row")
    return origin, points


def render_svg(drawing, path):
    lines = [row for row in drawing.lines if row[-1] > 0]
    strokes = [row for row in drawing.strokes if row[-1] > 0]
    circles = [row for row in drawing.circles if row[-1] > 0]
    boxes = [(min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2))
             for _, x1, y1, x2, y2, _ in lines]
    boxes.extend((min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2))
                 for x1, y1, x2, y2, _ in strokes)
    boxes.extend((x - r, y - r, x + r, y + r) for x, y, r, _ in circles)
    if boxes:
        left, top, right, bottom = zip(*boxes)
        x, y = min(left), min(top)
        width, height = max(right) - x, max(bottom) - y
    else:
        x = y = 0
        width, height = 640, 400
    canvas_width, canvas_height = 640, 400
    scale = min((canvas_width - 24) / max(width, 1), (canvas_height - 24) / max(height, 1))
    margin_x = (canvas_width - width * scale) / 2
    margin_y = (canvas_height - height * scale) / 2

    def point(px, py):
        return (px - x) * scale + margin_x, (py - y) * scale + margin_y

    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="640" height="400" viewBox="0 0 640 400">',
        '<rect width="640" height="400" fill="black"/>',
        '<g fill="none" stroke="#aaaaaa" stroke-width="1">',
    ]
    for pen, x1, y1, x2, y2, layer in lines:
        colour, dashed = style(pen)
        dash = ' stroke-dasharray="5 4"' if dashed else ""
        x1, y1 = point(x1, y1)
        x2, y2 = point(x2, y2)
        parts.append(f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" '
                     f'stroke="{PALETTE[colour]}" data-layer="{layer:g}"{dash}/>')
    for x1, y1, x2, y2, layer in strokes:
        x1, y1 = point(x1, y1)
        x2, y2 = point(x2, y2)
        parts.append(f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" '
                     f'data-layer="{layer:g}"/>')
    for cx, cy, radius, layer in circles:
        cx, cy = point(cx, cy)
        parts.append(f'<circle cx="{cx:g}" cy="{cy:g}" r="{radius * scale:g}" '
                     f'data-layer="{layer:g}"/>')
    parts.extend(("</g>", "</svg>"))
    path.write_text("\n".join(parts) + "\n", encoding="ascii")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path)
    parser.add_argument("--svg-dir", type=Path, help="write a preview for each file")
    args = parser.parse_args()
    if args.svg_dir:
        args.svg_dir.mkdir(parents=True, exist_ok=True)

    failed = False
    for path in args.files:
        try:
            data = path.read_bytes()
            if path.suffix.lower() == ".do":
                origin, points = read_do(data)
                print(f"{path.name}: origin {origin}, offsets {points}")
                continue
            if path.suffix.lower() == ".blk":
                drawing = read_blk(data)
            elif path.suffix.lower() == ".dwg":
                drawing = read_dwg(data)
            else:
                raise ValueError("expected a DWG, BLK or DO file")
            print(f"{path.name}: {len(data)} bytes, {len(drawing.lines)} lines, "
                  f"{len(drawing.strokes)} text strokes, {len(drawing.circles)} circles, "
                  f"unit {drawing.unit!r}")
            if args.svg_dir:
                render_svg(drawing, args.svg_dir / f"{path.stem}.svg")
        except (ValueError, OSError) as error:
            print(f"{path.name}: {error}", file=sys.stderr)
            failed = True
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
