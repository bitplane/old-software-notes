#!/usr/bin/env python3
"""Inspect BeckerCAD ST .CAD, .SYM and vector .FNT files."""

import argparse
import json
import math
from collections import Counter
from pathlib import Path
from struct import unpack_from
from xml.etree import ElementTree as ET


CAD_MAGIC = b'"BCAD V1.2"'
LINE_KINDS = {17: "freehand_segment", 18: "hatch_segment", 1000: "line"}
PEN_WIDTHS_MM = (0, 0.25, 0.35, 0.5, 0.7)
DIMENSION_MODES = {
    0: "linear_below",
    1: "linear_above",
    2: "diameter",
    3: "linear_manual",
    5: "radius",
    10: "angle",
}


def _header(data, count):
    fields = data.split(b"\r\n", count)
    if len(fields) != count + 1:
        raise ValueError(f"expected {count} CRLF-terminated header lines")
    return fields[:-1], fields[-1]


def _columns(data, width, count):
    return [
        unpack_from(f">{width}i", data, col * width * 4)
        for col in range(count)
    ]


def _real(field):
    value = float(field)
    if not math.isfinite(value):
        raise ValueError("non-finite numeric header field")
    return value


def _arc_sweep(start, end):
    # BeckerCAD draws from the smaller stored angle to the larger one, never through 0.
    return min(abs(end - start), 360)


TEXT_ATTRIBUTES = {1: "bold", 2: "italic", 4: "underline", 8: "mirrored", 16: "proportional"}


