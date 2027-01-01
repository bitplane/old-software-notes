#!/usr/bin/env python3
"""Read EasyCab Pro 5.0 cabinets, projects, panel presets and companion exports."""

import argparse
import base64
import csv
import io
import json
import math
import re
import struct
import sys
import xml.etree.ElementTree as ET
import zlib
from decimal import Decimal, InvalidOperation
from pathlib import Path, PureWindowsPath


CABINET_PARTS = (
    "top", "bottom", "left_side", "right_side", "back", "front", "nailers",
    "toekick", "face_frame", "mullions", "mid_rails", "shelves", "partitions",
    "partition_rails", "drawers", "drawer_faces", "raised_panels", "door_panels",
    "door_mullions", "carcass_rails", "drawer_mullions", "drawer_dividers",
    "left_side_raised", "right_side_raised", "back_raised",
)


# Text slots 0-92, in the order of the program's Dims.dat (all 93 checked with fine/Base/ParamsAll.ecf).
PARAMETERS = (
    'Cabinet Height', 'Cabinet Width', 'Cabinet Depth', 'Toekick Height',
    'Toekick Depth', 'Stile Width Right', 'Stile Width Left', 'Rail Width Top',
    'Rail Width Bottom', 'Blind Corner Depth', 'Adj. Shelve Width Trim', 'Adj. Shelve Length Trim',
    'Rail Width Mid', 'Mullion Width', 'Drawer Height 1A', 'Drawer Height 2A',
    'Drawer Height 3A', 'Drawer Height 4A', 'Drawer Height 1B', 'Drawer Height 2B',
    'Drawer Height 3B', 'Drawer Height 4B', 'Drawer Height 1C', 'Drawer Height 2C',
    'Drawer Height 3C', 'Drawer Height 4C', 'Drawer Offset Height', 'Drawer Depth',
    'Dado Drawer Bottom', 'Drawer Slide Type', 'Drawer Face OverLay', 'Panel Gap',
    'Partition 1 Offset', 'Partition 2 Offset', 'Partition 3 Offset', 'Rail Width Partition',
    'Dado Shelf/Bottom', 'Nailer Width', 'Door Stiles Width Left', 'Door Stiles Width Right',
    'Door Rails Width Top', 'Door Rails Width Bottom', 'Door Panels OverLay', 'Door Mullion Width',
    'Door Rails Width Mid', 'Mortise Depth', 'Panel Offset Lower', 'Panel Offset Upper',
    'Rail Width Carcass', 'Cabinet Offset Front', 'Cabinet Offset Bottom', 'Rabbit Toekick',
    'Dado Partition', 'Rabbit Drawer', 'Dovetail Remainder', 'Panel Inset',
    'Drawer Face Inset', 'Top/Carcass Offset', 'Rabbit Top/Bottom', 'Dado Top',
    'Rabbit/Dado Nailer', 'Dado Divider', 'Rabbit Carcass Rail', 'Dado Carcass Rail',
    'Mortise Space Length', 'Mortise Space Width', 'Top OverLay Length', 'Top OverLay Width',
    'Scribe Depth', 'Drawer Offset Bottom', 'Mullion 1 Offset', 'Mullion 2 Offset',
    'Mullion 3 Offset', 'Drawer Mullion Width', 'Dado Drawer Divider', 'Drawer 1PA Offset',
    'Drawer 2PA Offset', 'Drawer 3PA Offset', 'Drawer 1PB Offset', 'Drawer 2PB Offset',
    'Drawer 3PB Offset', 'Drawer 1PC Offset', 'Drawer 2PC Offset', 'Drawer 3PC Offset',
    'Stiles Side Rear Width', 'Stiles Side Front Width', 'Rails Side Top Width', 'Rails Side Bottom Width',
    'Stiles Back Left Width', 'Stiles Back Right Width', 'Rails Back Top Width', 'Rails Back Bottom Width',
    'Rabbit Back',
)

# Single bytes that one controlled pair each showed. A 1 means the box or radio button named is on.
OPTIONS = {
    "divider_1_centre": 2823, "divider_1_flush_right": 2824, "divider_1_flush_left": 2825,
    "dado_drawer_bottoms": 2830, "dado_shelves": 2832, "right_scribe": 2834, "double_partition": 2835,
    "drawer_front_dovetail": 2840, "drawer_back_dovetail": 2841,
    "drawer_front_butt": 2842, "drawer_back_butt": 2843, "inset_door_panels": 2844,
    "notched_dividers": 2846, "dado_bottom": 2847,
    "top_rabbet": 2851, "top_dado": 2852, "top_overlay": 2853,
    "rail_rabbet": 2854, "rail_dado": 2855, "rail_butt": 2857,
    "rabbet_back_unchecked": 2858,
}


