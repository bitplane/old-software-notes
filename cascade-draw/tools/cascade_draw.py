"""Read the verified subset of Cascade DRAW's 1990 DWG format."""

import argparse
from dataclasses import dataclass
import json
import math
from pathlib import Path
import struct
import sys


GEOMETRY = 0x1000
FIRST_OBJECT = 0x58
PAPER_TICKS = 381_300.4
GROUP_MEMBER = 0x08
DELETED = 0x80
UNITS = {1: "in", 2: "ft", 3: "yd", 4: "mi", 5: "mm", 6: "cm", 7: "m", 8: "km"}
STYLES = {11: "solid", 12: "dash", 13: "centre", 14: "phantom"}
COLOURS = {
    0: (255, 255, 255), 1: (0, 255, 255), 2: (255, 0, 255),
    3: (0, 0, 255), 4: (255, 255, 0), 5: (0, 255, 0), 6: (255, 0, 0),
}


def u16(data, offset):
    return struct.unpack_from("<H", data, offset)[0]


def i32(data, offset):
    return struct.unpack_from("<i", data, offset)[0]


def f32(data, offset):
    return struct.unpack_from("<f", data, offset)[0]


def point(data, offset):
    return struct.unpack_from("<2i", data, offset)


def checked_size(data, amount):
    if len(data) < amount:
        raise ValueError(f"short object, need {amount} bytes and have {len(data)}")
    return amount


def style(data, offset):
    value = u16(data, offset)
    if value not in STYLES:
        raise ValueError(f"unknown line style {value}")
    return value


def read_object(data, offset):
    checked_size(data, 44)
    kind, status = struct.unpack_from("<2H", data)
    if status & ~(GROUP_MEMBER | DELETED):
        raise ValueError(f"unknown object status {status:#x}")
    item = {
        "offset": offset,
        "type": kind,
        "status": status,
        "level": data[4],
        "pen": data[5],
        "colour": data[6],
        "group": u16(data, 0x0A) if status & GROUP_MEMBER else None,
        "origin": point(data, 0x12),
        "bounds": struct.unpack_from("<4i", data, 0x1A),
        "flag": data[0x2A],
        "intensity": data[0x2B],
    }
    if kind == 1:
        end = checked_size(data, 45)
        item["marker"] = data[44]
        if item["marker"] not in range(1, 5):
            raise ValueError(f"unknown point marker {item['marker']}")
    elif kind == 2:
        checked_size(data, 48)
        count = u16(data, 0x2C)
        end = checked_size(data, 48 + 10 * count)
        item["style"] = style(data, 0x2E)
        item["vertices"] = [
            struct.unpack_from("<H2i", data, at) for at in range(48, end, 10)
        ]
        if any(code not in (0, 1) for code, _, _ in item["vertices"]):
            raise ValueError("unknown polyline vertex mode")
        if item["flag"] not in (0, 0x61, 0x78, 0x79, 0x83):
            raise ValueError(f"unknown polyline flag {item['flag']:#x}")
    elif kind == 3:
        end = checked_size(data, 64)
        entered, drawn = data[0x2C], data[0x2D]
        if entered not in (0, 1) or drawn not in (0, 1):
            raise ValueError(f"unknown arc direction bytes {entered} {drawn}")
        item.update(clockwise=bool(drawn), entered_clockwise=bool(entered),
                    style=style(data, 0x2E),
                    end=point(data, 0x30), centre=point(data, 0x38))
    elif kind == 4:
        checked_size(data, 63)
        end = checked_size(data, 63 + data[62])
        xx, yy, xy, yx = struct.unpack_from("<4h", data, 0x36)
        item.update(step=point(data, 0x2C), font=u16(data, 0x34),
                    glyph_x=(xx * 256, xy * 256),
                    glyph_y=(yx * 256, yy * 256),
                    text=data[63:end].decode("cp437"))
    elif kind == 5:
        checked_size(data, 60)
        count = u16(data, 0x3A)
        end = checked_size(data, 60 + 4 * count)
        item["group_settings"] = struct.unpack_from("<H3f", data, 0x2C)
        links = [struct.unpack_from("<2H", data, at) for at in range(60, end, 4)]
        if any(bank != 0 for bank, _ in links):
            raise ValueError("unknown group reference bank")
        item["children"] = [child for _, child in links]
    elif kind == 7:
        end = checked_size(data, 50)
        item.update(radius=i32(data, 0x2C), style=style(data, 0x30))
        if item["radius"] <= 0:
            raise ValueError("nonpositive circle radius")
    else:
        raise ValueError(f"unknown object kind {kind}")
    item["length"] = end
    return item