def _shape(row, symbol):
    code = row[0]
    if symbol and code % 1000 == 0:
        code //= 1000
    divisor = 1_000_000 if symbol else 1000
    x1, y1, x2, y2 = (v / divisor for v in row[1:5])

    if code == 0:
        return {"kind": "empty"}
    if code in LINE_KINDS:
        return {
            "kind": LINE_KINDS[code],
            "start": (x1, y1),
            "end": (x2, y2),
        }
    if code == 2000:
        angle_divisor = 1000 if symbol else 1
        start, end = (v / angle_divisor for v in row[5:7])
        return {
            "kind": "ellipse" if _arc_sweep(start, end) == 360 else "elliptic_arc",
            "center": (x1, y1),
            "radii": (x2, y2),
            "start_degrees": start,
            "end_degrees": end,
        }
    if code == 50:
        char_code = row[4] // 1000 if symbol else row[4]
        return {
            "kind": "character",
            "position": (x1, y1),
            "size": x2,
            "attributes": [name for bit, name in TEXT_ATTRIBUTES.items()
                           if (row[5] // (1000 if symbol else 1)) & bit],
            "angle_degrees": row[6] / (1000 if symbol else 1) - 180,
            "width_code": row[7] // (1000 if symbol else 1),
            "character_code": char_code,
            "ascii": chr(char_code) if 32 <= char_code <= 126 else None,
        }
    if code == 3000:
        return {
            "kind": "dimension",
            "reference_start": (x1, y1),
            "reference_end": (x2, y2),
            "dimension_code": row[5],
            "mode": DIMENSION_MODES.get(row[5]),
            "auxiliary_position": (row[6] / divisor, row[7] / divisor),
            "parameter_8": row[8] / divisor,
        }
    return {"kind": "unknown"}


def read_drawing(path):
    """Return a drawing with its decoded shapes and all raw header and slot values."""
    path = Path(path)
    data = path.read_bytes()
    symbol = not data.startswith(CAD_MAGIC + b"\r\n") and path.suffix.lower() == ".sym"
    fields, body = _header(data, 7 if symbol else 16)
    if symbol:
        count, declared_length, column_count = int(fields[0]), int(fields[6]), 9
    else:
        if fields[0] != CAD_MAGIC:
            raise ValueError("expected a BCAD V1.2 drawing")
        count, declared_length, column_count = int(fields[5]), int(fields[15]), 12

    if count < 0:
        raise ValueError("negative object count")
    expected_length = (count + 1) * column_count * 4
    if declared_length != expected_length:
        raise ValueError(f"header declares {declared_length} body bytes, expected {expected_length}")
    if len(body) < declared_length:
        raise ValueError(f"truncated body: found {len(body)} of {declared_length} bytes")
    rows = list(zip(*_columns(body, count + 1, column_count)))

    objects = []
    unknown_kinds = Counter()
    for index, row in enumerate(rows[:-1]):
        shape = _shape(row, symbol)
        if shape["kind"] == "unknown":
            unknown_kinds[row[0]] += 1
        obj = {"index": index, "type_code": row[0], **shape, "raw": row}
        if not symbol:
            obj.update(group_code=row[9], layer=row[10], flag_11=row[11])
        if shape["kind"] in {
            *LINE_KINDS.values(), "ellipse", "elliptic_arc", "character"
        }:
            obj["pen_style_code"] = row[7] // 1000 if symbol else row[7]
            pen_style, pen_width = divmod(obj["pen_style_code"], 100)
            obj["line_pattern_index"] = pen_style
            obj["pen_width_index"] = pen_width
            if pen_style >= 0 and pen_width < len(PEN_WIDTHS_MM):
                obj["pen_width_mm"] = PEN_WIDTHS_MM[pen_width]
        objects.append(obj)

    warnings = [
        f"{total} of type {code} left as raw integers"
        for code, total in sorted(unknown_kinds.items())
    ]
    bad_layers = Counter(
        obj["layer"] for obj in objects
        if not symbol and obj["kind"] != "empty" and not 1 <= obj["layer"] <= 300
    )
    warnings.extend(
        f"{total} objects on layer {layer}, outside the editor's 1–300 layer range"
        for layer, total in sorted(bad_layers.items())
    )
    bad_conics = sum("radii" in obj and min(obj["radii"]) <= 0 for obj in objects)
    if bad_conics:
        warnings.append(f"{bad_conics} conics with nonpositive radii preserved in JSON only")
    trailing = body[declared_length:]
    if trailing:
        warnings.append(f"{len(trailing)} bytes after the declared body")
    result = {
        "format": "BeckerCAD ST SYM" if symbol else "BeckerCAD ST CAD",
        "header": [field.decode("latin-1") for field in fields],
        "header_bytes": len(data) - len(body),
        "object_count": count,
        "binary_bytes": declared_length,
        "objects": objects,
        "extra_slot": rows[-1],
        "warnings": warnings,
    }
    if symbol:
        result["header_bounds"] = [_real(field) for field in fields[1:5]]
        result["header_scale"] = _real(fields[5])
    else:
        metres_per_tick, display_units_per_metre = (_real(fields[i]) for i in (9, 11))
        result["font_paths"] = [field.decode("latin-1").strip('"') for field in fields[1:3]]
        result["unit_label"] = fields[10].decode("latin-1").strip('" ')
        result["metres_per_tick"] = metres_per_tick
        result["display_units_per_metre"] = display_units_per_metre
    if trailing:
        result["trailing_hex"] = trailing.hex()
    return result


def read_font(path):
    """Return the raw glyph stroke slots of a BeckerCAD vector font."""
    fields, body = _header(Path(path).read_bytes(), 2)
    glyph_count, stroke_slots = 128, 21
    expected_length = glyph_count * stroke_slots * 16
    if len(body) != expected_length:
        raise ValueError(f"expected {expected_length} font bytes, found {len(body)}")
    rows = list(zip(*_columns(body, glyph_count * stroke_slots, 4)))
    glyphs = []
    for index in range(glyph_count):
        slots = rows[index::glyph_count]
        strokes = [row for row in slots if row[:2] != row[2:]]
        glyphs.append({"character_code": index + 32, "strokes": strokes, "slots": slots})
    return {
        "format": "BeckerCAD ST vector font",
        "header": [field.decode("latin-1") for field in fields],
        "glyphs": glyphs,
    }


def _point_on_ellipse(center, radii, angle):
    ax = math.radians(angle)
    return center[0] + radii[0] * math.cos(ax), center[1] + radii[1] * math.sin(ax)


def write_svg(drawing, path, layers=None):
    """Write a geometry preview in stored sheet orientation."""
    root = ET.Element("svg", {"xmlns": "http://www.w3.org/2000/svg"})
    info = ET.SubElement(root, "desc")
    geometry = ET.SubElement(root, "g", fill="none", stroke="black")
    points = []
    omitted = Counter()
    for obj in drawing["objects"]:
        kind = obj["kind"]
        if kind == "empty":
            continue
        layer = obj.get("layer")
        if layers is not None and layer not in layers:
            continue
        if layers is None and layer is not None and not 1 <= layer <= 300:
            omitted["out-of-range layer"] += 1
            continue
        common = {"data-index": str(obj["index"]), "stroke-width": "0.35"}
        if kind in LINE_KINDS.values():
            (x1, y1), (x2, y2) = obj["start"], obj["end"]
            points.extend((obj["start"], obj["end"]))
            ET.SubElement(geometry, "line", common, x1=f"{x1:g}", y1=f"{y1:g}", x2=f"{x2:g}", y2=f"{y2:g}")
        elif kind in {"ellipse", "elliptic_arc"} and min(obj["radii"]) > 0:
            cx, cy = center = obj["center"]
            rx, ry = radii = obj["radii"]
            if kind == "ellipse":
                points.extend(((cx - rx, cy - ry), (cx + rx, cy + ry)))
                ET.SubElement(geometry, "ellipse", common, cx=f"{cx:g}", cy=f"{cy:g}", rx=f"{rx:g}", ry=f"{ry:g}")
                continue
            start, end = sorted((obj["start_degrees"], obj["end_degrees"]))
            sweep = _arc_sweep(start, end)
            tail = _point_on_ellipse(center, radii, start)
            if sweep == 0:
                points.append(tail)
                ET.SubElement(
                    geometry, "circle", cx=f"{tail[0]:g}", cy=f"{tail[1]:g}", r="0.175",
                    fill="black", stroke="none", **{"data-index": str(obj["index"])},
                )
                continue
            head = _point_on_ellipse(center, radii, start + sweep)
            points.extend((tail, head))
            for angle in (0, 90, 180, 270):
                if (angle - start) % 360 <= sweep:
                    points.append(_point_on_ellipse(center, radii, angle))
            d = f"M {tail[0]:g} {tail[1]:g} A {rx:g} {ry:g} 0 {int(sweep > 180)} 1 {head[0]:g} {head[1]:g}"
            ET.SubElement(geometry, "path", common, d=d)
        else:
            omitted[kind] += 1
    info.text = "Geometry preview with uniform pen width. "
    if omitted:
        info.text += "Omitted " + ", ".join(f"{total} {kind}" for kind, total in sorted(omitted.items())) + "."
    if points:
        x, y = zip(*points)
        left, top = min(x), min(y)
        width, height = max(x) - left, max(y) - top
        margin = max(max(width, height) * 0.02, 0.5)
        view = left - margin, top - margin, width + 2 * margin, height + 2 * margin
    else:
        view = 0, 0, 1, 1
    root.set("viewBox", " ".join(f"{value:g}" for value in view))
    ET.indent(root)
    Path(path).write_bytes(ET.tostring(root, encoding="utf-8", xml_declaration=True) + b"\n")
    return omitted


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--svg", type=Path, help="write a monochrome line and conic preview")
    parser.add_argument("--layer", type=int, action="append", help="limit the SVG to this CAD layer (repeatable)")
    args = parser.parse_args()
    if args.layer and not args.svg:
        parser.error("--layer requires --svg")
    if args.svg and args.svg.resolve() == args.input.resolve():
        parser.error("the SVG destination must differ from the input")
    try:
        if args.input.suffix.lower() == ".fnt":
            if args.svg:
                parser.error("--svg expects a CAD drawing or SYM symbol")
            result = read_font(args.input)
        else:
            result = read_drawing(args.input)
            if args.svg:
                if args.layer and result["format"] == "BeckerCAD ST SYM":
                    parser.error("SYM symbols have no layer column")
                write_svg(result, args.svg, set(args.layer) if args.layer else None)
        print(json.dumps(result, ensure_ascii=True, indent=2))
    except (OSError, ValueError) as exc:
        parser.exit(1, f"{parser.prog}: {exc}\n")


if __name__ == "__main__":
    main()
