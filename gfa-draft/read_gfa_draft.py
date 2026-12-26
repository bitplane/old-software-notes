#!/usr/bin/env python3
"""Inspect a GFA-DRAFT plus 3.13 level or symbol and emit JSON."""

import argparse
import json
import re
import struct
from pathlib import Path


RECORD = struct.Struct(">HHH")
COUNTS_PER_MM = 48
LEVEL_MAGIC = 0x0060
GROUP_START = 0x0004
GROUP_END = 0x0000


def point(x, y):
    return {"raw": [x, y], "mm": [x / COUNTS_PER_MM, y / COUNTS_PER_MM]}


def read_stream(data, suffix):
    if len(data) < RECORD.size:
        raise ValueError("file is shorter than a single GFA-DRAFT record")

    first, second, third = RECORD.unpack_from(data)
    if suffix.lower() == ".sym":
        if first != GROUP_START:
            raise ValueError("symbol is missing its opening marker")
        kind = "symbol"
        end = len(data) - len(data) % RECORD.size
    else:
        if first != LEVEL_MAGIC:
            raise ValueError(f"expected level marker 0x0060, got 0x{first:04x}")
        kind = "level"
        end = third * RECORD.size
        if not (1 <= second == third and end <= len(data)):
            raise ValueError(f"inconsistent level counts {second}, {third} in {len(data)} bytes")

    records = []
    lines = []
    glyphs = []
    previous = None
    depth = int(kind == "symbol")
    for offset in range(RECORD.size, end, RECORD.size):
        word, x, y = RECORD.unpack_from(data, offset)
        record = {"offset": offset, "words": [word, x, y]}
        records.append(record)
        low_nibble = word & 0x000F

        if word == GROUP_START:
            depth += 1
            previous = None
            record["kind"] = "group_start"
        elif word == GROUP_END:
            depth -= 1
            previous = None
            record["kind"] = "group_end"
            if kind == "symbol" and depth == 0:
                end = offset + RECORD.size
                break
        elif word & 0xE000 == 0 and low_nibble in (1, 3):
            current = point(x, y)
            record["point"] = current
            record["kind"] = "move" if low_nibble == 1 else "draw"
            if low_nibble == 3 and previous is not None:
                lines.append({
                    "offset": offset,
                    "from": previous,
                    "to": current,
                    "attributes_raw": word & 0xFFF0,
                })
            previous = current
        elif word >> 8 in (0xC0, 0xC2) and word & 1 == 0:
            glyph = {"offset": offset, "point": point(x, y), "code": (word & 0xFF) >> 1}
            if 32 <= glyph["code"] <= 126:
                glyph["ascii"] = chr(glyph["code"])
            glyphs.append(glyph)
            record["kind"] = "glyph"
            previous = None
        else:
            record["kind"] = "unknown"
            previous = None

    if kind == "symbol" and depth != 0:
        raise ValueError("symbol has no closing marker")

    return {
        "kind": kind,
        "header_words": [first, second, third],
        "records": records,
        "lines": lines,
        "glyphs": glyphs,
        "trailing_bytes_hex": data[end:].hex(),
    }


def load(path):
    drawing = read_stream(path.read_bytes(), path.suffix)
    drawing["file"] = path.name
    return drawing


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="a numbered level file or .SYM symbol")
    parser.add_argument(
        "--family", action="store_true", help="inspect every numeric sibling of this level"
    )
    args = parser.parse_args()

    try:
        if args.family:
            if not re.fullmatch(r"\.[0-9]{3}", args.file.suffix):
                raise ValueError("--family expects a numbered level")
            if not args.file.is_file():
                raise FileNotFoundError(args.file)
            paths = sorted(
                path for path in args.file.parent.iterdir()
                if path.is_file() and path.stem.casefold() == args.file.stem.casefold()
                and re.fullmatch(r"\.[0-9]{3}", path.suffix)
            )
            result = {"levels": [load(path) for path in paths]}
        else:
            result = load(args.file)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{parser.prog}: {error}\n")

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
