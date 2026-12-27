#!/usr/bin/env python3
"""Read JIL2D 1b DWG/FIG files in the documented standalone subset."""
import argparse
from dataclasses import asdict, dataclass
from html import escape
import json
import math
from pathlib import Path
import re
import struct


class FormatError(ValueError):
    pass


@dataclass
class Point:
    flags: int
    x: float
    y: float

    @property
    def position(self):
        return self.x, self.y


@dataclass
class Line:
    kind: str
    layer: int | None
    style: int
    construction: bool
    points: list[Point]
    end_word: int
    format_text: str | None = None


@dataclass
class TextLine(Line):
    text: str = ""
    justification: tuple[float, float] = (0, 0)
    angle: float = 0
    height: float = 0
    first_flag: int = 0
    corners: tuple[float, ...] = ()
    unknown_bytes: str = ""


@dataclass
class Drawing:
    lines: list[Line]
    footer: int


class Reader:
    def __init__(self, data):
        self.data = data
        self.offset = 0

    def unpack(self, layout):
        size = struct.calcsize(layout)
        if self.offset + size > len(self.data):
            raise FormatError(f"truncated field at byte {self.offset}")
        value = struct.unpack_from(layout, self.data, self.offset)
        self.offset += size
        return value

    def dimension_format(self):
        start = self.offset
        end = self.data.find(b"\0", start)
        if end < 0:
            raise FormatError(f"unterminated dimension format at byte {start}")
        raw = self.data[start:end]
        if not re.fullmatch(rb"#\.[#]{1,6}", raw):
            raise FormatError(f"unsupported dimension format at byte {start}: {raw!r}")
        self.offset = end + 1
        return raw.decode("ascii")

    def point(self):
        offset = self.offset
        point = Point(*self.unpack(">Hdd"))
        if not math.isfinite(point.x) or not math.isfinite(point.y):
            raise FormatError(f"non-finite position at byte {offset}")
        return point

    def text_line(self, offset, point_count):
        marker, = self.unpack(">H")
        if point_count != 1 or marker != 0x2200:
            raise FormatError(f"unsupported text at byte {offset}")
        start = self.offset
        end = self.data.find(b"\0", start)
        if end < 0 or not re.fullmatch(rb"[ -~]+", self.data[start:end]):
            raise FormatError(f"unsupported text string at byte {start}")
        text = self.data[start:end].decode("ascii")
        self.offset = end + 1
        jx, jy, unknown, angle, height, flag, *corners = self.unpack(">dd32sddHdddd")
        if height <= 0 or not all(map(math.isfinite, (jx, jy, angle, height, *corners))):
            raise FormatError(f"invalid text geometry at byte {offset}")
        anchor = self.point()
        end_word, = self.unpack(">H")
        if end_word != 0:
            raise FormatError(f"unknown text-end word at byte {self.offset - 2}")
        return TextLine(
            "text", None, 1, False, [anchor], end_word,
            text=text, justification=(jx, jy), angle=angle, height=height,
            first_flag=flag, corners=tuple(corners), unknown_bytes=unknown.hex(),
        )

    def line(self):
        offset = self.offset
        point_count, layer = self.unpack(">HH")
        if not point_count:
            raise FormatError(f"zero point count at byte {offset}")
        if layer == 32002:
            return self.text_line(offset, point_count)
        if layer == 32001:
            marker, = self.unpack(">H")
            if marker != 0x2100 or point_count != 3:
                raise FormatError(f"unsupported dimension at byte {offset}")
            number_format = self.dimension_format()
            points = [self.point() for _ in range(point_count)]
            if points[0].flags not in {0, 1, 2} or any(
                point.flags not in {0, 8} for point in points[1:]
            ):
                raise FormatError(f"unsupported dimension flags at byte {offset}")
            kind = "dimension"
            style = 1
            construction = False
            layer = None
        else:
            if layer >= 32000 and layer != 32003:
                raise FormatError(f"unsupported layer or object type {layer} at byte {offset}")
            points = [self.point() for _ in range(point_count)]
            style = points[0].flags >> 13
            construction = bool(points[0].flags & 0x0800)
            first_flags = points[0].flags & 0x1FFF
            if not style or first_flags not in {0, 0x0800}:
                raise FormatError(f"unsupported first point flags at byte {offset + 4}")
            flags = [point.flags for point in points[1:]]
            number_format = None
            if layer == 32003:
                if point_count < 2 or any(flag not in {0, 8} for flag in flags):
                    raise FormatError(f"unsupported hatch flags at byte {offset}")
                kind = "hatch"
                layer = None
            elif all(flag in {0, 8} for flag in flags):
                kind = "point" if point_count == 1 else "polyline"
            elif flags == [0x0002, 0x001B]:
                kind = "arc"
            elif flags == [0x0013, 0x000A]:
                kind = "reverse_arc"
            elif flags == [0, 0x0002, 0x001B, 0x0002]:
                kind = "circle"
            else:
                raise FormatError(f"unsupported point sequence at byte {offset}: {flags!r}")

        end_word, = self.unpack(">H")
        if end_word not in {0, 2, 8}:
            raise FormatError(f"unknown line-end word {end_word:#x} at byte {self.offset - 2}")
        return Line(kind, layer, style, construction, points, end_word, number_format)

    def drawing(self):
        marker, version, line_count = self.unpack(">HHH")
        if (marker, version) != (0x014D, 0x000F):
            raise FormatError("expected JIL2D header 01 4d 00 0f")
        lines = [self.line() for _ in range(line_count)]
        zero, footer = self.unpack(">HH")
        if zero or footer not in {0, 1}:
            raise FormatError(f"unknown footer at byte {self.offset - 4}")
        if self.offset != len(self.data):
            raise FormatError(f"extra bytes at byte {self.offset}")
        return Drawing(lines, footer)


