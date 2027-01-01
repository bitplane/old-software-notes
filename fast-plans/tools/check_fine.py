#!/usr/bin/env python3
"""Compare what fpread reads in testdata/fine with the numbers that were typed. Usage: check_fine.py FINE_DIR"""
import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fpread

D = sys.argv[1]
bad = done = 0

def recs(name, t=None):
    head, r = fpread.read(os.path.join(D, name if "." in name else name + ".DB0"))
    assert head[0] == len(r), (name, "record count")
    r = [x for x in r if x["type"] < 32000]
    return r if t is None else [x for x in r if x["type"] == t]

def eq(name, what, got, want):
    global bad, done
    done += 1
    if got != want:
        bad += 1
        print("MISMATCH", name, what, "got", got, "typed", want)

size = lambda r: (abs(r["x2"] - r["x1"]), abs(r["y2"] - r["y1"]))
for n in "right left up down red blue thick dashed dotted dotdash moved".split():
    r = recs("line-" + n, 1)[0]
    eq(n, "length", size(r), (0, 10000) if n in ("up", "down") else (10000, 0))
for n, k, v in [("red", "colour", 255), ("blue", "colour", 0xFF0000), ("thick", "weight", 2), ("dashed", "style", 1),
                ("dotted", "style", 2), ("dotdash", "style", 3)]:
    eq(n, k, recs("line-" + n, 1)[0][k], v)
eq("rot90", "size (1 mm off allowed)", abs(size(recs("line-rotated-90", 1)[0])[1] - 10000) <= 1, True)
eq("rot30", "size", size(recs("line-rotated-30", 1)[0]), (8660, 5000))
eq("twice", "n", len(recs("line-right-twice", 1)), 2)
eq("copy", "n", len(recs("line-copy-paste", 1)), 2)
for n in ("empty", "line-erased", "line-undone"):
    eq(n, "objects", len(recs(n)), 0)
eq("circle", "size", size(recs("circle", 6)[0]), (10000, 10000))
for n in ("rectangle", "rectangle-red", "rectangle-dashed", "rectangle-thick"):
    eq(n, "size", size(recs(n, 7)[0]), (10000, 6000))
eq("rect-red", "colour", recs("rectangle-red", 7)[0]["colour"], 255)
eq("rect-thick", "weight", recs("rectangle-thick", 7)[0]["weight"], 2)
for n, rad in (("roundrect-r1000", 1000), ("roundrect-r2000", 2000)):
    r = recs(n, 8)[0]; eq(n, "size+radius", size(r) + (r["radius"],), (10000, 6000, rad))
for n, k in (("multiline-3", 3), ("multiline-50", 50), ("multiline-typed-200", 2), ("lines-grid-198", 198)):
    eq(n, "lines", len(recs(n, 1)), k)
for n, t, text, extra in [("text", 4, "SAMPLE", {}), ("text-left-end", 24, "SAMPLE", {}),
        ("text-vertical", 4, "SAMPLE", {"angle": 2700}), ("text-vertical-left", 24, "SAMPLE", {"angle": 2700}),
        ("text-red", 4, "SAMPLE", {"colour": 255}), ("text-24pt", 4, "SAMPLE", {"points": 24}),
        ("text-regular", 4, "SAMPLE", {"weight": 400}), ("text-italic", 4, "SAMPLE", {"weight": 400}),
        ("text-courier", 4, "SAMPLE", {"font": "Courier"}), ("text-changed", 4, "CHANGED", {}),
        ("text-empty", 4, "text", {}), ("text-spaces", 24, "  two  spaces 1 2 ", {}),
        ("text-accents", 4, "caf\u00e9 \u00e5ngstr\u00f6m \u00df \u00a3 \u00bd \u00b1", {}),
        ("text-79", 24, ("abcdefghij1234567890" * 4)[:79], {})]:
    r = recs(n, t)[0]
    eq(n, "text", r["text"], text)
    for k, v in extra.items():
        eq(n, k, r[k], v)
eq("two-lines", "texts", [r["text"] for r in recs("text-two-lines", 24)], ["first line", "second line"])
for n, side in (("line-text-above", "above"), ("line-text-below", "below")):
    eq(n, "text", recs(n, 35)[0]["text"], "SAMPLE")
for n, v in (("dim-horizontal", "5005"), ("dim-vertical", "5000"), ("dim-typed", "4321")):
    eq(n, "text", recs(n, 35)[0]["text"], v)
walls = lambda n: recs(n, 1000)
for n in ("base-veneer240", "base-cavity275", "base-walls100", "three-floors"):
    eq(n, "ground walls", sorted(w["length"] for w in walls(n) if w["floor"] == 50), [5000, 5000, 8000, 8000])
for n, w in (("base-veneer240", 240), ("base-cavity275", 275), ("base-walls100", 100)):
    eq(n, "width", walls(n)[0]["width"], w)
eq("three-floors", "floors", sorted({w["floor"] for w in walls("three-floors")}), [50, 51, 52])
eq("above-four", "lengths", [w["length"] for w in walls("walls-secondary-above-four")], [8000, 5000, 8000, 5000])
for n in ("wall-one-below", "wall-one-above"):
    eq(n, "length", [w["length"] for w in walls(n)], [6000])
eq("angled", "directions", [w["direction"] for w in walls("wall-angled")], [900, 1511])
for n, w, lens in (("intwall-75", 75, [2000]), ("intwall-110", 110, [2000]), ("intwall-corner", 110, [2000, 1500])):
    r = recs(n, 1500)
    eq(n, "width", [x["width"] for x in r], [w] * len(lens))
    eq(n, "lengths", [max(size(x)) for x in r], lens)
for n, lab in (("window-bottom-1728", ["1728 w x 1152 h"]), ("window-bottom-900x600", ["900 w x 600 h"]),
               ("window-bottom-no-sizes", [])):
    eq(n, "label", [r["text"] for r in recs(n, 35)], lab)
for n in ("room-named", "room-named-no-sizes"):
    eq(n, "name", [r["lines"][0].split("Arial")[-1] for r in recs(n, 36)], ["bed"])
for n, k in (("symbol-once", 1), ("symbol-twice", 2), ("symbol-rotated-90", 1)):
    want = (1000, 2000) if "90" in n else (2000, 1000)
    r = recs(n, 7)
    eq(n, "count", len(r), k)
    for x in r:
        got = size(x)
        eq(n, "size (1 mm off allowed)", all(abs(a - b) <= 1 for a, b in zip(got, want)), True)
eq("symbol-source", "size", size(recs("symbol-source", 7)[0]), (2000, 1000))
eq("msm", "size", size(recs("test block.MSM", 7)[0]), (2000, 1000))
eq("feet", "length in 1/24 inch", recs("feet-line-12ft-6half", 1)[0]["length"], 3612)
eq("text-80", "font (damaged record)", recs("text-80", 24)[0]["font"], "Q")
print(f"{done} comparisons, {bad} mismatches")