class Binary:
    """Account for each field, preserving the bytes of unknown fields and padding."""

    def __init__(self, data, size):
        if len(data) != size:
            raise ValueError(f"expected {size} bytes, got {len(data)}")
        self.data = data
        self.seen = bytearray(size)
        self.unknown = []
        self.warnings = []

    def take(self, offset, size):
        end = offset + size
        if offset < 0 or end > len(self.data) or any(self.seen[offset:end]):
            raise ValueError(f"invalid or overlapping range at byte {offset}")
        self.seen[offset:end] = b"\x01" * size
        return self.data[offset:end]

    def opaque(self, offset, size, label):
        raw = self.take(offset, size)
        entry = {"offset": offset, "size": size, "description": label}
        if any(raw):
            entry["hex"] = raw.hex()
        self.unknown.append(entry)

    def byte(self, offset):
        return self.take(offset, 1)[0]

    def flag(self, offset):
        value = self.byte(offset)
        if value > 1:
            self.warnings.append(f"unknown flag {value} at {offset}")
        return value

    def string(self, offset, size):
        raw = self.take(offset, size)
        length = raw[0]
        if length >= size:
            raise ValueError(f"invalid string length {length} at {offset}")
        padding = raw[1 + length:]
        if any(padding):
            self.warnings.append(f"nonzero string padding at {offset + 1 + length}: {padding.hex()}")
        return raw[1:1 + length].decode("cp1252", errors="replace")

    def strings(self, offset, size, count):
        return [self.string(offset + size * index, size) for index in range(count)]

    def reals(self, offset, count):
        return [real48(self.take(offset + 6 * index, 6)) for index in range(count)]

    def finish(self, result):
        if 0 in self.seen:
            raise ValueError(f"unaccounted byte at {self.seen.index(0)}")
        return dict(result, size=len(self.data), unknown=self.unknown, warnings=self.warnings)


def real48(raw):
    exponent = raw[0]
    if exponent == 0:
        return 0.0
    bits = int.from_bytes(raw[1:], "little")
    mantissa = 1 + (bits & ((1 << 39) - 1)) / (1 << 39)
    return math.ldexp(-mantissa if raw[5] & 128 else mantissa, exponent - 129)


def read_cabinet(data):
    binary = Binary(data, 3109)
    dimensions = binary.strings(0, 11, 101)
    for index, value in enumerate(dimensions):
        if value and not re.fullmatch(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)", value):
            binary.warnings.append(f"unknown decimal parameter {value!r} at {index * 11}")
    names = binary.strings(1111, 15, 51)
    thicknesses = binary.strings(1876, 9, 51)
    prices = binary.strings(2335, 6, 51)
    binary.opaque(2669, 1, "unmapped lower section value")
    binary.opaque(2671, 161, "remaining section and option data")
    binary.opaque(2833, 276, "remaining cabinet switches and trailer")
    return binary.finish({
        "kind": "cabinet",
        "unit": "inch",
        "height": dimensions[0],
        "width": dimensions[1],
        "depth": dimensions[2],
        "toekick_height": dimensions[3],
        "toekick_depth": dimensions[4],
        "dimensions": dimensions,
        "parameters": {name: dimensions[i] for i, name in enumerate(PARAMETERS)},
        # three 50-byte section records from 2667
        "sections": [
            {"shelves": data[at], "drawers": data[at + 1], "doors": data[at + 3],
             "mullion_offset": data[at + 4], "partition": data[at + 5],
             "partition_moved_up": data[at + 6], "partition_moved_down": data[at + 7],
             "upper_shelves": data[at + 8]}
            for at in (2667, 2717, 2767)
        ],
        "options": {name: data[at] for name, at in OPTIONS.items()},
        "nailers_to_cut": data[3097:3097 + data[3096]].decode("cp1252") if data[3096] == 1 else None,
        "stock": [
            {"name": name, "thickness": thickness, "price_per_sq_ft": price}
            for name, thickness, price in zip(names, thicknesses, prices)
        ],
        "include_parts": {
            part: binary.flag(2641 + index) for index, part in enumerate(CABINET_PARTS)
        },
        "section_count": binary.byte(2666),
        "section_1_lower": {
            "shelves": binary.byte(2667),
            "drawers": binary.byte(2668),
            "doors": binary.byte(2670),
        },
        "shelf_dado": binary.flag(2832),
    })


