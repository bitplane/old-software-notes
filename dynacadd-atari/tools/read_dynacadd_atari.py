#!/usr/bin/env python3
"""Read the measured subset of Atari ST DynaCADD 2.04.06 files (.DPT, .PRT) and simple DEF 3.0 exports.
Adapted from the reader written for the Amiga 2.04.04 version. Differences: the header is DYNACADD2.0, the
first record is at 35, and every record has 8 more bytes (memory left-overs) after its type (and count) word."""
import argparse
import json
import math
from pathlib import Path
import struct

# (entity, coordinates per point or scalar, number of points or scalars)
FIXED_NATIVE = {
    1: ("2D_Point", 2, 1),
    2: ("2D_Line", 2, 2),
    3: ("2D_Circle", 1, 7),
    4: ("2D_Arc", 1, 7),
    6: ("2D_Ellipse", 1, 7),
    7: ("2D_EllArc", 1, 7),
    11: ("2D_Solid", 2, 4),
    0x66: ("3D_Line", 3, 2),
    0x67: ("3D_Circle", 1, 11),  # same layout as the 3D arc
    0x68: ("3D_Arc", 1, 11),  # centre x y z, radius 1, radius 2, 0, start, end, three rotation angles
    0x6F: ("3D_Face", 3, 4),
}
VARIABLE_NATIVE = {8: "2D_Text", 9: "2D_Bspline", 10: "2D_Bezier"}
DEF_AXES = {
    "2D_Point": 2,
    "2D_Line": 2,
    "2D_Circle": 1,
    "2D_Arc": 1,
    "2D_Ellipse": 1,
    "2D_EllArc": 1,
    "2D_Ell_Arc": 1,  # the name DEF writes for an elliptical arc
    "2D_Solid": 2,
    "2D_Bspline": 2,
    "2D_Bezier": 2,
    "3D_Line": 3,
    "3D_Face": 3,
}


def partition(values, axes):
    if axes == 1:
        return values
    if len(values) % axes:
        raise ValueError("Incomplete coordinate")
    return [values[i : i + axes] for i in range(0, len(values), axes)]


def doubles(data, offset, count):
    if offset + count * 8 > len(data):
        raise ValueError(f"Truncated coordinates at {offset:#x}")
    values = struct.unpack_from(f">{count}d", data, offset)
    if not all(math.isfinite(value) for value in values):
        raise ValueError(f"Non-finite coordinate at {offset:#x}")
    return values


def read_native(data):
    """Read a DPT, PRT or FIG stream in the tested 8-byte-float Atari layout."""
    if len(data) < 37 or data[:11] != b"DYNACADD2.0":
        raise ValueError("Expected a DYNACADD2.0 entity stream")

    entities = []
    offset = 35
    while offset + 2 <= len(data):
        code = int.from_bytes(data[offset : offset + 2], "big")
        if code == 0xFFFF:
            if offset + 2 != len(data):
                raise ValueError(f"Unexpected bytes after terminator at {offset:#x}")
            return entities

        if code in FIXED_NATIVE:
            name, axes, count = FIXED_NATIVE[code]
            prefix_size = 22
            tag_offset = 10
        elif code in VARIABLE_NATIVE:
            name = VARIABLE_NATIVE[code]
            size = int.from_bytes(data[offset + 2 : offset + 4], "big")
            axes, count = (1, 15) if code == 8 else (2, size)
            prefix_size = 24 if code == 8 else 26
            tag_offset = 12
        else:
            raise ValueError(f"Unsupported entity {code:#x} at {offset:#x}")

        attributes = offset + tag_offset + 1
        first_value = offset + prefix_size
        if first_value > len(data) or data[offset + tag_offset] != code:
            raise ValueError(f"Malformed {name} prefix at {offset:#x}")
        if code in (9, 10) and int.from_bytes(data[first_value - 2 : first_value], "big") != count:
            raise ValueError(f"Inconsistent curve count at {offset:#x}")

        if code == 8:
            count = 6  # anchor x, y, character width, height, rotation, slant
        values = doubles(data, first_value, axes * count)
        entity = {
            "offset": offset,
            "entity": name,
            "layer": data[attributes],
            "color": data[attributes + 1],
            "style": data[attributes + 2],
            "weight": data[attributes + 3],
            "group": int.from_bytes(data[attributes + 9 : attributes + 11], "big"),  # the two bytes before it are left-overs
            "values": partition(values, axes),
        }
        next_record = first_value + axes * count * 8
        if code == 0x66:
            next_record += 128
        elif code in (0x67, 0x68):
            next_record += 224  # view projections, not studied
        elif code == 8:
            # +48: 12 zero bytes, +60: 10-byte font name, +70: 4 box corners, +134: length, text, one byte per character
            entity["font"] = data[first_value + 60 : first_value + 70].split(b"\x00", 1)[0].decode("latin-1")
            entity["box"] = partition(doubles(data, first_value + 70, 8), 2)
            text_at = first_value + 136
            text = data[text_at : text_at + size]
            if size < 2 or len(text) != size or text[-1] != 0 or int.from_bytes(data[text_at - 2 : text_at], "big") != size:
                raise ValueError(f"Invalid text length at {offset:#x}")
            entity["text"] = text[:-1].decode("latin-1")
            next_record = text_at + 2 * size
        elif code in (9, 10):
            entity["values"].pop()  # The last pair did not export as a control point.
        if next_record > len(data):
            raise ValueError(f"Truncated {name} record at {offset:#x}")
        entities.append(entity)
        offset = next_record

    raise ValueError("Missing terminator")


