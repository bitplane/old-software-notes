#!/usr/bin/env python3
"""Inspect the early little-endian Drafix Windows CAD and SLB formats as JSON."""

import argparse
import json
import struct
from pathlib import Path


class FormatError(ValueError):
    pass


class Cursor:
    def __init__(self, data, start=0, end=None):
        self.data = data
        self.pos = start
        self.end = len(data) if end is None else end

    def take(self, size):
        start = self.pos
        if size < 0 or start + size > self.end:
            raise FormatError(f"truncated field at 0x{start:x}")
        self.pos += size
        return self.data[start:self.pos]

    def number(self, code):
        fmt = "<" + code
        return struct.unpack(fmt, self.take(struct.calcsize(fmt)))[0]

    def byte(self):
        return self.number("B")

    def word(self):
        return self.number("H")

    def text(self, size):
        return self.take(size).decode("cp1252", errors="replace")

    def short_text(self):
        return self.text(self.byte())

    def point(self, code="f"):
        return [self.number(code), self.number(code)]


def chunks(cursor):
    """Yield header-inclusive chunks, whose zero end marker is five bytes."""
    while cursor.pos < cursor.end:
        start = cursor.pos
        tag = cursor.byte()
        size = cursor.number("I")
        if tag == size == 0:
            if cursor.pos != cursor.end:
                raise FormatError(f"data after chunk terminator at 0x{start:x}")
            return
        if not tag or size < 5 or start + size > cursor.end:
            raise FormatError(f"invalid chunk length at 0x{start:x}")
        payload = Cursor(cursor.data, cursor.pos, start + size)
        cursor.pos = payload.end
        yield tag, start, size, payload


def read_header(cursor):
    fields = {}
    while cursor.pos < cursor.end:
        tag = cursor.byte()
        if not tag:
            break
        fields[f"{tag:02x}"] = cursor.short_text()
    if fields.get("0e") != "Drafix Windows CAD":
        raise FormatError("expected an early Drafix Windows CAD header")
    if fields.get("0b") not in {"80", "90", "100"} or fields.get("13") != "FLOAT":
        raise FormatError("this reader covers early FLOAT files (80, 90 and 100)")
    return fields


def read_layers(cursor):
    states = {2: "current", 4: "active"}
    layers = []
    while cursor.pos < cursor.end:
        kind = cursor.byte()
        if not kind:
            break
        if kind not in {1, 2}:
            raise FormatError("unrecognized layer definition")
        index = cursor.word()
        name = cursor.text(15).partition("\0")[0]
        state = cursor.byte()
        layers.append({"index": index, "name": name, "state_code": state,
                       "state": states.get(state), "color_index": cursor.word(),
                       "width": cursor.word(), "style_code": cursor.word(),
                       "description": cursor.short_text() if kind == 2 else ""})
    return layers


