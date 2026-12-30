#!/usr/bin/env python3
"""Verify the drawing A9CAD wrote, including exact geometry in its AC1015 DXF."""
from collections import Counter
from pathlib import Path
import struct
import sys

folder = Path(sys.argv[1])
base = folder / "bell-rope-guide-plate"
dwg = base.with_suffix(".dwg").read_bytes()
emf = base.with_suffix(".emf").read_bytes()
assert dwg.startswith(b"AC1015"), "Expected AutoCAD 2000 DWG"
assert struct.unpack_from("<I", emf, 0)[0] == 1 and emf[40:44] == b" EMF", "Invalid EMF header"
assert struct.unpack_from("<I", emf, 48)[0] == len(emf), "Truncated EMF"

lines = base.with_suffix(".dxf").read_text(encoding="ascii").splitlines()
pairs = [(int(code), value.strip()) for code, value in zip(lines[::2], lines[1::2])]
version = pairs.index((9, "$ACADVER"))
assert pairs[version+1] == (1, "AC1015")
entities = []
section = pairs.index((2, "ENTITIES"))
for code, value in pairs[section+1:]:
    if (code, value) == (0, "ENDSEC"):
        break
    if code == 0:
        entities.append((value, {}))
    else:
        entities[-1][1].setdefault(code, value)

assert Counter(kind for kind, _ in entities) == {
    "ARC": 2, "LINE": 6, "CIRCLE": 4, "DIMENSION": 4, "TEXT": 1,
}


def values(fields, codes):
    return tuple(round(float(fields[code]), 7) for code in codes)


arcs = {values(fields, (10, 20, 40, 50, 51)) for kind, fields in entities if kind == "ARC"}
assert arcs == {(0, 0, 3, 0, 180), (0, 0, 1.5, 0, 180)}, arcs
holes = {values(fields, (10, 20, 40)) for kind, fields in entities if kind == "CIRCLE"}
assert holes == {(1.35, 1.8, .25), (2.25, -1.2, .25), (-1.35, 1.8, .25), (-2.25, -1.2, .25)}, holes
legs = {frozenset((values(fields, (10, 20)), values(fields, (11, 21))))
        for kind, fields in entities if kind == "LINE"}
expected_legs = set()
for side in (-1, 1):
    points = [(side * 3, 0), (side * 3, -2), (side * 1.5, -2), (side * 1.5, 0)]
    expected_legs.update(frozenset(segment) for segment in zip(points, points[1:]))
assert legs == expected_legs, legs
dims = [fields for kind, fields in entities if kind == "DIMENSION"]
assert sorted(round(float(fields[42]), 7) for fields in dims) == [.5, 3, 5, 6], dims
assert all(fields[8] == "Dimensions" for fields in dims)
text = next(fields for kind, fields in entities if kind == "TEXT")
assert text[1] == "BELL ROPE GUIDE PLATE / INCHES"
print("DWG and DXF AC1015. Verified both arcs, both legs, four holes, four dimensions, and lettering. EMF header and size valid.")
