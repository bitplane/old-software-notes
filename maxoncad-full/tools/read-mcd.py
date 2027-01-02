#!/usr/bin/env python3
"""Read MaxonCAD drawing records and print their contents as JSON."""

import argparse
import json
import struct
from pathlib import Path

CONTAINERS = {"VARS", "PENS", "LIBS", "FONS", "LYRS", "GO2D", "GRPS"}
GEOMETRY = {
    "LINE": ("x1", "y1", "x2", "y2"),
    "MLIN": ("x1", "y1", "x2", "y2"),
    "CIRC": ("cx", "cy", "radius"),
    "CARC": ("cx", "cy", "radius", "angle1", "angle2"),
    "ELLP": ("cx", "cy", "radius1", "radius2"),
    "EARC": ("cx", "cy", "radius1", "radius2", "angle1", "angle2"),
    "RELL": ("cx", "cy", "radius1", "radius2", "rotation"),
}
LEGACY_GEOMETRY = {1: "LINE", 2: "CIRC", 3: "CARC", 4: "ELLP", 5: "EARC", 6: "RELL"}
MAGIC = {b"MXCDDRAW": "MaxonCAD 2.0 drawing", b"MXCDLIBY": "MaxonCAD 2.0 library"}


def unpack(fmt, data, offset=0):
    return struct.unpack_from(">" + fmt, data, offset)


def read_records(data, version, base=0):
    offset = 0
    while offset < len(data):
        tag, size = unpack("4sI", data, offset)
        kind = tag.decode("latin-1")
        start = offset + 8
        # The length on freehand POLY excludes one four-byte field.
        end = start + size + (4 if kind == "POLY" else 0)
        if end > len(data):
            raise ValueError(f"{kind!r} record runs past its parent at {base + offset}")
        payload = data[start:end]
        record = {"type": kind, "offset": base + offset, "size": size}
        if kind in CONTAINERS:
            record["records"] = list(read_records(payload, version, base + start))
        elif kind == "LAYR":
            layer, flags, pen = unpack("IHH", payload)
            record.update(layer=layer, flags=flags, pen=pen,
                          name=payload[8:].split(b"\0", 1)[0].decode("latin-1"))
        elif kind == "PEN ":
            pen, width, pattern, color = unpack("IHHH", payload)
            record.update(pen=pen, width_index=width, pattern_index=pattern, color_index=color)
        elif kind == "FONT":
            (font,) = unpack("I", payload)
            record.update(font=font, name=payload[4:].rstrip(b"\0").decode("latin-1"))
        elif kind == "LBRF":
            path_end = payload.index(b"\0")
            name_start = (path_end + 2) & ~1
            name_end = payload.index(b"\0", name_start)
            children = (name_end + 2) & ~1
            record.update(path=payload[:path_end].decode("latin-1"),
                          library=payload[name_start:name_end].decode("latin-1"),
                          records=list(read_records(payload[children:], version, base + start + children)))
        elif kind == "SYRF":
            (index,) = unpack("I", payload)
            record.update(index=index, name=payload[4:].split(b"\0", 1)[0].decode("latin-1"))
        elif kind == "SYMB" and version == 1:
            layer, pen, x, y, m00, m01, m10, m11, symbol = unpack("IIff4dI", payload)
            record.update(layer=layer, pen=pen, x=x, y=y, matrix=[[m00, m01], [m10, m11]],
                          symbol=symbol)
        elif kind == "SYDF":
            name_end = payload.index(b"\0")
            fields = (name_end + 2) & ~1
            bounds = unpack("4f", payload, fields)
            children = fields + 16
            record.update(name=payload[:name_end].decode("latin-1"), bounds=bounds,
                          records=list(read_records(payload[children:], version, base + start + children)))
        elif kind == "GRP ":
            group_kind, members = unpack("II", payload, 8)
            header = 62 if group_kind in (6, 7, 8, 9) else 26
            record.update(group_kind=group_kind, members=members,
                          records=list(read_records(payload[header:], version, base + start + header)))
        elif kind in GEOMETRY or kind in {"TEXT", "POIN", "POLY"}:
            geom = 8 if version == 1 else 16
            if version == 2:
                record["group_fields"] = list(unpack("II", payload))
            record["layer"], record["pen"] = unpack("II", payload, geom - 8)
            if kind in GEOMETRY:
                labels = GEOMETRY[kind]
                values = unpack(f"{len(labels)}f", payload, geom)
                record.update(zip(labels, values))
                remainder = payload[geom + 4 * len(labels):]
                if remainder:
                    record["extra"] = remainder.hex()
            elif kind == "POIN":
                x, y, style = unpack("ffI", payload, geom)
                record.update(x=x, y=y, style=style)
            elif kind == "POLY":
                x, y, byte_count = unpack("ffI", payload, geom)
                if byte_count % 8 or geom + 12 + byte_count != len(payload):
                    raise ValueError(f"bad POLY delta byte count at {base + offset}")
                deltas = list(struct.iter_unpack(">ff", payload[geom + 12:]))
                record.update(x=x, y=y, deltas=deltas)
            else:
                x, y, align, height, width, angle, slant, font = unpack("ffIfdffI", payload, geom)
                stop = payload.index(b"\0", geom + 36)
                text = payload[geom + 36:stop]
                styles = payload[stop + 1:stop + 1 + len(text)]
                record.update(x=x, y=y, align=align, height=height, width=width,
                              angle=angle, slant=slant, font=font,
                              text=text.decode("latin-1"), styles=list(styles))
        yield record
        offset = end + (end & 1)
    if offset != len(data):
        raise ValueError(f"missing word padding at {base + len(data)}")


