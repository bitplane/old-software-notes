#!/usr/bin/env python3
"""Re-read the delivered Sheet Lightning files and render the exchange formats."""

import argparse
from collections import Counter
import math
from pathlib import Path
import re
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection


def get_point(entity, index):
    return tuple(float(entity.get(code+index, ["0"])[0]) for code in (10, 20, 30))


def plot_flat(paths, title, output, y_down=False):
    xs, ys = zip(*(point for points, _, _ in paths for point in points))
    ratio = (max(ys)-min(ys))/max(1, max(xs)-min(xs))
    fig, ax = plt.subplots(figsize=(8.4, max(3.8, min(9, 8.4*ratio+.9))),
                           layout="constrained")
    for points, color, width in paths:
        ax.plot(*zip(*points), color=color, linewidth=width)
    ax.set(aspect="equal", title=title, xlabel="mm", ylabel="mm")
    if y_down:
        ax.invert_yaxis()
    ax.grid(alpha=.12)
    fig.savefig(output, dpi=135)
    plt.close(fig)


def dxf_picture(dxf, path, output):
    entities = dxf.read(path)
    counts = Counter(kind for kind, _ in entities)
    assert counts
    print(path.name, dict(counts))
    faces = []
    wires = []
    flat = []
    polyline = []
    for kind, entity in entities:
        layer = entity.get(8, [""])[0]
        if kind == "3DFACE":
            faces.append([get_point(entity, index) for index in range(4)])
        elif kind == "LINE" and layer == "L3" and path.stem in {"SEEDM", "SEEDW"}:
            wires.append([get_point(entity, index) for index in range(2)])
        elif kind == "LINE":
            flat.append(([get_point(entity, index)[:2] for index in range(2)], "#6c8291", .6))
        elif kind == "POLYLINE":
            polyline = []
        elif kind == "VERTEX":
            polyline.append(get_point(entity, 0)[:2])
        elif kind == "SEQEND" and polyline:
            flat.append((polyline, "#18374a", 1.5))
    if faces or wires:
        fig = plt.figure(figsize=(9, 7), layout="constrained")
        ax = fig.add_subplot(projection="3d", proj_type="ortho")
        if faces:
            ax.add_collection3d(Poly3DCollection(faces, facecolor="#80b1c9",
                                                edgecolor="#365966", linewidth=.35))
        for a, b in wires:
            ax.plot(*zip(a, b), color="#15374a", linewidth=.9)
        xs, ys, zs = zip(*(p for group in faces+wires for p in group))
        ax.auto_scale_xyz(xs, ys, zs)
        ax.set_box_aspect((max(xs)-min(xs), max(ys)-min(ys), max(zs)-min(zs)))
        ax.view_init(elev=24, azim=-30)
        ax.set(xlabel="X (mm)", ylabel="Y (mm)", zlabel="Z (mm)", title=path.name)
        fig.savefig(output, dpi=135)
        plt.close(fig)
        if faces:
            assert counts["3DFACE"] == 54 and counts["LINE"] == 51
            lip = min(z for face in faces for x, y, z in face if y > 105)
            assert 101.93 < lip < 101.95
            print(f"Lowest mouth vertex {lip:.4f} mm, above the 100 mm rim")
    else:
        plot_flat(flat, path.name, output)


def coord_paths(path):
    for section in re.split(r"\n\s*\n", path.read_text(encoding="ascii", errors="strict")):
        points = [(int(x), int(y)) for x, y in re.findall(
            r"^\s*\d+\s+X:\s*(-?\d+)\s+Y:\s*(-?\d+)\s*$", section, re.MULTILINE)]
        if len(points) > 1:
            outline = "PLATE" in section
            yield points, "#18374a" if outline else "#6c8291", 1.5 if outline else .6


def check(directory, workshop):
    sys.path.insert(0, str(workshop / "programs/sheet-lightning/notes/tools"))
    import dxf
    import page
    import sheetlightning as sl

    pictures = directory / "pictures"
    pictures.mkdir(exist_ok=True)
    for name, length in (("SEED90.GRD", 90), ("SEED136.GRD", 136),
                         ("SEEDSH.GRD", 136), ("SEED136.GRP", 136)):
        path = directory / name
        if not path.exists():
            continue
        design = sl.read(path)
        body, spout = design["parts"]
        assert body["D"] == [60, 60] and spout["D"] == [26, 14]
        assert math.isclose(math.dist(body["P"][0], body["P"][2]), 100, abs_tol=1e-6)
        assert math.isclose(math.dist(spout["P"][0], spout["P"][2]), length, abs_tol=1e-6)
        rim = max(point[2] for point in body["P"])
        mouth = min(point[2] for point in sl.ends(spout)[1])
        print(f"{name}: mouth lower edge {mouth-rim:+.4f} mm relative to the rim")
        assert math.isclose(mouth-rim, {90: -21.06218, 136: 1.93782}[length], abs_tol=.001)
        if name == "SEEDSH.GRD":
            assert [item["piece"] for item in design["sheet"]] == [1, 2]
    par = directory / "SEED136.PAR"
    if par.exists():
        fields = sl.read_par(par)
        assert fields["groups"]
        print(par.name, fields)
    for path in sorted(directory.glob("*.DXF")):
        dxf_picture(dxf, path, pictures / f"{path.stem}-dxf.png")
    for path in sorted(directory.glob("*.HGL")):
        strokes = page.strokes(path)
        assert strokes
        closed = [stroke for stroke in strokes if len(stroke) > 3 and stroke[0] == stroke[-1]]
        print(path.name, len(strokes), "strokes,", len(closed), "closed contours")
        if path.stem == "SEEDF":
            assert len(closed) == 3
            width = max(x for x, _ in closed[0])-min(x for x, _ in closed[0])
            assert abs(width-188.5) < .01
        plot_flat([(s, "#18374a", .9) for s in strokes], path.name,
                  pictures / f"{path.stem}-hgl.png")
    for path in sorted(directory.glob("*.TXT")):
        paths = list(coord_paths(path))
        assert paths
        plot_flat(paths, path.name, pictures / f"{path.stem}-xy.png", y_down=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("drawings", type=Path)
    parser.add_argument("workshop", type=Path)
    args = parser.parse_args()
    check(args.drawings.resolve(), args.workshop.resolve())
