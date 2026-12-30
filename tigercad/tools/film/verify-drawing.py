#!/usr/bin/env python3
"""Check the native geometry against the shelf plan and the exported DXF."""
from collections import Counter
from pathlib import Path
import sys

FILM = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(FILM.parent / "notes/tools"))
from tgcread import read


def segment(points):
    return ("LINE", *sorted((tuple(points[:2]), tuple(points[2:]))))


def native(path):
    drawing = read(path)
    shapes = Counter()
    dimensions = Counter()
    labels = []
    for item in drawing["elements"]:
        match item["type"]:
            case "line":
                shapes[segment(item["line"])] += 1
            case "arc":
                if item["sweep_deg"] == 360:
                    shapes["CIRCLE", item["centre"], item["radius"]] += 1
                else:
                    shapes["ARC", item["centre"], item["radius"],
                           item["from_deg"] % 360, item["sweep_deg"]] += 1
            case "dimension":
                dimensions[item["kind"], item["added_text"]] += 1
            case "text":
                labels.append(item["text"])
            case unexpected:
                raise ValueError(f"Unexpected native element: {unexpected}")
    assert dimensions == {(0, ""): 4, (1, ""): 1, (2, "FOUR HOLES"): 1}, dimensions
    assert labels == ["FUNNEL SHELF  (MM)"], labels
    assert drawing["arrow_length"] == 8, drawing["arrow_length"]
    return shapes


def dxf(path):
    lines = path.read_text(encoding="ascii").splitlines()
    records = [(int(code), value.strip()) for code, value in zip(lines[::2], lines[1::2], strict=True)]
    shapes = Counter()
    for i, (code, kind) in enumerate(records):
        if code != 0:
            continue
        if kind in {"SECTION", "ENDSEC", "EOF"}:
            continue
        fields = {}
        for tag, value in records[i + 1:]:
            if tag == 0:
                break
            fields[tag] = value
        xy = tuple(round(float(fields[tag]), 6) for tag in (10, 20))
        if kind == "LINE":
            shape = segment((*xy, float(fields[11]), float(fields[21])))
        else:
            radius = round(float(fields[40]), 6)
            if kind == "CIRCLE":
                shape = (kind, xy, radius)
            elif kind == "ARC":
                start, end = (round(float(fields[tag]), 4) % 360 for tag in (50, 51))
                shape = (kind, xy, radius, start, (end - start) % 360)
            else:
                raise ValueError(f"Unexpected DXF entity: {kind}")
        shapes[shape] += 1
    return shapes


def expected():
    offset = (-120, -55)

    def xy(x, y):
        return x + offset[0], y + offset[1]

    chains = [
        [(0, 0), (240, 0), (240, 140), (160, 140), (160, 85)],
        [(0, 0), (0, 140), (80, 140), (80, 85)],
    ]
    shapes = Counter(segment((*xy(*a), *xy(*b)))
                     for chain in chains for a, b in zip(chain, chain[1:]))
    shapes["ARC", xy(120, 85), 40, 180, 180] = 1
    for x in (40, 200):
        for y in (40, 100):
            shapes["CIRCLE", xy(x, y), 6] = 1
    return shapes


def render(shapes, path):
    import matplotlib
    matplotlib.use("Agg")
    from matplotlib import pyplot as plt
    from matplotlib.patches import Arc, Circle

    fig, ax = plt.subplots(figsize=(8, 4.7))
    for kind, *values in shapes:
        if kind == "LINE":
            (x1, y1), (x2, y2) = values
            ax.plot([x1, x2], [y1, y2], color="black", linewidth=1.3)
        elif kind == "CIRCLE":
            centre, radius = values
            ax.add_patch(Circle(centre, radius, fill=False, edgecolor="black", linewidth=1.3))
        else:
            centre, radius, start, sweep = values
            ax.add_patch(Arc(centre, 2 * radius, 2 * radius, theta1=start,
                             theta2=start + sweep, color="black", linewidth=1.3))
    ax.set_aspect("equal")
    ax.autoscale_view()
    ax.set_axis_off()
    fig.savefig(path, dpi=150, bbox_inches="tight", pad_inches=.25)
    plt.close(fig)


base = Path(sys.argv[1])
target = expected()
tgc = native(base.with_suffix(".tgc"))
dxf_shapes = dxf(base.with_suffix(".dxf"))
for name, actual in (("TGC", tgc), ("DXF", dxf_shapes)):
    assert actual == target, (name, "extra", actual - target, "missing", target - actual)
if len(sys.argv) > 2:
    render(dxf_shapes, Path(sys.argv[2]))
print("Both formats match seven straight edges, one radius-40 semicircle and four diameter-12 holes.")
print("The native drawing has six dimensions and its title.")
