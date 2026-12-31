"""Read a CNC-Trailblazer 3 .SRC or numbered .Snn source into plain data."""

import argparse
from decimal import Decimal, InvalidOperation
import json
from pathlib import Path
import re


SIGNED_DECIMAL = rb"([+-]\d+\.\d{11})"
PLOT_RECORD = re.compile(
    rb"(G\d{2})" + SIGNED_DECIMAL * 8 + rb"([+-]\d{2})" + SIGNED_DECIMAL * 4
)


def dos_text(data):
    return data.decode("cp437")


def read_geometry(row):
    fields = row.split()
    record = {"raw": dos_text(row)}
    if len(fields) == 5:
        try:
            values = [Decimal(field.decode("ascii")) for field in fields[1:]]
        except (UnicodeDecodeError, InvalidOperation):
            return record
        record.update(kind=dos_text(fields[0]), values=values)
    return record


def read_plot(row):
    match = PLOT_RECORD.fullmatch(row)
    if match is None:
        return {"raw": dos_text(row)}
    opcode, *fields = match.groups()
    flags = dos_text(fields[8])
    circles = []
    for group in (fields[4:8], fields[9:]):
        values = [Decimal(value.decode("ascii")) for value in group]
        if values[2]:
            circles.append(dict(zip(("x", "y", "radius", "angle_rad"), values)))
    return {
        # sign, direction digit (1 = counterclockwise), pick digit (1 = line, 0 = circle)
        "ccw_selected": flags[1] == "1",
        "picked": "circle" if flags[2] == "0" else "line",
        "circles": circles,
        "opcode": dos_text(opcode),
        "end": [Decimal(value.decode("ascii")) for value in fields[:2]],
        "ij": [Decimal(value.decode("ascii")) for value in fields[2:4]],
        "geometry_a": [Decimal(value.decode("ascii")) for value in fields[4:8]],
        "flags": flags,
        "geometry_b": [Decimal(value.decode("ascii")) for value in fields[9:]],
    }


def read_src(path):
    """Return geometry, ordered plot rows, window bounds and raw per-row code."""
    rows = Path(path).read_bytes().removesuffix(b"\x1a").splitlines()
    try:
        plot_at = rows.index(b"PLOT")
        size_at = rows.index(b"SIZE", plot_at + 1)
        code_at = size_at + 5
        if rows[code_at] != b"ADD CODE":
            raise ValueError("expected ADD CODE after four SIZE values")
        max_x, min_x, max_y, min_y = (
            Decimal(row.decode("ascii").strip()) for row in rows[size_at + 1 : code_at]
        )
    except (IndexError, UnicodeDecodeError, InvalidOperation, ValueError) as exc:
        raise ValueError(f"{path}: invalid Trailblazer 3 source sections") from exc

    return {
        "geometry": [read_geometry(row) for row in rows[:plot_at]],
        "plot": [read_plot(row) for row in rows[plot_at + 1 : size_at]],
        "window": {"min_x": min_x, "max_x": max_x, "min_y": min_y, "max_y": max_y},
        "added_code": [dos_text(row) for row in rows[code_at + 1 :]],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    args = parser.parse_args()
    try:
        drawing = read_src(args.source)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"{exc}\n")
    print(json.dumps(drawing, indent=2, default=str))


if __name__ == "__main__":
    main()
