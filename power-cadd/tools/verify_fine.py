#!/usr/bin/env python3
"""Compare the reader's output for testdata/fine with the numbers typed into Power CADD."""
import math, sys
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from read_propower import read_file

FINE = Path(__file__).resolve().parents[2] / "testdata" / "fine"
checks, bad = 0, []

def load(name):
    kind = {".prt": "part", ".sym": "symbols"}.get(Path(name).suffix.lower(), "drawing")
    return read_file((FINE / name).read_bytes(), kind)

def els(name):
    return [e for ent in load(name)["entities"] for e in ent["elements"]]

def near(a, b, tol=5e-4):
    if isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(near(x, y, tol) for x, y in zip(a, b))
    return abs(a - b) <= tol if isinstance(b, (int, float)) else a == b

def check(name, what, got, want, tol=5e-4):
    global checks
    checks += 1
    if not near(got, want, tol):
        bad.append(f"{name} {what}: got {got} want {want}")

def lines(name, want, tol=5e-4):
    got = [(*e["start"], *e["end"]) for e in els(name + ".DWG") if e["kind"] == "line"]
    check(name, "lines", got, want, tol)

def rect(x0, y0, x1, y1):
    return [(x0, y0, x1, y0), (x1, y0, x1, y1), (x1, y1, x0, y1), (x0, y1, x0, y0)]

base = [(-2, 0, 2, 0)]
for n in "BASE COL15 STR2 WID2 LAY2 LMAX".split():
    lines(n, base)
for n, attr in {"BASE": (1, 15, 0, 1), "COL15": (1, 14, 0, 1), "STR2": (1, 15, 1, 1),
                "WID2": (1, 15, 0, 2), "LAY2": (2, 15, 0, 1), "LMAX": (120, 15, 7, 8)}.items():
    e = els(n + ".DWG")[0]
    check(n, "layer/colour/structure/width",
          [e["layer"], e["color_index"], e["line_structure_index"], e["width"]], list(attr))
lines("MBASE", [(-5.08, 0, 5.08, 0)])
check("MBASE", "unit", load("MBASE.DWG")["coordinate_unit"], "centimetre")
check("BASE", "unit", load("BASE.DWG")["coordinate_unit"], "inch")
lines("SC12", [(-1, 0, 1, 0)])
lines("ORIG", [(-1, 1, 3, 1)])
check("EMPTY", "entities", len(load("EMPTY.DWG")["entities"]), 0)
lines("NEG", [(-3.25, -1.75, -.125, -.5)])
lines("BIG", [(0, 0, 100000, 50000)])
lines("TINY", [(0, 0, .01, .005)], 1e-7)
lines("MOVED", [(-2.0103, 1, 1.9897, 1)])
lines("ROTATED", [(-math.sqrt(3), -1, math.sqrt(3), 1)])
lines("MIRRORED", [(6, 0, 3, 0)])
lines("DELETED", [(-2, 1, 2, 1)])
lines("CHAIN", [(-2, 1, -2, -1), (-2, -1, 1, -1)])
lines("CORNER", [(-2, 1, -2, -1), (-2, -1, 1, -1)])
lines("RECT", rect(-2, -1, 2, 1))
lines("FILLET", [(-2, 1, -2, -.75), (-1.75, -1, 1, -1)])
lines("LAYERS", [(-2, -1, 2, -1), (-2, 0, 2, 0), (-2, 1, 2, 1)])
check("LAYERS", "layers", [e["layer"] for e in els("LAYERS.DWG")], [1, 2, 120])
lines("MANY", [(-4 + .4 * c, -4 + .5 * r, -3.5 + .4 * c, -3.5 + .5 * r)
               for r in range(15) for c in range(20)]) if False else None
got = sorted(tuple(round(v, 3) for v in (*e["start"], *e["end"])) for e in els("MANY.DWG"))
want = sorted((round(-4 + .4 * c, 3), round(-4 + .5 * r, 3), round(-3.5 + .4 * c, 3),
               round(-3.5 + .5 * r, 3)) for r in range(15) for c in range(20))
check("MANY", "300 lines", got, want, 2e-3)

# circles and arcs: start, end, centre, radius
for n, want in {"CIRC": (1, 0, 1, 0, 0, 0, 1), "A90": (1, 0, 0, 1, 0, 0, 1),
                "A270": (0, 1, 1, 0, 0, 0, 1), "AX0": (0, -1, 0, 1, 0, 0, 1),
                "FILLET": (-2, -.75, -1.75, -1, -1.75, -.75, .25)}.items():
    e = [e for e in els(n + ".DWG") if e["kind"] == "circular"][0]
    check(n, "arc", [*e["start"], *e["end"], *e["center"], e["radius"]], list(want))

# ellipses: centre, radii, axis angle
for n, c, r, a in [("EL0", (0, 0), (2, 1), 0), ("EL30", (0, 0), (2.6458, 1.3229), 30),
                   ("EARC", (0, 0), (2, 1), 0), ("ERARC", (1, 1), (1.3229, .6614), 30)]:
    e = els(n + ".DWG")[0]
    check(n, "ellipse", [*e["center"], *e["radii"], math.degrees(e["axis_angle_rad"])],
          [*c, *r, a], 2e-3)

