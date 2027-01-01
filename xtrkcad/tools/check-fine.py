#!/usr/bin/env python3
"""Compare what xtrkcad.py reads from testdata/fine with the numbers typed or intended when drawing. Run: python3 -B check-fine.py"""
import sys, math
from pathlib import Path
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
import xtrkcad

FINE = here.parent.parent / "testdata" / "fine"
count = 0
bad = []


def layout(name):
    return xtrkcad.read_layout(FINE / (name + ".xtc"))


def near(a, b, tol=0.03):
    return abs(a - b) <= tol


def check(name, what, ok):
    global count
    count += 1
    if not ok:
        bad.append(f"{name}: {what}")


def segs(data, tag):
    return [(o, s) for o in data["objects"] for s in o.get("segments", []) if s["tag"] == tag]


def lines(name, expected, color=0, width=0):
    d = layout(name)
    got = [s for _, s in segs(d, "L")]
    check(name, "line count", len(got) == len(expected))
    for s, (x1, y1, x2, y2) in zip(got, expected):
        check(name, f"line {x1, y1, x2, y2}", near(s["x"], x1) and near(s["y"], y1) and near(s["x2"], x2) and near(s["y2"], y2))
        check(name, "colour and width", s["color"] == color and s["width"] == width)


def arc(name, radius, cx, cy, start, sweep):
    s = segs(layout(name), "A")[0][1]
    check(name, "arc", near(s["radius"], radius) and near(s["x"], cx) and near(s["y"], cy)
          and near(s["start"], start, .01) and near(s["sweep"], sweep, .01))


BASE = [(10, 10, 30, 20)]
lines("line-black", BASE)
lines("line-red", BASE, color=0xFF0000)
lines("line-width1", BASE, width=8)
lines("line-width10", BASE, width=80)
lines("line-width3-at-zoom-in", [(24.7083, 22.6875, 37.2083, 22.6875)], width=12)
lines("line-zero-length", [(20, 20, 20, 20)])
lines("line-fraction", [(10.25, 10.75, 30.5, 20 + 1 / 12)])
lines("polyline-open", [(10, 10, 20, 25), (20, 25, 30, 10), (30, 10, 40, 25)])
lines("triangle-closed", [(10, 10, 30, 10), (30, 10, 20, 25), (20, 25, 10, 10)])
lines("box", [(10, 10, 30, 10), (30, 10, 30, 22), (30, 22, 10, 22), (10, 22, 10, 10)])
arc("circle", 8, 20, 20, 0, 360)
arc("arc-quarter", 10, 20, 20, 90, 90)
arc("arc-across-0deg", math.hypot(10, 10), 20, 10, 315, 90)
arc("arc-270deg", 10, 20, 20, 270, 270)

for name, text, size, x in [
        ("text-small", "ABC", 36, 20), ("text-medium", "ABC", 72, 20), ("text-large", "ABC", 144, 20),
        ("text-font-courier", "ABC", 72, 20), ("text-basesize12", "ABC", 12, 20),
        ("text-quotes", 'Say "stop" now', 72, 10),
        ("text-long", "The quick brown fox jumps over the lazy dog. " * 3, 36, 2),
        ("text-accents", "a\u00e0b\u00e8c\u00fcd\u00f1e\u00e7f\u00f8g\u00b5h\u00b1i\u00bdj\u00d7k\u00e4l\u00df\u00b0", 72, 10)]:
    o = layout(name)["objects"][0]
    check(name, f"text {ascii(o.get('text'))}", o.get("text") == text)
    check(name, "size and place", o["size"] == size and near(o["x"], x) and near(o["y"], 20))
check("text-empty", "no object", layout("text-empty")["objects"] == [])
note = layout("note-empty-modified")["objects"][0]
check("note-empty-modified", "length 0 at (20,20)", note["tag"] == "NOTE" and note["text_length"] == 0 and near(note["x"], 20))

for name, layers in [("layers-1-2-3", [0, 1, 2]), ("layers-2-3-hidden", [0, 1, 2]), ("layer-10", [9]),
                     ("track-straight-layer5", [4])]:
    check(name, "layers", [o["layer"] for o in layout(name)["objects"]] == layers)

L1, L2 = (10, 10, 30, 20), (10, 30, 30, 30)
for name, origins, angle, layers in [
        ("ops-base-two-lines", [(0, 0), (0, 0)], 0, [0, 0]), ("ops-one-deleted", [(0, 0)], 0, [0]),
        ("ops-moved", [(5, 5), (0, 0)], 0, [0, 0]), ("ops-rotated", [(30, -10), (0, 0)], 270, [0, 0]),
        ("ops-moved-negative", [(-12, -12), (0, 0)], 0, [0, 0]),
        ("ops-copy-paste", [(0, 0), (0, 0), (-9.6469, -9.6469)], 0, [0, 0, 0]),
        ("ops-moved-to-layer4", [(0, 0), (0, 0)], 0, [3, 0]), ("ops-delete-undone", [(0, 0), (0, 0)], 0, [0, 0])]:
    o = layout(name)["objects"]
    check(name, "origins", len(o) == len(origins) and all(near(a["x"], x) and near(a["y"], y) for a, (x, y) in zip(o, origins)))
    check(name, "angle and layers", near(o[0]["angle"], angle) and [a["layer"] for a in o] == layers)
