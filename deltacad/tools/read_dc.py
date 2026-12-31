#!/usr/bin/env python3
"""Read the DeltaCad 2.4 drawing records seen in the accompanying fixtures."""

import argparse
import json
import math
import struct
from pathlib import Path

MAGIC = b"MCB\x02\x04"
LAYER_COUNT_OFFSET = 241
FONT_COUNT_OFFSET = 345
LAYER_SIZE = 17
FONT_SIZE = 64
OBJECT = struct.Struct("<6B5i")
GROUP_DEFINITION = struct.Struct("<BI32s")
GROUP_INSTANCE = struct.Struct("<Iiidii")
DIMENSIONS = (
    "horizontal_dimension",
    "vertical_dimension",
    "angled_dimension",
    "oblique_dimension",
    "leader",
    "diameter_dimension",
    "radius_dimension",
    "angle_dimension",
)
UNITS = 10_000


class FormatError(ValueError):
    pass


def read_struct(fmt, data, offset):
    if offset + fmt.size > len(data):
        raise FormatError(f"truncated record at 0x{offset:x}")
    return fmt.unpack_from(data, offset)


def unpack(fmt, data, offset):
    return read_struct(struct.Struct(fmt), data, offset)


def pair(x, y):
    return [x / UNITS, y / UNITS]


def read_name(field):
    return field.split(b"\0", 1)[0].decode("cp1252", errors="replace")


def points(data, offset, count):
    if count > (len(data) - offset) // 8:
        raise FormatError(f"truncated point array at 0x{offset:x}")
    items = struct.iter_unpack("<ii", data[offset : offset + count * 8])
    return [pair(x, y) for x, y in items], offset + count * 8


def read_dimension(data, offset, variant):
    first, second, label = points(data, offset + 16, 3)[0]
    angle1, angle2 = unpack("<ii", data, offset + 44)
    geometry = {"kind": DIMENSIONS[variant], "label_position": label}
    if variant < 4:
        geometry.update(
            extension_points=[first, second],
            dimension_angle_degrees=angle1 / UNITS,
            extension_angle_degrees=angle2 / UNITS,
        )
    elif variant == 4:
        geometry.update(arrowhead=first, elbow=second)
    elif variant == 5:
        geometry["endpoints"] = [first, second]
    elif variant == 6:
        geometry.update(center=first, edge=second)
    else:
        geometry.update(
            center=first,
            arc_end=second,
            start_angle_degrees=angle1 / UNITS,
            end_angle_degrees=angle2 / UNITS,
        )
    return geometry


