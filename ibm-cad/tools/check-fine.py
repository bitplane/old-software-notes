#!/usr/bin/env python3
"""Compare the reader's output for testdata/fine with the numbers that were typed."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
FINE = HERE.parent.parent / "testdata" / "fine"
spec = importlib.util.spec_from_file_location("reader", HERE / "ibm-cad-dwg.py")
reader = importlib.util.module_from_spec(spec)
spec.loader.exec_module(reader)


def load(name):
    return reader.read_drawing((FINE / f"{name}.dwg").read_bytes())


def close(a, b, tol=1e-4):
    if isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(close(x, y, tol) for x, y in zip(a, b))
    if isinstance(b, float) or isinstance(b, int):
        return abs(a - b) <= tol * max(1, abs(b))
    return a == b


checks = []


def expect(name, index, **wanted):
    shape = load(name)["shapes"][index]
    for key, value in wanted.items():
        got = shape.get(key)
        checks.append((name, key, got is not None and close(got, value), got, value))


def path(name, index, *vertices):
    got = [p["xy"] for p in load(name)["shapes"][index]["points"] if p["code"] != 3]
    checks.append((name, "vertices", close(got, [list(v) for v in vertices]), got, vertices))


path("ln-base", 0, (1, 1), (4, 3))
path("ln-rev", 0, (4, 3), (1, 1))
path("ln-neg", 0, (-2, -1.5), (4, 3))
path("ln-huge", 0, (0, 0), (1000000, 500000))
path("ln-small", 0, (1, 1), (1.001, 1.0005))
path("ln-frac", 0, (1.2345678, 1.0000001), (3.1415927, 2.7182818))
path("pl-open", 0, (1, 1), (2, 3), (3, 1), (4, 3))
path("pl-close", 0, (1, 1), (2, 3), (4, 2), (1, 1))
for number, name in enumerate(("blue", "yel", "cyan", "brwn")):
    expect(f"col-{name}", 0, color=("blue", "yellow", "cyan", "brown")[number])
for i in range(15):
    expect("col-all", i, color_code=i + 1)
for name, kind in (("long", "long_dash"), ("med", "medium_dash"), ("dot", "dotted"), ("dashd", "dash_dot"),
                   ("phant", "phantom"), ("centr", "center"), ("break", "break_line")):
    expect(f"lt-{name}", 0, line_type=kind)
expect("ln-wide", 0, line_width=0.1)
for name, sides in (("poly-3", 3), ("poly-8", 8), ("poly-6v", 6), ("poly-6f", 6)):
    points = load(name)["shapes"][0]["points"]
    checks.append((name, "sides", points[0]["code"] == 3 and len(points) == sides + 2, len(points) - 2, sides))
    checks.append((name, "center", close(points[0]["xy"], [3, 2.5]), points[0]["xy"], (3, 2.5)))
for name, start, end in (("arc-rad", 0, 90), ("arc-wrap", 300, 60), ("arc-long", 90, 0), ("arc-low", 180, 270),
                         ("arc-diam", 0, 90), ("arc-3pa", 0, 180), ("arc-3pb", 180, 0)):
    expect(name, 0, kind="arc", center=[3, 2], radius=1)
    shape = load(name)["shapes"][0]
    for key, want in (("start_angle", start), ("end_angle", end)):
        diff = (shape[key] - want + 180) % 360 - 180
        checks.append((name, key, abs(diff) < 0.01, shape[key], want))
for name in ("circ-2p", "circ-3p"):
    expect(name, 0, kind="circle", center=[3, 2], radius=1)
expect("circ-dia", 0, kind="circle", center=[2, 2], radius=1)
for name, point in (("ell-30", [4.5, 2]), ("ell-two", [3, 2.5]), ("ell-rot", [2.7, 2.4])):
    points = load(name)["shapes"][0]["points"]
    checks.append((name, "center", close(points[0]["xy"], [3, 2]), points[0]["xy"], (3, 2)))
    checks.append((name, "axis_point", close(points[1]["xy"], point), points[1]["xy"], point))
path("spl-3", 0, (1, 1), (3, 3), (6, 1))
expect("spl-tan", 0, kind="spline")
checks.append(("spl-tan", "initial_angle", close(load("spl-tan")["shapes"][0]["end_tangent_angles"][0], 90.0),
               load("spl-tan")["shapes"][0]["end_tangent_angles"], 90))
common = dict(kind="text", insertion=[1, 2], font="DRAFTING", char_width=0.2, char_height=0.2, rotation=0, slant=0,
              text="TEXT Ab12", color="cyan")
expect("tx-base", 0, **common)
for name, changed in (("tx-high", dict(char_height=0.5)), ("tx-wide", dict(char_width=0.4)),
                      ("tx-rot90", dict(rotation=90)), ("tx-rot33", dict(rotation=-33.5)),
                      ("tx-slant", dict(slant=20)), ("tx-dfix", dict(font="DRAFTFIX")),
                      ("tx-dimen", dict(font="DIMEN")), ("tx-dimfx", dict(font="DIMENFIX")),
                      ("tx-color", dict(color="yellow"))):
    expect(name, 0, **{**common, **changed})
expect("tx-just5", 0, insertion=[3, 2], justification={"vertical": 1, "horizontal": 1})
expect("tx-just9", 0, insertion=[3, 2], justification={"vertical": 2, "horizontal": 2})
for i, text in enumerate(("FIRST LINE", "SECOND LINE", "THIRD LINE")):
    expect("tx-3line", i, text=text, insertion=[1, 3 - 0.25 * i])
    expect("tx-3sp", i, text=text, insertion=[1, 3 - 0.6 * i])
expect("tx-long", 0, text="ABCDEFGHIJKLMNOPQRSTUVWXYZ 0123456789 abcdefghijklmnopqrstuvwxyz !?.,:;+-*/=")
expect("tx-accnt", 0, text=b"\x82\x85\x87 \x84\x94\x81 \x8e\x99\x9a \xe1 \xf8 \xf1 \xe6".decode("cp437"))
expect("tx-symb", 0, text="%%d %%p %%c | # & @ $ ^ ~")
expect("dm-horiz", 4, text="3.000")
expect("dm-vert", 4, text="2.000")
expect("dm-scale", 4, text="6.000")
expect("ld-plain", 1, text="NOTE")
expect("ld-ball", 1, text="7")
expect("tx-edit", 0, text="EDITED 99")
expect("tx-empty", 0, text="")
for i, layer in enumerate((1, 2, 3)):
    expect("ly-three", i, layer=layer)
for i, layer in enumerate((1, 2, 1)):
    expect("ly-back", i, layer=layer)
for name, names in (("ly-two", ["LAYER 1", "OUTLINE"]), ("ly-name1", ["LAYER 1", "HIDDEN DETAIL"]),
                    ("ly-three", ["LAYER 1", "SECOND", "THIRD"])):
    got = [n["name"] for n in load(name)["names"] if n["type"] == 9]
    checks.append((name, "layer_names", got == names, got, names))
expect("fill-red", 0, filled=True, fill_color_code=2)
expect("fill-cir", 0, filled=True, fill_color_code=7)
expect("fill-off", 0, filled=False)
expect("md-color", 1, color="red")
expect("md-ltype", 1, line_type="short_dash")
expect("md-width", 1, line_width=0.1)
path("ed-move", 1, (2.5, 2.5), (3.5, 4.5))
path("un-mm", 0, (25, 25), (100, 75))  # stored in the drawing's own unit
path("un-m", 0, (1, 1), (4, 3))
path("un-ftin", 0, (12, 12), (48, 36))
for name, count in (("big-100", 100), ("big-126", 126)):
    got = len(load(name)["shapes"])
    checks.append((name, "shape_count", got == count, got, count))

for path_ in sorted(FINE.glob("*.dwg")):
    want = {"un-mm": "millimetres", "un-m": "metres", "un-ftin": "feet_inch_fraction"}.get(path_.stem, "inches")
    got = load(path_.stem)["linear_unit"]
    checks.append((path_.stem, "linear_unit", got == want, got, want))
bad = [c for c in checks if not c[2]]
for name, key, _, got, want in bad:
    print(f"{name} {key}: read {got}, typed {want}")
print(f"{len(checks)} checks, {len(bad)} differ")
