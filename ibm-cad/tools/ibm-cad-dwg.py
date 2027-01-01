#!/usr/bin/env python3
"""Read IBM CAD DWG 3.0 tables and the geometry confirmed by paired drawings."""

import argparse
import json
import struct
from math import atan2, degrees, dist
from pathlib import Path

BLOCK = 1024
SIZES = (128, 128, 64, 128, 128, 128, 128)
KINDS = {
    1: "path", 2: "circle", 3: "text", 4: "dimension_line", 5: "hatch", 7: "image", 8: "polygon",
    9: "ellipse", 10: "arc", 11: "annotation_text", 12: "spline", 13: "point",
}
LINE_TYPES = {
    1: "solid", 2: "long_dash", 3: "medium_dash", 4: "short_dash", 5: "dash_dot", 6: "dotted",
    7: "phantom", 8: "center", 23: "break_line",
}
COLORS = (
    "black", "white", "red", "green", "blue", "yellow", "cyan", "magenta", "dark_blue",
    "orange", "purple", "dark_green", "turquoise", "mustard", "gray", "brown",
)


def read_drawing(data):
    if (
        len(data) < BLOCK or len(data) % BLOCK or data[6:12] != b"ACCORD"
        or data[22:29] != b"IBM CAD" or data[54:62] != b"VER. 3.0"
    ):
        raise ValueError("expected IBM CAD DWG 3.0 in 1024-byte blocks")
    first_block, *counts = struct.unpack_from("<8I", data, 0x100)
    if not 8 <= first_block <= len(data) // BLOCK:
        raise ValueError("invalid start of drawing tables")

    start = first_block * BLOCK
    tables = []
    for count, size in zip(counts, SIZES, strict=True):
        length = count * size
        end = start + ((length + BLOCK - 1) // BLOCK) * BLOCK
        if end > len(data):
            raise ValueError("drawing table extends past the end of the file")
        records = memoryview(data)[start:start + length]
        tables.append([records[i:i + size] for i in range(0, length, size)])
        start = end

    views, details, shapes, geometry, names, layers, attributes = tables
    return {
        "version": "3.0",
        "linear_unit_code": data[0x846],
        "linear_unit": {2: "inches", 4: "feet_inch_fraction", 7: "millimetres", 9: "metres"}.get(data[0x846]),
        "view_records": len(views),
        "detail_records": len(details),
        "geometry_records": len(geometry),
        "layer_records": len(layers),
        "attribute_record_candidates": len(attributes),
        "names": [
            {
                "id": struct.unpack_from("<H", record)[0],
                "type": record[5],
                "name": bytes(record[52:104]).rstrip(b" \0").decode("cp437"),
            }
            for record in names
        ],
        "shapes": [
            read_entity(index, record, geometry)
            for index, record in enumerate(shapes, 1)
        ],
        "trailing_blocks": (len(data) - start) // BLOCK,
    }


def read_tuples(geometry, first):
    """Follow a geometry chain. Each record holds six 18-byte (code, x, y) tuples from offset 8."""
    points, seen, index = [], set(), first
    while 0 < index <= len(geometry) and index not in seen:
        seen.add(index)
        chunk = geometry[index - 1]
        for offset in range(8, 116, 18):
            code, x, y = struct.unpack_from("<Hdd", chunk, offset)
            if not code:
                break
            points.append({"code": code, "xy": [x, y]})
        index = struct.unpack_from("<H", chunk)[0]
    return points


def read_text(geometry, first):
    """Byte 41 counts the characters (typed text adds one space). They start at byte 86; a long
    string goes on from byte 10 of the next record in the chain."""
    chunk = geometry[first - 1]
    count, data, seen = chunk[41], bytearray(chunk[86:128]), {first}
    index = struct.unpack_from("<H", chunk)[0]
    while len(data) < count and 0 < index <= len(geometry) and index not in seen:
        seen.add(index)
        data += geometry[index - 1][10:128]
        index = struct.unpack_from("<H", geometry[index - 1])[0]
    return bytes(data[:count]).rstrip(b" \0").decode("cp437")


def read_entity(index, record, geometry):
    detail, _, kind_word, next_shape = struct.unpack_from("<4H", record)
    role, kind = divmod(kind_word, 256)
    first = struct.unpack_from("<H", record, 10)[0]
    ymax, xmax, ymin, xmin = struct.unpack_from("<4f", record, 40)
    color, line_type = record[24], record[27]
    entity = {
        "id": index,
        "detail": detail,
        "next_shape": next_shape,
        "kind": KINDS.get(kind, "unknown"),
        "kind_code": kind,
        "role_code": role,
        "first_geometry_record": first,
        "color_code": color,
        "color": COLORS[color] if color < len(COLORS) else None,
        "line_type_code": line_type,
        "line_type": LINE_TYPES.get(line_type),
        "line_width": struct.unpack_from("<f", record, 30)[0],
        "filled": bool(record[28]),
        "fill_color_code": record[38],
        "layer": struct.unpack_from("<H", record, 34)[0],
        "bounds": [xmin, ymin, xmax, ymax],
    }
    if not 0 < first <= len(geometry):
        return entity

    chunk = geometry[first - 1]
    if kind in (3, 11):
        justification = chunk[40]
        entity["insertion"] = list(struct.unpack_from("<2d", chunk, 10))
        entity["justification"] = {"vertical": justification >> 4, "horizontal": justification & 15}
        entity["rotation"], entity["char_width"], entity["char_height"], entity["slant"] = (struct.unpack_from("<f", chunk, at)[0] for at in (42, 46, 50, 54))
        entity["font"] = bytes(chunk[66:74]).rstrip(b" \0").decode("cp437")
        entity["text"] = read_text(geometry, first)
    else:
        points = read_tuples(geometry, first)
        entity["points"] = points
        if kind in (2, 10) and len(points) >= 2:
            center = points[0]["xy"]
            entity["center"] = center
            entity["radius"] = dist(center, points[1]["xy"])
            start, end = points[1]["xy"], points[-1]["xy"]
            entity["start_angle"] = degrees(atan2(start[1] - center[1], start[0] - center[0])) % 360
            entity["end_angle"] = degrees(atan2(end[1] - center[1], end[0] - center[0])) % 360
        if kind == 12 and points and points[0]["code"] == 3:
            entity["end_tangent_angles"] = points[0]["xy"]
    return entity


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("drawing", type=Path)
    args = parser.parse_args()
    try:
        drawing = read_drawing(args.drawing.read_bytes())
        print(json.dumps(drawing, indent=2, allow_nan=False))
    except (OSError, ValueError, struct.error) as error:
        parser.exit(1, f"{args.drawing.name}: {error}\n")


if __name__ == "__main__":
    main()
