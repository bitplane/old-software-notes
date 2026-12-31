#!/usr/bin/env python3
"""Read Professional Power CADD 6.5 drawing, part and symbol records as JSON."""

import argparse
import json
import math
from pathlib import Path
import struct


DRAWING_HEADER_SIZE = 0x9E
DRAWING_END = b"\xff" * 4
SYMBOL_PAGE_TABLE = 0x70
SYMBOL_DATA_START = 0x670
NO_POINTER = 0xFFFFFFFF
TEXT_STYLES = {0: "normal", 1: "bold", 2: "italic", 3: "underline"}
JUSTIFICATIONS = {0: "left", 1: "center", 2: "right"}


class FormatError(ValueError):
    """The data does not match the supported record framing."""


def word(data, offset):
    return struct.unpack_from("<H", data, offset)[0]


def floats(data, offset, count):
    values = struct.unpack_from(f"<{count}f", data, offset)
    if not all(map(math.isfinite, values)):
        raise FormatError(f"non-finite number at 0x{offset:x}")
    return values


def dos_string(data):
    return data.decode("cp437")


def padded_string(data):
    return dos_string(data.rstrip(b" \0"))


def record_end(data, start, limit, minimum, label, length_offset=0):
    if limit - start < minimum:
        raise FormatError(f"truncated {label} header at 0x{start:x}")
    size = word(data, start + length_offset)
    if size < minimum or start + size > limit:
        raise FormatError(f"invalid {label} size {size} at 0x{start:x}")
    return start + size


def read_element_payload(data, start, end):
    element_type = data[start]
    size = end - start
    if element_type == 1 and size == 28:
        xy = floats(data, start + 12, 4)
        return {"kind": "line", "start": xy[:2], "end": xy[2:]}

    if element_type == 2 and size == 40:
        xy = floats(data, start + 12, 7)
        return {"kind": "circular", "start": xy[:2], "end": xy[2:4],
                "center": xy[4:6], "radius": xy[6]}

    if element_type == 3 and size >= 34:
        text_size = word(data, start + 32)
        if text_size == size - 34:
            text = data[start + 34:end]
            placement = floats(data, start + 16, 4)
            font, _, style, justify = data[start + 12:start + 16]
            return {"kind": "text", "style_bytes_hex": data[start + 12:start + 16].hex(),
                    "font": font, "style": TEXT_STYLES.get(style, style),
                    "justification": JUSTIFICATIONS.get(justify, justify),
                    "insertion": placement[:2], "height": placement[2],
                    "rotation_rad": placement[3], "text": dos_string(text),
                    "text_bytes_hex": text.hex()}

    if element_type == 4 and size == 20:
        return {"kind": "port", "position": floats(data, start + 12, 2),
                "included_in_plot": False}

    if element_type == 5 and size == 52:
        xy = floats(data, start + 12, 10)
        return {"kind": "elliptical", "start": xy[:2], "end": xy[2:4],
                "center": xy[4:6], "radii": xy[6:8],
                "axis_angle_rad": math.atan2(xy[8], xy[9]),
                "axis_sin_cos": xy[8:]}

    if element_type == 6 and size >= 22:
        count = word(data, start + 12)
        if size == 22 + 8 * count:
            xy = floats(data, start + 22, count * 2)
            start_angle, end_angle = floats(data, start + 14, 2)
            return {"kind": "spline", "start_direction_rad": start_angle,
                    "end_direction_rad": end_angle,
                    "points": list(zip(xy[::2], xy[1::2]))}

    return {"kind": "unknown", "payload_hex": data[start + 12:end].hex()}


def read_elements(data, start, limit):
    elements = []
    while start < limit:
        end = record_end(data, start, limit, 12, "element", length_offset=10)
        elements.append({
            "offset": start,
            "length": end - start,
            "type": data[start],
            "layer": data[start + 1],
            "color_index": data[start + 2],
            "line_structure_index": data[start + 3],
            "width": data[start + 4],
            "unknown_bytes_hex": data[start + 5:start + 10].hex(),
            **read_element_payload(data, start, end),
        })
        start = end
    return elements


