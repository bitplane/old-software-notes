"""Check the bracket's BDF, MCR, DXF, and PCX as written by bCAD."""
from collections import Counter
from pathlib import Path
import re
import sys

from PIL import Image
from bcad import read, words
from dxfcheck import entities, flat

def xy(points):
    return [(round(p[0], 3), round(p[1], 3)) for p in points]

def closed(points):
    assert points[0] == points[-1]
    return {frozenset(pair) for pair in zip(points, points[1:])}

def inside_arm(x, y):
    return (
        55 <= x <= 196 and 78 <= y <= 90
        or 184 <= x <= 196 and 90 <= y <= 127
        or 103 <= x <= 115 and 90 <= y <= 104
    )

def check_native(file):
    layers = read(file.read_bytes())
    assert len(layers) == 1 and layers[0]["name"] == b"default"
    assert not layers[0]["behind"].strip(b"\0")
    objects = layers[0]["objects"]
    circles = [o for o in objects if o["type"] == "circle"]
    assert {(*xy([o["center"]])[0], o["radius"]) for o in circles} == {(310, 64, 5), (310, 152, 5)}
    labels = [o for o in objects if o["type"] == "text" and o["text"]]
    assert {words(o) for o in labels} == {"SIDE", "PLATE", "RAIL"}
    expected_labels = {"SIDE": (80, 205), "PLATE": (297, 205), "RAIL": (126, 107)}
    for label in labels:
        name = words(label)
        x, y = xy([label["at"]])[0]
        assert all(abs(a - b) < 2 for a, b in zip((x, y), expected_labels[name]))
        assert (label["width"], label["height"], label["angle"], label["slant"]) == (4, 6, 0, 0)
        print(f"{name} at {label['at'][0]:.5f}, {label['at'][1]:.5f}")
    strokes = [o for o in objects if o["type"] == "polyline"]
    center = [o for o in strokes if o["line"] == 2]
    assert {frozenset(xy(o["points"])) for o in center} == {
        frozenset([(310, 53), (310, 163)]),
        frozenset([(299, 64), (321, 64)]),
        frozenset([(299, 152), (321, 152)]),
    }
    outlines = [closed(xy(o["points"])) for o in strokes if o["line"] == 0]
    for x1, y1, x2, y2 in ((28, 48, 45, 184), (45, 48, 55, 172),
                           (115, 90, 160, 144), (270, 48, 350, 172)):
        assert closed([(x1, y1), (x1, y2), (x2, y2), (x2, y1), (x1, y1)]) in outlines
    assert closed([(55, 78), (196, 78), (196, 127), (184, 127), (184, 90),
                   (115, 90), (115, 104), (103, 104), (103, 90),
                   (55, 90), (55, 78)]) in outlines
    groups = [o["objects"] for o in objects if o["type"] == "group"]
    hatch = [group for group in groups if all(o["type"] == "polyline" for o in group)]
    assert len(hatch) == 3
    for i, group in enumerate(hatch):
        for stroke in group:
            (x1, y1), (x2, y2) = xy(stroke["points"])
            assert abs((x1 - x2) - (y1 - y2)) < .02
            for x, y in ((x1, y1), (x2, y2), ((x1 + x2) / 2, (y1 + y2) / 2)):
                if i == 0:
                    assert 28 <= x <= 45 and 48 <= y <= 184
                elif i == 1:
                    assert 45 <= x <= 55 and 48 <= y <= 172
                else:
                    assert inside_arm(x, y)
    dimensions = [words(o) for group in groups for o in group if o["type"] == "text" and o["text"]]
    assert len(dimensions) == 7 and {"70", "60", "151", "88", "80", "124"} <= set(dimensions)
    assert any("10" in dimension for dimension in dimensions)
    print(f"BDF: {len(objects)} objects, {len(hatch)} hatches, dimensions {dimensions}")
    return objects

def signature(points):
    points = tuple(points)
    return min(points, points[::-1])

def export_file(base, suffix):
    path = base.with_suffix(suffix)
    return path if path.exists() else base.with_suffix(suffix.lower())

def check_exports(base, objects, pcx):
    macro = read(export_file(base, ".MCR").read_bytes())
    assert len(macro) == 1 and macro[0]["base"] == (0, 0, 0)
    assert Counter(o["type"] for o in macro[0]["objects"]) == Counter(o["type"] for o in objects)
    dxf_path = export_file(base, ".DXF")
    dxf = dxf_path.read_text(encoding="ascii")
    rows = dxf.splitlines()
    assert len(rows) % 2 == 0 and rows[-1] == "EOF"
    tags = list(zip(map(int, rows[::2]), rows[1::2]))
    assert sum(code == 0 and value == "CIRCLE" for code, value in tags) == 2
    assert "ENTITIES" in rows and "BLOCKS" in rows
    for value in rows:
        assert not re.search(r"\\|/|https?://|@", value)
    blocks, drawing = entities(dxf_path)
    shapes = flat(drawing)
    dxf_lines = Counter((signature(pts), style, color)
                        for kind, pts, style, color in shapes if kind == "POLYLINE")
    bdf_lines = Counter((signature(xy(o["points"])), {0: "BCONTINUOUS", 2: "BCENTER"}[o["line"]], o["color"])
                        for o in objects if o["type"] == "polyline")
    dxf_holes = {(*pts[0], pts[1][0]) for kind, pts, _, _ in shapes if kind == "CIRCLE"}
    assert dxf_lines == bdf_lines and dxf_holes == {(310, 64, 5), (310, 152, 5)}
    assert len(blocks["defaultTX0"]) > 1
    with Image.open(pcx) as image:
        image.load()
        print(f"PCX: {image.width} × {image.height}, {len(image.getcolors())} colors in use")
    print("MCR: zero base with matching top-level objects. DXF: matching outlines, center lines and holes, with repeated text blocks.")

if __name__ == "__main__":
    bdf = Path(sys.argv[1])
    native = check_native(bdf)
    if len(sys.argv) > 2:
        base = Path(sys.argv[2])
        check_exports(base, native, Path(sys.argv[3]) if len(sys.argv) > 3 else export_file(base, ".PCX"))
