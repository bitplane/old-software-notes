#!/usr/bin/env python3
"""Inspect the verified default-layer CADintosh 6.1.1 Classic file layout."""

import argparse
import json
import math
from pathlib import Path
from struct import Struct

HEADER_TAG = bytes.fromhex("0000001003500904")
LAYER_TABLE_START = 0x27D4
DEFAULT_LAYERS = b"".join(b"\x0aLayer_%04d" % index for index in range(1024))
COUNTS_START = 0x5456
COUNTS = Struct(">8I")
WORD = Struct(">H")
LONG = Struct(">I")
REAL = Struct(">d")
POINT = Struct(">2d")
RECTANGLE = Struct(">4d")
LINE_VALUES = Struct(">5d")
ARC_VALUES = Struct(">6d")


def read_bytes(data, offset, length):
    result = data[offset:offset + length]
    if len(result) != length:
        raise ValueError(f"truncated field at 0x{offset:x}")
    return result


def pascal_text(data, offset):
    length = read_bytes(data, offset, 1)[0]
    text = read_bytes(data, offset + 1, length).decode("mac_roman")
    return text, offset + 1 + length


def numbers(layout, data, offset):
    values = layout.unpack(read_bytes(data, offset, layout.size))
    if not all(math.isfinite(value) for value in values):
        raise ValueError(f"nonfinite coordinate at 0x{offset:x}")
    return values


def word(data, offset):
    return WORD.unpack(read_bytes(data, offset, WORD.size))[0]


def read_line(data, offset):
    x0, y0, x1, y1, scale = numbers(LINE_VALUES, data, offset + 10)
    return {
        "type": "line", "start": (x0, y0), "end": (x1, y1),
        "layer": word(data, offset + 4), "pen": word(data, offset + 6),
        "style": word(data, offset + 8), "scale": scale,
    }


def read_arc(data, offset):
    x, y, radius, start, end, scale = numbers(ARC_VALUES, data, offset + 8)
    return {
        "type": "circle" if abs(end - start) == 360 else "arc",
        "center": (x, y), "radius": radius, "start_degrees": start,
        "end_degrees": end, "layer": word(data, offset + 2),
        "pen": word(data, offset + 4), "style": word(data, offset + 6),
        "scale": scale,
    }


def read_named_areas(data):
    layer_end = LAYER_TABLE_START + len(DEFAULT_LAYERS)
    if word(data, layer_end):
        raise ValueError("unsupported inline variable table")

    count = word(data, layer_end + 2)
    if count == 0:
        return [], COUNTS_START
    if count != 1 or word(data, 8) != 187:
        raise ValueError("unsupported named area layout")

    name, offset = pascal_text(data, layer_end + 4)
    bounds = numbers(RECTANGLE, data, offset + 133)
    record_size = offset + 133 + RECTANGLE.size - (layer_end + 4)
    return [{"name": name, "bounds": bounds}], COUNTS_START + record_size


def read_symbol_definition(data, offset):
    name, after_name = pascal_text(data, offset + 32)
    definition = {
        "name": name,
        "bounds": numbers(RECTANGLE, data, offset),
        "scale": numbers(REAL, data, after_name + 10)[0],
    }
    return definition, after_name + 18


