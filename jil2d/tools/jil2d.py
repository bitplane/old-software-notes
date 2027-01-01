#!/usr/bin/env python3
"""Read JIL2D 1b drawings (.DWG), figures (.FIG) and figure libraries (.LIB).

Prints what is stored as JSON, or writes a rough preview with --svg.
Layout: notes/format.md.
"""
import argparse
from html import escape
import json
import math
from pathlib import Path
import struct

DIMENSION, TEXT, HATCH = 32001, 32002, 32003


class FormatError(ValueError):
    pass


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

    def word(self):
        return self.unpack(">H")[0]

    def double(self):
        value = self.unpack(">d")[0]
        if not math.isfinite(value):
            raise FormatError(f"non-finite number at byte {self.offset - 8}")
        return value

    def string(self):
        end = self.data.find(b"\0", self.offset)
        if end < 0:
            raise FormatError(f"unterminated string at byte {self.offset}")
        raw = self.data[self.offset:end]
        self.offset = end + 1
        return raw.decode("latin1")  # Atari character set; bytes kept one to one

    def point(self):
        """x, y, then the flag word that belongs to this point."""
        x, y = self.double(), self.double()
        return [x, y, self.word()]

    def record(self):
        count, layer, attribute = self.unpack(">HHH")
        item = {
            "layer": layer,
            "style": attribute >> 13,
            "construction": bool(attribute & 0x0800),
            "selected": bool(attribute & 0x1000),
            "attribute": attribute,
        }
        if layer == TEXT:
            if count != 1 or not attribute & 0x0200:
                raise FormatError(f"unknown text record before byte {self.offset}")
            item.update(type="text", layer=None, text=self.string())
            item["justification"] = [self.double(), self.double()]
            item["buffer_left_overs"] = self.unpack("32s")[0].hex()
            item["angle"] = self.double()          # radians
            item["height"] = self.double()
            item["raw_word_1"] = self.word()
            item["box"] = [self.double() for _ in range(4)]
            item["raw_word_2"] = self.word()
            item["points"] = [self.point()]
            return item
        if layer == DIMENSION:
            if not attribute & 0x0100:
                raise FormatError(f"unknown dimension record before byte {self.offset}")
            item.update(type="dimension", layer=None, format=self.string())
            item["kind"] = self.word()             # 0 sloping 1 horiz 2 vert 3..6 radius/diameter 7 angle
        elif layer >= 32000 and layer != HATCH:
            raise FormatError(f"unknown object type {layer} before byte {self.offset}")
        else:
            item["type"] = "hatch" if layer == HATCH else "line"
            if layer == HATCH:
                item["layer"] = None
        item["points"] = [self.point() for _ in range(count)]
        return item

    def instance(self):
        name = self.string()
        x, y, angle, scale = (self.double() for _ in range(4))
        attribute = self.word()
        return {"type": "instance", "figure": name, "x": x, "y": y,
                "angle": angle, "scale": scale, "attribute": attribute}

    def drawing(self):
        marker, version, count = self.unpack(">HHH")
        if marker != 0x014D or version not in (0x0001, 0x000F):
            raise FormatError("not a JIL2D drawing (want 01 4d 00 0f, or 00 01)")
        objects = [self.record() for _ in range(count)]
        objects += [self.instance() for _ in range(self.word())]
        buffers = self.word()
        return {"version": version, "objects": objects, "buffer_count": buffers,
                "extra_bytes": len(self.data) - self.offset}

    def library(self):
        marker, version, count = self.unpack(">HHH")
        if marker != 0x006F:
            raise FormatError("not a JIL2D library (want 00 6f)")
        figures = []
        for _ in range(count):
            name = self.string()
            figures.append({"name": name,
                            "objects": [self.record() for _ in range(self.word())]})
        return {"version": version, "figures": figures,
                "extra_bytes": len(self.data) - self.offset}


def read(path):
    data = Path(path).read_bytes()
    reader = Reader(data)
    return reader.library() if data[:2] == b"\0\x6f" else reader.drawing()


def geometry(item):
    """Straight segments and arcs drawn by a line or hatch record.

    A point's flag word: bit 0x0008, a segment runs into this point from the
    one before (the first point: from the last); bit 0x0002, the point belongs
    to an arc; bit 0x0001, it is the arc's centre, the arc running from the
    point before to the point after; bit 0x0010 on a centre, clockwise.
    """
    points = item["points"]
    segments, arcs = [], []
    for i, (x, y, flag) in enumerate(points):
        before = points[i - 1]
        if flag & 1:
            if 0 < i < len(points) - 1:
                end = points[i + 1]
                arcs.append({"centre": [x, y], "start": before[:2], "end": end[:2],
                             "clockwise": bool(flag & 0x10)})
        elif flag & 8 and not before[2] & 1 and len(points) > 1:
            segments.append([before[:2], [x, y]])
    return segments, arcs


def arc_path(arc):
    (cx, cy), (sx, sy), (ex, ey) = arc["centre"], arc["start"], arc["end"]
    radius = math.hypot(sx - cx, sy - cy)
    a, b = math.atan2(sy - cy, sx - cx), math.atan2(ey - cy, ex - cx)
    sweep = (a - b if arc["clockwise"] else b - a) % math.tau or math.tau
    if arc["clockwise"]:
        sweep = -sweep
    steps = max(2, int(abs(sweep) / (math.pi / 36)) + 1)
    return [[cx + radius * math.cos(a + sweep * i / steps),
             cy + radius * math.sin(a + sweep * i / steps)] for i in range(steps + 1)]


def render(drawing):
    """Rough preview: lines, arcs, hatching, text, dimension points, instance marks."""
    paths, labels = [], []
    for item in drawing["objects"]:
        if item["type"] in ("line", "hatch"):
            segments, arcs = geometry(item)
            paths += segments + [arc_path(a) for a in arcs]
        elif item["type"] == "text":
            x, y = item["points"][0][:2]
            labels.append((x, y, item["angle"], item["height"], item["text"]))
        elif item["type"] == "dimension":
            paths.append([p[:2] for p in item["points"]])
        else:
            labels.append((item["x"], item["y"], item["angle"], 0.2, f"[{item['figure']}]"))
    every = [p for path in paths for p in path] + [[x, y] for x, y, *_ in labels] or [[0, 0], [1, 1]]
    xs, ys = zip(*every)
    scale = 500 / (max(max(xs) - min(xs), max(ys) - min(ys)) or 1)

    def screen(x, y):
        return 30 + (x - min(xs)) * scale, 530 - (y - min(ys)) * scale

    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="600" height="560">',
           '<rect width="600" height="560" fill="white"/>']
    for path in paths:
        coords = " ".join("{:.2f},{:.2f}".format(*screen(*p)) for p in path)
        svg.append(f'<polyline points="{coords}" fill="none" stroke="black"/>')
    for x, y, angle, height, text in labels:
        sx, sy = screen(x, y)
        svg.append(f'<text transform="translate({sx:.2f} {sy:.2f}) rotate({-math.degrees(angle):.2f})" '
                   f'font-size="{max(height * scale, 8):.2f}">{escape(text)}</text>')
    return "\n".join(svg + ["</svg>"]) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--svg", type=Path, help="write an SVG preview (drawings only)")
    args = parser.parse_args()
    try:
        result = read(args.file)
        if args.svg:
            args.svg.write_text(render(result), encoding="utf-8")
        else:
            print(json.dumps(result, indent=1))
    except (FormatError, OSError) as error:
        parser.exit(1, f"{args.file.name}: {error}\n")


if __name__ == "__main__":
    main()
