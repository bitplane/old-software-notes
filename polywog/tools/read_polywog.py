#!/usr/bin/env python3
"""Read the mesh dialects exported by PolyWog 1.94 and print them as JSON."""

import argparse
import json
import math
import re
import sys
from pathlib import Path


class FormatError(ValueError):
    pass


class Records:
    def __init__(self, source, comment):
        self.lines = []
        for number, line in enumerate(source.splitlines(), 1):
            content = line.split(comment, 1)[0].strip()
            if content:
                self.lines.append((number, content))
        self.cursor = 0
        self.line = 1

    def __bool__(self):
        return self.cursor < len(self.lines)

    def next(self):
        if not self:
            raise FormatError("unexpected end of file")
        self.line, content = self.lines[self.cursor]
        self.cursor += 1
        return content

    def fields(self):
        return self.next().split()

    def count(self, label):
        fields = self.fields()
        if label:
            if not fields or fields.pop(0) != label:
                raise FormatError(f"expected {label}")
        if len(fields) != 1:
            raise FormatError("expected a single count")
        return count(fields[0])


def count(value):
    number = int(value)
    if number < 0:
        raise FormatError("negative count or unsupported record variant")
    return number


def vector(fields):
    if len(fields) != 3:
        raise FormatError("expected three coordinates")
    coordinates = [float(value) for value in fields]
    if not all(math.isfinite(value) for value in coordinates):
        raise FormatError("non-finite coordinate")
    return coordinates


def rgb(fields):
    if len(fields) != 3:
        raise FormatError("expected three RGB components")
    channels = [int(value) for value in fields]
    if not all(0 <= value <= 255 for value in channels):
        raise FormatError("RGB component out of range")
    return channels


def rgb_hex(value):
    if not re.fullmatch(r"0[xX][0-9A-Fa-f]{6}", value):
        raise FormatError("expected a 24-bit hexadecimal RGB colour")
    return [int(value[offset:offset + 2], 16) for offset in (2, 4, 6)]


def indices(fields, vertices, minimum=3):
    if len(fields) < minimum:
        raise FormatError("too few vertices for a polygon or line")
    result = [int(value) for value in fields]
    if any(value < 0 or value >= len(vertices) for value in result):
        raise FormatError("vertex index out of range")
    return result


def vertex_nff(fields):
    vertex = {"xyz": vector(fields[:3])}
    rest = fields[3:]
    while rest:
        key, *rest = rest
        if key == "norm":
            vertex["normal"] = vector(rest[:3])
            rest = rest[3:]
        elif key == "uv":
            if len(rest) < 2:
                raise FormatError("incomplete vertex UV")
            vertex["uv"] = [float(value) for value in rest[:2]]
            if not all(math.isfinite(value) for value in vertex["uv"]):
                raise FormatError("non-finite texture coordinate")
            rest = rest[2:]
        else:
            vertex["unparsed_attributes"] = [key, *rest]
            break
    return vertex


def read_nff(records):
    if records.next().lower() != "nff":
        raise FormatError("expected nff header")
    key, version = records.fields()
    if key != "version" or version != "2.1":
        raise FormatError("expected Sense8 NFF version 2.1")

    meshes = []
    while records:
        name = records.next()
        vertices = [vertex_nff(records.fields()) for _ in range(records.count(None))]
        faces = []
        for _ in range(records.count(None)):
            fields = records.fields()
            arity = count(fields[0])
            if len(fields) < arity + 2:
                raise FormatError("short NFF polygon record")
            face = {
                "vertices": indices(fields[1:arity + 1], vertices),
                "rgb": rgb_hex(fields[arity + 1]),
                "double_sided": "both" in fields[arity + 2:],
            }
            extra = [field for field in fields[arity + 2:] if field != "both"]
            if extra:
                face["unparsed_attributes"] = extra
            faces.append(face)
        meshes.append({"name": name, "vertices": vertices, "faces": faces})
    return meshes


