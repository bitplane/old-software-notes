#!/usr/bin/env python3
"""Read coordinates from the default-style line-only JustCad 4.00 fixtures."""

import argparse
import json
import math
import struct
from pathlib import Path

# The two observed JCD files share this 103-byte default drawing header.
DEFAULT_HEADER = bytes.fromhex(
    "00004042000040420000803f000000000000003e"
    + "00" * 57
    + "ffff0001000000180000000d00"
    + "4d532053616e73205365726966"
)
RECORD_SIZE = 90
COORDINATES = struct.Struct("<4f")
DEFAULT_LINE_STYLE = bytes.fromhex("ffff0001000000010000000000")


def read_lines(data):
    if not data.startswith(DEFAULT_HEADER):
        raise ValueError("Expected the observed JustCad 4.00 default drawing header.")
    records = data[len(DEFAULT_HEADER):]
    if not records or len(records) % RECORD_SIZE:
        raise ValueError("Expected one or more complete 90-byte line records.")

    lines = []
    for offset in range(0, len(records), RECORD_SIZE):
        record = records[offset:offset + RECORD_SIZE]
        if record[77:] != DEFAULT_LINE_STYLE or any(record[24:77]):
            raise ValueError(f"Unsupported record layout at file offset {offset + len(DEFAULT_HEADER)}.")
        x1, y1, x2, y2 = COORDINATES.unpack_from(record)
        if not all(math.isfinite(value) for value in (x1, y1, x2, y2)):
            raise ValueError("Line coordinates must be finite.")
        lines.append([[x1 / 12, -y1 / 12], [x2 / 12, -y2 / 12]])
    return {"units": "inches", "lines": lines}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("drawing", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(read_lines(args.drawing.read_bytes()), indent=2))
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
