#!/usr/bin/env python3
"""Read Personal Patterns Jackets (.wfs) and Children (.chl, .std) measurement files.

Usage: python3 -I wfsread.py FILE...   Values are printed in inches, as stored.
"""
import struct
import sys

REC = 155
WFS_FIELDS = (
    "back full length", "front full length", "back width across shoulders",
    "front width across shoulders", "centre back length", "centre front length",
    "shoulder length", "back neck", "back shoulder slope", "front shoulder slope",
    "back full body width", "front full body width", "hidden 12",
    "width across shoulder blades", "back waist", "front waist", "front body width",
    "width across chest", "centre front (skirt) length", "centre back (skirt) length",
    "shoulder to apex", "centre to apex", "bottom circumference", "overarm length",
    "underarm length", "biceps", "elbow", "wrist", "hidden 28", "hip", "hidden 30",
    "crotch depth", "outseam",
)
CHL_HEAD = "Personal Patterns Children - Measurements"


def read_wfs(data):
    """A list of (name, sex, {field: inches}), one per 155-byte record."""
    if not data or len(data) % REC:
        raise ValueError("size is not a multiple of %d" % REC)
    records = []
    for at in range(0, len(data), REC):
        rec = data[at:at + REC]
        name = rec[:21].split(b"\0")[0].decode("cp1252", "replace")
        sex = rec[21:22].rstrip(b"\0").decode("cp1252", "replace")
        values = struct.unpack("<33f", rec[23:])
        records.append((name, sex, dict(zip(WFS_FIELDS, values))))
    return records


def read_chl(data):
    """(sex, {label: inches}) from a .chl or Children .std file."""
    lines = data.decode("cp1252", "replace").splitlines()
    if len(lines) < 2 or lines[0] != CHL_HEAD:
        raise ValueError("not a Children measurement file")
    pairs = lines[2:]
    if len(pairs) % 2:
        raise ValueError("label without a value")
    return lines[1], {k: float(v) for k, v in zip(pairs[::2], pairs[1::2])}


def main(paths):
    status = 0
    for path in paths:
        try:
            with open(path, "rb") as f:
                data = f.read()
            if data.startswith(CHL_HEAD.encode()):
                sex, values = read_chl(data)
                print("%s: Children, sex %s" % (path, sex))
                for k, v in values.items():
                    print("  %-28s %.6f" % (k, v))
            else:
                records = read_wfs(data)
                print("%s: Jackets, %d record(s)" % (path, len(records)))
                for name, sex, values in records:
                    print(" %s (sex %s)" % (name, sex or "-"))
                    for k, v in values.items():
                        print("  %-28s %.6f" % (k, v))
        except (OSError, ValueError) as e:
            print("%s: %s" % (path, e), file=sys.stderr)
            status = 1
    return status


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