def read_geometry(data, offset, kind, pattern, subtype, left, top, right, bottom):
    if kind == 0:
        return {"kind": "point", "point": pair(left, top)}, offset

    if kind == 1:
        # Low two bits: 0 horizontal, 1 vertical, 2 rising, 3 falling. Bits 2-5 are a
        # slope hint. 0x80 and 0x40 put an arrowhead on the first and second endpoint.
        if subtype & 3 == 3:
            endpoints = [pair(left, top), pair(right, bottom)]
        else:
            endpoints = [pair(left, bottom), pair(right, top)]
        line = {"kind": "line", "endpoints": endpoints}
        arrows = [end for bit, end in zip((0x80, 0x40), endpoints) if subtype & bit]
        if arrows:
            line["arrowheads"] = arrows
        return line, offset

    if kind == 2:
        radii = pair((right - left) / 2, (top - bottom) / 2)
        center = pair((left + right) / 2, (bottom + top) / 2)
        return {"kind": "ellipse", "center": center, "radii": radii}, offset

    if kind == 3:
        corners = [pair(left, bottom), pair(right, top)]
        return {"kind": "rectangle", "opposite_corners": corners}, offset

    if kind == 4 or (kind == 5 and pattern < len(DIMENSIONS) and subtype in (0, 1)):
        (length,) = unpack("<I", data, offset)
        fixed_size = 44 if kind == 4 else 52
        start = offset + fixed_size
        end = start + length
        if not length or end > len(data) or data[end - 1] != 0:
            raise FormatError(f"invalid text length at 0x{offset:x}")
        (line_count,) = unpack("<I", data, offset + 12)
        label = data[start : end - 1].decode("cp1252", errors="replace")
        if kind == 4:
            coords, _ = points(data, offset + 16, 1)
            (width,) = unpack("<i", data, offset + 8)
            char_gap, line_gap, angle, size, flags = unpack("<iiiiI", data, offset + 24)
            # A NUL inside the string is a wrap made by the program; "\n" was typed.
            (font,) = unpack("<I", data, offset + 4)
            obj = {
                "kind": "text",
                "font": font,
                "insertion": coords[0],
                "lines": label.replace("\0", "\n").split("\n"),
                "line_count": line_count,
                "width": width / UNITS,
                "size_points": size / 1000,
                "angle_degrees": angle / 10,
                "character_spacing": char_gap / UNITS,
                "line_spacing": line_gap / UNITS,
                "flags": flags,
            }
            label = label.replace("\0", " ")
        else:
            (font,) = unpack("<I", data, offset + 4)
            obj = {**read_dimension(data, offset, pattern), "font": font}
            label = label.split("\0", 1)[0]
        return {**obj, "text": label}, end

    if kind == 9 and subtype & 3 in (0, 1, 2):
        cx, cy, sx, sy, ex, ey, rx, ry, _, sweep = unpack("<9id", data, offset)
        return {
            "kind": "arc",
            "center": pair(cx, cy),
            "start": pair(sx, sy),
            "end": pair(ex, ey),
            "radii": pair(rx, ry),
            "sweep_degrees": sweep,
            # Geometry is always counterclockwise from start to end; subtype 2 says
            # the arc was entered clockwise, so the first pick is the stored end.
            "drawn_clockwise": subtype & 3 == 2,
        }, offset + 44

    if kind == 10 and subtype == 0:
        minor, major, _, sine, cosine = unpack("<3i2d", data, offset)
        return {
            "kind": "ellipse",
            "center": pair((left + right) / 2, (bottom + top) / 2),
            "radii": pair(major, minor),
            "rotation_degrees": math.degrees(math.atan2(sine, cosine)),
        }, offset + 28

    if kind == 11 and subtype & 3 in (0, 1, 2):
        cx, cy, sx, sy, ex, ey, major, minor, _, cosine, sine, sweep = unpack(
            "<9i3d", data, offset
        )
        return {
            "kind": "elliptical_arc",
            "center": pair(cx, cy),
            "start": pair(sx, sy),
            "end": pair(ex, ey),
            "radii": pair(major, minor),
            "rotation_degrees": math.degrees(math.atan2(sine, cosine)),
            "sweep_degrees": sweep,
            "drawn_clockwise": subtype & 3 == 2,
        }, offset + 60

    if kind == 12:
        (count,) = unpack("<I", data, offset)
        vertices, end = points(data, offset + 4, count)
        return {"kind": "polygon", "vertices": vertices}, end

    if kind == 14:
        (count,) = unpack("<I", data, offset)
        control, end = points(data, offset + 4, 1 + 3 * count)
        segments = [control[index : index + 4] for index in range(0, len(control) - 1, 3)]
        return {"kind": "spline", "cubic_segments": segments}, end

    if kind == 16:
        group_id, x, y, scale, angle, flags = read_struct(GROUP_INSTANCE, data, offset)
        return {
            "kind": "group",
            "group_id": group_id,
            "insertion": pair(x, y),
            "scale": scale,
            "rotation_degrees": angle / UNITS,
            "transform_flags": flags,
        }, offset + GROUP_INSTANCE.size

    raise FormatError(f"unsupported object {kind}, subtype {subtype}, at 0x{offset - OBJECT.size:x}")


def read_settings(data):
    """Drawing settings kept in the fixed header."""
    x, y, view_scale = unpack("<iid", data, 13)
    doubles = unpack("<17d", data, 29)
    names = (
        "thickness_thin", "thickness_normal", "thickness_thick",
        "phantom_dash", "phantom_gap", "center_dash", "center_gap",
        "hidden_dash", "hidden_gap", "cutting_dash", "cutting_gap",
        "stitch_dash", "stitch_gap", "break_gap", "break_width",
        "variable_min", "variable_max",
    )
    gaps = unpack("<5i", data, 181)
    return {
        "drawing_scale": unpack("<d", data, 5)[0],
        "initial_view": {"center": pair(x, y), "scale": view_scale},
        # The thin thickness is stored negative when "Actual Thickness" is chosen.
        **dict(zip(names, doubles)),
        "arrow_length": unpack("<i", data, 165)[0] / UNITS,
        "arrow_ratio": unpack("<d", data, 173)[0],
        **{
            name: value / UNITS
            for name, value in zip(
                ("extension_gap", "extension_extra", "text_gap",
                 "horizontal_leader", "short_arrow"),
                gaps,
            )
        },
        "scale_with_view": bool(unpack("<i", data, 201)[0]),
        "current_layer": unpack("<i", data, 205)[0],
        "layers_on": unpack("<I", data, 209)[0],
    }


