#!/usr/bin/env python3
"""Read Easy-Draw drawings, bitmaps, patterns and OUTPRINT settings."""

import argparse
import json
from pathlib import Path
import struct

VDI = {
    6: "polyline",
    7: "polymarker",
    8: "text",
    9: "fill area",
    12: "text height",
    13: "text rotation",
    14: "palette entry",
    15: "line type",
    16: "line width",
    17: "line colour",
    18: "marker type",
    19: "marker height",
    20: "marker colour",
    21: "font",
    22: "text colour",
    23: "fill interior",
    24: "fill style",
    25: "fill colour",
    32: "writing mode",
    39: "text alignment",
    104: "fill perimeter",
    106: "text effects",
    107: "text point size",
    108: "line ends",
    112: "user fill pattern",
    113: "user line style",
    129: "clip",
}
GDP = {
    1: "bar",
    2: "arc",
    3: "pie",
    4: "circle",
    5: "ellipse",
    6: "elliptic arc",
    7: "elliptic pie",
    8: "rounded rectangle",
    9: "filled rounded rectangle",
    10: "justified text",
}
ESCAPE_99 = {
    10: "group marker",
    11: "end group",
    49: "no line",
    50: "shadow on",
    51: "shadow off",
    80: "begin figure",
    81: "end figure",
    150: "Easy-Draw metadata 150",
    151: "Easy-Draw group",
    152: "Easy-Draw begin text block",
    153: "Easy-Draw end text block",
    154: "Easy-Draw text break",
    158: "Easy-Draw page settings",
    159: "Easy-Draw metadata 159",
    160: "Easy-Draw metadata 160",
}


def read_gem(data):
    """Read the little-endian GEM records and keep even unrecognized payloads."""
    if len(data) < 30 or data[:2] != b"\xff\xff":
        raise ValueError("missing GEM header")
    length, = struct.unpack_from("<H", data, 2)
    offset = length * 2
    if length < 15 or offset > len(data):
        raise ValueError("invalid GEM header length")
    words = struct.unpack_from(f"<{length}h", data)
    header = {
        "words": words,
        "version": words[2],
        "coordinate_mode": words[3],
        "extents": words[4:8],
        "page_tenths_mm": words[8:10],
        "coordinate_bounds": words[10:14],
        "flags": words[14],
    }
    records = []
    while offset + 2 <= len(data):
        opcode, = struct.unpack_from("<H", data, offset)
        if opcode == 0xffff:
            return {"header": header, "records": records,
                    "trailing_bytes": data[offset + 2:].hex()}
        if offset + 8 > len(data):
            break
        _, npoints, nints, sub = struct.unpack_from("<4H", data, offset)
        end = offset + 8 + (2 * npoints + nints) * 2
        if end > len(data):
            raise ValueError(f"truncated GEM record at 0x{offset:x}")
        points = list(struct.iter_unpack("<hh", data[offset + 8:end - 2 * nints]))
        ints = struct.unpack_from(f"<{nints}h", data, end - 2 * nints)
        name = VDI.get(opcode)
        text_words = ()
        if opcode == 8:
            text_words = ints
        elif opcode == 11:
            name = GDP.get(sub)
            if sub == 10:
                text_words = ints[2:]
        elif opcode == 5 and sub == 99 and ints:
            name = ESCAPE_99.get(ints[0])
        elif opcode == 5 and sub in (23, 101):
            name = "bitmap reference"
            text_words = ints[5:] if sub == 23 else ints[8:]
        record = {"offset": offset, "opcode": opcode, "sub": sub,
                  "name": name, "points": points, "ints": ints}
        if text_words:
            record["string_bytes"] = bytes(word & 255 for word in text_words).hex()
            if all(32 <= word <= 126 or word == 0 for word in text_words):
                record["ascii"] = "".join(chr(word) for word in text_words).rstrip("\0")
        records.append(record)
        offset = end
    raise ValueError("missing GEM end marker")


