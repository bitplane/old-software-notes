#!/usr/bin/env python3
"""Read Plans CA2D drawings or fonts as a lossless chunk inventory with decoded fields."""

import argparse
import json
import math
import struct
from pathlib import Path

CONTAINERS = {"FORM", "LIST", "CAT ", "PROP"}


def fields(data, fmt, position=0):
    return struct.unpack_from(">" + fmt, data, position)


def floats(data, count, position):
    return tuple(value if math.isfinite(value) else None
                 for value in fields(data, f"{count}f", position))


def points(data, position, count, dimensions):
    coords = floats(data, count * dimensions, position)
    return [coords[i:i + dimensions] for i in range(0, len(coords), dimensions)]


def string(data, position):
    length, = fields(data, "I", position)
    start = position + 4
    end = start + length
    next_position = end + (length & 1)
    if next_position > len(data):
        raise ValueError("short string")
    return data[start:end].removesuffix(b"\0").decode("latin-1"), next_position


def mesh(data):
    flags, kind, count = fields(data, "IHH")
    vertices = points(data, 8, count, 3)
    pos = 8 + 12 * count
    length, = fields(data, "I", pos)
    pos += 4
    end = pos + length
    if end > len(data):
        raise ValueError("face list exceeds mesh")
    faces = []
    while pos < end:
        face_flags, count = fields(data, "HH", pos)
        indices = fields(data, f"{count}H", pos + 4)
        pos += 4 + 2 * count
        if pos > end or any(index >= len(vertices) for index in indices):
            raise ValueError("invalid face bounds or vertex index")
        faces.append({"flags": face_flags, "vertices": indices})
    return {"flags": flags, "kind": kind, "vertices": vertices, "faces": faces}


def text_entity(data):
    flags, = fields(data, "I")
    info = {"flags": flags, "origin": floats(data, 2, 4)}
    pos = 12
    for bit, label in ((2, "width"), (4, "height"), (8, "slant")):
        if flags & bit:
            info[label], = floats(data, 1, pos)
            pos += 4
    if flags & 0x100 and not flags & ~0x10f:
        info["text"], _ = string(data, pos)
    return info


