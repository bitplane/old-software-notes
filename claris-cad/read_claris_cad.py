#!/usr/bin/env python3
"""Inspect Claris CAD 2.x data forks or MacBinary-wrapped drawings as JSON."""

import argparse
import json
import math
import struct
from pathlib import Path

SIGNATURES = (b"CAD2D2", b"CST2D2")
LAYER_SIZE = 128
OBJECT_SIZE = 32
KINDS = {
    1: "text",
    2: "line",
    3: "rectangle",
    4: "rounded_rectangle",
    5: "circle",
    6: "arc",
    7: "freehand",
    8: "polyline",
    13: "wall",
    14: "point",
    26: "group_start",
    27: "group_end",
}


class FormatError(ValueError):
    """The input is truncated or uses a layout the reader cannot identify."""


def unsigned(data, offset):
    return struct.unpack_from(">I", data, offset)[0]


def fixed(value):
    return value / 65536


def unwrap(blob):
    if blob.startswith(SIGNATURES):
        return blob, {"container": "data_fork"}

    if (
        len(blob) < 128
        or blob[0] != 0
        or not 1 <= blob[1] <= 63
        or blob[65:69] not in (b"CAD2", b"CST2")
        or blob[69:73] != b"CCAD"
    ):
        raise FormatError("expected a CAD2D2/CST2D2 data fork or CAD2/CST2 MacBinary file")

    data_size, resource_size = struct.unpack_from(">II", blob, 83)
    data_start = 128 + ((struct.unpack_from(">H", blob, 120)[0] + 127) // 128) * 128
    resource_start = data_start + ((data_size + 127) // 128) * 128
    if resource_start + resource_size > len(blob):
        raise FormatError("MacBinary forks extend beyond the end of the file")
    return blob[data_start:data_start + data_size], {
        "container": "MacBinary",
        "finder_name": blob[2:2 + blob[1]].decode("mac_roman"),
        "finder_type": blob[65:69].decode("ascii"),
        "finder_creator": "CCAD",
        "resource_fork_bytes": resource_size,
    }


def layer_names(data, start, end, count):
    names = []
    for _ in range(count):
        if start >= end:
            return None
        size = data[start]
        start += 1
        if not size or start + size > end:
            return None
        name = data[start:start + size]
        if any(byte < 32 or byte == 127 for byte in name):
            return None
        names.append(name.decode("mac_roman"))
        start += size
    if start == end or (start + 1 == end and data[start] == 0):
        return names
    return None


def layer_directory(data):
    """Find the first heap using its name index and validate the preceding directory."""
    marker = struct.pack(">I", 264)
    heap = data.find(marker, 0x200)
    while 0 <= heap <= len(data) - 264:
        used = unsigned(data, heap + 4)
        count = (used - 8) // 4
        if 1 <= count <= 63 and used == 8 + 4 * count:
            offsets = struct.unpack_from(f">{count}I", data, heap + 8)
            if offsets == tuple(range(4, 8 * count, 8)):
                minimum_name_start = max(count * LAYER_SIZE, heap - 256 * count - 1)
                for names_start in range(heap - 2 * count, minimum_name_start - 1, -1):
                    names = layer_names(data, names_start, heap, count)
                    if names is None:
                        continue
                    directory = names_start - count * LAYER_SIZE
                    if directory % 2:
                        continue
                    descriptors = [
                        struct.unpack_from(">32I", data, directory + index * LAYER_SIZE)
                        for index in range(count)
                    ]
                    if sorted(row[31] for row in descriptors) != list(range(8, 8 + 4 * count, 4)):
                        continue
                    if any(row[30] != row[2] * OBJECT_SIZE for row in descriptors):
                        continue
                    if sum(row[30] for row in descriptors) > len(data) - heap:
                        continue
                    return directory, heap, names, descriptors
        heap = data.find(marker, heap + 2)
    raise FormatError("could not find a supported layer directory")


def read_heaps(data, start, layer_count):
    heaps = []
    library = []
    for heap_id in range(6):
        if start + 4 > len(data):
            raise FormatError("truncated heap size")
        size = unsigned(data, start)
        end = start + size
        if size < 4 or end > len(data):
            raise FormatError(f"unsupported or truncated heap at 0x{start:x}")
        heaps.append((start, end))
        start = end
        if heap_id == 1:
            remainder = size - (4 + 8 * layer_count)
            if remainder < 0 or remainder % 8:
                raise FormatError("unsupported layer and library heap")
            library_count = remainder // 8
            name_start = start + library_count * 8
            for index in range(library_count):
                if name_start >= len(data):
                    raise FormatError("truncated library name")
                name_end = name_start + 1 + data[name_start]
                if name_end > len(data):
                    raise FormatError("truncated library name")
                pair = struct.unpack_from(">ii", data, start + index * 8)
                library.append({
                    "name": data[name_start + 1:name_end].decode("mac_roman"),
                    "coordinate_words": pair,
                })
                name_start = name_end
            start = name_start
    return heaps, library


def read_chunk(data, index_heap, payload_heap, ref):
    index_start, index_end = index_heap
    payload_start, payload_end = payload_heap
    if ref < 8 or ref % 4 or index_start + ref + 4 > index_end:
        return None
    offset = unsigned(data, index_start + ref)
    if offset < 4:
        return None
    start = payload_start + offset
    if start + 8 > payload_end:
        return None
    size = unsigned(data, start + 4)
    if size < 8 or start + size > payload_end:
        return None
    return data[start + 8:start + size]


def valid_object_runs(data, start, descriptors):
    for descriptor in descriptors:
        end = start + descriptor[30]
        if end > len(data):
            return False
        groups = 0
        for offset in range(start, end, OBJECT_SIZE):
            top, left, bottom, right = struct.unpack_from(">4i", data, offset)
            kind = data[offset + 17] & 0x1F
            if kind == 0 or top > bottom or left > right:
                return False
            if kind == 26:
                groups += 1
            elif kind == 27:
                groups -= 1
                if groups < 0:
                    return False
        if groups:
            return False
        start = end
    return True


def plausible_runs(data, start, descriptors):
    """Stricter than valid_object_runs: known kinds and sizes that fit a sheet."""
    end = start + sum(row[30] for row in descriptors)
    if end > len(data) or not valid_object_runs(data, start, descriptors):
        return False
    for offset in range(start, end, OBJECT_SIZE):
        bounds = struct.unpack_from(">4i", data, offset)
        if data[offset + 17] & 0x1F not in KINDS or not any(bounds):
            return False
        if any(abs(value) >= 4000 << 16 for value in bounds):
            return False
        if (bounds[2] - bounds[0]) + (bounds[3] - bounds[1]) < 65536:
            return False
        if data[offset + 20] not in (0, 0x10, 0x20, 0x40) or data[offset + 21] > 31:
            return False
        kind = data[offset + 17] & 0x1F
        if kind in (6, 7, 8, 13) and not data[offset + 16] & 0x40:
            return False
        if kind not in (1, 26, 27) and not (data[offset + 18] and data[offset + 19]):
            return False
    return True


def find_objects(data, heap_end, descriptors):
    # Between the heaps and the objects is what Undo needs for the last
    # command. Its size varies (0, 2, 4, 6, 16, 22, 32 ... bytes) and it can
    # look like object records, so take the last start that fits.
    if sum(row[30] for row in descriptors):
        for start in range(min(heap_end + 4096, len(data) - OBJECT_SIZE), heap_end - 1, -2):
            if plausible_runs(data, start, descriptors):
                return start
    if valid_object_runs(data, heap_end, descriptors):
        return heap_end

    byte_count = sum(row[30] for row in descriptors)
    point_count = sum(row[18] for row in descriptors)
    candidates = {heap_end + point_count * 8, len(data) - byte_count}
    matches = [
        start for start in sorted(candidates)
        if start >= heap_end and (start - heap_end) % 8 == 0
        and valid_object_runs(data, start, descriptors)
    ]
    if len(matches) != 1:
        raise FormatError("could not identify an unambiguous object run after the heaps")
    return matches[0]


def pattern_ref(word):
    """0x4000 marks a colour (3 red, 5 blue); otherwise a pattern number (6 black), 0 none."""
    return {"colour": bool(word & 0x4000), "number": word & 0x3FFF}


def read_object(data, offset, heaps):
    top, left, bottom, right, flags, type_byte, pen, pattern, style, ref, tail = (
        struct.unpack_from(">4i4B3I", data, offset)
    )
    kind = type_byte & 0x1F
    obj = {
        "offset": offset,
        "kind": kind,
        "name": KINDS.get(kind, "unknown"),
        "bounds_pt": [fixed(left), fixed(top), fixed(right), fixed(bottom)],
        "flags": flags,
        "type_byte": type_byte,
        "ruler_number": pen,
        "pen_size_index": pattern,
        "pen_pattern": pattern_ref(style >> 16),
        "fill_pattern": pattern_ref(style & 0xFFFF),
        "style_word": style,
        "reference_word": ref,
        "tail_word": tail,
        "raw": data[offset:offset + OBJECT_SIZE].hex(),
    }
    obj["deleted"] = bool(flags & 0x02)
    if kind not in (26, 27):
        obj["locked"] = bool(flags & 0x20)
    if kind == 2:
        obj["object_id"] = tail
        angle = fixed(int.from_bytes((ref & 0xFFFFFF).to_bytes(3, "big"), "big", signed=True))
        obj["angle_rad"] = angle
        obj["line_style_byte"] = ref >> 24
        # Clockwise on the screen (y downwards), from the first point to the second.
        xs = [fixed(left), fixed(right)]
        ys = [fixed(top), fixed(bottom)]
        if math.cos(angle) < -1e-4:
            xs.reverse()
        if math.sin(angle) < -1e-4:
            ys.reverse()
        obj["ends_pt"] = [[xs[0], ys[0]], [xs[1], ys[1]]]
    if kind == 3 and flags & 0x40:
        payload = read_chunk(data, heaps[2], heaps[3], ref)
        if payload is not None and len(payload) >= 24:
            # A turned rectangle: the angle (radians, clockwise on screen), then
            # the box before turning (top, left, bottom, right) from the object's top left.
            angle, t, l, b, r = [fixed(v) for v in struct.unpack_from(">5i", payload, 4)]
            obj["rotation_rad"] = angle
            obj["unturned_box_pt"] = [fixed(left) + l, fixed(top) + t, fixed(left) + r, fixed(top) + b]
    if kind in (7, 8) and flags & 0x40:
        payload = read_chunk(data, heaps[2], heaps[3], ref)
        if payload is not None and len(payload) >= 12:
            # One leading word, then (y, x) pairs from the object's top left.
            # A spline: the leading word counts control points; after them come
            # the points of the drawn curve.
            words = [fixed(v) for v in struct.unpack_from(f">{(len(payload) - 4) // 4}i", payload, 4)]
            points = [[fixed(left) + x, fixed(top) + y] for y, x in zip(words[0::2], words[1::2])]
            control = struct.unpack_from(">I", payload)[0]
            if control and control < len(points):
                obj["control_points_pt"] = points[:control]
                obj["curve_points_pt"] = points[control:]
            else:
                obj["points_pt"] = points
            obj["closed"] = bool(type_byte & 0x20)
    if kind in (5, 6, 13) and flags & 0x40:
        payload = read_chunk(data, heaps[2], heaps[3], ref)
        if payload is not None:
            obj["geometry_payload"] = payload.hex()
            if kind == 6 and len(payload) >= 44:
                # After a leading word: start and sweep (degrees), start point,
                # end point (y, x), then the full ellipse's box (t, l, b, r).
                v = [fixed(w) for w in struct.unpack_from(">10i", payload, 4)]
                x, y = fixed(left), fixed(top)
                obj["arc_fields"] = {
                    "start_deg_stored": v[0],
                    "sweep_deg_stored": v[1],
                    "start_point_pt": [x + v[3], y + v[2]],
                    "end_point_pt": [x + v[5], y + v[4]],
                    "centre_pt": [x + (v[7] + v[9]) / 2, y + (v[6] + v[8]) / 2],
                    "radius_x_pt": (v[9] - v[7]) / 2,
                    "radius_y_pt": (v[8] - v[6]) / 2,
                }
    if kind == 1:
        info = read_chunk(data, heaps[2], heaps[3], ref)
        if info is not None and len(info) >= 10:
            text_ref = unsigned(info, 0)
            length = struct.unpack_from(">H", info, 8)[0]
            payload = read_chunk(data, heaps[4], heaps[5], text_ref)
            if payload is not None and length <= len(payload):
                obj["text"] = payload[:length].decode("mac_roman")
    return obj


def text_styles(data, directory):
    """The text styles used, just before the layer directory: 18-byte entries
    (uses, line height, ascent, font id, face bits, pad, size, 6 bytes)."""
    styles = []
    start = directory - 18
    while start >= 0:
        uses, height, ascent, font, face, pad, size = struct.unpack_from(">4H2BH", data, start)
        if not (0 < size <= 500 and 0 < ascent <= height <= 700 and not pad
                and face < 128 and data[start + 12:start + 18] == bytes(6)):
            break
        styles.insert(0, {"uses": uses, "line_height": height, "ascent": ascent, "font_id": font,
                          "bold": bool(face & 1), "italic": bool(face & 2), "size_pt": size})
        start -= 18
    return styles


def read_drawing(blob):
    """Return a drawing's layer information and physical object records."""
    data, source = unwrap(blob)
    if not data.startswith(SIGNATURES) or len(data) < 0x200:
        raise FormatError("truncated or unsupported CAD2D2/CST2D2 header")
    directory, first_heap, names, descriptors = layer_directory(data)
    heaps, library = read_heaps(data, first_heap, len(descriptors))
    heap_end = heaps[-1][1]
    start = find_objects(data, heap_end, descriptors)

    layers = []
    offset = start
    for index, descriptor in enumerate(descriptors):
        end = offset + descriptor[30]
        layers.append({
            "name": names[(descriptor[31] - 8) // 4],
            "id": descriptor[0] & 0x3FFFFFFF,
            "hidden": bool(descriptor[0] & 0x80000000),
            "locked": bool(descriptor[0] & 0x40000000),
            "descriptor_offset": directory + index * LAYER_SIZE,
            "objects": [
                read_object(data, item, heaps) for item in range(offset, end, OBJECT_SIZE)
            ],
        })
        offset = end
    return {
        **source,
        "signature": data[:6].decode("ascii"),
        "data_fork_bytes": len(data),
        "heaps": [{"offset": begin, "bytes": end - begin} for begin, end in heaps],
        "bytes_between_heaps_and_objects": start - heap_end,
        "trailing_data_bytes": len(data) - offset,
        "library": library,
        "text_styles": text_styles(data, directory),
        "layers": layers,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, nargs="+")
    args = parser.parse_args()
    drawings = []
    for path in args.file:
        try:
            drawing = read_drawing(path.read_bytes())
        except (OSError, FormatError, struct.error) as exc:
            parser.exit(1, f"{path}: {exc}\n")
        drawings.append({"file": str(path), **drawing})
    result = drawings[0] if len(drawings) == 1 else drawings
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    raise SystemExit(main())
