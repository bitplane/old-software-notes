#!/usr/bin/env python3
"""Reopen the exported files, validate the surface, and plot the exports."""
from collections import Counter
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import numpy as np

root, reader_file = map(Path, sys.argv[1:])
spec = spec_from_file_location("read_quikgrid", reader_file)
reader = module_from_spec(spec)
spec.loader.exec_module(reader)
images = root / "images"
images.mkdir(exist_ok=True)


def finish(fig, ax, name, title, z_label=None):
    ax.set_title(title, loc="left", pad=12, fontweight="semibold")
    ax.set_xlabel("Easting (ft)")
    ax.set_ylabel("Northing (ft)")
    if z_label:
        ax.set_zlabel(z_label)
    else:
        ax.set_aspect("equal")
    fig.savefig(images / f"{name}.png", dpi=135, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def xyz(name, data, title, marker):
    fig, ax = plt.subplots(figsize=(8.4, 5.2), layout="constrained")
    x, y, z = data.T
    values = ax.scatter(x, y, c=z, cmap="terrain", marker=marker, s=38,
                        vmin=98, vmax=131, edgecolors="#344253", linewidths=0.3)
    fig.colorbar(values, ax=ax, label="Elevation (ft)", shrink=0.84)
    finish(fig, ax, f"{name}-decoded", title)


def raster(name, data, title):
    fig, ax = plt.subplots(figsize=(8.4, 5.2), layout="constrained")
    z = np.asarray(data["z_rows"])
    surface = ax.pcolormesh(data["x"], data["y"], z, cmap="terrain", shading="nearest",
                            vmin=98, vmax=131)
    fig.colorbar(surface, ax=ax, label="Elevation (ft)", shrink=0.84)
    ax.contour(data["x"], data["y"], z, levels=[103, 105, 110, 120],
               colors=["#1a4ea1", "#a13616", "#394652", "#394652"], linewidths=0.95)
    if name == "pit-ers":
        iy, ix = np.argwhere(z == 0)[0]
        ax.annotate("Exported minimum = 0", (data["x"][ix], data["y"][iy]),
                    xytext=(45, 80), arrowprops={"arrowstyle": "->", "color": "#182338"},
                    color="#182338", bbox={"facecolor": "white", "edgecolor": "#a4abb4"})
    finish(fig, ax, f"{name}-decoded", title)


def connected_nodes(mask):
    unvisited = set(map(tuple, np.argwhere(mask)))
    groups = 0
    while unvisited:
        groups += 1
        frontier = [unvisited.pop()]
        while frontier:
            y, x = frontier.pop()
            for candidate in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
                if candidate in unvisited:
                    unvisited.remove(candidate)
                    frontier.append(candidate)
    return groups


def dxf_geometry(name):
    entities = reader.read_dxf(root / name)
    return [(entity["type"], entity["groups"]) for entity in entities]


def dxf_point(groups, offset):
    return [float(groups[axis + offset][0]) for axis in (10, 20, 30)]


def contour_dxf():
    entities = dxf_geometry("levels.dxf")
    counts = Counter((groups[8][0], kind) for kind, groups in entities)
    assert counts == {("CONTOUR103", "LINE"): 162, ("CONTOUR105", "LINE"): 190,
                      ("CONTOUR103", "TEXT"): 9, ("CONTOUR105", "TEXT"): 12}, counts
    fig, ax = plt.subplots(figsize=(8.4, 5.2), layout="constrained")
    colors = {"CONTOUR103": "#1a4ea1", "CONTOUR105": "#a13616"}
    for layer, color in colors.items():
        segments = [[dxf_point(groups, i)[:2] for i in (0, 1)]
                    for kind, groups in entities if kind == "LINE" and groups[8][0] == layer]
        ax.add_collection(LineCollection(segments, colors=color, linewidths=1.3))
    for kind, groups in entities:
        if kind == "TEXT":
            x, y, _ = dxf_point(groups, 0)
            ax.text(x, y, groups[1][0].strip(), color=colors[groups[8][0]],
                    rotation=float(groups.get(50, [0])[0]), fontsize=8.2, rotation_mode="anchor")
    ax.autoscale_view()
    ax.margins(0.12)
    finish(fig, ax, "levels-dxf-decoded", "Clay pit water levels from DXF")
    print(f"DXF contours {dict(counts)}")


def face_plot(name, faces, title, z_label, colors=None):
    fig = plt.figure(figsize=(8.4, 6.0), layout="constrained")
    ax = fig.add_subplot(projection="3d")
    coords = np.asarray(faces)
    if colors is None:
        average = coords[:, :, 2].mean(axis=1)
        colors = plt.colormaps["terrain"]((average - coords[:, :, 2].min()) /
                                          np.ptp(coords[:, :, 2]))
    mesh = Poly3DCollection(coords, facecolors=colors, edgecolors="#25324465", linewidths=0.26)
    ax.add_collection3d(mesh)
    ax.auto_scale_xyz(*coords.reshape(-1, 3).T)
    ax.set_box_aspect((160, 100, 57))
    ax.view_init(elev=42, azim=-86)
    finish(fig, ax, name, title, z_label)


native = reader.read_qg(root / "pit.qg")
x, y = native["x"], native["y"]
z = np.array(native["z_rows"], dtype=float)
assert x == list(range(0, 161, 5)) and y == list(range(0, 101, 5)) and z.shape == (21, 33)
assert np.isfinite(z).all()
assert np.isclose(z.min(), 98.63, atol=0.001) and np.isclose(z.max(), 130.69, atol=0.01)
assert [connected_nodes(z <= level) for level in (103, 105)] == [2, 1]
print(f"Native grid {len(x)} × {len(y)}, {z.size} nodes, {z.min():.5f}–{z.max():.5f} ft")

point_arrays = {}
for name in ("pit", "pit-points", "pit-nodes"):
    point_arrays[name] = np.array([point["xyz"] for point in reader.read_xyz(root / f"{name}.xyz")])
points, saved, nodes = (point_arrays[name] for name in ("pit", "pit-points", "pit-nodes"))
assert points.shape == saved.shape == (99, 3)
assert np.array_equal(points, np.round(saved, 2))
assert list(points[49]) == [80, 50, 104]
assert nodes.shape == (693, 3)
assert np.allclose(nodes[:, 2], z.T.ravel(), rtol=0, atol=0.001)
xyz("pit-xyz", points, "Clay pit survey · 99 original points", "o")
xyz("pit-points-xyz", saved, "Clay pit survey · QuikGrid point save", "o")
xyz("pit-nodes-xyz", nodes, "Clay pit interpolated XYZ · 693 nodes", "s")
print("XYZ verified 99 equal survey records and 693 interpolated nodes")

surfer = reader.read_grd(root / "pit.grd")
ers = reader.read_ers(root / "pit.ers")
assert surfer["x"] == ers["x"] == x and surfer["y"] == ers["y"] == y
assert np.allclose(surfer["z_rows"], z, rtol=0, atol=0.001)
ers_z = np.array(ers["z_rows"])
minimum = z == z.min()
assert minimum.sum() == 1 and (ers_z[minimum] == 0).all()
assert np.allclose(ers_z[~minimum], z[~minimum], rtol=0, atol=0.001)
raster("pit-grd", surfer, "Clay pit elevations from Surfer DSAA")
raster("pit-ers", ers, "Clay pit elevations from ER Mapper")
print("Surfer matches native precision. ER Mapper replaced one minimum with zero.")

contour_dxf()
dxf_faces = [np.array([dxf_point(groups, i) for i in range(3)])
             for kind, groups in dxf_geometry("pit.3df") if kind == "3DFACE"]
assert len(dxf_faces) == 1280
assert np.allclose([np.min(dxf_faces), np.max(dxf_faces)], [0, 160], atol=0.001)
assert np.allclose([np.min(dxf_faces, axis=(0, 1))[2], np.max(dxf_faces, axis=(0, 1))[2]],
                   [z.min(), z.max()], rtol=0, atol=0.001)
face_plot("pit-3df-decoded", dxf_faces, "Clay pit DXF 3D faces · 1,280 triangles", "Elevation (ft)")

wrl = reader.read_wrl(root / "pit.wrl")
wrl_faces = [face for face in wrl["elements"] if face["type"] == "face"]
wrl_coords = np.array(wrl["points"])
assert len(wrl_faces) == 1280 and all(len(face["indices"]) == 3 for face in wrl_faces)
assert np.isclose(wrl_coords[:, 2].min(), 0, atol=0.001)
face_plot("pit-wrl-decoded", [wrl_coords[face["indices"]] for face in wrl_faces],
          "Clay pit VRML 1.0 · 1,280 triangles", "Height above minimum (ft)",
          [face["rgb"] for face in wrl_faces])
print(f"3DFACE and VRML meshes verified. VRML Z = 0–{wrl_coords[:, 2].max():.4f} ft.")
