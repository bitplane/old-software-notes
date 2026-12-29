#!/usr/bin/env python3
"""Read geometry from Drafix 1.00 Atari DWG and DFXPORT ASCII into JSON."""
import argparse
import json
import math
import struct
from pathlib import Path


class FormatError(ValueError):
    """The file is unsupported, malformed or incomplete."""


PROJECT_FIELDS = ("title", "project", "company", "number", "revision", "draftsman")
ENTITY_TYPES = {1: "line", 2: "arc", 4: "ptmark", 8: "note", 16: "poly"}


def numbers(data, fmt, offset):
    try:
        return struct.unpack_from(">" + fmt, data, offset)
    except struct.error as error:
        raise FormatError(f"truncated data at 0x{offset:x}") from error


def take(data, offset, count):
    result = data[offset:offset + count]
    if len(result) != count:
        raise FormatError(f"truncated data at 0x{offset:x}")
    return result


def text_field(raw):
    return raw.split(b"\0", 1)[0].decode("latin-1")


def xy(x, y, units=1.0):
    return [x / units, y / units]


def read_symbol(data, offset, units):
    """Symbol insert (0x20) or definition header (0x40): 33 bytes, then names."""
    layer, pen, _, flags = take(data, offset + 1, 4)
    x, y, a, b = numbers(data, "4f", offset + 5)
    end = data.index(b"\0", offset + 33)
    name = data[offset + 33:end].decode("latin-1")
    return layer, pen, flags, (x / units, y / units, a / units, b / units), name, end + 1


def read_binary_entities(data, offset, units, definition=False):
    entities = []
    trailer_size = 5
    while True:
        kind = take(data, offset, 1)[0]
        if kind == 0 and definition:
            return entities, offset
        if kind == 0x20:
            layer, pen, flags, (x, y, scale, angle), name, offset = read_symbol(data, offset, units)
            offset = data.index(b"\0", offset) + 2  # second copy of the name, one spare byte
            entities.append({"kind": "symbol", "layer": layer, "pen": pen, "flags": flags,
                             "name": name, "point": [x, y], "scale": scale, "angle": angle})
            continue
        if kind == 0:
            if take(data, offset, 2) == b"\0\0" and data[offset + 2:offset + 3][:1] and data[offset + 2] in ENTITY_TYPES:
                # Two zero bytes separate runs of records (before polygons, and
                # after records added by Modify/Copy).
                offset += 2
                trailer_size = 3
                continue
            if take(data, offset, trailer_size) == b"\0" * trailer_size:
                return entities, offset + trailer_size
            raise FormatError(f"invalid end marker or unsupported separator at 0x{offset:x}")
        if kind not in ENTITY_TYPES:
            raise FormatError(f"unsupported record 0x{kind:02x} at 0x{offset:x}")
        layer, pen, attribute, flags = take(data, offset + 1, 4)
        entity = {"kind": ENTITY_TYPES[kind], "layer": layer, "pen": pen,
                  "flags": flags}
        if kind == 8:
            entity["font"] = attribute  # 0 Block ... 6 Greek / Math, order of the Font list
        elif kind != 4:
            entity["linetype"] = attribute
        if kind == 1:
            x1, y1, x2, y2 = numbers(data, "4f", offset + 5)
            entity.update(start=xy(x1, y1, units), end=xy(x2, y2, units))
            size = 22
        elif kind == 2:
            x, y, radius, start, end = numbers(data, "5f", offset + 5)
            entity.update(center=xy(x, y, units), radius=radius / units,
                          start_angle=start / units, sweep_angle=end / units)
            size = 26
        elif kind == 4:
            x, y, height, angle = numbers(data, "4f", offset + 5)
            entity.update(marker=attribute, point=xy(x, y, units),
                          height=height / units, angle=angle / units)
            size = 22
        elif kind == 8:
            x, y, height, angle = numbers(data, "4f", offset + 5)
            count, = numbers(data, "H", offset + 21)
            raw_text = take(data, offset + 27, count).decode("latin-1")
            # Each tested line begins with a pair of lettering codes.
            lines = raw_text.splitlines()
            if any(len(line) < 2 for line in lines):
                raise FormatError(f"unsupported note encoding at 0x{offset:x}")
            entity.update(point=xy(x, y, units), height=height / units, angle=angle / units,
                          lines=[line[2:] for line in lines],
                          lettering_codes=[line[:2] for line in lines])
            size = 29 + count
        else:
            count, = numbers(data, "H", offset + 11)
            coords = numbers(data, f"{count * 2}f", offset + 17)
            entity.update(points=[xy(x, y, units)
                                  for x, y in zip(coords[::2], coords[1::2])],
                          poly_fields=list(numbers(data, "3H", offset + 5)))
            size = 18 + count * 8
        take(data, offset, size)
        entities.append(entity)
        offset += size


