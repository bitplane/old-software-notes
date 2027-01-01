#!/usr/bin/env python3
"""Read Campus Draft and ZZ-Draft files into JSON-compatible dictionaries."""

import argparse
import json
import math
from pathlib import Path
import re


class FormatError(ValueError):
    """The file does not have the expected record framing."""


def require(condition, offset, message):
    if not condition:
        raise FormatError(f"0x{offset:x}: {message}")


def uint(data, offset, size):
    return int.from_bytes(data[offset:offset + size], "big")


def mffp(data, offset):
    mantissa = uint(data, offset, 3)
    sign_and_exponent = data[offset + 3]
    if sign_and_exponent & 0x80:
        mantissa = -mantissa
    return math.ldexp(mantissa, (sign_and_exponent & 0x7f) - 88)


def point(data, offset):
    return [mffp(data, offset), mffp(data, offset + 4)]


# The Atari ST character set agrees with code page 437 for the accented letters; these differ.
ATARI = {0x9E: "\u00df", 0xDD: "\u00a7"}


def label(data):
    raw = data.split(b"\0", 1)[0]
    return "".join(ATARI.get(byte) or bytes([byte]).decode("cp437") for byte in raw)


def text_layout(record):
    return {
        "insertion_mm": point(record, 4),
        "angle_degrees": mffp(record, 12),
        "height_mm": mffp(record, 16),
        "slant_field": uint(record, 20, 2),
        "underline_field": uint(record, 22, 2),
    }


DIMENSIONS = {
    13: ("distance_dimension", 6, 74),
    14: ("angular_dimension", 6, 78),
    16: ("circle_dimension", 5, 66),
    17: ("radial_dimension", 2, 42),
}


def entity_fields(record, offset, end):
    tag, subtype, size, attribute = record[:4]
    if subtype != 1:
        return {}
    if tag == 2 and size == 20:
        return {
            "kind": "segment",
            "pen": attribute >> 3,
            "line_style": attribute & 7,
            "start_mm": point(record, 4),
            "end_mm": point(record, 12),
        }
    if tag == 3 and size == 32:
        center = point(record, 4)
        start = point(record, 12)
        return {
            "kind": "arc",
            "pen": attribute >> 3,
            "line_style": attribute & 7,
            "center_mm": center,
            "start_mm": start,
            "radius_mm": math.dist(center, start),
            "sweep_degrees": mffp(record, 28),
        }
    if tag == 10 and size == 24:
        stroke_bytes = uint(record, 4, 4)
        require(stroke_bytes <= end - offset - size, offset, "hatch extends past this block")
        return {
            "kind": "hatch_header",
            "stroke_bytes": stroke_bytes,
            "bounds_mm": [point(record, 8), point(record, 16)],
        }
    if tag == 12 and size > 24:
        return {"kind": "text", **text_layout(record), "text": label(record[24:])}
    if tag in DIMENSIONS:
        name, pair_count, label_at = DIMENSIONS[tag]
        if size > label_at:
            result = {
                "kind": name,
                **text_layout(record),
                "points_mm": [point(record, 26 + 8 * index) for index in range(pair_count)],
                "text": label(record[label_at:]),
            }
            if tag == 14:
                result["measure_angle_degrees"] = mffp(record, 74)
            if tag == 17 and record[25] in (0, 1):
                result["kind"] = ("radius_dimension", "diameter_dimension")[record[25]]
            return result
    return {}


def read_entities(data, offset, end):
    entities = []
    while offset < end:
        require(end - offset >= 4, offset, "incomplete entity header")
        tag, subtype, size, attribute = data[offset:offset + 4]
        require(4 <= size <= end - offset, offset, f"invalid entity size {size}")
        record = data[offset:offset + size]
        entities.append({
            "offset": offset,
            "type": tag,
            "subtype": subtype,
            "size": size,
            "attribute": attribute,
            "raw_hex": record.hex(),
            **entity_fields(record, offset, end),
        })
        offset += size
    return entities


