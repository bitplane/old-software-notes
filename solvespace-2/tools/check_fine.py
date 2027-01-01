#!/usr/bin/env python3
"""Compare the reader's numbers for testdata/fine with what was typed when each drawing was made.
Usage: python3 -B -I check_fine.py FINE_FOLDER"""
import sys, os, math, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from slvs import read, geometry, group_params

D = sys.argv[1]
bad, n = [], 0
def load(name):
    rec, other = read(f"{D}/{name}.slvs")
    return rec, other, list(geometry(rec).values())
def near(a, b, tol=0.15):
    return len(a) == len(b) and all(abs(x - y) <= tol for p, q in zip(a, b) for x, y in zip(p, q))
def ck(what, ok):
    global n
    n += 1
    if not ok:
        bad.append(what)
def lines(name, *segs, tol=0.15):
    got = [p for t, p, d, r in load(name)[2] if t == 200]
    ck(f"{name} lines {got}", len(got) == len(segs) and all(near([q[:2] for q in g], list(s), tol) for g, s in zip(got, segs)))
def circle(name, centre, radius, tol=0.15):
    got = [(p[0][:2], d[0]) for t, p, d, r in load(name)[2] if t == 400]
    ck(f"{name} circle {got}", any(near([c], [centre], tol) and abs(rad - radius) <= tol for c, rad in got))
def pts(name, type_, *want):
    got = [q[:2] for t, p, d, r in load(name)[2] if t == type_ for q in p]
    ck(f"{name} points {got}", near(got, list(want)))
def cons(name, type_, val=None):
    got = [(int(c["type"]), float(c.get("valA", 0))) for c in load(name)[0]["Constraint"]]
    ck(f"{name} constraint {type_} {val} in {got}", any(t == type_ and (val is None or abs(v - val) < 1e-3) for t, v in got))
def style(drawing, **want):
    s = [s for s in load(drawing)[0]["Style"] if int(s["h.v"], 16) == 0x100]
    got = s[0] if s else {}
    for k, v in want.items():
        ck(f"{drawing} style {k}={got.get(k)} want {v}", (got.get(k) == v) if isinstance(v, str) or v is None
           else abs(float(got.get(k, 0)) - v) < 1e-6)
def group(name, i=-1):
    rec = load(name)[0]
    g = rec["Group"][i]
    return g, group_params(rec, g)

A, B = (-20, 10), (30, 20)
for f in ("base-line",):
    lines(f, (A, B))
lines("polyline-open", ((-30, -10), (-10, 20)), ((-10, 20), (10, -10)), ((10, -10), (30, 20)))
lines("polyline-closed", ((-20, -10), (20, -10)), ((20, -10), (0, 20)), ((0, 20), (-20, -10)))
hexa = [(20, 0), (10, 17.4), (-10, 17.4), (-20, 0), (-10, -17.4), (10, -17.4)]
lines("polygon-hexagon", *[(hexa[i], hexa[(i + 1) % 6]) for i in range(6)])
circle("circle-r10", (10, 6), 10); circle("circle-r16", (10, 6), 16)
pts("arc-semi-ab", 500, (5, 10), (20, 10), (-10, 10))          # centre, start, end
pts("arc-semi-ba", 500, (5, 10), (-10, 10), (20, 10))
pts("arc-across-0", 500, (14, 0), (14, -16), (14, 16))
pts("arc-quarter", 500, (0, 0), (24, 0), (0, 24))
pts("points-3", 101, (-12.2, -7.4), (4.2, 6.4), (33.4, 21.6))
pts("points-3-snapped", 101, (-10, -5), (5, 5), (35, 20))
for name, v in (("line-dist-frac", 33.333), ("line-dist-inches-view", 33.333), ("line-dist-huge", 500000), ("line-dist-tiny", 0.001)):
    cons(name, 30, v)
    p = [p for t, p, d, r in load(name)[2] if t == 200][0]
    ck(f"{name} length {math.dist(*p)}", abs(math.dist(*p) - v) < max(1e-3, v * 1e-6))