def read_entity(cursor, tag):
    flags = cursor.byte()
    mask = cursor.byte()
    modes = {0x66: {2, 0x12, 0x22}, 0x67: {2}, 0x68: {2},
             0x69: {2}, 0x6A: {0x0A}, 0x6B: {2}, 0x6C: {2, 0x0A}}
    mode = flags & ~4
    if mode not in modes.get(tag, set()) or not mask & 1 or mask & 0x82:
        raise FormatError("entity flags outside the decoded subset")

    result = {"flags": flags, "property_mask": mask, "color_index": cursor.word()}
    for bit, name in ((4, "style_code"), (8, "extra_word"), (16, "type_word"),
                      (32, "fill_method_code"), (64, "pattern_word")):
        if mask & bit:
            result[name] = cursor.word()
    if flags & 4:
        result["attributes_visible_code"] = cursor.word()
        result["attributes"] = [
            {"name": cursor.short_text(), "value": cursor.short_text()}
            for _ in range(cursor.word())
        ]

    if tag == 0x66:
        x, y = cursor.point()
        if mode == 0x12:
            end = [x, cursor.number("f")]
        elif mode == 0x22:
            end = [cursor.number("f"), y]
        else:
            end = cursor.point()
        result.update(kind="line", start=[x, y], end=end)
    elif tag in {0x67, 0x68}:
        result.update(kind="arc" if tag == 0x67 else "circle",
                      center=cursor.point(), radius=cursor.number("f"))
        if tag == 0x67:
            result.update(start_radians=cursor.number("f"), sweep_radians=cursor.number("f"))
    elif tag == 0x69:
        kind = result.get("type_word", 0)
        result.update(kind="path", closed=bool(kind & 1), fitted=bool(kind & 16),
                      spline=bool(kind & 8),
                      points=[cursor.point() for _ in range(cursor.word())])
    elif tag == 0x6A:
        result.update(kind="text", point=cursor.point(), height=cursor.number("f"),
                      aspect=cursor.number("f"), angle_radians=cursor.number("f"),
                      text_options_hex=cursor.take(6).hex())
        result["text"] = cursor.text(cursor.word())
    elif tag == 0x6B:
        if result.get("type_word") != 1 or cursor.end - cursor.pos != 173:
            raise FormatError("only the terminal default horizontal dimension is decoded")
        result.update(kind="horizontal_dimension",
                      definition_points=[cursor.point("d"), cursor.point("d")],
                      line_points=[cursor.point("d"), cursor.point("d")],
                      remaining_hex=cursor.take(108).hex())
    elif tag == 0x6C:
        result.update(kind="object", point=cursor.point())
        if mode == 0x0A:
            result.update(scale=cursor.point(), rotation_radians=cursor.number("f"),
                          transform_extra_hex=cursor.take(4).hex())
        result["symbol"] = cursor.short_text()
    return result


def read_entities(cursor):
    entities = []
    while cursor.pos < cursor.end:
        start = cursor.pos
        tag = cursor.byte()
        if tag == 0:
            if cursor.pos != cursor.end:
                entities.append({"offset": start, "trailing_hex": cursor.take(cursor.end - cursor.pos).hex()})
            break
        try:
            entity = read_entity(cursor, tag)
        except FormatError as error:
            entities.append({"offset": start, "tag": tag, "unparsed": str(error),
                             "bytes_hex": cursor.data[start:cursor.end].hex()})
            break
        entities.append({"offset": start, "tag": tag, **entity})
    return entities


def read_symbol(cursor):
    name = cursor.short_text()
    prefix = cursor.take(3)
    if prefix == b"\0\0\0":
        return {"name": name, "entities": read_entities(cursor)}
    return {"name": name, "unparsed": "symbol metadata outside the decoded subset",
            "bytes_hex": (prefix + cursor.take(cursor.end - cursor.pos)).hex()}


def read_native(data):
    result = {"chunks": [], "layers": [], "symbols": [], "entity_layers": []}
    for tag, offset, size, payload in chunks(Cursor(data)):
        result["chunks"].append({"tag": tag, "offset": offset, "size": size})
        if tag == 0x0A:
            result["header"] = read_header(payload)
        elif "header" not in result:
            raise FormatError("missing Drafix file header")
        elif tag == 0x28:
            for kind, start, length, section in chunks(payload):
                result["chunks"].append({"tag": kind, "offset": start, "size": length, "parent": tag})
                if kind == 0x2A:
                    try:
                        result["layers"] = read_layers(section)
                    except FormatError as error:
                        result["layer_table_error"] = str(error)
        elif tag == 0x50:
            result["symbols"].extend(read_symbol(s) for t, _, _, s in chunks(payload) if t == 0x52)
        elif tag == 0x52:
            result["symbols"].append(read_symbol(payload))
        elif tag == 0x64:
            for kind, _, _, layer in chunks(payload):
                if kind == 0xC8:
                    result["entity_layers"].append({"name": layer.short_text(), "entities": read_entities(layer)})
    if "header" not in result:
        raise FormatError("missing Drafix file header")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="Drafix native CAD or SLB file")
    args = parser.parse_args()
    try:
        print(json.dumps(read_native(args.file.read_bytes()), indent=2))
    except (FormatError, OSError) as error:
        parser.exit(1, f"{args.file}: {error}\n")


if __name__ == "__main__":
    main()