def read_geo(records):
    if records.next() != "3DG1":
        raise FormatError("expected 3DG1 header")
    vertices = [{"xyz": vector(records.fields())} for _ in range(records.count(None))]
    faces, lines = [], []
    while records:
        fields = records.fields()
        arity = count(fields[0])
        if len(fields) != arity + 2:
            raise FormatError("unexpected GEO face layout")
        element = {
            "vertices": indices(fields[1:-1], vertices, minimum=2),
            "color_code": int(fields[-1]),
        }
        (lines if arity == 2 else faces).append(element)
    return [{"vertices": vertices, "faces": faces, "lines": lines}]


def read_plg(records):
    name, vertex_count, face_count = records.next().rsplit(maxsplit=2)
    vertices = [{"xyz": vector(records.fields())} for _ in range(count(vertex_count))]
    faces = []
    for _ in range(count(face_count)):
        descriptor, arity, *corners = records.fields()
        if len(corners) != count(arity):
            raise FormatError("PLG face corner count mismatch")
        faces.append({"vertices": indices(corners, vertices), "descriptor": int(descriptor, 0)})
    return [{"name": name, "vertices": vertices, "faces": faces}]


def read_slim(records):
    vertex_count = records.count("points")
    face_count = records.count("polys")
    vertices = []
    for _ in range(vertex_count):
        key, *fields = records.fields()
        if key != "point":
            raise FormatError("expected Slim point")
        vertices.append({"xyz": vector(fields)})
    faces = []
    for _ in range(face_count):
        key, arity, *fields = records.fields()
        if key != "poly" or len(fields) != count(arity) + 3:
            raise FormatError("unexpected Slim polygon layout")
        faces.append({"vertices": indices(fields[:-3], vertices), "rgb": rgb(fields[-3:])})
    return [{"vertices": vertices, "faces": faces}]


POV_TRIANGLE = re.compile(
    r"\s*triangle\s*\{\s*<([^<>]+)>\s*,?\s*<([^<>]+)>\s*,?\s*<([^<>]+)>"
    r"\s*pigment\s*\{\s*color\s+rgb\s*<([^<>]+)>\s*\}\s*\}"
)


def read_pov(source):
    body = "\n".join(line.split("//", 1)[0] for line in source.splitlines())
    vertices, faces = [], []
    offset = 0
    while body[offset:].strip():
        block = POV_TRIANGLE.match(body, offset)
        if not block:
            line = body.count("\n", 0, offset) + 1
            raise FormatError(f"POV line {line}: expected an exported triangle")
        start = len(vertices)
        vertices.extend({"xyz": vector(block.group(i).split(","))} for i in (1, 2, 3))
        color = vector(block.group(4).split(","))
        if not all(0 <= value <= 1 for value in color):
            raise FormatError("POV pigment outside the exported RGB range")
        faces.append({"vertices": list(range(start, start + 3)), "rgb01": color})
        offset = block.end()
    return [{"vertices": vertices, "faces": faces}]


def read(path):
    with path.open(encoding="latin-1") as stream:
        source = stream.read()
    lines = source.lstrip().splitlines()
    if not lines:
        raise FormatError("empty file")
    header = lines[0].strip()
    if header == "// Persistence Of Vision raytracer file":
        return {"format": "pov", "meshes": read_pov(source)}
    if header.lower() == "nff":
        kind, reader, comment = "nff", read_nff, "//"
    elif header == "3DG1":
        kind, reader, comment = "geo", read_geo, "#"
    elif header == "#simple 3D file":
        kind, reader, comment = "slim-3d", read_slim, "#"
    elif header == "# PLG file" or path.suffix.lower() == ".plg":
        kind, reader, comment = "plg", read_plg, "#"
    else:
        raise FormatError("unrecognized PolyWog export header")

    records = Records(source, comment)
    try:
        meshes = reader(records)
        if records:
            records.next()
            raise FormatError("unexpected data after the mesh")
    except (IndexError, ValueError) as error:
        message = str(error) if not isinstance(error, IndexError) else "incomplete record"
        raise FormatError(f"line {records.line}: {message}") from error
    result = {"format": kind, "meshes": meshes}
    if kind == "nff":
        result["version"] = "2.1"
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("drawing", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(read(args.drawing), indent=2, ensure_ascii=True))
    except (OSError, FormatError) as error:
        print(f"{args.drawing}: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
