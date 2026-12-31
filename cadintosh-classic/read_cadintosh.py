#!/usr/bin/env python3
"""Read the CADintosh 6.1.1 Classic files that the test drawings cover."""

import argparse
import json
import math
from pathlib import Path
from struct import Struct

HEADER_TAG = bytes.fromhex("00000010035009")  # the byte at 7 is 00 or 04
LAYER_TABLE_START = 0x27D4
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


def common(data, offset, first):
    """Group, layer, pen and style words; first is the offset of the group word."""
    return {name: word(data, offset + first + 2 * i)
            for i, name in enumerate(("group", "layer", "pen", "style"))}


def colour(data, offset):
    return [word(data, offset + 2 * i) for i in range(3)]


def read_line(data, offset):
    x0, y0, x1, y1, scale = numbers(LINE_VALUES, data, offset + 10)
    return {
        "type": "line", "start": (x0, y0), "end": (x1, y1),
        "group": word(data, offset), "end_symbols": word(data, offset + 2),
        "layer": word(data, offset + 4), "pen": word(data, offset + 6),
        "style": word(data, offset + 8), "scale": scale,
        "rgb": colour(data, offset + 52), "width_mm": word(data, offset + 58) / 100,
    }


def read_arc(data, offset):
    x, y, radius, start, end, scale = numbers(ARC_VALUES, data, offset + 8)
    return {
        "type": "circle" if abs(end - start) == 360 else "arc",
        "center": (x, y), "radius": radius, "start_degrees": start,
        "end_degrees": end, "scale": scale, "rgb": colour(data, offset + 58),
        "width_mm": word(data, offset + 64) / 100, **common(data, offset, 0),
    }


def read_text(data, offset):
    boxed = data[offset + 180] == 0 and LONG.unpack(read_bytes(data, offset + 180, 4))[0] != 0
    if boxed:  # text box: u32 length, text, 4 zeros, u32 style length, TextEdit styles
        length = LONG.unpack(read_bytes(data, offset + 180, 4))[0]
        text = read_bytes(data, offset + 184, length).decode("mac_roman")
        after = offset + 184 + length
        extra = LONG.unpack(read_bytes(data, after + 4, 4))[0]
        end = after + 8 + extra
    else:
        text, after = pascal_text(data, offset + 180)
        extra = LONG.unpack(read_bytes(data, after + 4, 4))[0]
        end = after + 8 + extra
    return {
        "type": "text", "text": text,
        "group": word(data, offset), "layer": word(data, offset + 2),
        "pen": word(data, offset + 4), "catch_point": word(data, offset + 8),
        "frame_flags": read_bytes(data, offset + 10, 1)[0],
        "position": numbers(POINT, data, offset + 12),
        "angle_degrees": numbers(REAL, data, offset + 44)[0],
        "inclination_degrees": numbers(REAL, data, offset + 52)[0],
        "height": numbers(REAL, data, offset + 68)[0],
        "font_id": word(data, offset + 84), "text_box": boxed, "style_bytes": extra,
    }, end


def read_dimension(data, offset):
    label, after = pascal_text(data, offset + 190)
    return {
        "type": "dimension", "label": label,
        "group": word(data, offset), "layer": word(data, offset + 2),
        "pen": word(data, offset + 4),
        "start": numbers(POINT, data, offset + 6),
        "end": numbers(POINT, data, offset + 22),
    }, after


def read_instance(data, offset):
    if word(data, offset + 4) != 0xFFFF:
        raise ValueError(f"unsupported symbol placement at 0x{offset:x}")
    return {
        "type": "symbol", "group": word(data, offset),
        "layer": word(data, offset + 2),
        "position": numbers(POINT, data, offset + 6),
        "angle_degrees": numbers(REAL, data, offset + 22)[0],
        "scale_x": numbers(REAL, data, offset + 30)[0],
        "scale_y": numbers(REAL, data, offset + 112)[0],
        "bounds_corners": numbers(Struct(">8d"), data, offset + 38),
    }


XLINE_KINDS = {0: "polyline", 1: "bezier", 2: "spline", 3: "markers",
               11: "ellipse", 12: "rounded_rectangle"}


def read_xline(data, offset):
    kind = word(data, offset + 10)
    count = word(data, offset + 42)
    points = [numbers(POINT, data, offset + 78 + 16 * i) for i in range(count)]
    result = {"type": XLINE_KINDS.get(kind, f"xline_{kind}"), **common(data, offset, 0),
              "points": points, "rgb": colour(data, offset + 66),
              "width_mm": word(data, offset + 72) / 100}
    if kind == 11:
        result["start_degrees"], result["end_degrees"] = numbers(POINT, data, offset + 18)
    if kind == 12:
        result["corner_radius"] = numbers(REAL, data, offset + 18)[0]
    return result, offset + 78 + 16 * count