lines("two-lines", ((-30, 10), (-5, 25)), ((5, -25), (30, -10)))
lines("two-lines-one-deleted", ((-30, 10), (-5, 25)))
lines("line-moved", ((-20, -30), (30, -20)))
lines("line-end-moved", ((-20, 10), (20, -20)))
corner = [((6, 4), (30, 8)), ((30, 8), (30, 24))]
lines("paste-none", *corner)
lines("paste-mirrored", *corner, ((-6, 4), (-30, 8)), ((-30, 8), (-30, 24)))
lines("paste-scaled-half", *corner, ((3, 2), (15, 4)), ((15, 4), (15, 12)))

# styles: the four lines of one rectangle, or one comment
for name, want in (("style-base", dict(color="00ffffff", width=1.5, filled="0", visible="1", exportable="1")),
                   ("style-red", dict(color="000000ff")), ("style-width-6px", dict(width=6)),
                   ("style-width-2mm", dict(width=2, widthAs="1")), ("style-filled", dict(filled="1")),
                   ("style-filled-blue", dict(filled="1", fillColor="00ff0000")), ("style-hidden", dict(visible="0")),
                   ("style-noexport", dict(exportable="0")), ("style-renamed", dict(name="outline")),
                   ("comment-base", dict(textHeight=11.5)), ("comment-height-30", dict(textHeight=30)),
                   ("comment-angle-30", dict(textAngle=30)), ("comment-left-bottom", dict(textOrigin="00000005")),
                   ("comment-right-top", dict(textOrigin="0000000a")), ("comment-red", dict(color="000000ff"))):
    style(name, **want)
def comment(name, text):
    got = [c.get("comment") for c in load(name)[0]["Constraint"] if c["type"] == "1000"]
    ck(f"{name} comment {got}", got == [text])
comment("comment-base", "Style test")
# typed with capitals Å and Ø; the typing tool dropped Shift on them, so the files hold the small letters
comment("comment-accents", "Café ångström øre ß µ ±°")
comment("comment-long", ("A long comment: " + "0123456789 " * 14 + "end")[:63])     # the program keeps 63 characters
comment("comment-default", "NEW COMMENT -- DOUBLE-CLICK TO EDIT")

def text(name, s, font="arial.ttf", p=((-20, 15), (-20, 0))):
    t = [(p_, r) for t, p_, d, r in load(name)[2] if t == 600]
    ck(f"{name} text {[(r.get('str', ''), r.get('font')) for _, r in t]}",
       bool(t) and t[0][1].get("str", "") == s and t[0][1]["font"] == font)
    ck(f"{name} text points {t[0][0] if t else None}", bool(t) and near([q[:2] for q in t[0][0]], list(p)))
text("text-abc", "Abc"); text("text-hello", "Hello World 123"); text("text-accents", "Café ångström øre ß")
text("text-empty", ""); text("text-long", "The quick brown fox jumps over the lazy dog 0123456789 again and again"[:63])
text("text-height-30", "Abc", p=((-20, 30), (-20, 0))); text("text-angle-30", "Abc", p=((-30, 17.4), (-20, 0)))
text("text-serif", "Abc", font="times.ttf"); text("text-construction", "Abc")
ck("text-construction flag", load("text-construction")[2][0][3].get("construction") == "1")

cons("c-vertical", 81); cons("c-points-horizontal", 80); cons("c-points-vertical", 81)
cons("c-points-distance", 30, math.dist((-20, 10), (20, 14))); cons("c-point-line-distance", 32, -25)
cons("c-projected-distance", 34, -40); cons("c-point-on-circle", 100); cons("c-equal-angle", 54)
cons("c-equal-line-arc", 55); cons("c-symmetric-horizontal", 62); cons("c-symmetric-about-line", 63)
cons("c-angle", 120, 45); cons("c-angle-supplement", 120, 135); cons("c-angle-ref", 120, 45)
cons("c-angle-label-moved", 120, 45); cons("c-diameter-measured", 90, 20); cons("c-diameter-25", 90, 25)
circle("c-diameter-measured", (0, 0), 10); circle("c-diameter-25", (0, 0), 12.5)
ck("c-angle-ref flag", load("c-angle-ref")[0]["Constraint"][-1].get("reference") == "1")
ck("c-angle-supplement flag", load("c-angle-supplement")[0]["Constraint"][-1].get("other") == "1")
pts("bezier-4points-closed-click", 301, (-20, 0), (0, 20), (20, 0), (0, -20))

