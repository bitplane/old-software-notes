#!/usr/bin/env python3
"""Compare every drawing in testdata/fine with the numbers that were typed when it was made.

Usage: python3 -B -I notes/tools/check-fine.py [testdata/fine]
Each entity is reduced to (type, colour, layer, pattern, weight, flags, geometry).
"""
import importlib.util
import math
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("reader", here / "read-draw-2000.py")
reader = importlib.util.module_from_spec(spec)
spec.loader.exec_module(reader)


def path(*p, c=3, l=0, pat=0, w=0, fl=0):
    return ("path", c, l, pat, w, fl, tuple(p))


def line(x0, y0, x1, y1, **k):
    return path((x0, y0), (x1, y1), **k)


def rect(x, y, w, h, **k):
    return path((x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y), **k)


def tri(*, closed=True, **k):
    p = [(20, 20), (60, 80), (100, 20)]
    return path(*(p + p[:1] if closed else p), **k)


def circle(x, y, r, *, c=3, l=0, pat=0, w=0, fl=0):
    return ("circle", c, l, pat, w, fl, (x, y, r))


def arc(x, y, r, a, b):
    return ("arc", 3, 0, 0, 0, 0, (x, y, r, math.radians(a), math.radians(b)))


def ellipse(x, y, rx, ry, a=0):
    return ("ellipse", 3, 0, 0, 0, 0, (x, y, rx, ry, math.radians(a)))


def text(x, y, s="ABC abc 123", w=5, h=10, a=0, c=3):
    return ("text", c, 0, 0, 0, 0, (x, y, w, h, math.radians(a), s))


def dim(x0, y0, x1, y1, w=5, h=10):
    return ("dimension", 3, 0, 0, 0, 0, (x0, y0, x1, y1, w, h))


def ref(name, x, y, sx=1, sy=1, a=0, c=3):
    return ("part_reference", c, 0, 0, 0, 0, (name, x, y, sx, sy, a))


def polar(x, y, n, deg):
    return line(x, y, x + n * math.cos(math.radians(deg)), y + n * math.sin(math.radians(deg)))


def turned(points, cx, cy, deg):
    s, co = math.sin(math.radians(deg)), math.cos(math.radians(deg))
    return [(cx + (x - cx) * co - (y - cy) * s, cy + (x - cx) * s + (y - cy) * co) for x, y in points]


BASE = line(20, 30, 100, 30)
CIRCLE_B0 = circle(60, 70, 25, l=1)
FILL = dict(fl=1)
BOXDEF = [rect(-50, -40, 40, 30), circle(-30, -25, 10)]
PLACED = ref("BOX", 70, 60, c=0)
SECOND = ref("BOX", 100, 50)
EXPECT = {
    "line-base": [BASE],
    "line-color4": [line(20, 30, 100, 30, c=4)],
    "line-color11": [line(20, 30, 100, 30, c=11)],
    "line-pattern1": [line(20, 30, 100, 30, pat=1)],
    "line-weight3": [line(20, 30, 100, 30, w=3)],
    "line-layer-b0": [line(20, 30, 100, 30, l=1)],
    "line-layer-p0": [line(20, 30, 100, 30, l=15)],
    "colors-all": [line(20, 10 + 6 * i, 100, 10 + 6 * i, c=i) for i in range(16)],
    "patterns-all": [line(20, 15 + 10 * i, 120, 15 + 10 * i, pat=i) for i in range(9)],
    "weights-all": [line(20, 30 + 15 * i, 120, 30 + 15 * i, w=i) for i in range(4)],
    "layers-two": [BASE, CIRCLE_B0],
    "layers-b0-hidden": [BASE, CIRCLE_B0],
    "rect": [rect(20, 20, 60, 40)],
    "polygon-open": [tri(closed=False)],
    "polygon-closed": [tri()],
    "circle": [circle(60, 60, 30)],
    "arc-0-90": [arc(60, 40, 40, 0, 90)],
    "arc-90-0": [arc(60, 40, 40, 90, 0)],
    "arc-300-60": [arc(60, 60, 40, 300, 60)],
    "arc-rotated-30": None,
    "ellipse-wide": [ellipse(80, 60, 40, 20)],
    "ellipse-tall": [ellipse(80, 60, 20, 40)],
    "dim-horizontal": [dim(20, 30, 100, 30)],
    "dim-vertical": [dim(40, 20, 40, 100)],
    "dim-diagonal": [dim(20, 20, 20 + 100 * math.cos(math.radians(30)), 70)],
    "dim-english-30.5": [dim(20, 30, 50.5, 30, 2.17857, 2.17857)],
    "dim-decimal-30.5": [dim(20, 30, 50.5, 30, 2.17857, 2.17857)],
    "dim-feet-80": [dim(20, 30, 100, 30)],
    "dim-feet-80ft6in": [dim(20, 30, 100.5, 30)],
    "part-from-file": [ref("BOX", 100, 60)],
    "dim-font-height20": [dim(20, 30, 100, 30, 5, 20)],
    "freehand": [("path", 3, 0, 0, 0, 8, None)],
    "text-base": [text(20, 60)],
    "text-height20": [text(20, 60, h=20)],
    "text-width10": [text(20, 60, w=10)],
    "text-long": [text(20, 60, "The quick brown fox jumps over the lazy dog, 0123456789 times.", 2, 5)],
    "text-color6": [text(20, 60, c=6)],
    "text-quote": [text(20, 60, 'say "hi" \\\\ back')],
    "text-two": [text(20, 80, "first line"), text(20, 60, "second line")],
    "text-highbyte": [text(20, 60, "\xa8")],
    "text-empty": [BASE],
    **{f"rect-fill-{i}": [rect(20, 20, 80, 60, pat=i, fl=1)] for i in range(8)},
    "circle-filled": [circle(60, 60, 30, **FILL)],
    "polygon-filled": [tri(**FILL)],
    "rect-fill-color6": [rect(20, 20, 80, 60, c=6, **FILL)],
    "overlap": [rect(20, 20, 60, 50, c=5, **FILL), rect(50, 40, 60, 50, c=11, **FILL)],
    "overlap-back": [rect(50, 40, 60, 50, c=11, **FILL), rect(20, 20, 60, 50, c=5, **FILL)],
    "scale-48": [BASE],
    "sheet-336x240": [BASE],
    "origin-negative": [line(-80, -40, 20, -40), circle(-40, 30, 20)],
    "numbers-large": [line(1000, 2000, 901000, 2000), circle(500000, 400000, 250000)],
    "numbers-small": [line(.125, .25, .625, .25), circle(.5, .5, .001), rect(.25, .375, .0625, .03125)],
    "numbers-fraction": [polar(20.125, 33.3333, 77.7777, 12.5), circle(84.1234, 60.5678, 22.2222)],
    "part-one": [PLACED],
    "part-twice": [PLACED, SECOND],
    "part-rotated-30": None,
    "part-width-doubled": [ref("BOX", 155, 50, 2, 1), PLACED],
    "part-mirrored": [ref("BOX", 90, 50, 1, -1, math.pi), PLACED, SECOND],
    "part-nested": [ref("OUTER", 80, 70, c=0)],
    "two-lines": [BASE, line(20, 60, 100, 60)],
    "two-lines-erased": [BASE],
    "line-moved": [line(20, 60, 100, 60)],
    "line-cloned": [BASE, line(20, 60, 100, 60)],
    "rect-base": [rect(40, 30, 60, 40)],
    "rect-rotated-30": None,
    "rect-mirrored": None,
    "many-objects-300": [rect(5 + 8 * i, 5 + 7 * j, 4, 3) for i in range(20) for j in range(15)],
    "ellipse-rotated-30": None,
    "text-rotated-30": None,
}
PARTS = {"part-one": {"BOX": BOXDEF}, "part-twice": {"BOX": BOXDEF}, "part-width-doubled": {"BOX": BOXDEF},
         "part-mirrored": {"BOX": BOXDEF}, "part-rotated-30": {"BOX": BOXDEF}, "part-from-file": {"BOX": BOXDEF}}
