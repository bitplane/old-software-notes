#!/usr/bin/env python3
"""Read Design 3D 1.0 models, drawing exports, scripts and glyph tables."""

import argparse
import json
import math
import shlex
import struct
from pathlib import Path


class FormatError(ValueError):
    pass


def fast_float(word):
    """Decode a 32-bit Motorola Fast Floating Point word."""
    mantissa = word >> 8
    exponent = (word & 127) - 64
    return math.ldexp(-mantissa if word & 128 else mantissa, exponent - 24)


def read_native(data):
    if len(data) < 136:
        raise FormatError("Native file is shorter than the empty drawing")
    last_object, point_count, facet_count = struct.unpack_from(">3H", data)
    cursor = 6
    objects = []
    for _ in range(last_object + 1):
        if cursor + 32 > len(data):
            raise FormatError("Truncated object table")
        first_point, last_point, first_facet, last_facet, *bounds = struct.unpack_from(
            ">4H6I", data, cursor
        )
        objects.append({
            "point_range": (first_point, last_point),
            "facet_range": (first_facet, last_facet),
            "bounds": [fast_float(word) for word in bounds],
        })
        cursor += 32

    if cursor + 2 * (facet_count + 1) > len(data):
        raise FormatError("Truncated facet offsets")
    offsets = struct.unpack_from(f">{facet_count + 1}H", data, cursor)
    if offsets[0] != 0 or any(a > b for a, b in zip(offsets, offsets[1:])):
        raise FormatError("Invalid facet offsets")
    cursor += 2 * (facet_count + 1)
    index_count = offsets[-1]
    point_start = cursor + index_count * 2
    state_start = point_start + 38 * point_count
    palette_start = state_start + facet_count
    if palette_start + 96 != len(data):
        raise FormatError("Native tables do not account for the file length")
    indices = struct.unpack_from(f">{index_count}H", data, cursor)
    if any(not 1 <= index <= point_count for index in indices):
        raise FormatError("Facet point index is out of range")

    points = []
    for point_id, offset in enumerate(range(point_start, state_start, 38), 1):
        x, y, z, color, byte13, pattern, degree, byte17, *connections = struct.unpack_from(
            ">3IBBHBB10H", data, offset
        )
        if degree > len(connections):
            raise FormatError(f"Point {point_id} exceeds the connection slots")
        adjacent = connections[:degree]
        if any(not 1 <= other <= point_count for other in adjacent):
            raise FormatError(f"Point {point_id} has an out-of-range connection")
        points.append({
            "xyz": [fast_float(word) for word in (x, y, z)],
            "color": color,
            "line_pattern": pattern,
            "connections": adjacent,
            "unused_connection_slots": connections[degree:],
            "unknown_bytes": [byte13, byte17],
        })

    facets = [
        {"points": indices[a:b], "state": state}
        for a, b, state in zip(offsets, offsets[1:], data[state_start:palette_start])
    ]
    # Stored by channel: 16 red words, then 16 green, then 16 blue.
    words = struct.unpack_from(">48H", data, palette_start)
    palette = list(zip(words[:16], words[16:32], words[32:]))
    return {
        "format": "Design 3D native",
        "objects": objects,
        "points": points,
        "facets": facets,
        "palette_rgb4": palette,
    }


def read_vso(data):
    rows = [line.split() for line in data.decode("ascii").splitlines() if line.strip()]
    if len(rows) < 2 or rows[0] != ["3DG1"] or len(rows[1]) != 1:
        raise FormatError("Expected a 3DG1 VideoScape file")
    count = int(rows[1][0])
    if count < 0 or len(rows) < count + 2:
        raise FormatError("Invalid 3DG1 point count")
    points = [tuple(map(float, row)) for row in rows[2:count + 2]]
    if any(len(point) != 3 or not all(map(math.isfinite, point)) for point in points):
        raise FormatError("Invalid 3DG1 coordinate row")
    faces = []
    for row in rows[count + 2:]:
        vertex_count = int(row[0])
        if vertex_count < 1 or len(row) != vertex_count + 2:
            raise FormatError("Invalid 3DG1 face row")
        vertices = tuple(map(int, row[1:-1]))
        if any(not 0 <= index < count for index in vertices):
            raise FormatError("3DG1 face point index is out of range")
        faces.append({"points": vertices, "color": int(row[-1])})
    return {"format": "VideoScape 3DG1", "points": points, "facets": faces}


