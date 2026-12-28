#!/usr/bin/env python3
"""Read uncompressed EasyCAD for Windows 4.02, 4.07, 4.11, and 4.50 drawing records.

Run with --records to include the geometry and the offsets of unknown records.
Values and offsets refer to the drawing file. This tool makes no changes to it.
"""
import argparse
from collections import Counter
import json
import math
from pathlib import Path
import re
from struct import unpack_from


SIGNATURE = re.compile(rb"ECWin (4\.02|4\.07|4\.11|4\.50) Drawing File:")
HEADER_SIZE = 128
RECORD_LENGTH_MASK = 0x1fff


class InvalidDrawing(ValueError):
    """An unsupported header, record, or missing end marker."""


def read(data):
    signature = SIGNATURE.match(data)
    if (not signature or len(data) < HEADER_SIZE or
            data[0x41:0x44] != b"\r\n\x1a" or data[0x7f] != 0xff):
        raise InvalidDrawing("expected an ECWin 4.02, 4.07, 4.11, or 4.50 header")
    if data[0x44] != 0x0e or data[0x45] != 0:
        raise InvalidDrawing("unrecognized database header")
    if data[HEADER_SIZE:HEADER_SIZE + 6] != b"\x60\0\0\0\x60\0":
        raise InvalidDrawing("missing 96-byte drawing settings record")

    records = []
    offset = HEADER_SIZE
    while offset + 2 <= len(data):
        raw_length, = unpack_from("<H", data, offset)
        if raw_length == 0:
            if offset + 2 != len(data):
                raise InvalidDrawing(f"trailing bytes after 0x{offset:x}")
            return signature[1].decode("ascii"), records
        length = raw_length & RECORD_LENGTH_MASK
        end = offset + length
        if length < 4 or end > len(data):
            raise InvalidDrawing(f"bad record length at 0x{offset:x}")
        block = memoryview(data)[offset:end]
        record = {
            "offset": offset,
            "length": length,
            "length_flags": raw_length & ~RECORD_LENGTH_MASK,
            "type": block[2],
        }
        if block[2] == 0:
            if length < 8:
                raise InvalidDrawing(f"bad table header at 0x{offset:x}")
            size_hint, item_count = unpack_from("<HH", block, 4)
            record.update(table=block[3], table_size_hint=size_hint,
                          table_item_count=item_count)
        else:
            geometry = decode_entity(block, offset)
            if geometry:
                layer, style, group = unpack_from("<HHH", block, 4)
                record.update(color=block[3], layer=layer, style=style, group=group)
                record.update(geometry)
        records.append(record)
        offset = end
    raise InvalidDrawing("missing end marker")


def floats(block, offset, count, file_offset):
    values = unpack_from(f"<{count}f", block, offset)
    if not all(map(math.isfinite, values)):
        raise InvalidDrawing(f"non-finite geometry at 0x{file_offset:x}")
    return values


def decode_entity(block, file_offset):
    kind = block[2]
    length = len(block)
    if kind == 1 and length == 18:
        return {"kind": "point", "point": floats(block, 10, 2, file_offset)}
    if kind == 2 and length == 26:
        values = floats(block, 10, 4, file_offset)
        return {"kind": "line", "start": values[:2], "end": values[2:]}
    if kind == 3 and length >= 25:
        count, = unpack_from("<H", block, 21)
        if length != 25 + 8 * count:
            raise InvalidDrawing(f"bad path size at 0x{file_offset:x}")
        start, end = floats(block, 13, 2, file_offset)
        xy = floats(block, 25, 2 * count, file_offset)
        return {
            "kind": "path",
            "path_type": block[11],
            "steps": block[12],
            "range": (start, end),
            "closed": bool(block[23] & 0x80),
            "points": tuple(zip(xy[::2], xy[1::2])),
        }
    if kind == 5 and length >= 40:
        text = bytes(block[39:])
        if not text.endswith(b"\0"):
            raise InvalidDrawing(f"unterminated text at 0x{file_offset:x}")
        x, y, height, stretch, angle, spacing = floats(block, 12, 6, file_offset)
        return {
            "kind": "text",
            "point": (x, y),
            "height": height,
            "stretch": stretch,
            "angle": angle,
            "line_spacing": spacing,
            "text_flags": tuple(block[36:39]),
            "text": text.split(b"\0", 1)[0].decode("cp1252", errors="replace"),
        }
    if kind == 6 and length == 23:
        x, y, radius = floats(block, 11, 3, file_offset)
        return {"kind": "circle", "center": (x, y), "radius": radius}
    if kind == 7 and length == 31:
        x, y, radius, start, sweep = floats(block, 11, 5, file_offset)
        return {
            "kind": "arc", "center": (x, y), "radius": radius,
            "start_angle": start, "sweep": sweep,
        }
    if kind == 8 and length == 31:
        x, y, radius, eccentricity, angle = floats(block, 11, 5, file_offset)
        return {
            "kind": "ellipse", "center": (x, y), "major_radius": radius,
            "eccentricity": eccentricity, "inclination": angle,
        }
    return {}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("drawings", type=Path, nargs="+")
    parser.add_argument("--records", action="store_true")
    arguments = parser.parse_args()
    reports = []
    for drawing in arguments.drawings:
        try:
            version, records = read(drawing.read_bytes())
        except (OSError, InvalidDrawing) as error:
            parser.error(f"{drawing.name}: {error}")
        reports.append({
            "file": drawing.name,
            "version": version,
            "tables": dict(Counter(
                record["table"] for record in records if "table" in record
            )),
            "entity_types": dict(Counter(
                record["type"] for record in records if "table" not in record
            )),
            "decoded_kinds": dict(Counter(
                record["kind"] for record in records if "kind" in record
            )),
        })
        if arguments.records:
            reports[-1]["records"] = records
    print(json.dumps(reports, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