HEADER = {"scale-48": ([0, 0, 168, 120], 48), "sheet-336x240": ([0, 0, 336, 240], 1),
          "origin-negative": ([-100, -50, 200, 150], 1), "numbers-large": ([0, 0, 900000, 800000], 1),
          "numbers-small": ([0, 0, 1, .75], 1)}


def reduce(e):
    a = (e["type"], e["color"], e["layer"], e["pattern_field"], e["weight"], e["flags_field"])
    t = e["type"]
    if t == "path":
        g = tuple(map(tuple, e["points"]))
    elif t == "circle":
        g = (*e["center"], e["radius"])
    elif t == "arc":
        g = (*e["center"], e["radius"], *e["angles"])
    elif t == "ellipse":
        g = (*e["center"], *e["radii"], e["angle"])
    elif t == "text":
        g = (*e["anchor"], *e["text_parameters"], e["text"])
    elif t == "dimension":
        g = (*e["start"], *e["end"], *e["dimension_parameters"])
    else:
        g = (e["part"], *e["insertion"], *e["scale"], e["angle"])
    return (*a, g)


def same(a, b):
    if isinstance(a, str) or isinstance(b, str) or a is None:
        return a is None or a == b
    if isinstance(a, (tuple, list)):
        return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    return abs(a - b) <= max(abs(a) * 6e-6, 6e-5)


def match(want, got):
    """The program writes paths in either direction."""
    if same(want, got):
        return True
    return want[0] == "path" == got[0] and same(want[:6], got[:6]) and want[6] is not None and same(want[6], got[6][::-1])


def compare(want, got):
    left = [reduce(e) for e in got]
    for w in want:
        hit = next((g for g in left if match(w, g)), None)
        if hit is None:
            return f"missing {w}; file has {left[:4]}"
        left.remove(hit)
    return f"extra {left[:4]}" if left else ""


def main():
    folder = Path(sys.argv[1] if len(sys.argv) > 1 else here.parent.parent / "testdata" / "fine")
    files = sorted(p for p in folder.iterdir() if p.is_file() and p.suffix != ".hpgl"
                   and p.name not in ("README.md",) and p.suffix not in (".LST", ".part"))
    bad = unchecked = 0
    for p in files:
        d = reader.Reader(p.read_bytes().decode("latin-1")).read()
        msg = ""
        want = EXPECT.get(p.name)
        if want is None:
            unchecked += 1
        else:
            msg = compare(want, d["entities"])
        for part in d["parts"]:
            if part["name"] in PARTS.get(p.name, {}) and not msg:
                msg = compare(PARTS[p.name][part["name"]], part["entities"])
        box, scale = HEADER.get(p.name, ([0, 0, 168, 120], 1))
        if not same(box, d["drawing_bounds"]) or not same(scale, d["scale_field"]):
            msg += f" header {d['drawing_bounds']} {d['scale_field']}"
        if msg:
            bad += 1
            print(p.name, msg)
    print(f"{len(files)} files read, {len(files) - unchecked} compared with typed values, "
          f"{unchecked} read only (turned or mirrored by the program), {bad} differ")


if __name__ == "__main__":
    main()
