#!/usr/bin/env python3
"""Read the observed JustCad 4.00 JCD, JCA, JCH and JCM records as JSON."""

import argparse
import json
import math
import struct
from pathlib import Path

NATIVE_UNITS_PER_INCH = 12
STYLES = ("solid", "dash", "dot", "dash-dot", "dash-dot-dot")
PENS = {0xFF0000: 1, 0x00FF00: 2, 0xFFFF00: 3, 0x0000FF: 4,
        0xFF00FF: 5, 0x0080FF: 6, 0x00FFFF: 7, 0xFFFFFF: 8}


class Records:
    def __init__(self, data):
        self.data = data
        self.offset = 0

    def take(self, size):
        end = self.offset + size
        if end > len(self.data):
            raise ValueError(f"Truncated field at byte {self.offset} (need {size} bytes).")
        field = self.data[self.offset:end]
        self.offset = end
        return field

    def string(self):
        size, = struct.unpack("<H", self.take(2))
        return self.take(size).decode("cp1252", errors="replace")

    def __bool__(self):
        return self.offset < len(self.data)


def properties(color, style):
    result = {
        "color_rgb": f"#{color & 255:02x}{color >> 8 & 255:02x}{color >> 16 & 255:02x}",
        "colorref": color,
        "style_code": style,
    }
    if style < len(STYLES):
        result["style"] = STYLES[style]
    if color in PENS:
        result["pen"] = PENS[color]
    return result


def length(value):
    if not math.isfinite(value):
        raise ValueError("Non-finite drawing coordinate or length.")
    return value / NATIVE_UNITS_PER_INCH


def xy(numbers, index):
    return [length(numbers[index]), -length(numbers[index + 1])]


def geometry(kind, values, label, font, *, radius_slot=12):
    if kind == 1:
        return {"type": "line", "start": xy(values, 0), "end": xy(values, 2)}
    if kind == 2:
        return {"type": "circle", "center": xy(values, 0), "radius": length(values[radius_slot])}
    if kind == 3:
        return {
            "type": "arc", "center": xy(values, 0), "radius": length(values[radius_slot]),
            "start": xy(values, 2), "end": xy(values, 4), "midpoint": xy(values, 6),
        }
    if kind == 4:
        return {
            "type": "ellipse", "major_axis_end": xy(values, 0),
            "center": xy(values, 2), "axis_ratio": values[4],
        }
    if kind == 5:
        return {"type": "point", "point": xy(values, 0)}
    if kind == 6:
        return {
            "type": "text", "insertion": xy(values, 0), "height": length(values[2]),
            "text": label, "font": font,
        }
    if kind == 7:
        return {
            "type": "linear_dimension", "first_point": xy(values, 0),
            "second_point": xy(values, 2), "dimension_line": [xy(values, 6), xy(values, 4)],
            "text": label, "font": font,
        }
    if kind == 8:
        return {
            "type": "radial_dimension", "center": xy(values, 0), "shoulder": xy(values, 2),
            "arrow_tip": xy(values, 6), "text": label, "font": font,
        }
    if kind == 9:
        return {
            "type": "leader", "arrow_tip": xy(values, 0), "shoulder": xy(values, 2),
            "shoulder_end": xy(values, 4), "text": label, "font": font,
        }
    if kind == 10:
        return {
            "type": "angular_dimension", "vertex": xy(values, 0),
            "first_ray_point": xy(values, 2), "second_ray_point": xy(values, 4),
            "dimension_radius": length(values[12]), "text": label, "font": font,
        }
    if kind == 25:
        return {
            "type": "layer_name", "named_layer": values[0] - 2,
            "stored_slot": values[0], "name": label,
        }
    return {"type": "unknown", "string_1": label, "string_2": font}


def drawing(records, associate):
    result = {"entities": []}
    if not associate:
        header = records.take(86)
        text_height, arrow_size, arrow_style, justification, tolerance = struct.unpack_from(
            "<5f", header,
        )
        underlined, = struct.unpack_from("<f", header, 24)
        color, layer, style = struct.unpack_from("<I2H", header, 76)
        result["settings"] = {
            **properties(color, style),
            "text_height": length(text_height),
            "dimension_arrow_size": length(arrow_size),
            "dimension_arrow_style_code": arrow_style,
            "text_justification_code": justification,
            "dimension_tolerance_inches": tolerance,
            "underlined": bool(underlined),
            "working_layer": layer,
            "numeric_display_code": records.string(),
            "font": records.string(),
            "raw_header": header.hex(),
        }

    while records:
        offset = records.offset
        prefix = records.take(86)
        values = struct.unpack_from("<19f", prefix)
        color, layer, style, kind = struct.unpack_from("<I3H", prefix, 76)
        label, font = records.string(), records.string()
        entity = geometry(kind - 10 if associate else kind, values, label, font)
        if entity["type"] == "text":
            entity["angle_degrees"], = struct.unpack_from("<d", prefix, 52)
        if entity["type"] in ("arc", "angular_dimension"):
            start_angle, end_angle = struct.unpack_from("<2d", prefix, 52)
            entity["start_angle_degrees"] = math.degrees(start_angle)
            entity["end_angle_degrees"] = math.degrees(end_angle)
        result["entities"].append({
            "offset": offset, "type_code": kind, "layer": layer,
            **properties(color, style), **entity,
            "raw_numeric": prefix[:76].hex(),
        })
    return result


def hatch(records):
    entries = []
    while records:
        offset = records.offset
        prefix = records.take(68)
        values = struct.unpack_from("<15f", prefix)
        color, style, kind = struct.unpack_from("<I2H", prefix, 60)
        name = records.string()
        arc = {}
        if kind == 3:
            start_angle, end_angle = struct.unpack_from("<2d", prefix, 44)
            arc = {"start_angle_degrees": math.degrees(start_angle),
                   "end_angle_degrees": math.degrees(end_angle)}
        entries.append({
            "offset": offset, "type_code": kind, "name": name, **properties(color, style),
            **geometry(kind if kind in (1, 2, 3) else 0, values, "", "", radius_slot=10), **arc,
            "tile_width": length(values[8]),
            "tile_height": length(values[9]), "raw_numeric": prefix[:60].hex(),
        })
    return {"entries": entries}


def multiple_lines(records):
    entries = []
    while records:
        offset = records.offset
        prefix = records.take(26)
        distance, = struct.unpack_from("<f", prefix)
        color, style = struct.unpack_from("<IH", prefix, 20)
        entries.append({
            "offset": offset, "name": records.string(), **properties(color, style),
            "signed_offset_inches": length(distance), "raw_numeric": prefix[:20].hex(),
        })
    return {"entries": entries}


def read_justcad(data, file_format):
    """Read a byte string given an explicit extension, with or without its dot."""
    file_format = file_format.lower().removeprefix(".")
    records = Records(data)
    if file_format in ("jcd", "jca"):
        contents = drawing(records, associate=file_format == "jca")
    elif file_format == "jch":
        contents = hatch(records)
    elif file_format == "jcm":
        contents = multiple_lines(records)
    else:
        raise ValueError(f"Unsupported format {file_format!r}.")
    return {"format": file_format, "units": "inches", **contents}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--format", choices=("jcd", "jca", "jch", "jcm"))
    args = parser.parse_args()
    try:
        result = read_justcad(args.file.read_bytes(), args.format or args.file.suffix)
        print(json.dumps(result, indent=2, allow_nan=False))
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