def read_panel(data):
    binary = Binary(data, 26)
    halves = {}
    for group, start in (("lower", 0), ("upper", 13)):
        halves[group] = {
            "offset_enabled": binary.flag(start),
            "sections": [
                dict(zip(("double", "negative", "horizontal", "vertical"),
                         (binary.flag(start + 1 + 4 * section + field) for field in range(4))))
                for section in range(3)
            ],
        }
    return binary.finish({"kind": "raised panel", **halves})


def read_project(data):
    binary = Binary(data, 16668)
    title = binary.string(0, 61)
    wallpapers = binary.strings(61, 101, 4)
    names = binary.strings(465, 81, 4)
    binary.opaque(789, 1, "byte before wall dimensions")
    widths = binary.reals(790, 4)
    heights = binary.reals(814, 4)
    binary.opaque(838, 72, "three more groups of four wall numbers")
    lower_widths = binary.reals(910, 4)
    upper_widths = binary.reals(934, 4)
    references = binary.strings(958, 51, 72)
    binary.opaque(4630, 32, "gap before bitmap name lists")
    captions = binary.strings(4662, 51, 84)
    bitmaps = binary.strings(8946, 51, 84)
    part_heights = binary.reals(13230, 84)
    part_widths = binary.reals(13734, 84)
    xs = binary.reals(14238, 84)
    lower_verticals = binary.reals(14742, 84)
    upper_verticals = binary.reals(15246, 84)
    cabinet_flags = [binary.flag(15750 + index) for index in range(84)]
    lower_flags = [binary.flag(15834 + index) for index in range(84)]
    binary.opaque(15918, 614, "further placement flags and values")
    counts = struct.unpack("<4I", binary.take(16532, 16))
    secondary_counts = struct.unpack("<4I", binary.take(16548, 16))
    background = binary.string(16564, 101)
    binary.opaque(16665, 3, "last three bytes")
    walls = []
    stale = []
    for wall in range(4):
        placements = []
        for row in range(21):
            slot = 4 * row + wall
            reference = references[18 * wall + row] if row < 18 else ""
            if not (reference or bitmaps[slot] or cabinet_flags[slot]):
                continue
            if row >= counts[wall]:
                # left behind, for example by Undo Last Operation; the program does not draw it
                stale.append({"wall": wall + 1, "slot": row, "reference": reference,
                              "x": xs[slot]})
                continue
            lower = bool(lower_flags[slot])
            vertical = lower_verticals[slot] if lower else upper_verticals[slot]
            y_top = vertical if lower else heights[wall] - part_heights[slot] - vertical
            placements.append({
                "slot": row, "reference": reference, "bitmap": bitmaps[slot],
                "caption": captions[slot], "cabinet_flag": cabinet_flags[slot],
                "lower_flag": lower_flags[slot], "x": xs[slot], "y_from_top": y_top,
                "width": part_widths[slot], "height": part_heights[slot],
                "lower_vertical": lower_verticals[slot], "upper_vertical": upper_verticals[slot],
            })
            if not cabinet_flags[slot] or not lower and lower_verticals[slot]:
                binary.warnings.append(f"unverified placement type for wall {wall + 1}, slot {row}")
        walls.append({
            "name": names[wall], "wallpaper": wallpapers[wall], "width": widths[wall],
            "height": heights[wall], "lower_used_width": lower_widths[wall],
            "upper_used_width": upper_widths[wall], "count": counts[wall],
            "secondary_count": secondary_counts[wall], "placements": placements,
        })
    return binary.finish({"kind": "project", "title": title, "unit": "inch",
                          "background": background, "walls": walls, "stale": stale})