def circle_points(center, radius, angle, sweep):
    count = max(2, math.ceil(abs(sweep) / (math.pi / 72)))
    return [
        (
            center[0] + radius * math.cos(angle + sweep * i / count),
            center[1] + radius * math.sin(angle + sweep * i / count),
        )
        for i in range(count + 1)
    ]


def arc_points(start, center, end):
    radius = math.dist(start, center)
    if not radius or not math.isclose(radius, math.dist(end, center), rel_tol=1e-5):
        raise FormatError("arc control points have unequal radii")
    start_angle = math.atan2(start[1] - center[1], start[0] - center[0])
    end_angle = math.atan2(end[1] - center[1], end[0] - center[0])
    sweep = -((start_angle - end_angle) % math.tau)
    return circle_points(center, radius, start_angle, sweep)


def dimension_geometry(line):
    a, b, placement = [point.position for point in line.points]
    mode = line.points[0].flags
    axis = {1: (1, 0), 2: (0, 1)}.get(mode, (b[0] - a[0], b[1] - a[1]))
    magnitude = math.hypot(*axis)
    if not magnitude:
        raise FormatError("degenerate dimension")
    ux, uy = (component / magnitude for component in axis)
    vx, vy = -uy, ux

    def projected(point):
        offset = (placement[0] - point[0]) * vx + (placement[1] - point[1]) * vy
        return point[0] + vx * offset, point[1] + vy * offset

    begin, end = projected(a), projected(b)
    width = math.dist(begin, end)
    precision = len(line.format_text.partition(".")[2])
    text = f"{width:.{precision}f}"
    center = ((begin[0] + end[0]) / 2, (begin[1] + end[1]) / 2)
    return [(a, begin), (begin, end), (end, b)], (center, text), width


def render(drawing):
    paths = []
    dots = []
    dimensions = []
    labels = []
    for line in drawing.lines:
        points = [point.position for point in line.points]
        if line.kind == "text":
            labels.append(line)
            continue
        if line.kind == "point":
            dots.append(points[0])
            continue
        if line.kind == "dimension":
            segments, label, width = dimension_geometry(line)
            paths.extend((segment, line) for segment in segments)
            dimensions.append((*label, width))
            continue
        if line.kind == "hatch":
            paths.extend(
                ((start.position, end.position), line)
                for start, end in zip(line.points, line.points[1:])
                if not end.flags & 8
            )
            continue
        if line.kind == "circle":
            center, edge = points[:2]
            points = circle_points(center, math.dist(center, edge), 0, math.tau)
        elif line.kind == "arc":
            points = arc_points(*points)
        elif line.kind == "reverse_arc":
            # JIL2D opens this checked sequence with no visible segment.
            continue
        paths.append((points, line))

    bounds = dots + [point for points, _ in paths for point in points]
    for label in labels:
        x1, y1, x2, y2 = label.corners
        bounds.extend(((x1, y1), (x2, y2)))
    if not bounds:
        bounds = [(0, 0), (1, 1)]
    x_values, y_values = zip(*bounds)
    span_x = max(x_values) - min(x_values)
    span_y = max(y_values) - min(y_values)
    scale = 1 / (max(span_x / 496, span_y / 288) or 1)
    cx = (min(x_values) + max(x_values)) / 2
    cy = (min(y_values) + max(y_values)) / 2

    def screen(point):
        return (272 + (point[0] - cx) * scale, 168 - (point[1] - cy) * scale)

    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="544" height="336" viewBox="0 0 544 336">',
           '<rect width="544" height="336" fill="white"/>']
    for points, line in paths:
        coords = " ".join(f"{x:.3f},{y:.3f}" for x, y in map(screen, points))
        dash = {2: "10 5", 4: "1 3", 6: "10 4 2 4"}.get(line.style)
        if line.construction:
            dash = "4 4"
        option = f' stroke-dasharray="{dash}"' if dash else ""
        weight = 2.5 if line.style in {3, 5} else 1
        svg.append(f'<polyline points="{coords}" fill="none" stroke="black" stroke-width="{weight}"{option}/>')
    for point in dots:
        x, y = screen(point)
        svg.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="2" fill="black"/>')
    for center, label, width in dimensions:
        x, y = screen(center)
        box_width = min(14 * len(label), max(10, width * scale * 0.9))
        svg.append(f'<g transform="translate({x:.3f} {y:.3f})">')
        svg.append(f'<rect x="{-box_width / 2:.3f}" y="-12" width="{box_width:.3f}" height="24" fill="white"/>')
        svg.append(f'<text text-anchor="middle" y="6" font-family="sans-serif" font-size="18">{escape(label)}</text></g>')
    for label in labels:
        x, y = screen(label.points[0].position)
        angle = -math.degrees(label.angle)
        svg.append(
            f'<text transform="translate({x:.3f} {y:.3f}) rotate({angle:.3f})" '
            f'font-family="sans-serif" font-size="{label.height * scale:.3f}">'
            f'{escape(label.text)}</text>'
        )
    svg.append("</svg>")
    return "\n".join(svg) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("drawing", type=Path)
    parser.add_argument("--svg", type=Path, help="write an SVG preview")
    args = parser.parse_args()
    try:
        drawing = Reader(args.drawing.read_bytes()).drawing()
        if args.svg:
            args.svg.write_text(render(drawing), encoding="utf-8")
        else:
            print(json.dumps(asdict(drawing), indent=2))
    except (FormatError, OSError) as error:
        parser.exit(1, f"{args.drawing.name}: {error}\n")


if __name__ == "__main__":
    main()