def read_dc(data, *, counted_objects=False):
    if not data.startswith(MAGIC):
        raise FormatError("expected a DeltaCad 2.4 drawing")
    (layer_count,) = unpack("<I", data, LAYER_COUNT_OFFSET)
    if not 1 <= layer_count <= 256:
        raise FormatError(f"invalid layer count {layer_count}")
    layers = {}
    start = LAYER_COUNT_OFFSET + 4
    for index in range(layer_count):
        number, name = unpack("<B16s", data, start + index * LAYER_SIZE)
        layers[number] = read_name(name)

    font_count_offset = FONT_COUNT_OFFSET + LAYER_SIZE * (layer_count - 1)
    (font_count,) = unpack("<I", data, font_count_offset)
    start = font_count_offset + 4
    offset = start + font_count * FONT_SIZE
    if offset > len(data):
        raise FormatError("truncated font table")
    fonts = []
    weights = []
    for index in range(font_count):
        font_start = start + index * FONT_SIZE
        fonts.append(read_name(data[font_start + 32 : font_start + FONT_SIZE]))
        weights.append(unpack("<i", data, font_start + 16)[0])

    expected_count = None
    if counted_objects:
        (expected_count,) = unpack("<I", data, offset)
        offset += 4
    objects = []
    groups = {}
    members = objects
    references = set()
    record_count = 0
    while offset < len(data):
        record_count += 1
        if data[offset] == 15:
            _, group_id, name = read_struct(GROUP_DEFINITION, data, offset)
            if group_id in groups:
                raise FormatError(f"duplicate group definition {group_id} at 0x{offset:x}")
            members = []
            groups[group_id] = {"name": read_name(name), "objects": members}
            offset += GROUP_DEFINITION.size
            continue
        kind, pattern, weight, subtype, color, layer, width, left, top, right, bottom = (
            read_struct(OBJECT, data, offset)
        )
        obj, offset = read_geometry(
            data, offset + OBJECT.size, kind, pattern, subtype, left, top, right, bottom
        )
        if kind == 16:
            references.add(obj["group_id"])
        record = {
            **obj,
            "layer": layers.get(layer, layer),
            "color": color,
            "line_pattern": pattern,
            "line_weight": weight,
            "bounds": [*pair(left, bottom), *pair(right, top)],
            "stored_width": width / UNITS,
        }
        if kind in (4, 5):
            del record["line_pattern"], record["line_weight"]
        if kind == 5 and weight == 2:
            record["text_parallel"] = True
        members.append(record)
    if expected_count is not None and record_count != expected_count:
        raise FormatError(f"expected {expected_count} records, read {record_count}")
    missing = references.difference(groups)
    if missing:
        raise FormatError(f"missing group definitions {sorted(missing)}")
    result = {
        "settings": read_settings(data),
        "layers": layers,
        "fonts": fonts,
        "font_weights": weights,
        "objects": objects,
    }
    if groups:
        result["groups"] = groups
    return result


def read_sym(data):
    if not data.startswith(b"Sym"):
        raise FormatError("expected a DeltaCad symbol library")
    (count,) = unpack("<I", data, 3)
    if count > (len(data) - 7) // 8:
        raise FormatError("invalid symbol directory count")
    entries = []
    offset = 7
    for _ in range(count):
        size, payload = unpack("<II", data, offset)
        end = offset + 8 + size
        label = data[offset + 8 : end]
        if (
            end > len(data)
            or not label.endswith(b"\0")
            or b"\0" in label[:-1]
            or b"\t" not in label
        ):
            raise FormatError(f"invalid symbol directory label at 0x{offset:x}")
        section, name = read_name(label).split("\t", 1)
        entries.append((section, name, payload))
        offset = end

    end = offset
    for payload in sorted(entry[2] for entry in entries):
        if payload < end:
            raise FormatError(f"overlapping symbol payload at 0x{payload:x}")
        (length,) = unpack("<I", data, payload)
        end = payload + 4 + length
        if end > len(data) or length < 24:
            raise FormatError(f"invalid symbol payload length at 0x{payload:x}")

    symbols = []
    for section, name, payload in entries:
        (length,) = unpack("<I", data, payload)
        drawing = read_dc(data[payload + 28 : payload + 4 + length], counted_objects=True)
        symbols.append({"section": section, "name": name, "drawing": drawing})
    if count == 1:
        return symbols[0]["drawing"]
    return {"symbols": symbols}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("drawing", type=Path)
    args = parser.parse_args()
    try:
        data = args.drawing.read_bytes()
        result = read_sym(data) if data.startswith(b"Sym") else read_dc(data)
    except (OSError, FormatError) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
