#!/usr/bin/env python3
"""Read and inspect PC-CAD 3.31 fixtures with the standard library."""
import argparse
import html
import json
from pathlib import Path
import struct
import sys

MAGIC = b"#PC-CAD " + bytes.fromhex("c3 de b0 c0 cc a7 b2 d9 1a 0a")
HEADER = 0x31
DIRECTORY = 0x180
DATA_START = 0x7E80
NAME_SIZE = 32
SLOT_SIZE = 0x50
BLOCK_SIZE = 2004
BLOCK_DATA = 2000  # the last 4 bytes of a block point to the next one, or are 0
MAX_EXPANDED = 64 * 1024 * 1024
GDS_FIELDS = {
    0x00: (2, 2, "version"), 0x01: (2, 24, "library_dates"),
    0x02: (6, None, "library_name"), 0x03: (5, 16, "units"),
    0x04: (0, 0, "end_library"), 0x05: (2, 24, "cell_dates"),
    0x06: (6, None, "cell_name"), 0x07: (0, 0, "end_cell"),
    0x08: (0, 0, "boundary"), 0x09: (0, 0, "path"),
    0x0A: (0, 0, "reference"), 0x0B: (0, 0, "array"),
    0x0C: (0, 0, "text"), 0x0D: (2, 2, "layer"),
    0x0E: (2, 2, "datatype"), 0x0F: (3, 4, "width"),
    0x10: (3, None, "points"), 0x11: (0, 0, "end_element"),
    0x12: (6, None, "target"), 0x13: (2, 4, "counts"),
    0x16: (2, 2, "text_type"), 0x17: (1, 2, "presentation"),
    0x19: (6, None, "text_string"), 0x1A: (1, 2, "transform"),
    0x1B: (5, 8, "scale"), 0x1C: (5, 8, "angle"),
    0x21: (2, 2, "path_type"), 0x22: (2, 2, "generations"),
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def zero(data, label):
    require(not any(data), f"unexpected nonzero bytes in {label}")


def settings(data):
    """Editor settings saved in the header, found by changing one at a time."""
    return {"hatch_step": struct.unpack_from("<H", data, 0x12)[0],
            "snap_pitch": struct.unpack_from("<i", data, 0x14)[0] / 1000,
            "grid_dots": data[0x18], "grid_factor": data[0x1a], "base_marks": data[0x1e],
            "hatch_display": data[0x22], "reference_contents": data[0x26],
            "element": data[0x30], "text_height": data[0x36], "acute_mode": data[0x3e]}


def fixed_string(data, label):
    text, separator, padding = data.partition(b"\0")
    if separator:
        zero(padding, f"{label} padding")
    return text.decode("cp932")


def expand(data):
    """Expand MSB-first packets, including a terminal repeat without a literal."""
    require(len(data) >= HEADER and data.startswith(MAGIC), "invalid PC-CAD header")
    result = bytearray(data[:HEADER])
    position = HEADER
    while position < len(data):
        flags = data[position]
        position += 1
        for bit in range(7, -1, -1):
            if position == len(data):
                break
            if not flags & (1 << bit):
                count = data[position]
                require(count > 0, f"zero repeat count at 0x{position:x}")
                result.extend(bytes([result[-1]]) * count)
                position += 1
                if position == len(data):
                    break
            result.append(data[position])
            position += 1
        require(len(result) <= MAX_EXPANDED, "expanded file exceeds size limit")
    return bytes(result)


def dates(data):
    return [list(struct.unpack_from("<6H", data, offset)) for offset in (0, 12)]


def point(data, offset):
    return [value / 1000 for value in struct.unpack_from("<2i", data, offset)]


def entity_records(data):
    offset = 0
    while offset < len(data):
        start = offset

        def take(size):
            nonlocal offset
            require(offset + size <= len(data), f"truncated entity at 0x{start:x}")
            raw = data[offset:offset + size]
            offset += size
            return raw

        kind, field = struct.unpack("<2H", take(4))
        deleted = 100 <= kind <= 105
        if deleted:
            kind -= 100
        if kind in (0, 1):
            scale, angle = struct.unpack("<2i", take(8))
            element = {"kind": ("array", "reference")[kind], "reflection": bool(field),
                       "scale": scale / 1_000_000, "angle": angle / 1_000_000}
            require(field in (0, 1), f"unknown reflection flags {field}")
            if kind == 0:
                columns, rows, dx, dy = struct.unpack("<2I2i", take(16))
                element.update(columns=columns, rows=rows, dx=dx / 1000, dy=dy / 1000)
            element["target"] = fixed_string(take(NAME_SIZE), "reference name")
            element["origin"] = point(take(8), 0)
        else:
            require(field <= 63, f"unexpected layer {field}")
            element = {"layer": field}
            if kind == 2:
                zero(take(6), "text reserved fields")
                reflection, = struct.unpack("<H", take(2))
                require(reflection in (0, 1), f"unknown text reflection {reflection}")
                scale, angle, length = struct.unpack("<iiH", take(10))
                element.update(kind="text", reflection=bool(reflection), scale=scale / 1_000_000,
                               angle=angle / 1_000_000, text=take(length).decode("cp932"),
                               origin=point(take(8), 0))
            elif kind in (3, 4, 5):
                element["kind"] = {3: "rectangle", 4: "area", 5: "path"}[kind]
                if kind == 5:
                    end_style, width = struct.unpack("<Hi", take(6))
                    require(end_style in (0, 1), f"unknown line end style {end_style}")
                    element.update(end_style=end_style, width=width / 1000)
                count, = struct.unpack("<H", take(2))
                points = [point(take(8), 0) for _ in range(count)]
                if kind in (3, 4):
                    require(count >= 4 and points[0] == points[-1], "unclosed boundary")
                element["points"] = points
            else:
                raise ValueError(f"unknown native entity type {kind} at 0x{start:x}")
        if deleted:
            element["deleted"] = True
        yield element


def read_cad(raw):
    data = expand(raw)
    require(len(data) >= DATA_START, "truncated directory")
    require(data[0x140] == 0xFF, "missing layer table marker")
    end, names_flag, names_offset = struct.unpack_from("<IBI", data, 0x141)
    require(end + 128 == len(data), f"expanded size mismatch at 0x{end:x}")
    require(names_flag in (0, 0xFF), f"unknown layer name flag 0x{names_flag:02x}")
    zero(data[0x14A:DIRECTORY], "header padding")
    zero(data[end:], "final padding")
    layers = [
        {"id": layer, "colour": data[0x100 + layer] % 14,
         "line_style": data[0x100 + layer] // 14, "fill_flags": data[0xC0 + layer],
         "visible": data[0x40 + layer], "selectable": data[0x80 + layer]}
        for layer in range(64)
    ]
    require(all(layer["line_style"] <= 4 for layer in layers), "unknown layer style")
    cell_data_end = end
    if names_flag:
        require(names_offset + 64 * 20 == end, "invalid layer name table")
        cell_data_end = names_offset
        for layer in layers:
            start = names_offset + layer["id"] * 20
            # bytes after the NUL are leftovers and can be anything
            layer["name"] = data[start:start + 20].split(b"\0")[0].decode("cp932")
    else:
        require(names_offset == 0, "unexpected layer name offset")
    cells = {}
    blocks = []
    for start in range(DIRECTORY, DATA_START, SLOT_SIZE):
        entry = data[start:start + SLOT_SIZE]
        if not any(entry):
            zero(data[start:DATA_START], "unused directory slots")
            break
        name = fixed_string(entry[:NAME_SIZE], "cell name")
        require(name and name not in cells, f"invalid or duplicate cell name {name!r}")
        x0, y0, x1, y1, size, offset = struct.unpack_from("<4i2I", entry, NAME_SIZE)
        stored = bytearray()
        if size:
            block, left = offset, size
            while left > 0:
                require(DATA_START <= block < cell_data_end
                        and (block - DATA_START) % BLOCK_SIZE == 0
                        and block + BLOCK_SIZE <= cell_data_end and block not in blocks,
                        f"invalid block for {name!r}")
                blocks.append(block)
                used = min(left, BLOCK_DATA)
                stored += data[block:block + used]
                zero(data[block + used:block + BLOCK_DATA], f"unused block for {name!r}")
                left -= used
                block, = struct.unpack_from("<I", data, block + BLOCK_DATA)
                require(bool(block) == bool(left), f"broken block chain for {name!r}")
        else:
            require(offset == 0, f"unexpected pointer on empty cell {name!r}")
        records = list(entity_records(bytes(stored)))
        cells[name] = {
            "bounds": [x0 / 1000, y0 / 1000, x1 / 1000, y1 / 1000],
            "dates": dates(entry[56:]), "offset": offset, "size": size,
            "entities": [record for record in records if not record.get("deleted")],
        }
        deleted = [record for record in records if record.get("deleted")]
        if deleted:
            cells[name]["deleted_entities"] = deleted
    require(sorted(blocks) == list(range(DATA_START, cell_data_end, BLOCK_SIZE))
            and cell_data_end - DATA_START == len(blocks) * BLOCK_SIZE,
            "unclaimed or overlapping cell data")
    for cell in cells.values():
        for element in cell["entities"]:
            if "target" in element and element["target"] not in cells:
                element["target_missing"] = True  # the program saves these without complaint
    return {"encoding": "PC-CAD", "expanded_size": len(data), "layers": layers,
            "settings": settings(data),
            "header_hex": data[:0x14A].hex(), "cells": cells}


def read_stream(raw):
    position = 0
    records = []
    depth = "library"
    while position + 4 <= len(raw):
        size, code, dtype = struct.unpack_from(">HBB", raw, position)
        require(size >= 4 and size % 2 == 0 and position + size <= len(raw),
                f"invalid GDSII record length at 0x{position:x}")
        require(code in GDS_FIELDS, f"unknown GDSII record 0x{code:02x} at 0x{position:x}")
        expected_dtype, expected_length, name = GDS_FIELDS[code]
        payload = raw[position + 4:position + size]
        require(dtype == expected_dtype and (expected_length is None
                or len(payload) == expected_length), f"invalid GDSII {name} record")
        if dtype in (1, 2, 3):
            fmt = {1: "H", 2: "h", 3: "i"}[dtype]
            values = [value for value, in struct.iter_unpack(">" + fmt, payload)]
        elif dtype == 5:
            values = []
            for start in range(0, len(payload), 8):
                number = payload[start:start + 8]
                fraction = int.from_bytes(number[1:], "big") / (1 << 56)
                value = fraction * 16.0 ** ((number[0] & 0x7F) - 64)
                values.append(-value if number[0] & 0x80 else value)
        elif dtype == 6:
            values = fixed_string(payload, f"GDSII {name}")
        else:
            values = []
        records.append({"offset": position, "type": name, "values": values})
        position += size
        if name == "cell_dates":
            require(depth == "library", "nested GDSII cell records")
            depth = "cell"
        elif name in {"boundary", "path", "reference", "array", "text"}:
            require(depth == "cell", "GDSII element outside a cell")
            depth = "element"
        elif name == "end_element":
            require(depth == "element", "unmatched GDSII element end")
            depth = "cell"
        elif name == "end_cell":
            require(depth == "cell", "unmatched GDSII cell end")
            depth = "library"
        elif name == "end_library":
            require(depth == "library", "GDSII library closes with open records")
            require(len(raw) - position == 2048, "unexpected GDSII padding length")
            zero(raw[position:], "GDSII tail")
            return {"encoding": "GDSII", "pad_bytes": 2048, "records": records}
    raise ValueError("missing GDSII ENDLIB")


COLOURS = ("#fff", "#0ff", "#f0f", "#ff0", "#f00", "#0f0", "#00f", "#8a8a8a",
           "#008a8a", "#8a008a", "#8a8a00", "#8a0000", "#008a00", "#00008a")
DASHES = ("", "1 .6", ".18 .55", "1 .5 .18 .5", "1 .5 .18 .5 .18 .5")


def svg(drawing, cell_name=None):
    cells = drawing["cells"]
    cell_name = cell_name or ("TOP" if "TOP" in cells else next(iter(cells), None))
    if cell_name is None:
        x0, y0, x1, y1 = 0, 0, 10, 10
    else:
        x0, y0, x1, y1 = cells[cell_name]["bounds"]
    span = max(x1 - x0, y1 - y0, 1)
    margin = span * 0.08
    stroke = span / 450
    body = []
    visited = 0

    def emit(name, level):
        nonlocal visited
        visited += 1
        require(visited <= 10_000, "preview exceeds 10,000 cell placements")
        if level > 11:
            return
        for element in cells[name]["entities"]:
            kind = element["kind"]
            if kind in {"reference", "array"}:
                x, y = element["origin"]
                scale = element["scale"]
                y_scale = -scale if element["reflection"] else scale
                for iy in range(element.get("rows", 1)):
                    for ix in range(element.get("columns", 1)):
                        x_shift = x + ix * element.get("dx", 0)
                        y_shift = y + iy * element.get("dy", 0)
                        body.append(f'<g transform="translate({x_shift},{y_shift}) '
                                    f'rotate({element["angle"]}) scale({scale},{y_scale})">')
                        emit(element["target"], level + 1)
                        body.append("</g>")
                continue
            layer = drawing["layers"][element["layer"]]
            colour = COLOURS[layer["colour"]]
            style = DASHES[layer["line_style"]]
            if kind == "text":
                x, y = element["origin"]
                body.append(f'<text transform="translate({x},{y}) rotate({element["angle"]}) '
                            f'scale(1,-1)" font-family="monospace" '
                            f'font-size="{element["scale"]}" fill="{colour}">'
                            f'{html.escape(element["text"])}</text>')
            else:
                points = " ".join(f"{x},{y}" for x, y in element["points"])
                width = element.get("width", 0) or stroke
                cap = "square" if element.get("end_style") else "butt"
                fill = "none"
                if kind in {"rectangle", "area"} and layer["fill_flags"] & 1:
                    fill = f'url(#hatch{element["layer"]})'
                body.append(f'<polyline points="{points}" stroke="{colour}" '
                            f'stroke-width="{width}" stroke-linecap="{cap}" '
                            f'stroke-dasharray="{style or "none"}" fill="{fill}"/>')

    patterns = []
    for layer in drawing["layers"]:
        colour = COLOURS[layer["colour"]]
        angle = 45 if layer["fill_flags"] & 2 else -45
        hatch_step = 0.7
        patterns.append(f'<pattern id="hatch{layer["id"]}" patternUnits="userSpaceOnUse" '
                        f'width="{hatch_step}" height="{hatch_step}" patternTransform="rotate({angle})">'
                        f'<path d="M0 0V{hatch_step}" stroke="{colour}" stroke-width="{stroke}"/>'
                        '</pattern>')
    if cell_name:
        emit(cell_name, 0)
    view = (x0 - margin, -y1 - margin, x1 - x0 + 2 * margin, y1 - y0 + 2 * margin)
    height = round(800 * view[3] / view[2])
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="800" height="{height}" '
            f'viewBox="{" ".join(map(str, view))}">'
            f'<defs>{"".join(patterns)}</defs><rect x="{view[0]}" y="{view[1]}" '
            f'width="{view[2]}" height="{view[3]}" fill="black"/>'
            '<g transform="scale(1,-1)">' + "\n".join(body) + "</g></svg>\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("drawing", type=Path)
    parser.add_argument("--svg", type=Path, help="save an approximate native drawing preview")
    parser.add_argument("--cell", help="choose a cell in the SVG preview")
    args = parser.parse_args()
    try:
        raw = args.drawing.read_bytes()
        result = read_cad(raw) if raw.startswith(MAGIC) else read_stream(raw)
        if args.svg:
            require(result["encoding"] == "PC-CAD", "SVG preview requires a native file")
            args.svg.write_text(svg(result, args.cell), encoding="utf-8")
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except (OSError, ValueError, struct.error, KeyError) as error:
        sys.exit(f"{args.drawing.name}: {error}")


if __name__ == "__main__":
    main()