def read_legacy(data):
    """Read the legacy markers and the geometry verified in our fixtures."""
    (leading_word,) = unpack("I", data)
    offset = 4
    layer = None
    records = []

    def legacy_string(start):
        end = data.index(b"\0", start)
        return data[start:end].decode("latin-1"), (end + 4) & ~3

    while offset < len(data):
        (marker,) = unpack("I", data, offset)
        if marker == 0xffffff01:
            settings = unpack("4I", data, offset + 4)
            records.append({"type": "settings", "words": settings})
            offset += 20
        elif marker == 0xffffff0e:
            flags, group_kind, members = unpack("IHH", data, offset + 4)
            records.append({"type": "group_definition", "flags": flags,
                            "group_kind": group_kind, "members": members})
            offset += 12
        elif marker == 0xffffff0b:
            path, end = legacy_string(offset + 4)
            name, offset = legacy_string(end)
            records.append({"type": "library_reference", "path": path, "library": name})
        elif marker == 0xffffff0d:
            name, offset = legacy_string(offset + 4)
            records.append({"type": "symbol_reference", "name": name})
        elif marker == 0xffffff0c:
            offset += 4
        elif marker == 0xffffff03:
            layer, attrs = legacy_string(offset + 4)
            flags, pen = unpack("HH", data, attrs)
            records.append({"type": "layer", "name": layer, "flags": flags, "pen": pen})
            offset = attrs + 4
        elif marker == 0xffffff04:
            layer = None
            offset += 4
        elif marker == 0xffffff02:
            offset += 4
            if offset != len(data):
                raise ValueError(f"bytes after legacy end marker at {offset}")
            return {"format": "MaxonCAD 1.x", "leading_word": leading_word, "records": records}
        elif marker >> 24 == 0x08:
            x, y, words, mode = unpack("iiIh", data, offset + 4)
            end = offset + 16 + 2 * words
            if words == 0 or mode != 1 - words or (words - 1) % 4 or end > len(data):
                return {"format": "MaxonCAD 1.x", "leading_word": leading_word,
                        "records": records, "undecoded": {"offset": offset, "word": f"{marker:08x}"}}
            deltas = list(struct.iter_unpack(">ii", data[offset + 18:end]))
            records.append({"type": "POLY", "layer": layer, "x": x, "y": y, "deltas": deltas})
            offset = (end + 3) & ~3
        elif marker >> 24 == 0x0a:
            x, y, *matrix, symbol = unpack("ii9I", data, offset + 4)
            records.append({"type": "SYMB", "layer": layer, "x": x, "y": y,
                            "matrix_words": matrix, "symbol": symbol})
            offset += 48
        elif marker >> 24 in (0x09, 0x49):
            grouped = marker >> 24 == 0x49
            start = offset + (8 if grouped else 4)
            x, y, align, height, width, angle = unpack("6i", data, start)
            start += 24
            end = data.index(b"\0", start)
            text = data[start:end].decode("latin-1")
            length = end - start + 1
            padded = (length + 3) & ~3  # text and style bytes are each padded to four
            styles = data[start + padded:start + padded + length - 1]
            record = {"type": "TEXT", "layer": layer, "x": x, "y": y, "align": align,
                      "height": height, "width": width, "angle": angle, "text": text,
                      "styles": list(styles)}
            if grouped:
                (record["group"],) = unpack("I", data, offset + 4)
            records.append(record)
            offset = start + 2 * padded
        elif marker >> 24 in (*LEGACY_GEOMETRY, 0x41):
            grouped = marker >> 24 == 0x41
            tag = "LINE" if grouped else LEGACY_GEOMETRY[marker >> 24]
            labels = GEOMETRY[tag]
            geometry_offset = offset + (8 if grouped else 4)
            fields = unpack(f"{len(labels)}i", data, geometry_offset)
            record = {"type": tag, "layer": layer, "record_word": f"{marker:08x}",
                      "width_index": (marker >> 16) & 255,
                      "pattern_index": (marker >> 8) & 255, "color_index": marker & 255}
            if grouped:
                (record["group"],) = unpack("I", data, offset + 4)
            record.update(zip(labels, fields))
            records.append(record)
            offset = geometry_offset + 4 * len(fields)
        else:
            return {"format": "MaxonCAD 1.x", "leading_word": leading_word,
                    "records": records, "undecoded": {"offset": offset, "word": f"{marker:08x}"}}
    raise ValueError("missing legacy end marker")