@dataclass
class Drawing:
    sheet: dict
    records: list
    warnings: list


def read_drawing(data):
    if len(data) < 0x1200 or len(data) % 512:
        raise ValueError("expected 512-byte Cascade DWG blocks")
    if data[GEOMETRY:GEOMETRY + 4] != b"\x02\x00\x60\x00":
        raise ValueError("no Cascade object-area prefix at 0x1000")
    used = u16(data, 0x1C)
    if not FIRST_OBJECT <= used <= len(data) - GEOMETRY:
        raise ValueError(f"object area length {used} is out of bounds")

    sheet = {
        "width": f32(data, 0x76),
        "height": f32(data, 0x52),
        "scale": f32(data, 0x4E),
        "unit_code": u16(data, 0x20),
        "unit": UNITS.get(u16(data, 0x20)),
        "settings": {
            "free_pick": bool(data[0x00]), "grid_shown": bool(data[0x05]),
            "axis_off": bool(data[0x08]), "intensity": data[0x18],
            "level": data[0x1E], "pen": data[0x2A], "colour": data[0x18C],
            "isometric": bool(data[0x18F]),
            "arrow_length": f32(data, 0x3A), "arrow_ratio": f32(data, 0x3E),
            "hit_window": f32(data, 0x56),
            "window_low": (f32(data, 0x62), f32(data, 0x66)),
            "grid_spacing": (f32(data, 0x7A), f32(data, 0x7E)),
            "view_height_width": (f32(data, 0x82), f32(data, 0x86)),
            "dot_line_toggle": data[0x3AD], "work_colour": data[0x3AE],
            "ref_colour": data[0x3AF], "ref_interval": data[0x3B0],
            "text_xsize_ysize_xstep_ystep": [f32(data, at) for at in (0x3B2, 0x3B6, 0x3BA, 0x3BE)],
            "text_angle": f32(data, 0x3CA), "text_font": u16(data, 0x3D6),
            "text_slant": u16(data, 0x3D8),
        },
        "buffer_size": i32(data, 0x202),
        "levels": list(data[0x206:0x306]),
    }
    lengths = (sheet["width"], sheet["height"], sheet["scale"])
    if not all(math.isfinite(value) and value > 0 for value in lengths):
        raise ValueError(f"invalid sheet size or scale {lengths}")
    warnings = []
    offset = FIRST_OBJECT
    records = []
    while offset < used:
        try:
            record = read_object(data[GEOMETRY + offset:GEOMETRY + used], offset)
        except ValueError as exc:
            raise ValueError(f"at file offset {GEOMETRY + offset:#x}, {exc}") from exc
        records.append(record)
        offset += record["length"]
    by_offset = {record["offset"]: record for record in records}
    for record in records:
        if record["status"] & DELETED:
            continue
        for child in record.get("children", []):
            member = by_offset.get(child)
            if (member is None or member["status"] & DELETED
                    or member["group"] != record["offset"]):
                raise ValueError(f"bad group member link {child:#x}")
        if record["group"] is not None:
            parent = by_offset.get(record["group"])
            if parent is None or record["offset"] not in parent.get("children", []):
                raise ValueError(f"bad parent group at {record['offset']:#x}")
    if sheet["buffer_size"] == 6000:
        scratch = data[0xA00:GEOMETRY]
        if scratch != data[GEOMETRY:GEOMETRY + len(scratch)]:
            warnings.append("the two initial drawing regions differ")
    if any(data[GEOMETRY + used:]):
        warnings.append("nonzero bytes after the last object")
    if len(data) % 2048:
        warnings.append("physical end is not a multiple of 2048 bytes")
    if any(level not in (0, 1) for level in sheet["levels"]):
        warnings.append("unrecognised level-table byte values")
    return Drawing(sheet, records, warnings)


