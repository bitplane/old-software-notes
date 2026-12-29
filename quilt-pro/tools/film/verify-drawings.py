#!/usr/bin/env python3
"""Check the filmed take's native geometry and PostScript measurements."""
from collections import Counter, defaultdict
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(sys.argv[1]) / "programs/quilt-pro/new/notes/tools"))
from quiltpro import place, read

root = Path(sys.argv[2])
blue = (0, 0, 192)
white = (255, 255, 255)
red = (192, 0, 0)


def bounds(points):
    x, y = zip(*points)
    return min(x), min(y), max(x), max(y)


block = read(root / "PINWHEEL.BLK")
assert block["kind"] == "BLK" and block["ended"]
assert block["title"] == "Rocker pinwheel"
assert Counter((s["type"], s["brush_rgb"]) for s in block["shapes"]) == {
    (407, blue): 4, (407, white): 4,
}
assert bounds(p for shape in block["shapes"] for p in shape["points"]) == (500, 500, 3500, 3500)
assert all((2000, 2000) in shape["points"] for shape in block["shapes"])

project = read(root / "ROCKER.PRJ")
assert project["kind"] == "PRJ" and project["ended"]
assert project["title"] == "Rocker lap quilt"
layout = project["layout"]
expected = {
    "block_width": 12, "block_height": 12, "border_width": 2, "sash_width": 1,
    "across": 3, "down": 4, "border": True, "sashing": True, "on_point": False,
}
assert all(layout[key] == value for key, value in expected.items())
blocks = defaultdict(list)
for shape, points in place(project):
    if shape["type"] == 407:
        blocks[shape["section"]].append((shape, points))
    else:
        assert shape["brush_rgb"] == red
assert len(blocks) == 12
block_bounds = set()
for instance in blocks.values():
    assert Counter(shape["brush_rgb"] for shape, _ in instance) == {blue: 4, white: 4}
    block_bounds.add(bounds(p for _, points in instance for p in points))
assert block_bounds == {
    (x, y, x + 12, y + 12)
    for x in (2, 15, 28)
    for y in (2, 15, 28, 41)
}

for named in ("QUILT", "YARDAGE", "TRIANGLE"):
    data = (root / "printed" / f"{named}.PS").read_bytes()
    assert data.lstrip(b"\x04").startswith(b"%!PS-Adobe-3.0")
    assert b"%%Pages: 1" in data and b"%%EOF" in data

yardage = (root / "printed/YARDAGE.PS").read_bytes()
assert b"42 inches wide by 55 inches high" in yardage
assert yardage.count(b"48 Patches") == 2 and b"41 Patches" in yardage
assert yardage.count(b"1 1/2 Yards") == 2 and b"0 5/8 Yards" in yardage
template = (root / "printed/TRIANGLE.PS").read_bytes()
assert b"12 inches wide by 12 inches high" in template
assert b"0 -1800 1800 1800 -1800 0 3 PP" in template
# This driver records drawing coordinates in 300ths of an inch.
assert b"1943 593 M" in template and b"2018 518 M" in template
print("Eight joined triangles, twelve correctly placed blocks and all three print files verified.")