def read_dwg(data):
    """Read the tested Atari big-endian version 100 drawings."""
    if not data.startswith(b"Drafix-II gpsi/lgp"):
        raise FormatError("missing Drafix-II signature")
    version, units = numbers(data, "Hf", 0x20)
    if version != 100:
        raise FormatError(f"unsupported Atari drawing version {version}")
    if not math.isfinite(units) or units <= 0:
        raise FormatError("invalid drawing unit factor")
    envelope = take(data, 0x362, 8)
    if not envelope.startswith(b"Gdbg"):
        raise FormatError("missing Gdbg envelope at 0x362")
    symbols, start = [], 0x36a
    if envelope[4:] != b"\0" * 4:
        # Symbol definitions: 0x40 header, name, one spare byte, member records.
        offset = 0x368
        while data[offset:offset + 1] == b"\x40":
            *_, box, name, offset = read_symbol(data, offset, units)
            members, offset = read_binary_entities(data, offset + 1, units, definition=True)
            symbols.append({"name": name, "box": list(box), "entities": members})
            while data[offset:offset + 1] == b"\0":
                offset += 1
        if not symbols:
            raise FormatError("unsupported Gdbg envelope")
        start = offset
    entities, end = read_binary_entities(data, start, units)
    if end != len(data):
        raise FormatError(f"unexpected data at 0x{end:x} after end marker")
    project = {name: text_field(take(data, 0x5e + 32 * step, 32))
               for step, name in enumerate(PROJECT_FIELDS)}
    return {"format": "atari-dwg", "version": version, "native_units_per_inch": units,
            "project": project, "symbols": symbols, "entities": entities}


def read_sym(data):
    """Read a disk symbol: two zero bytes, spare byte, one definition, a zero."""
    *_, box, name, offset = read_symbol(data, 3, 4.0)  # no unit factor stored; 4 as in DWGs
    members, end = read_binary_entities(data, offset + 1, 4.0, definition=True)
    if end + 1 != len(data):
        raise FormatError(f"unexpected data at 0x{end:x} in symbol file")
    return {"format": "atari-sym", "name": name, "box": list(box), "entities": members}


def read_ascii(data):
    """Read the matching records in a DFXPORT 1.00c ASCII export."""
    lines = iter(enumerate(data.decode("latin-1").splitlines(), 1))

    def get():
        try:
            return next(lines)
        except StopIteration as error:
            raise FormatError("truncated ASCII export") from error

    def values(converters):
        line_number, line = get()
        tokens = line.split()
        if len(tokens) != len(converters):
            raise FormatError(f"wrong field count at line {line_number}")
        try:
            return [convert(token) for convert, token in zip(converters, tokens)]
        except ValueError as error:
            raise FormatError(f"invalid field at line {line_number}") from error

    if get()[1] != "header":
        raise FormatError("missing ASCII header")
    project = {name: get()[1] for name in PROJECT_FIELDS}
    entities = []
    while True:
        line_number, kind = get()
        if kind == "eof":
            if any(line.strip() for _, line in lines):
                raise FormatError("unexpected data after ASCII eof")
            return {"format": "dfxport-ascii", "project": project,
                    "entities": entities}
        if kind == "line":
            layer, pen, style, x1, y1, x2, y2 = values([int] * 3 + [float] * 4)
            fields = {"linetype": style, "start": xy(x1, y1), "end": xy(x2, y2)}
        elif kind == "arc":
            layer, pen, style, x, y, radius, start, end = values(
                [int] * 3 + [float] * 5)
            fields = {"linetype": style, "center": xy(x, y), "radius": radius,
                      "start_angle": start, "sweep_angle": end}
        elif kind == "ptmark":
            layer, pen, marker, x, y, height, angle = values(
                [int] * 3 + [float] * 4)
            fields = {"marker": marker, "point": xy(x, y), "height": height,
                      "angle": angle}
        elif kind == "note":
            layer, pen, style, option, x, y, height, angle, count = values(
                [int] * 4 + [float] * 4 + [int])
            if count < 0:
                raise FormatError(f"negative note line count at line {line_number}")
            fields = {"font": style, "note_option": option, "point": xy(x, y),
                      "height": height, "angle": angle,
                      "lines": [get()[1] for _ in range(count)]}
        elif kind == "poly":
            layer, pen, style, *options, count = values([int] * 9)
            if count < 0:
                raise FormatError(f"negative polygon point count at line {line_number}")
            fields = {"linetype": style, "poly_options": options,
                      "points": [values([float, float]) for _ in range(count)]}
        else:
            raise FormatError(f"unsupported ASCII record {kind!r} at line {line_number}")
        entities.append({"kind": kind, "layer": layer, "pen": pen, **fields})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        data = args.file.read_bytes()
        drawing = (read_dwg(data) if data.startswith(b"Drafix-II") else
                   read_sym(data) if data.startswith(b"\0\0\0\x40") else read_ascii(data))
        print(json.dumps(drawing, indent=2, allow_nan=False))
    except (OSError, ValueError) as error:
        parser.exit(1, f"{args.file}: {error}\n")


if __name__ == "__main__":
    main()
