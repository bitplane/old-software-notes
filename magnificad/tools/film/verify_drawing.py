#!/usr/bin/env python3
"""Check the structure and measured geometry of the saved film drawing."""
import json
from math import dist
from pathlib import Path
import subprocess
import sys

reader = Path(sys.argv[1])
drawing = Path(sys.argv[2])
project = json.loads(subprocess.check_output([sys.executable, reader, drawing]))
board, rims = project["layers"]
assert project["unit"] == "mm" and project["preferences_reference"] == "None"
assert (board["number"], board["name"], board["state"]) == (0, "Unnamed", 1)
assert (rims["number"], rims["name"], rims["state"]) == (1, "Rims", 1)
assert len(board["entities"]) == 7 and len(rims["entities"]) == 2
outline, *circles = board["entities"]
assert outline["type"] == "rectangle"
assert all(circle["type"] == "circle" for circle in circles + rims["entities"])
assert all(e["line_pattern"] == 65535 for e in board["entities"])
assert all(e["line_pattern"] == 65280 and e["color"] == 9 for e in rims["entities"])

xs, ys = zip(*outline["points"])
width, height = max(xs) - min(xs), max(ys) - min(ys)
assert 315 < width < 325 and 175 < height < 185
cutouts = sorted((e for e in circles if e["parameters"][0] > 40), key=lambda e: e["points"][0])
holes = sorted((e for e in circles if e["parameters"][0] < 6), key=lambda e: e["points"][0])
assert len(cutouts) == 2 and len(holes) == 4
cut_radius = cutouts[0]["parameters"][0]
screw_radius = holes[0]["parameters"][0]
assert 43 < cut_radius < 45 and 3 < screw_radius < 6
assert cut_radius == cutouts[1]["parameters"][0]
assert all(e["parameters"][0] == screw_radius for e in holes)
assert [e["points"][0] for e in cutouts] == [[150, 170], [310, 170]]
outer = sorted(rims["entities"], key=lambda e: e["points"][0])
assert all(dist(rim["points"][0], cutout["points"][0]) < 2 for rim, cutout in zip(outer, cutouts))
gap = dist(*(e["points"][0] for e in outer)) - sum(e["parameters"][0] for e in outer)
assert 38 < gap < 46
assert all(min(xs) + 10 < hole["points"][0][0] < max(xs) - 10 and
           min(ys) + 10 < hole["points"][0][1] < max(ys) - 10 for hole in holes)
for label, elements in (("cutouts", cutouts), ("screw holes", holes), ("rims", outer)):
    print(label)
    for element in elements:
        print("  center", *element["points"][0], "diameter", round(2 * element["parameters"][0], 4))
print(f"Board {width:.4f} × {height:.4f} mm")
print(f"Rim gap {gap:.4f} mm")