ck("group-renamed", group("group-renamed")[0]["name"] == "outline")
ck("group-hidden", group("group-hidden")[0].get("visible") == "0")
ck("group-relaxed", group("group-relaxed")[0].get("relaxConstraints") == "1")
ck("two-groups", len(load("two-groups")[0]["Group"]) == 3); circle("two-groups", (10, 5), 4)
lines("group-sketch-3d", ((-20, -10), (30, 20)))

many = [p for t, p, d, r in load("many-lines-100")[2] if t == 200]
ck(f"many-lines-100 count {len(many)}", len(many) == 100)
for k, p in enumerate(many):       # copy k is the first line turned k * 3.6 degrees about the origin
    c, s = math.cos(math.radians(3.6 * k)), math.sin(math.radians(3.6 * k))
    want = [(x * c - y * s, x * s + y * c) for x, y in ((8, 3), (30, 8))]
    if not near([q[:2] for q in p], want, 0.02):
        bad.append(f"many-lines-100 line {k} {p}")
n += 1

def ex(name, subtype, depth, i=-1):
    g, p = group(name, i)
    ck(f"{name} extrude {g.get('subtype')} {p}", g.get("subtype") == subtype and abs(p[2] - depth) < 1e-6)
ex("3d-extrude-rect", "7000", 40); ex("3d-extrude-rect-twosided", "7001", 40)
ck("red solid", group("3d-extrude-rect-red")[0].get("color") == "000000ff")
ck("mesh solid", group("3d-extrude-rect-mesh")[0].get("forceToMesh") == "1" and load("3d-extrude-rect-mesh")[1]["Triangle"] > 0)
ck("union", "meshCombine" not in group("3d-two-extrudes-union")[0])
ck("difference", group("3d-two-extrudes-difference")[0].get("meshCombine") == "1")
circle("3d-extrude-circle", (0, 0), 15); circle("3d-extrude-with-hole", (10, 0), 6); circle("3d-lathe-torus", (20, 0), 5); circle("3d-step-rotate", (0, 20), 5); circle("3d-step-translate", (-30, 0), 6)

def step(name, type_, times, subtype, param=None):
    g, p = group(name)
    ck(f"{name} step {g['type']} {g.get('valA')} {g.get('subtype')} {p}",
       g["type"] == type_ and float(g["valA"]) == times and g["subtype"] == subtype
       and (param is None or abs(p[3] - param) < 1e-3))
step("3d-step-translate", "5201", 3, "7000"); step("3d-step-translate-6", "5201", 6, "7000")
step("3d-step-translate-two-sided", "5201", 3, "7001")
step("3d-step-rotate", "5200", 3, "7000", math.radians(30)); step("3d-step-rotate-6", "5200", 6, "7000", math.radians(15))

P0 = (28.2843, 28.2843)          # where the program puts an imported part (40 mm out at 45 degrees)
def imp(name, *want):            # (scale, x, y, quaternion w) for each import group, in order
    rec = load(name)[0]
    got = []
    for g in rec["Group"]:
        if g["type"] == "5300":
            p = group_params(rec, g)
            got.append((float(g["scale"]), p[0], p[1], p[3]))
    ck(f"{name} imports {got}", near(got, list(want), 0.15))
imp("asm-flat-once", (1, *P0, 1)); imp("asm-flat-twice", (1, -19.9, -14.9, 1), (1, *P0, 1))
imp("asm-flat-scaled-2", (2, *P0, 1)); imp("asm-flat-scaled-neg", (-1, *P0, 1)); imp("asm-flat-turned", (1, *P0, 0.707))
imp("asm-flat-nested", (1, *P0, 1)); imp("asm-solid-once", (1, *P0, 1)); imp("asm-solid-scaled-2", (2, *P0, 1))
ck("asm-solid-union", "meshCombine" not in group("asm-solid-union")[0])
ck("asm-solid-suppressed", group("asm-solid-suppressed")[0].get("suppress") == "1")
ck("empty", not load("empty")[2])

print(len(glob.glob(D + "/*.slvs")), "drawings in the folder;", n, "checks,", len(bad), "differ")
for b in bad:
    print("  ", b[:200])
