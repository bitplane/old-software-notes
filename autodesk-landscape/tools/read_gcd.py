#!/usr/bin/env python3
"""Inspect Generic CADD 5.0 and 6.0 drawing records without changing the file.

Copy of programs/generic-cadd's reader, extended with what Landscape R2's files showed: colour and line type
from the entity header, placement rotation, hatch and fill placements, text lines."""

import argparse
from collections import Counter
import json
import math
from pathlib import Path
from struct import unpack_from


RECORD_SIZE = 10
MINIMUM_HEADER = 70
VERSIONS = {1: "5.0", 3: "6.0"}
V5_SHORT_COUNTS = {(32, 7): 5, (42, 6): 4, (52, 6): 4}
DEFINITIONS = {20: 21, 30: 31, 40: 41, 50: 51, 70: 71}
END_MARKER = b"\xff\xff" + bytes(8)


def uint16(data, offset):
    return unpack_from("<H", data, offset)[0]


def uint32(data, offset):
    return unpack_from("<I", data, offset)[0]


def xy(record):
    values = unpack_from("<ff", record, 2)
    return values if all(map(math.isfinite, values)) else None


def name_from_records(records):
    length = records[0][0]
    data = records[0][1:]
    if length > len(data) and len(records) > 1 and records[1][0] == 10:
        data += records[1][1:]
    if length <= len(data):
        return data[:length].decode("cp437")


def primitive(kind, records):
    if kind == 1 and len(records) == 1:
        return "point", [xy(records[0])]
    if kind == 2 and len(records) == 2:
        return "line", [xy(record) for record in records]
    if kind == 10 and len(records) == 2:
        return "circle", [xy(record) for record in records]
    if kind == 11 and len(records) == 3:
        return "arc_through_points", [xy(record) for record in records]
    if kind == 12 and len(records) == 4:
        return "ellipse", [xy(record) for record in records]
    if kind == 13 and len(records) >= 3:
        return "spline_through_points", [xy(record) for record in records]
    if kind == 14 and len(records) == 4:
        return "cubic_bezier", [xy(record) for record in records]


def decode(kind, records):
    geometry = primitive(kind, records)
    if geometry and all(geometry[1]) and all(
        uint16(record, 0) == index for index, record in enumerate(records, 1)
    ):
        shape, points = geometry
        if shape == "circle":
            center, rim = points
            return {"shape": shape, "center": center, "rim": rim,
                    "radius": math.dist(center, rim)}
        if shape == "ellipse":
            return {"shape": shape, "major_axis": points[:2], "minor_axis": points[2:]}
        return {"shape": shape, "points": points}

    if kind == 24 and len(records) >= 6:
        length = uint16(records[0], 0)
        font = records[4]
        text = b"".join(records[6:])[:length]
        return {"text": text.decode("cp437"), "insertion": xy(records[0]),
                "height": unpack_from("<f", records[1], 6)[0],
                "rotation_deg": unpack_from("<f", records[2], 2)[0],
                "font": font[1:1 + font[0]].decode("cp437")}
    if kind in (42, 52) and len(records) >= 3:
        return {"insertion": xy(records[0]), "xy_scale": xy(records[1]),
                "rotation_deg": unpack_from("<f", records[2], 2)[0]}
    if kind == 30 and len(records) == 3:
        return {"component_name": name_from_records(records[1:])}
    if kind == 32 and len(records) >= 5:
        return {
            "component_name": name_from_records(records[3:5]),
            "insertion": xy(records[0]),
            "xy_scale": xy(records[1]),
            "rotation_deg": unpack_from("<f", records[2], 2)[0],
        }
    if kind == 100 and len(records) == 4:
        return {"view_corners": [xy(record) for record in records[:2]],
                "view_name": name_from_records(records[2:])}
    if kind == 102 and len(records) == 1:
        return {"layer_name": name_from_records(records)}
    return {}


def iter_objects(data, offset, count, variant):
    """Yield entities in file order, keeping unknown payloads as hex."""
    index = 0
    scope = []
    while index < count:
        start = offset + index * RECORD_SIZE
        header = data[start:start + RECORD_SIZE]
        if index == count - 1 and header == END_MARKER:
            if scope:
                raise ValueError("unterminated definition at the end of the drawing")
            return
        if header[:2] != b"\0\0":
            raise ValueError(f"expected entity header at record {index}")

        kind = header[2]
        declared = uint16(header, 8)
        size = declared
        if variant == 1 and (kind, declared) in V5_SHORT_COUNTS:
            shorter = V5_SHORT_COUNTS[kind, declared]
            next_start = start + (1 + shorter) * RECORD_SIZE
            if data[next_start:next_start + 2] in (b"\0\0", b"\xff\xff"):
                size = shorter
        if index + 1 + size >= count:
            raise ValueError(f"entity at record {index} runs past the end marker")

        payload = [
            data[start + i * RECORD_SIZE:start + (i + 1) * RECORD_SIZE]
            for i in range(1, 1 + size)
        ]
        yield {
            "record": index,
            "offset": start,
            "type": kind,
            "definition_depth": len(scope),
            "attributes_hex": header[3:8].hex(" "),
            "colour": header[5],
            "line_type": header[6],
            "declared_payload_records": declared,
            "payload_hex": [record.hex(" ") for record in payload],
            **decode(kind, payload),
        }
        if kind in DEFINITIONS:
            scope.append(DEFINITIONS[kind])
        elif kind in DEFINITIONS.values():
            if not scope or kind != scope[-1]:
                raise ValueError(f"unexpected definition end at record {index}")
            scope.pop()
        index += 1 + size

    if count:
        raise ValueError("drawing has no end marker")


def read_gcd(data):
    if len(data) < MINIMUM_HEADER:
        raise ValueError("file is too short for a Generic CADD header")
    variant = data[0]
    if variant not in VERSIONS or not data[6:19].startswith(b"GENERIC CADD"):
        raise ValueError("unrecognized Generic CADD 5.0/6.0 header")
    offset = uint32(data, 1)
    count = uint32(data, 66)
    if not MINIMUM_HEADER <= offset <= len(data):
        raise ValueError("record stream offset is outside the file")
    if data[5] > 60:
        raise ValueError("version label runs past the version field")
    end = offset + count * RECORD_SIZE
    if end > len(data):
        raise ValueError("record stream is truncated")
    trailer = data[end:]
    if trailer and trailer != b"\x1a":
        raise ValueError("unexpected bytes after the record stream")

    header = {
        "variant": variant,
        "format_family": VERSIONS[variant],
        "version_label": data[6:6 + data[5]].decode("cp437"),
        "record_stream_offset": offset,
        "record_count": count,
        "dos_eof": bool(trailer),
    }
    return header, iter_objects(data, offset, count, variant)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("drawing", type=Path)
    parser.add_argument("--entities", action="store_true",
                        help="include decoded fields and raw records in the JSON")
    args = parser.parse_args()
    try:
        header, records = read_gcd(args.drawing.read_bytes())
        counts = Counter()
        all_records = [] if args.entities else None
        for entity in records:
            counts[entity["type"]] += 1
            if all_records is not None:
                all_records.append(entity)
        header["entity_count"] = sum(counts.values())
        header["entity_types"] = dict(sorted(counts.items()))
        if all_records is not None:
            header["entities"] = all_records
        print(json.dumps(header, indent=2, allow_nan=False))
    except (OSError, ValueError) as error:
        parser.exit(1, f"{args.drawing.name}: {error}\n")


if __name__ == "__main__":
    main()