def draw_preview(drawing, target):
    from PIL import Image, ImageDraw

    image = Image.new("RGB", (640, 480))
    canvas = ImageDraw.Draw(image)
    width, height = drawing.sheet["width"], drawing.sheet["height"]
    pixels = min(634 / width, 474 / height)
    canvas.rectangle((320 - width * pixels / 2, 240 - height * pixels / 2,
                      320 + width * pixels / 2, 240 + height * pixels / 2),
                     outline="#777777")
    pixels /= PAPER_TICKS

    def xy(p):
        x, y = p
        return 320 + pixels * x, 240 - pixels * y

    def add(a, b):
        return a[0] + b[0], a[1] + b[1]

    by_offset = {record["offset"]: record for record in drawing.records}

    def show(item, base=(0, 0), active=()):
        offset = item["offset"]
        if offset in active:
            raise ValueError("circular group reference")
        if item["status"] & DELETED or not drawing.sheet["levels"][item["level"]]:
            return
        origin = add(item["origin"], base)
        x, y = xy(origin)
        colour = COLOURS.get(item["colour"], COLOURS[0])
        intensity = min(item["intensity"], 3)
        fill = tuple(channel * intensity // 3 for channel in colour)
        kind = item["type"]
        if kind == 1:
            code = item["marker"]
            if code in (1, 3):
                canvas.line((x - 3, y, x + 3, y), fill=fill)
                canvas.line((x, y - 3, x, y + 3), fill=fill)
            if code in (2, 3):
                canvas.line((x - 2, y - 2, x + 2, y + 2), fill=fill)
                canvas.line((x - 2, y + 2, x + 2, y - 2), fill=fill)
            if code == 4:
                canvas.point((x, y), fill=fill)
        elif kind == 2:
            current = xy(origin)
            polygon = [current]
            for mode, dx, dy in item["vertices"]:
                endpoint = xy(add(origin, (dx, dy)))
                if mode == 0:
                    canvas.line([current, endpoint], fill=fill)
                current = endpoint
                polygon.append(current)
            if item["vertices"] and item["vertices"][0][0] == 1:
                polygon.pop(0)
            if item["flag"] == 0x83 and len(polygon) >= 4 and polygon[0] == polygon[-1]:
                canvas.polygon(polygon, fill=fill)
        elif kind == 3:
            centre = add(item["centre"], base)
            end = add(item["end"], base)
            cx, cy = centre
            radius = math.hypot(origin[0] - cx, origin[1] - cy)
            start = math.atan2(origin[1] - cy, origin[0] - cx)
            stop = math.atan2(end[1] - cy, end[0] - cx)
            turn = -1 if item["clockwise"] else 1
            sweep = turn * ((turn * (stop - start)) % math.tau)
            points = [xy((cx + radius * math.cos(start + sweep * i / 180),
                          cy + radius * math.sin(start + sweep * i / 180)))
                      for i in range(181)]
            canvas.line(points, fill=fill)
        elif kind == 4:
            canvas.text((x, y), item["text"], fill=fill, anchor="ls")
        elif kind == 5:
            if item["group_settings"] != (0, 1.0, 1.0, 0.0):
                raise ValueError(f"unverified group transform at {offset:#x}")
            for child in item["children"]:
                show(by_offset[child], origin, (*active, offset))
        elif kind == 7:
            radius = item["radius"] * pixels
            canvas.ellipse((x - radius, y - radius, x + radius, y + radius), outline=fill)

    for item in drawing.records:
        if item["group"] is None:
            show(item)
    image.save(target)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", type=Path, nargs="+")
    parser.add_argument("--json", action="store_true", help="show decoded fields")
    parser.add_argument("--png", type=Path, metavar="DIR", help="render rough previews")
    parser.add_argument("--strict", action="store_true", help="fail on layout warnings")
    args = parser.parse_args()

    failures = 0
    for path in args.paths:
        try:
            drawing = read_drawing(path.read_bytes())
            if args.json:
                print(json.dumps({"file": path.name, **vars(drawing)}, indent=2))
            else:
                print(f"{path.name}  {len(drawing.records)} objects")
            for warning in drawing.warnings:
                print(f"{path.name}: {warning}", file=sys.stderr)
            if args.strict and drawing.warnings:
                failures += 1
            if args.png:
                draw_preview(drawing, args.png / (path.stem.lower() + ".png"))
        except (OSError, ValueError, struct.error) as exc:
            print(f"{path.name}: {exc}", file=sys.stderr)
            failures += 1
    return bool(failures)


if __name__ == "__main__":
    sys.exit(main())