def decode(tag, parent, data):
    if tag == "LINE" and parent == "QLIN":
        flags, count = fields(data, "IH")
        return {"flags": flags, "points": points(data, 6, count, 2)}
    if tag == "PATH" and parent == "QLIN":
        kind, count, flags = fields(data, "HHI")
        return {"kind": kind, "flags": flags, "points": points(data, 8, count, 2)}
    if tag == "LPNT" and parent == "QPNT":
        flags, = fields(data, "I")
        info = {"flags": flags, "position": floats(data, 2, 4)}
        if flags & 2:
            info["extra"] = floats(data, 1, 12)[0]
        return info
    if tag == "LCON" and parent == "QCON":
        flags, = fields(data, "I")
        pos = 16
        info = {"flags": flags, "center": floats(data, 2, 4),
                "radius": floats(data, 1, 12)[0]}
        for bit, label in ((4, "start_angle"), (8, "end_angle"), (16, "angle_0x10"),
                           (32, "value_0x20")):
            if flags & bit:
                info[label], = floats(data, 1, pos)
                pos += 4
        if flags & 0x40:
            info["value_0x40"], = fields(data, "H", pos)
            pos += 2
        if flags & 0x80:
            info["value_0x80"], = fields(data, "H", pos)
        return info
    if tag == "LTXT" and parent == "QTXT":
        return text_entity(data)
    if tag == "LDIM" and parent == "QDIM":
        flags, = fields(data, "I")
        return {"flags": flags, "measured_points": points(data, 4, 2, 2),
                "dimension_line": points(data, len(data) - 16, 2, 2),
                "options_hex": data[20:-16].hex()}
    if tag == "LOBJ" and parent == "QOBJ":
        return mesh(data)
    if tag == "LLST" and parent == "QLST":
        flags, = fields(data, "I")
        info = {"flags": flags}
        pos = 4
        if flags & 1:
            info["name"], pos = string(data, pos)
        if flags & 2:
            info["layer"], = fields(data, "H", pos)
        return info
    if tag in {"LAYR", "ITEM"} and parent == "LYRS":
        flags, = fields(data, "I")
        name, pos = string(data, 4)
        info = {"flags": flags, "name": name, "index": 0}
        if flags & 2:
            info["index"], = fields(data, "H", pos)
            pos += 2
        if flags & 4:
            info["state_code"], = fields(data, "H", pos)
        return info
    if tag == "DPEN" and parent == "PENS":
        flags, = fields(data, "I")
        name, pos = string(data, 4)
        index, red, green, blue = fields(data, "HBBB", pos)
        return {"flags": flags, "name": name, "index": index, "rgb": (red, green, blue)}
    if tag == "STYL":
        flags, = fields(data, "I")
        info = {"flags": flags}
        pos = 4
        for bit, label, fmt in ((1, "layer", "H"), (2, "pen", "H"), (4, "pattern", "H"),
                                (0x10, "value_0x10", "H"), (0x200, "width", "f"),
                                (0x1000, "value_0x1000", "f")):
            if flags & bit:
                info[label], = floats(data, 1, pos) if fmt == "f" else fields(data, fmt, pos)
                pos += struct.calcsize(fmt)
        if pos < len(data):
            info["remainder_hex"] = data[pos:].hex()
        return info
    if tag == "DISP" and parent == "UVAR":
        flags, = fields(data, "I")
        return {"flags": flags, "center": floats(data, 2, 4),
                "scale": floats(data, 1, 12)[0]}
    if tag == "VR3D" and parent == "UVAR":
        flags, = fields(data, "I")
        distance, theta, phi, extra = floats(data, 4, 4)
        return {"flags": flags, "distance": distance, "theta_radians": theta,
                "phi_radians": phi, "extra": extra}
    if tag == "PFNT" and parent == "CA2D":
        flags, = fields(data, "I")
        name, _ = string(data, 4)
        return {"flags": flags, "name": name}
    return None


def read_chunks(data, start, stop, parent=None, depth=0):
    if depth > 100:
        raise ValueError("chunk nesting exceeds 100 levels")
    chunks = []
    while start < stop:
        if stop - start < 8:
            raise ValueError(f"short chunk header at 0x{start:x}")
        ident, length = fields(data, "4sI", start)
        tag = ident.decode("latin-1")
        pos = start + 8
        end = pos + length
        following = end + (length & 1)
        if following > stop:
            raise ValueError(f"{tag} at 0x{start:x} exceeds enclosing chunk")
        chunk = {"tag": tag, "offset": start, "length": length}
        if length & 1:
            chunk["padding_hex"] = data[end:following].hex()
        if tag in CONTAINERS:
            if length < 4:
                raise ValueError(f"{tag} at 0x{start:x} has no form type")
            form = data[pos:pos + 4].decode("latin-1")
            chunk.update(form=form, children=read_chunks(data, pos + 4, end, form, depth + 1))
        else:
            payload = data[pos:end]
            chunk["raw_hex"] = payload.hex()
            try:
                info = decode(tag, parent, payload)
            except (ValueError, struct.error) as exc:
                chunk["decode_error"] = str(exc)
            else:
                if info is not None:
                    chunk["decoded"] = info
        chunks.append(chunk)
        start = following
    return chunks


def read_plans(data):
    """Return the root FORM CA2D node, with offsets relative to the start of data."""
    if data[:4] != b"FORM" or data[8:12] != b"CA2D":
        raise ValueError("expected FORM CA2D")
    roots = read_chunks(data, 0, len(data))
    if len(roots) != 1:
        raise ValueError("expected a single FORM CA2D")
    return roots[0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(read_plans(args.file.read_bytes()), indent=2, allow_nan=False))
    except (OSError, ValueError) as exc:
        parser.exit(1, f"{args.file}: {exc}\n")


if __name__ == "__main__":
    main()