def read_projected(data):
    rows = [line.split() for line in data.decode("ascii").splitlines() if line.strip()]
    if len(rows) < 3 or rows[0][0] != "32086" or rows[1] != ["-1"] or rows[-1] != ["-1"]:
        raise FormatError("Expected a 32086 Design 3D drawing export")
    paths = []
    cursor = 2
    while cursor < len(rows) - 1:
        head = rows[cursor]
        cursor += 1
        if len(head) != 11 or head[:2] != ["1", "36"]:
            raise FormatError("Unsupported 32086 record")
        points = []
        while cursor < len(rows) - 1 and rows[cursor] != ["0"]:
            row = rows[cursor]
            if len(row) != 3 or row[0] != "1":
                raise FormatError("Invalid 32086 path point")
            points.append(tuple(map(float, row[1:])))
            cursor += 1
        if cursor == len(rows) - 1:
            raise FormatError("Unterminated 32086 path")
        paths.append({
            "stored_bounds": tuple(map(float, head[2:6])),
            "attributes": tuple(map(int, head[6:])),
            "points": points,
        })
        cursor += 1
    return {
        "format": "Design 3D 32086 projection",
        "header": shlex.split(data.decode("ascii").splitlines()[0]),
        "paths": paths,
    }


def read_script(data):
    tokens = data.decode("ascii").split()
    if not tokens:
        raise FormatError("Missing animation script frame count")
    count = int(tokens[0])
    values = list(map(int, tokens[1:]))
    if count < 0 or len(values) < count * 6:
        raise FormatError("Not enough values for the animation script frame count")
    return {
        "format": "Design 3D animation script",
        "frames": [values[offset:offset + 6] for offset in range(0, count * 6, 6)],
        "trailing_values": values[count * 6:],
    }


def read_font(data):
    record_size = 74
    if len(data) != 128 * record_size:
        raise FormatError("Expected 128 Design 3D glyph slots of 74 bytes")
    glyphs = {}
    for code in range(32, 127):
        record = data[code * record_size:(code + 1) * record_size]
        ends = [value for value in record[2:10] if value]
        offsets = [0, *ends]
        if any(a >= b or b > 32 for a, b in zip(offsets, offsets[1:])):
            raise FormatError(f"Invalid glyph offsets for ASCII {code}")
        points = list(zip(record[10:42], record[42:74]))
        glyphs[chr(code)] = {
            "metrics": list(record[:2]),
            "contours": [points[a:b] for a, b in zip(offsets, offsets[1:])],
        }
    return {"format": "Design 3D font", "glyphs": glyphs}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    kind = parser.add_mutually_exclusive_group()
    kind.add_argument("--script", action="store_true", help="read the animation's text instructions")
    kind.add_argument("--font", action="store_true", help="read a 74-byte-per-glyph font table")
    args = parser.parse_args()
    try:
        data = args.file.read_bytes()
        if args.script:
            model = read_script(data)
        elif args.font:
            model = read_font(data)
        elif data.startswith(b"3DG1"):
            model = read_vso(data)
        elif data.startswith(b"32086 "):
            model = read_projected(data)
        else:
            model = read_native(data)
        print(json.dumps(model, indent=2, allow_nan=False))
    except (ValueError, OSError, struct.error) as error:
        parser.exit(1, f"{args.file}: {error}\n")


if __name__ == "__main__":
    main()