def read_dwg(data):
    """The few settings found so far in a SHEET.DWG (21262 bytes)."""
    if len(data) != 21262 or data[:2] != b"\x00\xc8":
        raise ValueError("Expected a 21262-byte DynaCADD 2.04 Atari SHEET.DWG")
    per_inch = doubles(data, 0xA2A, 1)[0]
    return {
        "units_per_inch": per_inch,  # 1 inches, 2.54 cm, 25.4 mm
        "layer_0_name": data[0x35A4 : data.index(b"\x00", 0x35A4)].decode("latin-1"),
        "layers_off": [n for n in range(12) if data[0x48A4 + n] == 0],  # checked with layer 5 only
    }


def read_def(data):
    """Extract measured geometry blocks from the version 3.0 writer."""
    lines = [line.strip() for line in data.decode("latin-1").splitlines()]
    fields = [line for line in lines if line and not line.startswith("***")]
    if fields[:2] != ["Version", "300"] or fields[-1] != "EOF":
        raise ValueError("Expected a complete DEF 3.0 file")

    result = {"version": 300, "entities": []}
    if "Units" in fields:
        result["units_code"] = int(fields[fields.index("Units") + 1])
    first = lines.index("*** Single 2D entities") + 1
    fields = [line for line in lines[first:] if line and not line.startswith("***")]
    index = 0
    group = 0
    attrs = {"layer": 0, "color": 1, "style": 0, "weight": 0}
    while index < len(fields):
        name = fields[index]
        index += 1
        if name.lower() in attrs:
            attrs[name.lower()] = int(fields[index])
            index += 1
        elif name == "Group":
            group += 1
        elif name == "Groupend":
            group = 0
        elif name in DEF_AXES or name == "2D_Text":
            end = fields.index("End", index)
            block = fields[index:end]
            entity = {"entity": name, **attrs, "in_group": bool(group)}
            if name == "2D_Text":
                if len(block) < 10:
                    raise ValueError("Incomplete 2D text")
                entity["values"] = [float(value) for value in block[:8]]
                entity["font"] = block[8]
                entity["text"] = "\n".join(block[9:])
            else:
                entity["values"] = partition([float(value) for value in block], DEF_AXES[name])
            result["entities"].append(entity)
            index = end + 1
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("drawing", type=Path, help="A .PRT, .DPT, .FIG, .DEF or SHEET.DWG file")
    args = parser.parse_args()
    try:
        data = args.drawing.read_bytes()
        if args.drawing.suffix.lower() == ".dwg":
            result = read_dwg(data)
        elif args.drawing.suffix.lower() == ".def":
            result = read_def(data)
        else:
            result = {"units": "inch", "entities": read_native(data)}
        print(json.dumps(result, indent=2, allow_nan=False))
    except (IndexError, OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
