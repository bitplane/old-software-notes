#!/usr/bin/env python3
"""Inspect little-endian Visual CADD VCD, VCS and VCA records."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path
from struct import Struct, unpack_from

JUSTIFY = {76: "left", 67: "centre", 82: "right"}


def decode_property(tag, payload, extra):
    """Decode the property records whose layout one-change pairs have shown."""
    if tag == 33 and len(payload) >= 8:
        colour, layer, linetype, width = unpack_from("<4H", payload)
        item = {"colour": colour, "layer": layer, "line_type": linetype, "line_width": width}
        if len(payload) >= 12:
            item["serial"] = unpack_from("<I", payload, 8)[0]
        return item
    if tag == 2 and len(payload) >= 104:
        height, factor, rotation, slant = unpack_from("<4d", payload, 4)
        spacing, line_spacing = unpack_from("<2d", payload, 79)
        item = {"vector_font": bool(payload[3]), "height": height, "width_factor": factor,
                "rotation_deg": math.degrees(rotation), "slant_deg": math.degrees(slant),
                "weight": unpack_from("<H", payload, 36)[0], "italic": bool(payload[38]),
                "underline": bool(payload[97]), "justify": JUSTIFY.get(payload[40], payload[40]),
                "font": terminated_text(payload[41:73]), "char_spacing": spacing,
                "line_spacing": line_spacing, "proportional": bool(payload[95]),
                "aspect": unpack_from("<f", payload, 99)[0], "filled": bool(payload[103])}
        if len(extra) >= 4:
            length, = unpack_from("<H", extra, 2)
            item["text"] = extra[4:4 + length].decode("cp1252", errors="replace")
        return item
    if tag == 9 and len(payload) >= 57:
        rotation, scale_x, scale_y = unpack_from("<3d", payload, 33)
        return {"rotation_deg": math.degrees(rotation), "scale_x": scale_x, "scale_y": scale_y}
    if tag == 10 and len(payload) >= 48:
        angle, scale = unpack_from("<2d", payload, 33)
        return {"angle_deg": math.degrees(angle), "scale": scale}
    if tag == 5 and len(payload) >= 8:
        return {"dimension_text_height": unpack_from("<d", payload)[0]}
    if tag in (6, 25) and len(payload) >= 17:
        angle, size = unpack_from("<2d", payload, 1)
        return {"arrow_type": payload[0], "arrow_angle_deg": math.degrees(angle), "arrow_size": size}
    if tag == 32 and len(payload) >= 2:
        return {"closed": bool(unpack_from("<H", payload)[0])}
    return None


POINT = Struct("<dd")
ENTITY = Struct("<4H")
PROPERTY = Struct("<5H")
DRAWING_OFFSETS = Struct("<20I")
KINDS = {
    1: "line",
    2: "three-point arc",
    3: "circle",
    4: "ellipse",
    5: "cubic Bezier",
    6: "point",
    7: "symbol instance",
    8: "text",
    9: "linear dimension",
    10: "angular dimension",
    11: "radial dimension",
    12: "diameter dimension",
    13: "fill",
    14: "hatch",
    15: "attribute",
    17: "curve",
    18: "elliptical arc",
    19: "contour",
    20: "continuous Bezier",
    21: "leader",
}


def terminated_text(data):
    return data.split(b"\0", 1)[0].decode("cp1252", errors="replace")


def entity_frame(data, start, limit):
    if start + ENTITY.size > limit:
        raise ValueError(f"incomplete entity header at 0x{start:x}")
    kind, size, word, count = ENTITY.unpack_from(data, start)
    end = start + size + 6
    if end < start + ENTITY.size or end > limit:
        raise ValueError(f"entity at 0x{start:x} runs outside its section")
    return kind, word, count, end


def read_properties(data, start, limit):
    if start + 2 > limit:
        return {}, start
    count, = unpack_from("<H", data, start)
    cursor = start + 2
    properties = []
    for _ in range(count):
        if cursor + PROPERTY.size > limit:
            break
        tag, length, index, marker, payload_size = PROPERTY.unpack_from(data, cursor)
        end = cursor + length + 6
        payload_at = cursor + PROPERTY.size
        if marker != 0xAAAA or end > limit or payload_at + payload_size > end:
            break
        payload = data[payload_at:payload_at + payload_size]
        item = {
            "offset": cursor,
            "tag": tag,
            "index": index,
            "payload_hex": payload.hex(),
            "extra_hex": data[payload_at + payload_size:end].hex(),
        }
        if tag in (9, 10):
            item["name"] = terminated_text(payload[:32])
        decoded = decode_property(tag, payload, data[payload_at + payload_size:end])
        if decoded:
            item["decoded"] = decoded
        properties.append(item)
        cursor = end
    return {"property_count": count, "properties": properties}, cursor


def read_entity(data, start, limit, *, nested=False):
    kind, word, count, end = entity_frame(data, start, limit)
    body = start + ENTITY.size
    result = {
        "offset": start,
        "size": end - start,
        "type": kind,
        "kind": KINDS.get(kind, "unknown"),
        "header_word": word,
        "count_word": count,
    }
    cursor = body
    if kind in (13, 14) and not nested and body + 4 <= end:
        # u16 loop count, then for each loop a u16 member count and that many records
        loops, = unpack_from("<H", data, body)
        position, boundary, sizes = body + 2, [], []
        try:
            for _ in range(loops):
                if position + 2 > end:
                    raise ValueError("loop outside record")
                members, = unpack_from("<H", data, position)
                items, position = read_items(data, position + 2, end, members, nested=True)
                boundary += items
                sizes.append(members)
        except ValueError:
            pass
        else:
            cursor = position
            result["loops"] = sizes
            result["boundary"] = boundary
    elif kind in KINDS and kind not in (13, 14):
        after_points = body + count * POINT.size
        if after_points + 2 <= end:
            points = [POINT.unpack_from(data, pos) for pos in range(body, after_points, POINT.size)]
            if all(math.isfinite(coord) for point in points for coord in point):
                result["points"] = points
                cursor = after_points

    if cursor != body or ("points" in result and count == 0):
        properties, cursor = read_properties(data, cursor, end)
        result.update(properties)
    result["trailing_hex"] = data[cursor:end].hex()
    return result, end


def read_items(data, start, end, count=None, *, nested=False):
    items = []
    cursor = start
    while cursor < end and (count is None or len(items) < count):
        item, cursor = read_entity(data, cursor, end, nested=nested)
        items.append(item)
    if count is not None and len(items) != count:
        raise ValueError(f"expected {count} entities at 0x{start:x}, found {len(items)}")
    return items, cursor


def inspect_drawing(data):
    if len(data) < 112:
        raise ValueError("truncated VCD header")
    offsets = DRAWING_OFFSETS.unpack_from(data)
    version = terminated_text(data[80:96])
    if offsets[:2] != (80, 112) or not version.startswith(("1.", "2.")):
        raise ValueError("unrecognized VCD offset table or version")
    if b"CADD Draw" not in data[80:112]:
        raise ValueError("missing VCD drawing identifier")
    start, end = offsets[6:8]
    if not 112 <= start <= end <= len(data):
        raise ValueError("drawing offsets outside the file")
    entities, _ = read_items(data, start, end)
    result = {
        "format": "VCD",
        "version": version,
        "header_offsets": offsets,
        "entities": entities,
        "trailing_bytes": len(data) - end,
    }

    # Symbol definitions of version 2.04: a name (NUL-terminated in 16 bytes),
    # 17 bytes not understood, a u32 record count and the records.
    first, last = offsets[4:6]
    if version == "2.0.4" and 112 <= first < last <= start:
        definitions, cursor = [], first
        try:
            while cursor + 37 <= last:
                name = terminated_text(data[cursor:cursor + 16])
                count, = unpack_from("<I", data, cursor + 33)
                children, cursor = read_items(data, cursor + 37, last, count)
                definitions.append({"name": name, "entities": children})
        except ValueError:
            pass
        if definitions and cursor == last:
            result["symbol_definitions"] = definitions
    return result


def inspect_symbol(data):
    if len(data) < 132 or data[:6] != b"\x02\0\x3a\0\0\0":
        raise ValueError("unrecognized VCS header")
    end, repeated_end, file_size = unpack_from("<III", data, 6)
    if not (132 <= end == repeated_end == file_size - 2 and file_size == len(data)):
        raise ValueError("unexpected VCS extents")
    count, = unpack_from("<I", data, 128)
    entities, cursor = read_items(data, 132, end, count)
    if cursor != end:
        raise ValueError(f"extra data in VCS entity section at 0x{cursor:x}")
    return {"format": "VCS", "name": terminated_text(data[94:126]), "entities": entities}


def inspect_attribute(data):
    item, end = read_entity(data, 0, len(data))
    if item["type"] != 15 or end != len(data):
        raise ValueError("expected one standalone attribute record")
    return {"format": "VCA", "entities": [item]}


def inspect_file(path):
    readers = {".vcd": inspect_drawing, ".vcs": inspect_symbol, ".vca": inspect_attribute}
    reader = readers.get(path.suffix.lower())
    if reader is None:
        raise ValueError("expected a .vcd, .vcs or .vca file")
    return {"file": str(path), **reader(path.read_bytes())}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--summary", action="store_true", help="report top-level type counts")
    parser.add_argument("files", nargs="+", type=Path)
    args = parser.parse_args()
    results = []
    for path in args.files:
        try:
            result = inspect_file(path)
        except (OSError, ValueError) as exc:
            parser.exit(1, f"{path}: {exc}\n")
        if args.summary:
            counts = Counter(item["type"] for item in result.pop("entities"))
            result["entity_counts"] = dict(sorted(counts.items()))
            result.pop("symbol_definitions", None)
        results.append(result)
    print(json.dumps(results[0] if len(results) == 1 else results, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
