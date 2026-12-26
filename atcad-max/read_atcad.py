#!/usr/bin/env python3
"""Read ATcad Max atc drawings and ats symbols. Print the result as JSON."""

import argparse
import json
import math
from pathlib import Path


def number(field: str) -> float:
    value = float(field)
    if not math.isfinite(value):
        raise ValueError(f"invalid finite number {field!r}")
    return value


def record(row: str, line_number: int) -> dict:
    try:
        kind, x, y, a, b, layer = row.split(",")
        kind, layer = int(kind), int(layer)
        x, y, a, b = map(number, (x, y, a, b))
    except ValueError as error:
        raise ValueError(f"line {line_number}: invalid element record") from error

    if kind == 1:
        return {"type": "line", "layer": layer, "start": [x, y], "end": [a, b]}
    if kind == 2:
        return {"type": "rectangle", "layer": layer, "corners": [[x, y], [a, b]]}
    if kind == 3:
        return {
            "type": "circle", "layer": layer, "center": [x, y],
            "radius": a, "unused": b,
        }
    return {"type_code": kind, "layer": layer, "values": [x, y, a, b]}


def read_atcad(path: Path) -> dict:
    """Keep native coordinates, including the downward-positive Y axis."""
    rows = path.read_text(encoding="ascii").splitlines()
    if not rows or rows[0] not in {"atc", "ats"}:
        raise ValueError("expected an atc or ats signature on line 1")
    if rows[0] == "ats":
        return {
            "format": "ats",
            "elements": [record(row, i) for i, row in enumerate(rows[1:], 2)],
        }
    try:
        grid, step, xmax, ymax, xmin, ymin, scale, xoff, yoff, count = rows[1].split(",")
        header = {
            "grid_flag": int(grid),
            "grid_step": number(step),
            "grid_min": [number(xmin), number(ymin)],
            "grid_max": [number(xmax), number(ymax)],
            "zoom": number(scale),
            "view_offset": [int(xoff), int(yoff)],
            "record_count": int(count),
        }
    except (ValueError, IndexError) as error:
        raise ValueError("line 2: invalid drawing header") from error

    count = header["record_count"]
    if count < 0 or len(rows) != count + 3:
        raise ValueError(f"expected {count} elements followed by one terminator record")
    trailer = record(rows[-1], len(rows))
    if trailer.get("type_code") != 0 or trailer["values"] != [0, 0, 0, 0]:
        raise ValueError("expected a type-0 drawing terminator with zero coordinates")
    return {
        "format": "atc",
        "view": header,
        "elements": [record(row, i) for i, row in enumerate(rows[2:-1], 3)],
        "terminator_layer": trailer["layer"],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        drawing = read_atcad(args.file)
    except (ValueError, OSError) as error:
        parser.exit(1, f"{args.file}: {error}\n")
    print(json.dumps(drawing, indent=2))


if __name__ == "__main__":
    main()