def read_legacy_library(data):
    """Read the 1.x symbol-library markers and its verified line entries."""
    leading_word, _ = unpack("II", data)
    offset = 8
    symbols = []
    while offset < len(data):
        (marker,) = unpack("I", data, offset)
        if marker == 0xffffff08 and offset + 4 == len(data):
            return {"format": "MaxonCAD 1.x library", "leading_word": leading_word,
                    "records": symbols}
        if marker != 0xffffff09:
            raise ValueError(f"expected a legacy symbol definition at {offset}")
        end = data.index(b"\0", offset + 4)
        name = data[offset + 4:end].decode("latin-1")
        bounds_offset = (end + 4) & ~3
        bounds = unpack("4i", data, bounds_offset)
        children = []
        symbols.append({"type": "symbol_definition", "name": name,
                        "bounds": bounds, "records": children})
        offset = bounds_offset + 16
        while offset < len(data):
            (word,) = unpack("I", data, offset)
            if word == 0xffffff0a:
                offset += 4
                break
            if word >> 16 != 1:
                return {"format": "MaxonCAD 1.x library", "leading_word": leading_word,
                        "records": symbols, "undecoded": {"offset": offset, "word": f"{word:08x}"}}
            x1, y1, x2, y2 = unpack("4i", data, offset + 4)
            children.append({"type": "LINE", "x1": x1, "y1": y1, "x2": x2, "y2": y2})
            offset += 20
    raise ValueError("missing legacy library end marker")


def read_drawing(data):
    kind = MAGIC.get(data[:8])
    if kind is None:
        if data[4:8] == b"\xff\xff\xff\x01":
            return read_legacy(data)
        if data[4:8] == b"\xff\xff\xff\x07":
            return read_legacy_library(data)
        raise ValueError("unknown drawing signature")
    version, length = unpack("II", data, 8)
    if version not in (1, 2):
        raise ValueError(f"unsupported MaxonCAD drawing version {version}")
    if length != len(data) - 16:
        raise ValueError("drawing payload length does not match the file size")
    return {"format": kind, "version": version,
            "records": list(read_records(data[16:], version, 16))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("drawing", type=Path)
    path = parser.parse_args().drawing
    try:
        result = read_drawing(path.read_bytes())
        print(json.dumps(result, indent=2, allow_nan=False))
    except (OSError, ValueError, struct.error) as error:
        parser.exit(1, f"{path.name}: {error}\n")


if __name__ == "__main__":
    main()
