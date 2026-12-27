#!/usr/bin/env python3
"""Read IBM CAD DWG 3.0 tables and the geometry confirmed by paired drawings."""

import argparse
import json
import struct
from math import dist
from pathlib import Path

BLOCK = 1024
SIZES = (128, 128, 64, 128, 128, 128, 128)
KINDS = {1: "path", 2: "arc_or_circle", 3: "text", 5: "hatch", 8: "polygon", 13: "point"}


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


def read_entity(index, record, geometry):
    detail, _, kind = struct.unpack_from("<3H", record)
    first = struct.unpack_from("<H", record, 10)[0]
    ymax, xmax, ymin, xmin = struct.unpack_from("<4f", record, 40)
    entity = {
        "id": index,
        "detail": detail,
        "kind": KINDS.get(kind, "unknown"),
        "kind_code": kind,
        "first_geometry_record": first,
        "color_code": record[24],
        "line_type_code": record[27],
        "bounds": [xmin, ymin, xmax, ymax],
    }
    if not 0 < first <= len(geometry):
        return entity

    chunk = geometry[first - 1]
    if kind in (1, 2, 13):
        points = []
        for offset in range(8, 116, 18):
            command, x, y = struct.unpack_from("<Hdd", chunk, offset)
            if not command:
                break
            points.append({"code": command, "xy": [x, y]})
        entity["first_chunk_points"] = points
        entity["next_geometry_record"] = struct.unpack_from("<H", chunk)[0]
        if kind == 2 and len(points) >= 2:
            center = points[0]["xy"]
            entity["center_candidate"] = center
            entity["radius_candidate"] = dist(center, points[1]["xy"])
    if kind == 3:
        entity["insertion"] = list(struct.unpack_from("<2d", chunk, 10))
        entity["font"] = bytes(chunk[66:74]).rstrip(b" \0").decode("cp437")
        entity["first_chunk_text"] = bytes(chunk[86:]).rstrip(b" \0").decode("cp437")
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