def read_bmp(data):
    if len(data) < 54:
        raise ValueError("short BMP header")
    magic, size, spare_a, spare_b, start = struct.unpack_from("<2sIHHI", data)
    dib, width, height, planes, depth, compression, image_size, xppm, yppm, used, important = (
        struct.unpack_from("<IiiHHIIiiII", data, 14)
    )
    if (magic, size, spare_a, spare_b, start, dib, planes, compression, used, important) != (
        b"BM", len(data), 0, 0, 54, 40, 1, 0, 0, 0
    ):
        raise ValueError("unknown or inconsistent BMP header")
    if not (width > 0 and height != 0 and depth in (24, 32)):
        raise ValueError("unsupported BMP dimensions or pixel depth")
    stride = ((width * depth + 31) // 32) * 4
    expected = stride * abs(height)
    if len(data) - start != expected or image_size not in (0, expected):
        raise ValueError("wrong BMP pixel data length")
    return {"kind": "bitmap", "size": size, "width": width, "height": abs(height),
            "bits_per_pixel": depth, "bottom_up": height > 0, "row_stride": stride,
            "x_pixels_per_meter": xppm, "y_pixels_per_meter": yppm}


def read_cutlist(data):
    rows = []
    for number, row in enumerate(csv.reader(io.StringIO(data.decode("cp1252"), newline=""),
                                            strict=True), start=1):
        if len(row) != 6:
            raise ValueError(f"cut list row {number} has {len(row)} fields")
        item, quantity, length, width, part, stock = row
        if not all(Decimal(value).is_finite() for value in (length, width)):
            raise ValueError(f"non-finite length or width on row {number}")
        rows.append({"item": int(item), "quantity": int(quantity), "length": length,
                     "width": width, "part": part, "stock": stock})
    return {"kind": "cut list", "size": len(data), "rows": rows}


READERS = {
    ".ecf": read_cabinet, ".ecp": read_project, ".rpl": read_panel,
    ".bmp": read_bmp, ".txt": read_cutlist,
}


def bmp_png(data):
    info = read_bmp(data)
    width, height = info["width"], info["height"]
    stride = info["row_stride"]
    pixel_size = info["bits_per_pixel"] // 8
    scanlines = []
    for y in range(height):
        start = 54 + (height - 1 - y if info["bottom_up"] else y) * stride
        pixels = data[start:start + width * pixel_size]
        scanlines.append(b"\x00" + b"".join(pixels[i:i + 3][::-1]
                                            for i in range(0, len(pixels), pixel_size)))

    def chunk(tag, content):
        return struct.pack(">I", len(content)) + tag + content + struct.pack(">I", zlib.crc32(tag + content))

    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(b"".join(scanlines))) + chunk(b"IEND", b""))


def render_project(project, asset_root, output, wall_number):
    wall = project["walls"][wall_number - 1]
    width, height = max(wall["width"], 1), max(wall["height"], 1)
    xlink = "http://www.w3.org/1999/xlink"
    ET.register_namespace("xlink", xlink)
    svg = ET.Element("svg", {"xmlns": "http://www.w3.org/2000/svg",
                            "width": f"{4 * width:g}", "height": f"{4 * height:g}",
                            "viewBox": f"0 0 {width:g} {height:g}"})
    ET.SubElement(svg, "rect", width=f"{width:g}", height=f"{height:g}", fill="#f0f0f0")
    for placement in wall["placements"]:
        x, y = placement["x"], placement["y_from_top"]
        w, h = placement["width"], placement["height"]
        box = {"x": f"{x:g}", "y": f"{y:g}", "width": f"{w:g}", "height": f"{h:g}"}
        relative = PureWindowsPath(placement["bitmap"])
        if relative.is_absolute() or relative.drive or relative.root or ".." in relative.parts:
            raise ValueError(f"unsafe bitmap reference {relative}")
        bitmap = asset_root.joinpath(*relative.parts)
        if relative.suffix.lower() == ".bmp" and bitmap.is_file():
            picture = base64.b64encode(bmp_png(bitmap.read_bytes())).decode("ascii")
            box[f"{{{xlink}}}href"] = f"data:image/png;base64,{picture}"
            ET.SubElement(svg, "image", box, preserveAspectRatio="none")
        else:
            ET.SubElement(svg, "rect", box, fill="none", stroke="black", attrib={"stroke-width": ".2"})
            print(f"unavailable bitmap {relative}", file=sys.stderr)
    ET.ElementTree(svg).write(output, encoding="utf-8", xml_declaration=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--svg", type=Path, help="render one project wall using companion bitmaps")
    parser.add_argument("--assets", type=Path, help="root for project references, defaults above Projects")
    parser.add_argument("--wall", type=int, choices=range(1, 5), default=1)
    args = parser.parse_args()
    suffix = args.file.suffix.lower()
    try:
        if suffix not in READERS:
            raise ValueError(f"unsupported suffix {suffix!r}")
        result = READERS[suffix](args.file.read_bytes())
        if args.svg:
            if suffix != ".ecp":
                raise ValueError("--svg requires a project file")
            render_project(result, args.assets or args.file.parent.parent, args.svg, args.wall)
        for region in result.get("unknown", []):
            print(f"unmapped bytes {region['offset']}+{region['size']} ({region['description']})",
                  file=sys.stderr)
        for warning in result.get("warnings", []):
            print(warning, file=sys.stderr)
        print(json.dumps(result, indent=2))
    except (OSError, ValueError, csv.Error, InvalidOperation) as error:
        parser.exit(1, f"{args.file.name}: {error}\n")


if __name__ == "__main__":
    main()
