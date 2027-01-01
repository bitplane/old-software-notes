#!/usr/bin/env python3
"""Compare every drawing in testdata/fine with the numbers that were typed or clicked.

Usage: python3 -B -I check-fine.py ../../testdata/fine
"""
import importlib.util
import math
import sys
from pathlib import Path

spec = importlib.util.spec_from_file_location("reader", Path(__file__).with_name("read-draw-plus.py"))
reader = importlib.util.module_from_spec(spec)
spec.loader.exec_module(reader)

BASE = [(20, 20), (100, 60)]
RECT = [(20, 20), (100, 20), (100, 60), (20, 60), (20, 20)]
PENT = [(30, 20), (70, 20), (85, 50), (50, 75), (15, 50), (30, 20)]


def path(points, **more):
    return ("path", dict(points=points, **more))


def circle(c, r, **more):
    return ("circle", dict(center=c, radius=r, **more))


def ellipse(c, radii, **more):
    return ("ellipse", dict(center=c, radii=radii, **more))


def arc(a, b, c=(60, 40), r=30, **more):
    return ("arc", dict(center=c, radius=r, angles=(math.radians(a), math.radians(b)), **more))


def text(s, anchor=(20, 40), size=(5, 10), **more):
    return ("text", dict(text=s, anchor=anchor, text_parameters=(*size, 0), **more))


def dim(a, b, size=(5, 10)):
    return ("dimension", dict(start=a, end=b, dimension_parameters=size))


def ref(insertion, part="PAIR", scale=(1, 1), angle=0):
    return ("part_reference", dict(part=part, insertion=insertion, scale=scale, angle=math.radians(angle)))


E = {"line-base": [path(BASE, color=0, layer=0, line_pattern=0, weight=2, flags_field=0)]}
for name, colour in (("green", 4), ("yellow", 11), ("colour-15", 15)):
    E[f"line-{name}"] = [path(BASE, color=colour)]
for i in range(1, 9):
    E[f"line-pattern-{i}"] = [path(BASE, line_pattern=i)]
for i in (0, 1, 3):
    E[f"line-weight-{i}"] = [path(BASE, weight=i)]
for name, layer in (("b0", 1), ("a1", 25), ("y9", 249)):
    E[f"line-layer-{name}"] = [path(BASE, layer=layer, layer_name=name.upper())]
E["rect-base"] = [path(RECT, filled=False)]
for i in range(8):
    E[f"rect-fill-{i + 1}"] = [path(RECT, filled=True, fill_pattern=i)]
E["rect-fill-blue"] = [path(RECT, filled=True, fill_pattern=0, color=5)]
E["circle-base"] = [circle((60, 45), 25, filled=False)]
E["circle-filled"] = [circle((60, 45), 25, filled=True, fill_pattern=0)]
E["ellipse-wide"] = [ellipse((60, 35), (40, 15))]
E["ellipse-tall"] = [ellipse((55, 45), (15, 35))]
E["ellipse-filled"] = [ellipse((60, 35), (40, 15), filled=True, fill_pattern=3)]
E["polygon-pentagon"] = [path(PENT)]
E["polygon-filled"] = [path(PENT, filled=True, fill_pattern=4)]
E["polyline-open"] = [path([(10, 20), (40, 60), (70, 20), (100, 60), (130, 20)])]
E["polyline-closed"] = [path([(20, 20), (80, 20), (50, 70), (20, 20)])]
E["freehand"] = [("path", dict(freehand=True))]
E["smooth-closed"] = [path([(20, 20), (100, 20), (100, 60), (20, 60), (20, 20)], smoothed=True)]
E["smooth-polygon"] = [path(PENT, smoothed=True)]
E["arc-0-90"] = [arc(0, 90)]
E["arc-90-0"] = [arc(90, 0)]
E["arc-270"] = [arc(0, 270)]
E["arc-across-0"] = [arc(315, 45, r=math.hypot(20, 20))]
E["text-base"] = [text("ABC abc 123")]
E["text-size"] = [text("ABC abc 123", size=(10, 20))]
E["text-quote"] = [text('say "hi" now')]
E["text-punct"] = [text("a;b,c.d/e\\f [g] {h} -1 #")]
E["text-long"] = [text("The quick brown fox jumps over", anchor=(10, 40))]
E["text-empty"] = []
for name in ("horizontal", "units-decimal", "units-feet"):
    E[f"dim-{name}"] = [dim((20, 30), (100, 30))]
E["dim-reversed"] = [dim((100, 30), (20, 30))]
E["dim-size"] = [dim((20, 30), (100, 30), (80 / 14, 80 / 14))]
E["dim-vertical"] = [dim((30, 10), (30, 70), (60 / 14, 60 / 14))]
E["dim-diagonal"] = [dim((20, 20), (100, 80))]
E["part-twice"] = [ref((80, 50)), ref((100, 60))]
E["part-base"] = [ref((80, 50))]


def rot(p, deg=30, o=(10, 10)):
    """Where Edit > Numeric puts a point: turned counterclockwise about the box origin."""
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    x, y = p[0] - o[0], p[1] - o[1]
    return (o[0] + c * x - s * y, o[1] + s * x + c * y)


def line(a, b, **more):
    return path([a, b], **more)


