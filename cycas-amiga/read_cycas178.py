#!/usr/bin/env python3
"""Read big-endian CYCAS 1.78 projects, symbols, parts and preferences."""

import argparse
import json
import struct
from pathlib import Path


MAGICS = {
    b"FORMCYB3001\n": "drawing",
    b"FORMCYB3002\n": "symbol",
    b"FORMCYB3003\n": "part",
}
SETTINGS_SIZE = 8408
LAYER_SIZE = 54
KINDS = {
    1: "line", 2: "curve", 3: "text", 4: "dimension",
    5: "wall", 6: "pattern", 9: "3d_mesh", 11: "room",
}


def c_string(data):
    return data.partition(b"\0")[0].decode("latin-1")


def read_settings(data, include_raw):
    if len(data) != SETTINGS_SIZE:
        raise ValueError(f"expected {SETTINGS_SIZE} preference bytes, found {len(data)}")
    revision, scale, active_layer = struct.unpack_from(">IdI", data)
    if revision != 2:
        raise ValueError(f"unsupported preference revision {revision}")
    settings = {
        "revision": revision,
        "drawing_scale_denominator": scale,
        "active_layer": active_layer,
        "size": len(data),
    }
    if include_raw:
        settings["hex"] = data.hex()
    return settings


def read_wall(record):
    corners = [struct.unpack_from(">3d", record, 12 + 26 * i) for i in range(8)]
    edge_count, opening_count = struct.unpack_from(">II", record, 220)
    opening_offset = 302 + 36 * edge_count
    if opening_offset > len(record):
        raise ValueError("wall plan edges exceed record size")
    plan_edges = []
    for i in range(edge_count):
        a_x, a_y, _, b_x, b_y, _ = struct.unpack_from(">2dH2dH", record, 302 + 36 * i)
        plan_edges.append(((a_x, a_y), (b_x, b_y)))
    details = {
        "corners": corners,
        "material": c_string(record[228:302]),
        "plan_edges": plan_edges,
        "opening_count": opening_count,
    }
    if opening_count == 1 and len(record) - opening_offset == 244:
        details["single_opening_corners"] = [
            struct.unpack_from(">3d", record, opening_offset + 26 * i)
            for i in range(8)
        ]
    return details


def read_dimension(record):
    count = struct.unpack_from(">I", record, 66)[0]
    if len(record) != 70 + 84 * count:
        return {}
    points = []
    for index in range(count):
        offset = 70 + 84 * index
        points.append({
            "projected": struct.unpack_from(">2d", record, offset),
            "witness": struct.unpack_from(">2d", record, offset + 18),
            "preceding_value": struct.unpack_from(">d", record, offset + 36)[0],
        })
    return {
        "angle": struct.unpack_from(">d", record, 16)[0],
        "letter_height_mm": struct.unpack_from(">d", record, 24)[0],
        "points": points,
    }


def read_xy_stream(record, count_offset):
    count = struct.unpack_from(">I", record, count_offset)[0]
    start = count_offset + 4
    if start + count * 18 != len(record):
        return []
    return list(struct.iter_unpack(">2dH", record[start:]))


def read_mesh(record):
    vertex_count, face_count = struct.unpack_from(">II", record, 32)
    vertices_start = 42 + face_count * 4
    indices_start = vertices_start + vertex_count * 26
    if indices_start > len(record):
        return {}
    face_sizes = [size for size, in struct.iter_unpack(">I", record[42:vertices_start])]
    if indices_start + sum(face_sizes) * 4 != len(record):
        return {}
    vertices = [struct.unpack_from(">3d", record, vertices_start + i * 26)
                for i in range(vertex_count)]
    faces = []
    for size in face_sizes:
        face = struct.unpack_from(f">{size}I", record, indices_start)
        if any(index >= vertex_count for index in face):
            return {}
        faces.append(face)
        indices_start += size * 4
    return {"material": c_string(record[12:32]), "vertices": vertices, "faces": faces}