def read_img(data):
    """Expand the one-plane version 1 IMG written by SuperCharger."""
    if len(data) < 16:
        raise ValueError("truncated IMG header")
    version, length, planes, pattern, xum, yum, width, height = struct.unpack_from(">8H", data)
    offset = length * 2
    if version != 1 or planes != 1:
        raise ValueError("only monochrome version 1 IMG is supported")
    if length < 8 or offset > len(data) or not all((pattern, width, height)):
        raise ValueError("invalid IMG header")
    stride = (width + 7) // 8
    rows = bytearray()
    remaining = height

    def take(count):
        nonlocal offset
        end = offset + count
        if end > len(data):
            raise ValueError("truncated IMG run")
        result = data[offset:end]
        offset = end
        return result

    while remaining:
        repeat = 1
        if data[offset:offset + 3] == b"\x00\x00\xff":
            repeat = take(4)[3]
        if not 1 <= repeat <= remaining:
            raise ValueError("invalid IMG row repeat")
        row = bytearray()
        while len(row) < stride:
            code = take(1)[0]
            if code == 0x80:
                run = take(take(1)[0])
            elif code == 0:
                count = take(1)[0]
                if not count:
                    raise ValueError("unexpected IMG row marker")
                run = take(pattern) * count
            else:
                run = bytes([255 if code & 128 else 0]) * (code & 127)
            if not run or len(row) + len(run) > stride:
                raise ValueError("invalid IMG scan line length")
            row.extend(run)
        rows.extend(row * repeat)
        remaining -= repeat
    header = {"version": version, "header_words": length, "planes": planes,
              "pattern_bytes": pattern, "pixel_microns": [xum, yum],
              "width": width, "height": height,
              "trailing_bytes": data[offset:].hex()}
    return header, bytes(rows)


def read_pat(data):
    """Read the standalone 16 by 16 user pattern in screen row order."""
    if len(data) != 32:
        raise ValueError("a PAT tile must be exactly 32 bytes")
    rows = struct.unpack(">16H", data)
    return {"width": 16, "height": 16, "rows": [f"{row:016b}" for row in rows]}


def read_lis(data):
    """Read an OUTPRINT list of filenames, relative to the list's directory."""
    if len(data) != 480 or data[:10] != b"!!!!Batch\0":
        raise ValueError("unrecognized OUTPRINT list")
    count, = struct.unpack_from(">H", data, 10)
    if count > 36:
        raise ValueError("OUTPRINT list has too many entries")
    names = [data[offset:offset + 13].split(b"\0", 1)[0]
             for offset in range(12, 12 + count * 13, 13)]
    return {"files": [name.decode("ascii", errors="backslashreplace") for name in names]}


def read_opt(data):
    """Read the observed OUTPRINT options layout, retaining unresolved bytes."""
    if len(data) != 204 or data[:12] != b"!!!!!OPTIONS":
        raise ValueError("unrecognized OUTPRINT options")
    wait_index, = struct.unpack_from(">H", data, 14)
    wait_ms, = struct.unpack_from(">I", data, 16)
    return {"screen_wait_index": wait_index, "screen_wait_ms": wait_ms,
            "raw_hex": data.hex()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--pbm", type=Path, help="write decoded IMG pixels to this file")
    args = parser.parse_args()
    try:
        data = args.file.read_bytes()
        settings_readers = {".pat": read_pat, ".lis": read_lis, ".opt": read_opt}
        reader = settings_readers.get(args.file.suffix.lower())
        if reader is not None:
            if args.pbm:
                raise ValueError("--pbm requires an IMG")
            result = reader(data)
        elif data.startswith(b"\xff\xff"):
            if args.pbm:
                raise ValueError("--pbm requires an IMG")
            result = read_gem(data)
        else:
            result, pixels = read_img(data)
            if args.pbm:
                header = f"P4\n{result['width']} {result['height']}\n".encode("ascii")
                args.pbm.write_bytes(header + pixels)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"{args.file}: {exc}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