def box(a, b):
    return [a, (b[0], a[1]), b, (a[0], b[1]), a]


E["part-unused"] = []
E["part-nested"] = [ref((100, 60), part="OUTER")]
E["part-mirrored"] = [ref((80, 50), scale=(1, -1), angle=180), ref((80, 50))]
E["part-rotated-30"] = [ref(rot((80, 50)), angle=30)]
E["part-half-size"] = [ref((45, 30), scale=(0.5, 0.5))]
R40 = box((20, 20), (60, 40))
E["rect-40"] = [path(R40)]
E["rect-40-turned-30"] = [path([rot(p) for p in R40])]
E["ellipse-40"] = [ellipse((50, 30), (30, 10))]
E["ellipse-turned-30"] = [ellipse(rot((50, 30)), (30, 10), angle=math.radians(30))]
E["arc-40"] = [arc(0, 90, c=(40, 30))]
E["arc-turned-30"] = [arc(30, 120, c=rot((40, 30)))]
E["text-40"] = [text("ABC abc 123", anchor=(20, 30))]
E["text-turned-30"] = [("text", dict(anchor=rot((20, 30)), text_parameters=(5, 10, math.radians(30))))]
E["text-half-width"] = [("text", dict(anchor=(15, 30), text_parameters=(2.5, 10, 0)))]
E["circle-40-half-width"] = [circle((35, 40), 20)]
E["dim-turned-30"] = [dim(rot((20, 30)), rot((80, 30)), (60 / 14, 60 / 14))]
E["edit-erased"] = [line((20, 20), (100, 20))]
BLUE = path(box((20, 20), (70, 50)), color=5, filled=True)
MAGENTA = path(box((50, 35), (100, 70)), color=7, filled=True)
E["overlap-blue-under"] = [BLUE, MAGENTA]
E["overlap-blue-over"] = [MAGENTA, BLUE]
E["array-3"] = [path(box((20 + 20 * i, 20 + 10 * i), (30 + 20 * i, 30 + 10 * i))) for i in (3, 2, 1, 0)]
for name, a, b in (("num-negative", (-490, -240), (-430, -200)), ("num-huge", (123456799, 20), (123456859, 60)),
                   ("num-fraction", (22.3456789, 19.87654321), (82.3456789, 59.87654321)),
                   ("num-tiny", (10.01, 10.01), (10.07, 10.05)),
                   # Saved with the last digit missing; the true values are ten times these.
                   ("num-far", (100001, -199999), (100007, -199995))):
    E[name] = [line(a, b)]
E["layers-two"] = [line((20, 20), (80, 20), layer=0), line((20, 50), (80, 50), layer=1)]
E["layers-two-b0-hidden"] = E["layers-two"]
E["format-big-sheet"] = []
E["format-million"] = []
SHEETS = {"format-big-sheet": (-1000, -500, 100000, 60000), "format-million": (0, 0, 100000, 200000)}


def close(a, b):
    if isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(close(x, y) for x, y in zip(a, b))
    if isinstance(b, float) or (isinstance(b, int) and isinstance(a, float)):
        return abs(a - b) <= max(2e-4, abs(b) * 1e-5)
    return a == b


def main():
    folder = Path(sys.argv[1])
    bad = unread = checked = 0
    for file in sorted(folder.iterdir()):
        if not file.is_file() or file.suffix or file.name.startswith("README"):
            continue
        try:
            drawing = reader.Reader(file.read_bytes().decode("latin-1")).read()
        except (ValueError, OSError) as error:
            print("UNREAD", file.name, error)
            unread += 1
            continue
        if file.name == "many-200":
            corners = {tuple(round(v) for v in e["points"][0]) for e in drawing["entities"]}
            want_200 = {(5 + 8 * i, 5 + 8 * j) for i in range(20) for j in range(10)}
            checked += 1
            if len(drawing["entities"]) != 200 or not all(any(c in want_200 for c in [tuple(round(v) for v in p) for p in e["points"]]) for e in drawing["entities"]):
                bad += 1
                print("DIFFERS many-200", len(drawing["entities"]), len(corners))
            continue
        if file.name not in E:
            print("NO EXPECTATION", file.name)
            continue
        checked += 1
        want, got = E[file.name], drawing["entities"]
        problems = [] if len(want) == len(got) else [f"{len(got)} entities, expected {len(want)}"]
        bounds = SHEETS.get(file.name, (0, 0, 168, 120))
        if not close(drawing["drawing_bounds"], bounds):
            problems.append(f"sheet {drawing['drawing_bounds']} != {bounds}")
        for (kind, values), entity in zip(want, got):
            if entity["type"] != kind:
                problems.append(f"type {entity['type']} != {kind}")
                continue
            for key, value in values.items():
                have = entity.get(key)
                if key == "points" and have is not None:
                    # The writer may store a path from either end.
                    if not (close(have, value) or close(have, value[::-1])):
                        problems.append(f"points {have}")
                elif have is None or not close(have, value):
                    problems.append(f"{key} {have} != {value}")
        if problems:
            bad += 1
            print("DIFFERS", file.name, "; ".join(problems))
    total = sum(1 for f in folder.iterdir() if f.is_file() and not f.suffix)
    print(f"{total} native files, {unread} unread, {checked} compared with typed values, {bad} differ")


if __name__ == "__main__":
    main()