def read_record(data, offset, geometry_end, include_raw):
    if offset + 8 > geometry_end:
        raise ValueError(f"short entity header at {offset:#x}")
    kind, flags, word2, layer, size = struct.unpack_from(">BBHHH", data, offset)
    end = offset + size
    if size < 8 or end > geometry_end:
        raise ValueError(f"invalid entity size {size} at {offset:#x}")
    record = data[offset:end]
    entity = {
        "offset": offset,
        "size": size,
        "type": kind,
        "kind": KINDS.get(kind, "unknown"),
        "flag_byte": flags,
        "header_word_2": word2,
        "layer": layer,
    }
    if size >= 12:
        entity["style_hex"] = record[8:12].hex()
    if kind == 1 and size == 48:
        entity["start"] = struct.unpack_from(">2d", record, 12)
        entity["end"] = struct.unpack_from(">2d", record, 30)
    elif kind == 2 and size == 70:
        entity["centre"] = struct.unpack_from(">2d", record, 12)
        entity["radii"] = struct.unpack_from(">2d", record, 30)
        entity["angle_values"] = struct.unpack_from(">3d", record, 46)
    elif kind == 3 and size > 80 and record[-1] == 0:
        entity["anchor"] = struct.unpack_from(">2d", record, 12)
        entity["angle"], entity["height_mm"] = struct.unpack_from(">2d", record, 32)
        entity["text"] = c_string(record[80:])
    elif kind == 4 and size >= 70:
        entity.update(read_dimension(record))
    elif kind == 5 and size >= 302:
        try:
            entity.update(read_wall(record))
        except ValueError as exc:
            entity["wall_decode_note"] = str(exc)
    elif kind == 6 and size >= 86:
        entity["point_stream"] = read_xy_stream(record, 82)
    elif kind == 9 and size >= 42:
        entity.update(read_mesh(record))
    elif kind == 11 and size >= 252:
        entity["label_anchor"] = struct.unpack_from(">2d", record, 12)
        entity["room_number"] = c_string(record[200:220])
        entity["area_factor"] = struct.unpack_from(">d", record, 220)[0]
        entity["point_stream"] = read_xy_stream(record, 248)
    if include_raw:
        entity["hex"] = record.hex()
    return entity, end


def read(data, include_raw=False):
    kind = MAGICS.get(data[:12])
    if kind is None:
        if len(data) == SETTINGS_SIZE and data[:4] == b"\0\0\0\2":
            return {"kind": "preferences", "settings": read_settings(data, include_raw)}
        raise ValueError("unrecognised CYCAS 1.78 header")
    if len(data) < 20:
        raise ValueError("short native header")

    layer_count = struct.unpack_from(">I", data, 12)[0]
    if kind != "drawing" and layer_count:
        raise ValueError("unexpected layer table in symbol or part")
    trailer_size = SETTINGS_SIZE if kind == "drawing" else 4
    geometry_end = len(data) - trailer_size
    offset = 16 + layer_count * LAYER_SIZE
    if offset + 4 > geometry_end:
        raise ValueError("layer table or entity count exceeds file size")

    layers = []
    for start in range(16, offset, LAYER_SIZE):
        row = data[start:start + LAYER_SIZE]
        layer = {"number": row[0], "name": c_string(row[2:])}
        if include_raw:
            layer["hex"] = row.hex()
        layers.append(layer)

    count = struct.unpack_from(">I", data, offset)[0]
    offset += 4
    if count > (geometry_end - offset) // 8:
        raise ValueError("entity count exceeds file size")
    entities = []
    for _ in range(count):
        entity, offset = read_record(data, offset, geometry_end, include_raw)
        entities.append(entity)
    if offset != geometry_end:
        raise ValueError(f"{geometry_end - offset} unaccounted bytes before trailer")

    result = {"kind": kind, "layers": layers, "entities": entities}
    trailer = data[geometry_end:]
    if kind == "drawing":
        result["settings"] = read_settings(trailer, include_raw)
    else:
        result["trailer_hex"] = trailer.hex()
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("drawing", type=Path)
    parser.add_argument("--raw", action="store_true", help="include undecoded bytes as hex")
    args = parser.parse_args()
    try:
        drawing = read(args.drawing.read_bytes(), args.raw)
    except (OSError, ValueError, struct.error) as exc:
        parser.exit(1, f"{args.drawing}: {exc}\n")
    print(json.dumps(drawing, indent=2, ensure_ascii=True))


if __name__ == "__main__":
    main()