HATCH_KINDS = {0xFFFE: "lines", 0: "material", 1: "grey", 2: "pattern"}


def read_hatch(data, offset):
    islands = word(data, offset + 56)
    elements = 1 if islands == 0xFFFF else islands + 2
    result = {"type": "hatch", **common(data, offset, 0),
              "angle_degrees": numbers(REAL, data, offset + 6)[0],
              "distance_or_value": numbers(REAL, data, offset + 14)[0],
              "fill": HATCH_KINDS.get(word(data, offset + 22), "unknown"),
              "bounds": numbers(RECTANGLE, data, offset + 24),
              "contours": []}
    for i in range(elements):
        base = offset + 80 + 34 * i
        result["contours"].append(dict(zip(("center_x", "center_y", "radius_x", "radius_y"),
                                           numbers(RECTANGLE, data, base + 2))))
    return result, offset + 80 + 34 * elements


def read_table_area(data):
    """Return offset of the eight counts and the named area, if any."""
    offset = LAYER_TABLE_START
    names = []
    for _ in range(1024):
        name, offset = pascal_text(data, offset)
        names.append(name)
    if word(data, offset):
        raise ValueError("unsupported inline variable table")
    areas, extra = [], 0
    count = word(data, offset + 2)
    if count == 1:
        name, after = pascal_text(data, offset + 4)
        areas.append({"name": name, "bounds": numbers(RECTANGLE, data, after + 133)})
        extra = after + 133 + RECTANGLE.size - (offset + 4)
    elif count:
        raise ValueError("unsupported named area layout")
    return offset + 4 + 126 + extra, areas, names


def read_symbol_definition(data, offset):
    """62 bytes: bounds, a 20 byte name field, a word, the scale."""
    name, _ = pascal_text(data, offset + 32)
    return {
        "name": name,
        "bounds": numbers(RECTANGLE, data, offset),
        "scale": numbers(REAL, data, offset + 54)[0],
    }, offset + 62


def read_native(data):
    if not data.startswith(HEADER_TAG):
        raise ValueError("unsupported CADintosh version or numeric layout")
    counts_start, named_areas, names = read_table_area(data)
    counts = COUNTS.unpack(read_bytes(data, counts_start, COUNTS.size))
    (n_line, n_arc, n_text, n_dim, n_instance, n_xline, n_definition, n_hatch) = counts
    offset = counts_start + COUNTS.size
    if sum(counts) * 34 > len(data) - offset:
        raise ValueError("entity counts exceed file length")

    entities, symbol_entities = [], []
    for count, size, reader in ((n_line, 64, read_line), (n_arc, 70, read_arc)):
        for _ in range(count):
            item = reader(data, offset)
            (symbol_entities if item["group"] == 0xFFFF else entities).append(item)
            offset += size
    for count, reader in ((n_text, read_text), (n_dim, read_dimension)):
        for _ in range(count):
            item, offset = reader(data, offset)
            entities.append(item)
    for _ in range(n_instance):
        entities.append(read_instance(data, offset))
        offset += 120
    for count, reader in ((n_xline, read_xline), (n_hatch, read_hatch)):
        for _ in range(count):
            item, offset = reader(data, offset)
            entities.append(item)
    definitions = []
    for _ in range(n_definition):
        item, offset = read_symbol_definition(data, offset)
        definitions.append(item)
    if definitions:
        definitions[0]["entities"] = symbol_entities

    if data[offset:] != b"\0" * 4:
        raise ValueError(f"unsupported trailing data at 0x{offset:x}")
    return {
        "format": "CADintosh 6.1.1 Classic native",
        "drawing_number": pascal_text(data, 0x18)[0],
        "drawing_scale_text": pascal_text(data, 0x248)[0],
        "hpgl_bounds": numbers(RECTANGLE, data, 0x8A6),
        "pict_bounds": numbers(RECTANGLE, data, 0x8C6),
        "named_areas": named_areas,
        "symbol_definitions": definitions,
        "entities": entities,
    }


def read_library(data):
    if not data.startswith(b"\x01\x02\x03\xff"):
        raise ValueError("unsupported CADintosh library header")
    directory_name, _ = pascal_text(data, 4)
    offset = LONG.unpack(read_bytes(data, 0x18, LONG.size))[0]
    name, after = pascal_text(data, offset + 32)
    symbol = {"name": name, "bounds": numbers(RECTANGLE, data, offset),
              "scale": numbers(REAL, data, after + 10)[0]}
    offset = after + 18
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