check("ops-one-deleted", "the other line keeps ID 2", layout("ops-one-deleted")["objects"][0]["id"] == 2)

d = layout("titles-set")
check("titles-set", "titles", d["title1"] == "Signal box plan" and d["title2"] == "Second title line")
d = layout("room-48x24")
check("room-48x24", "room", d["room"] == {"width": 48.0, "height": 24.0})
for name, scale in [("track-straight", "N"), ("track-scale-nn3", "Nn3"), ("track-scale-ho", "HO"), ("titles-set", "N")]:
    o = layout(name)["objects"][0]
    check(name, "scale", o["scale"] == scale and layout(name)["scale"] == scale)
for name in ["track-straight", "track-straight-layer5", "titles-set", "room-48x24", "track-scale-nn3", "track-scale-ho"]:
    e = [s for _, s in segs(layout(name), "E")]
    check(name, "straight ends", near(e[0]["x"], 10) and near(e[0]["y"], 10) and near(e[1]["x"], 30) and near(e[1]["y"], 10))

for name, cx, cy, r in [("track-curve-left", 10, 30, 20), ("track-curve-right", 10, 10, 20),
                        ("track-curve-across-0deg", 20, 0, 14.125), ("track-curve-split", 10, 30, 20)]:
    for o in layout(name)["objects"]:
        check(name, "centre and radius", near(o["x"], cx) and near(o["y"], cy) and near(o["radius"], r))
check("track-curve-split", "two linked pieces", len(segs(layout("track-curve-split"), "T")) == 2)
for name, r in [("track-turntable-d10", 0), ("track-turntable-3stalls", 3)]:
    d = layout(name)
    t = d["objects"][0]
    check(name, "turntable", t["tag"] == "TURNTABLE" and near(t["x"], 40) and near(t["y"], 24) and near(t["radius"], 5))
    check(name, "stalls", len(t["segments"]) == r)
for name, n in [("track-join-noease", 0), ("track-join-sharp", 2), ("track-join-broad", 2), ("track-scurve-easement", 1)]:
    j = [o for o in layout(name)["objects"] if o["tag"] == "JOINT"]
    check(name, "joint count", len(j) == n)
    if name == "track-scurve-easement":
        check(name, "S-curve flag", j[0]["s_curve"] == 1)
    elif n:
        want = (9.75, 7.0) if name.endswith("sharp") else (16.5, 11.75)
        check(name, "R and L", all(near(o["R"], want[0]) and near(o["L"], want[1]) and o["s_curve"] == 0 for o in j))

P55 = "Peco-55 "
for name, places, angle, label in [
        ("turnout-medium-right", [(20, 20)], 0, P55 + "Medium Right SL-E395F"),
        ("turnout-medium-left", [(20, 20)], 0, P55 + "Medium Left SL-E396F"),
        ("turnout-medium-right-45deg", [(30, 20)], -45, P55 + "Medium Right SL-E395F"),
        ("turnout-wye", [(20, 20)], 0, P55 + "Wye SL-1797"),
        ("crossing-8deg", [(20, 20)], 0, P55 + "8\u00b0 Crossing SL-E74F"),
        ("turnout-two", [(10, 20), (40, 20)], 0, P55 + "Medium Right SL-E395F")]:
    o = layout(name)["objects"]
    check(name, "turnouts", len(o) == len(places) and all(near(a["x"], x) and near(a["y"], y) and near(a["angle"], angle, .01)
                                                        and a["label"] == label for a, (x, y) in zip(o, places)))
for name, angles in [("structure-tree", [0]), ("structure-tree-turned", [270]), ("structure-two-trees", [0, 0])]:
    o = layout(name)["objects"]
    check(name, "angles", [round(a["angle"]) for a in o] == angles and near(o[0]["x"], 20) and near(o[0]["y"], 20))
check("many-objects", "320 objects", len(layout("many-objects")["objects"]) == 320)
check("mixed", "11 objects", len(layout("mixed")["objects"]) == 11)

files = sorted(FINE.glob("*.xtc")) + sorted(FINE.glob("*.xti")) + sorted(FINE.glob("*.bmp"))
for p in files:
    try:
        (xtrkcad.read_bitmap if p.suffix == ".bmp" else xtrkcad.read_layout)(p)
        check(p.name, "reads", True)
    except (ValueError, UnicodeError) as error:
        check(p.name, str(error), False)
print(f"{count} checks on {len(files)} files, {len(bad)} failed")
print("\n".join(bad))
