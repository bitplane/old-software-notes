#!/usr/bin/env python3
"""Inspect little-endian Visual CADD VCD, VCS and VCA records."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path
from struct import Struct, unpack_from

POINT = Struct("<dd")
ENTITY = Struct("<4H")
PROPERTY = Struct("<5H")
DRAWING_OFFSETS = Struct("<20I")
KINDS = {
    1: "line",
    2: "three-point arc",
    3: "circle",
    5: "cubic Bezier",
    6: "point",
    7: "symbol instance",
    8: "text",
    9: "dimension",
    13: "fill",
    14: "hatch",
    15: "attribute",
    19: "rectangle contour",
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
        loops, members = unpack_from("<HH", data, body)
        if loops == 1:
            try:
                boundary, cursor = read_items(data, body + 4, end, members, nested=True)
            except ValueError:
                pass
            else:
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

    # The single version 2.04 definition observed in symbol.vcd has a 16-byte
    # name, 17 other bytes, then a uint32 child count followed by the entities.
    first, last = offsets[4:6]
    if version == "2.0.4" and 112 <= first < last <= start and last - first >= 37:
        name = terminated_text(data[first:first + 16])
        count, = unpack_from("<I", data, first + 33)
        try:
            children, consumed = read_items(data, first + 37, last, count)
        except ValueError:
            pass
        else:
            if consumed == last:
                result["symbol_definition"] = {"name": name, "entities": children}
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
            result.pop("symbol_definition", None)
        results.append(result)
    print(json.dumps(results[0] if len(results) == 1 else results, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