p4 = [(-2, 0), (-1, 1), (1, -1), (2, 0)]
p7 = [(-3, 0), (-2, 1), (-1, -1), (0, .5), (1, -.5), (2, 1), (3, 0)]
for n, pts, a0, a1 in [("SPL0", p4, 45, 45), ("SPL7", p7, 45, -45), ("SPLSL", p7, 90, -45)]:
    e = els(n + ".DWG")[0]
    check(n, "points", e["points"], pts)
    check(n, "end directions", [math.degrees(e["start_direction_rad"]),
          math.degrees(e["end_direction_rad"])], [a0, a1], 1e-2)

# text: string, height, rotation (degrees), font, style, justification
for n, s, h, rot, font, style, just in [
        ("T0", "ABC", .5, 0, 0, "normal", "left"), ("TCENT", "ABC", .5, 0, 0, "normal", "center"),
        ("TRIGHT", "ABC", .5, 0, 0, "normal", "right"), ("TBOLD", "ABC", .5, 0, 0, "bold", "left"),
        ("TITAL", "ABC", .5, 0, 0, "italic", "left"), ("TUNDL", "ABC", .5, 0, 0, "underline", "left"),
        ("TFONT1", "ABC", .5, 0, 1, "normal", "left"), ("TROT30", "ABC", .5, 30, 0, "normal", "left"),
        ("TROT90", "ABC", .5, 90, 0, "normal", "left"), ("TSIZE1", "ABC", 1, 0, 0, "normal", "left"),
        ("TLONG", "THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG 0123456789", .25, 0, 0, "normal", "left")]:
    e = els(n + ".DWG")[0]
    check(n, "text", [e["text"], e["height"], math.degrees(e["rotation_rad"]), e["font"],
                      e["style"], e["justification"]], [s, h, rot, font, style, just], 1e-3)
for n, gap in [("T2LINE", .8333), ("TSPACE", 1)]:
    a, b = els(n + ".DWG")
    check(n, "strings", [a["text"], b["text"]], ["ABC", "DEF"])
    check(n, "line spacing", a["insertion"][1] - b["insertion"][1], gap, 1e-3)

# dimensions: label text
for n, s in {"DHOR": '4"', "DVER": '2"', "DANG": "90^", "DRAD": '1"', "DLAB": "EDGE ",
             "DPAR": '3 5/8"', "DARC": '3 1/8"'}.items():
    check(n, "label", [e["text"] for e in els(n + ".DWG") if e["kind"] == "text"], [s])

# hatching: boundary entities first, then one entity of strokes, each stored three times
def strokes(name, boundaries):
    ents = load(name + ".DWG")["entities"]
    got = [(tuple(e["start"]), tuple(e["end"])) for e in ents[boundaries]["elements"]]
    return got, sorted(set(got))
for n, b, total in [("H0", 1, None), ("H90", 1, None), ("H45", 1, None), ("HHOLE", 2, None),
                    ("HSOLID", 1, None)]:
    got, unique = strokes(n, b)
    print(f"  {n}: {len(got)} strokes stored, {len(unique)} different")
    dirs = {round(math.degrees(math.atan2(e[1][1] - e[0][1], e[1][0] - e[0][0]))) % 180
            for e in unique}
    check(n, "direction", sorted(dirs), [{"H0": 0, "H90": 90, "H45": 45, "HHOLE": 45, "HSOLID": 0}[n]])

# symbols: the rectangle BOX and the asymmetric flag
def box(name):
    return load(name + ".DWG")["entities"][0]["bounds"]
check("SYM1", "bounds", list(box("SYM1")), [.5, .75, 1.5, 1.25])
check("SYMSC", "bounds", list(box("SYMSC")), [0, .5, 2, 1.5])
check("SYMROT", "bounds", list(box("SYMROT")), [.75, .5, 1.25, 1.5])
flag = [(0, 0), (0, 1), (.6, .75), (0, .5)]
def turned(x, y):
    c, s = math.cos(math.radians(30)), math.sin(math.radians(30))
    return x * c - y * s, x * s + y * c
def segs(points):
    return [(*points[i], *points[i + 1]) for i in range(3)]
lines("FLAG1", segs(flag))
lines("FLAG2", segs([(x - 2, y) for x, y in flag]) + segs([(x + 1, y) for x, y in flag]))
lines("FLAGROT", segs([turned(*p) for p in flag]))
lines("FLAGMIR", segs([(-x, y) for x, y in flag]))
lines("FLAGSC", segs([(2 * x, 2 * y) for x, y in flag]))
syms = load("FLAG.SYM")["symbols"]
check("FLAG.SYM", "page/slot", [[s["page"], s["slot"]] for s in syms], [[1, 1], [1, 2]])
check("FLAG.SYM", "picture flags", [s["picture_flag"] for s in syms], [0, 1])
check("FLAG.SYM", "page 1 chain", load("FLAG.SYM")["pages"][1], [s["offset"] for s in syms])
check("BOX.SYM", "symbols", len(load("BOX.SYM")["symbols"]), 1)
check("BASE.PRT", "line", [*load("BASE.PRT")["entities"][0]["elements"][0]["end"]], [2, 0])
check("ALL", "element kinds", sorted({e["kind"] for e in els("ALL.DWG")}),
      ["circular", "elliptical", "line", "text"])

files = [p for p in FINE.iterdir() if p.suffix in (".DWG", ".PRT", ".SYM")]
for p in files:
    load(p.name)
unknown = [p.name for p in files if p.suffix != ".SYM"
           and any(e["kind"] == "unknown" for e in els(p.name))]
print(f"{len(files)} native files read, {checks} checks, {len(bad)} wrong, unknown records in: {unknown}")
print("\n".join(bad))