def read_entities(data):
    limit = len(data) - len(DRAWING_END)
    if limit < DRAWING_HEADER_SIZE or data[limit:] != DRAWING_END:
        raise FormatError("missing drawing end marker")

    entities = []
    start = DRAWING_HEADER_SIZE
    while start < limit:
        end = record_end(data, start, limit, 22, "entity")
        entities.append({
            "offset": start,
            "length": end - start,
            "unknown_bytes_hex": data[start + 2:start + 4].hex(),
            "port_flag": word(data, start + 4),
            "bounds": floats(data, start + 6, 4),
            "elements": read_elements(data, start + 22, end),
        })
        start = end
    return entities


def read_symbol_library(data):
    table = struct.unpack_from("<384I", data, SYMBOL_PAGE_TABLE)
    records = []
    start = SYMBOL_DATA_START
    while start < len(data):
        end = record_end(data, start, len(data), 48, "symbol")
        next_offset = struct.unpack_from("<I", data, start + 8)[0]
        records.append({
            "offset": start,
            "length": end - start,
            "unknown_bytes_hex": data[start + 2:start + 4].hex(),
            "page": word(data, start + 4),
            "slot": word(data, start + 6),
            "next_offset": None if next_offset == NO_POINTER else next_offset,
            "picture_flag": word(data, start + 12),
            "name": padded_string(data[start + 14:start + 30]),
            "name_trailer_hex": data[start + 30:start + 32].hex(),
            "bounds": floats(data, start + 32, 4),
            "elements": read_elements(data, start + 48, end),
        })
        start = end

    # The table has one entry per page: its first record. +08 chains the rest.
    by_offset = {record["offset"]: record for record in records}
    pages = {}
    for page, offset in enumerate(table, 1):
        chain = []
        while offset != NO_POINTER and offset is not None:
            if offset not in by_offset or offset in chain:
                raise FormatError(f"bad symbol chain for page {page}")
            chain.append(offset)
            offset = by_offset[offset]["next_offset"]
        if chain:
            pages[page] = chain

    return {"pages": pages, "page_offsets": [None if offset == NO_POINTER else offset for offset in table],
            "symbols": records}


def read_file(data, kind):
    if kind not in ("drawing", "part", "symbols"):
        raise ValueError(f"unsupported file kind {kind!r}")
    header_size = SYMBOL_DATA_START if kind == "symbols" else DRAWING_HEADER_SIZE
    if len(data) < header_size or data[0] != 2:
        raise FormatError("missing supported ProPower CAD header (first byte 02)")

    flag = data[0x5D]
    unit = {0x06: "inch", 0x02: "centimetre"}.get(flag) if kind == "drawing" else None
    result = {
        "format": "Professional Power CADD",
        "kind": kind,
        "length": len(data),
        "identity": {
            "number": padded_string(data[1:0x10]),
            "description": padded_string(data[0x10:0x4C]),
            "revision": padded_string(data[0x4C:0x4E]),
        },
        "header_flag_5d": flag,
        "coordinate_unit": unit,
        "header_hex": data[:header_size].hex(),
    }
    if kind == "symbols":
        result.update(read_symbol_library(data))
    else:
        result["entities"] = read_entities(data)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="native .DWG, .PRT or .SYM file")
    parser.add_argument("--kind", choices=("drawing", "part", "symbols"),
                        help="select the native layout when the filename has a custom extension")
    args = parser.parse_args()
    kind = args.kind or {".dwg": "drawing", ".prt": "part", ".sym": "symbols"}.get(
        args.file.suffix.lower()
    )
    if kind is None:
        parser.error("use --kind for a filename without a recognized native extension")
    try:
        result = read_file(args.file.read_bytes(), kind)
    except (OSError, FormatError) as exc:
        parser.exit(1, f"{parser.prog}: {args.file}: {exc}\n")
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