def read_layers(data, offset):
    layers = []
    while offset < len(data):
        require(len(data) - offset >= 40, offset, "incomplete layer header")
        header = data[offset:offset + 40]
        require(header[0] == 30 and header[2] == 40, offset, "invalid layer header")
        start = offset + 40
        end = start + uint(header, 4, 4)
        require(end <= len(data), offset, "layer extends past end of file")
        layers.append({
            "offset": offset,
            "number": uint(header, 8, 4),
            "state": header[1],
            "sheet_mm": point(header, 28),
            "header_hex": header.hex(),
            "entities": read_entities(data, start, end),
        })
        offset = end
    return layers


def read_symbols(data):
    symbols = []
    offset = 0
    while offset < len(data):
        require(len(data) - offset >= 64, offset, "incomplete symbol header")
        header = data[offset:offset + 64]
        require(header[1] == 64, offset, "invalid symbol header size")
        start = offset + 64
        end = start + uint(header, 6, 4)
        require(end <= len(data), offset, "symbol extends past end of file")
        symbols.append({
            "offset": offset,
            "flag": header[0],
            "deleted": header[0] in (254, 255),
            "name": label(header[50:62]),
            "bounds_mm": [point(header, 10), point(header, 18)],
            "references_mm": [point(header, 26), point(header, 34)],
            "header_hex": header.hex(),
            "entities": read_entities(data, start, end),
        })
        offset = end
    return symbols


def read_queue(data):
    slots = data.split(b"\0")
    require(len(slots) == 21 and slots[-1] == b"", 0, "expected 20 terminated queue slots")
    return [
        {"number": index, "path": label(path) if path else None, "raw_hex": path.hex()}
        for index, path in enumerate(slots[:-1], 1)
    ]


def read_plotter_stream(data):
    syntax = "unknown"
    command_pattern = None
    if data.startswith(b"\x1b.I"):
        syntax = "HP-GL"
        command_pattern = rb"\s*(VS|SP|PU|PD)\s*(-?\d+(?:,-?\d+)*)?;\s*"
    elif data.startswith(b";\n\rT0,"):
        syntax = "MP3200"
        command_pattern = rb"\s*(J|M|D)(-?\d+(?:,-?\d+)*)\s*"
    result = {"format": "PLO", "driver_syntax": syntax, "raw_hex": data.hex()}
    if command_pattern is not None:
        commands = []
        for line in data.splitlines():
            if not line.strip():
                continue
            match = re.fullmatch(command_pattern, line)
            if match is None:
                commands.append({"raw_line_hex": line.hex()})
                continue
            opcode, arguments = match.groups()
            commands.append({
                "opcode": opcode.decode("ascii"),
                "arguments": [int(value) for value in arguments.split(b",")] if arguments else [],
            })
        result["commands"] = commands
    return result


def parse(data, kind):
    """Read DRA, PLT, SYM, LST or PLO bytes into a JSON-compatible dictionary."""
    kind = kind.upper().removeprefix(".")
    if kind == "SYM":
        return {"format": kind, "symbols": read_symbols(data)}
    if kind == "LST":
        return {"format": kind, "slots": read_queue(data)}
    if kind == "PLO":
        return read_plotter_stream(data)
    if kind not in {"DRA", "PLT"}:
        raise FormatError(f"unsupported extension {kind!r}")
    require(len(data) >= 24, 0, "incomplete sheet header")
    type_code = 101 if kind == "DRA" else 99
    require(uint(data, 4, 4) == 16 and uint(data, 8, 2) == type_code, 4, f"invalid {kind} sheet header")
    result = {"format": kind, "sheet_mm": point(data, 16), "header_hex": data[:24].hex()}
    if kind == "DRA":
        result["layers"] = read_layers(data, 24)
    else:
        result["entities"] = read_entities(data, 24, len(data))
    return result


def read_campus(path):
    """Read a supported file using its filename extension."""
    path = Path(path)
    return parse(path.read_bytes(), path.suffix)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        result = read_campus(args.file)
    except (OSError, FormatError) as exc:
        parser.exit(1, f"{args.file}: {exc}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
