#!/usr/bin/env python3
"""Check the filmed native drawing and the three translator round trips."""
from collections import Counter
import importlib.util
import math
import os
from pathlib import Path
import sys


REPO = Path(os.environ.get("VC_REPO", "oldcad-data"))
READER = REPO / "programs/versacad/new/notes/tools/read2d.py"
spec = importlib.util.spec_from_file_location("read2d", READER)
read2d = importlib.util.module_from_spec(spec)
sys.dont_write_bytecode = True
spec.loader.exec_module(read2d)

CIRCLES = Counter({
    (5, 6.5, 2.5): 1,
    (2, 2, .1875): 1, (8, 2, .1875): 1,
    (2, 7, .1875): 1, (8, 7, .1875): 1,
})
LINES = {
    ((1, 1), (1, 7)), ((1, 1), (9, 1)), ((9, 1), (9, 7)),
}
LABELS = {
    '8"', '10"', "CLOCK FACE BOARD", "3/4 IN PINE", "ARCH RADIUS 4 IN",
    "DIAL OPENING", "5 IN DIAMETER", "CENTER 4 IN FROM", "LEFT, 5 1/2 UP",
    "4 SCREW HOLES", "3/8 IN DIAMETER", "6 X 5 IN CENTERS", "LOWER LEFT HOLE",
    "1 IN FROM LEFT", "AND BOTTOM",
}
DIMENSIONS = {("x", 8, 0, 0), ("y", -4, 10, 0)}
IGES_DIMENSIONS = {("true", 8, 0, 0), ("x", 10, 4, 1.5708)}


def check(path, *, exploded=False, iges=False):
    objects, symbols = read2d.objects(path)
    assert not symbols, (path, symbols)
    labels = {o["text"].strip() for o in objects if o["kind"] == "text"}
    assert labels == LABELS, (path, labels ^ LABELS)

    q = lambda n: round(n, 6)
    lines, circles, arcs, dimensions = set(), Counter(), [], set()
    for o in objects:
        x, y = o["x"], o["y"]
        if o["kind"] == "line":
            endpoints = ((q(x), q(y)), (q(x + o["dx"]), q(y + o["dy"])))
            lines.add(tuple(sorted(endpoints)))
        elif o["kind"] == "ellipse":
            r = q(o["rx"])
            assert r == q(o["ry"]), (path, o)
            if math.isclose(o["start"] % math.tau, o["end"] % math.tau, abs_tol=1e-5):
                circles[q(x), q(y), r] += 1
            else:
                sweep = (o["end"] - o["start"]) * (-1 if o["clockwise"] else 1)
                arcs.append((q(x), q(y), r, sweep % math.tau))
        elif o["kind"] == "dimension":
            dimensions.add((o["axis"], q(o["dx"]), q(o["dy"]), round(o["angle"], 4)))
    assert LINES <= lines, (path, lines)
    assert circles == CIRCLES, (path, circles)
    assert len(arcs) == 1 and arcs[0][:3] == (5, 7, 4), (path, arcs)
    assert math.isclose(arcs[0][3], math.pi, abs_tol=1e-4), (path, arcs)
    if exploded:
        assert not dimensions and len(lines) > len(LINES), (path, dimensions, lines)
    else:
        expected = IGES_DIMENSIONS if iges else DIMENSIONS
        assert lines == LINES and dimensions == expected, (path, lines, dimensions)
        assert len(objects) == 26, (path, len(objects))
    print(f"{path.name}: outline, arch, five circles, both dimensions and all lettering checked"
          + (" (dimension linework)" if exploded else ""))


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    for name in (sys.argv[2:] or ["FACE"]):
        name = name.upper()
        check(folder / f"{name}.2D", exploded=name == "FACED", iges=name == "FACEI")