def read_native(data):
    if not data.startswith(HEADER_TAG):
        raise ValueError("unsupported CADintosh version or numeric layout")
    if read_bytes(data, LAYER_TABLE_START, len(DEFAULT_LAYERS)) != DEFAULT_LAYERS:
        raise ValueError("unsupported settings layout or renamed layers")

    named_areas, counts_start = read_named_areas(data)
    counts = COUNTS.unpack(read_bytes(data, counts_start, COUNTS.size))
    (line_count, arc_count, text_count, dimension_count, instance_count,
     unknown_a, definition_count, unknown_b) = counts
    if unknown_a or unknown_b or instance_count != definition_count or instance_count > 1:
        raise ValueError("unsupported entity table")
    offset = counts_start + COUNTS.size
    minimum = (
        64 * line_count + 70 * arc_count + 189 * text_count
        + 191 * dimension_count + 171 * definition_count
    )
    if len(data) - offset < minimum + 4:
        raise ValueError("entity counts exceed file length")

    entities = []
    contents = []
    for _ in range(line_count):
        target = contents if definition_count and word(data, offset) == 0xFFFF else entities
        target.append(read_line(data, offset))
        offset += 64

    for _ in range(arc_count):
        target = contents if definition_count and word(data, offset) == 0xFFFF else entities
        target.append(read_arc(data, offset))
        offset += 70

    for _ in range(text_count):
        text, following = pascal_text(data, offset + 180)
        entities.append({
            "type": "text", "text": text,
            "position": numbers(POINT, data, offset + 12),
            "height": numbers(REAL, data, offset + 68)[0],
            "layer": word(data, offset + 2),
        })
        offset = following + 8

    for _ in range(dimension_count):
        label, following = pascal_text(data, offset + 190)
        entities.append({
            "type": "dimension", "label": label,
            "start": numbers(POINT, data, offset + 6),
            "end": numbers(POINT, data, offset + 22),
            "label_box_first_corner": numbers(POINT, data, offset + 62),
        })
        offset = following

    symbols = []
    if instance_count:
        if word(data, offset + 4) != 0xFFFF:
            raise ValueError("unsupported symbol placement")
        definition, following = read_symbol_definition(data, offset + 120)
        definition["entities"] = contents
        symbols.append(definition)
        entities.append({
            "type": "symbol", "name": definition["name"],
            "layer": word(data, offset + 2),
            "bounds_corners": numbers(Struct(">8d"), data, offset + 38),
        })
        offset = following

    if data[offset:] != b"\0" * 4:
        raise ValueError(f"unsupported trailing data at 0x{offset:x}")
    return {
        "format": "CADintosh 6.1.1 Classic native",
        "drawing_number": pascal_text(data, 0x18)[0],
        "drawing_scale_text": pascal_text(data, 0x248)[0],
        "hpgl_bounds": numbers(RECTANGLE, data, 0x8A6),
        "pict_bounds": numbers(RECTANGLE, data, 0x8C6),
        "named_areas": named_areas,
        "symbol_definitions": symbols,
        "entities": entities,
    }


def read_library(data):
    if not data.startswith(b"\x01\x02\x03\xff"):
        raise ValueError("unsupported CADintosh library header")
    directory_name, _ = pascal_text(data, 4)
    offset = LONG.unpack(read_bytes(data, 0x18, LONG.size))[0]
    symbol, offset = read_symbol_definition(data, offset)
    if symbol["name"] != directory_name or read_bytes(data, offset, 4) != b"\xff\xff\0\x01":
        raise ValueError("unsupported library directory or line count")
    line = read_line(data, offset + 4)
    offset += 68
    if word(data, offset) != 1:
        raise ValueError("unsupported library arc count")
    arc = read_arc(data, offset + 2)
    if data[offset + 72:] != b"\0" * 8:
        raise ValueError("unsupported library trailer or additional symbols")
    symbol["entities"] = [line, arc]
    return {"format": "CADintosh symbol library", "symbols": [symbol]}


def read_variables(data):
    count = word(data, 0)
    offset = 2
    entries = []
    for _ in range(count):
        definition, offset = pascal_text(data, offset)
        entries.append(definition)
    if offset != len(data):
        raise ValueError("unsupported data after variables")
    return {"format": "CADintosh variables", "definitions": entries}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    kind = parser.add_mutually_exclusive_group()
    kind.add_argument("--variables", action="store_true",
                      help="read a separate CADintosh variable list")
    kind.add_argument("--library", action="store_true",
                      help="read the verified CADintosh symbol library layout")
    args = parser.parse_args()
    try:
        data = args.file.read_bytes()
        if args.variables:
            result = read_variables(data)
        elif args.library:
            result = read_library(data)
        else:
            result = read_native(data)
    except (OSError, ValueError) as error:
        parser.exit(2, f"{args.file}: {error}\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
