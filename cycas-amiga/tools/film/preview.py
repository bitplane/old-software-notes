#!/usr/bin/env python3
"""Render proof images by reading CYCAS exchange files and reopened screenshots."""
import argparse
from collections import Counter
from itertools import pairwise
import math
import io
from pathlib import Path
import re
import struct
import subprocess

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.patches import Arc, Circle
import numpy as np
from PIL import Image


def dxf(path):
    lines = path.read_text(encoding="ascii").splitlines()
    entity = ""
    record = {}
    for code, value in zip(lines[::2], lines[1::2], strict=True):
        tag = int(code)
        if tag == 0:
            if entity in {"LINE", "ARC", "CIRCLE", "TEXT", "3DFACE"}:
                yield entity, record
            entity, record = value.strip(), {}
        else:
            record[tag] = value.strip()


def xy(record, index=0):
    return float(record[10 + index]), float(record[20 + index])


def dxf_plan(path, axes):
    counts = Counter()
    for kind, record in dxf(path):
        counts[kind] += 1
        color = "#2444a5" if record.get(62) == "5" else "#24343b"
        if kind == "LINE":
            axes.plot(*zip(xy(record), xy(record, 1)), color=color, lw=0.8)
        elif kind in ("ARC", "CIRCLE"):
            radius = float(record[40])
            first, last = (float(record.get(key, val)) for key, val in ((50, 0), (51, 360)))
            axes.add_patch(Arc(xy(record), radius * 2, radius * 2,
                               theta1=first, theta2=last, color=color, lw=0.8))
        elif kind == "TEXT":
            position = xy(record)
            axes.text(*position, record[1], rotation=float(record.get(50, 0)),
                      color=color, fontsize=max(6, float(record[40]) * 0.52))
    if not counts["LINE"]:
        raise ValueError("DXF does not contain a plan")
    return counts


def dxf_model(path):
    faces = []
    for kind, record in dxf(path):
        if kind == "3DFACE":
            points = [[*xy(record, index), float(record[30 + index])] for index in range(4)]
            faces.append((record[8], points))
    return faces


def hpgl(path, axes):
    pen, position = "0", (0, 0)
    dash = False
    counts = Counter()
    for element in path.read_text(encoding="ascii").split(";"):
        command = element.strip()[:2]
        numbers = [int(v) for v in re.findall(r"-?\d+", element)]
        counts[command] += 1
        if command == "SP" and numbers:
            pen = str(numbers[0])
        elif command == "LT":
            dash = bool(numbers)
        color = "#2444a5" if pen == "4" else "#24343b"
        if command in ("PU", "PD") and numbers:
            points = list(zip(numbers[::2], numbers[1::2], strict=True))
            if command == "PD":
                if all(point == position for point in points):
                    axes.plot(*position, marker=".", color=color, markersize=2.5)
                else:
                    axes.plot(*zip(position, *points), color=color, lw=0.85,
                              linestyle="--" if dash else "-")
            position = points[-1]
        elif command == "CI":
            axes.add_patch(Circle(position, numbers[0], fill=False, color=color, lw=0.85))
    if not counts["PD"]:
        raise ValueError("No draw commands in HP-GL")
    return counts


def lwob(path):
    data = path.read_bytes()
    magic, size, form = struct.unpack_from(">4sI4s", data)
    if (magic, form, size) != (b"FORM", b"LWOB", len(data) - 8):
        raise ValueError("Invalid LWOB header")
    chunks = {}
    offset = 12
    while offset < len(data):
        tag, length = struct.unpack_from(">4sI", data, offset)
        chunks[tag] = data[offset + 8:offset + 8 + length]
        offset += 8 + ((length + 1) & ~1)
    points = [(x, z, y) for x, y, z in struct.iter_unpack(">3f", chunks[b"PNTS"])]
    names = [name.decode("ascii") for name in chunks[b"SRFS"].split(b"\0") if name]
    polys = chunks[b"POLS"]
    offset = 0
    faces = []
    while offset < len(polys):
        count, = struct.unpack_from(">H", polys, offset)
        indices = struct.unpack_from(f">{count}H", polys, offset + 2)
        surface, = struct.unpack_from(">h", polys, offset + 2 + 2 * count)
        if not 1 <= surface <= len(names):
            raise ValueError(f"Unexpected LWOB surface {surface}")
        faces.append((names[surface - 1], [points[index] for index in indices]))
        offset += 4 + 2 * count
    return faces


def rpl(path):
    lines = path.read_text(encoding="ascii").splitlines()
    faces, pending = [], []
    for index, line in enumerate(lines):
        if line == "C_POLYGON DROP":
            count = int(lines[index - 5])
            values = [tuple(map(float, item.split())) for item in lines[index - 6 - count:index - 6]]
            pending.append(values)
        elif line == "C_POLYHEDRON DROP":
            count = int(lines[index - 5])
            values = np.asarray([list(map(float, item.split()))
                                 for item in lines[index - 6 - count:index - 5]])
            base, extrusion = values[:-1], values[-1]
            top = base + extrusion
            pending.extend((base, top))
            for vertex in range(count):
                next_vertex = (vertex + 1) % count
                pending.append((base[vertex], base[next_vertex], top[next_vertex], top[vertex]))
        elif line == "C_ATTRIB DROP" and pending:
            material = lines[index - 1].split('"')[1]
            faces.extend((material, [(x, -z, y) for x, y, z in points]) for points in pending)
            pending.clear()
    if pending:
        raise ValueError("Unassigned RPL geometry")
    return faces


def model_views(faces, axes):
    if not faces:
        raise ValueError("Model did not contain polygons")
    vertices = np.concatenate([np.asarray(points) for _, points in faces])
    spread = np.ptp(vertices, axis=0)
    if not np.all(spread > 0):
        raise ValueError("Model has a collapsed axis")
    angle = math.atan(1 / math.sqrt(2))
    azimuth = math.pi / 4
    right = np.array([math.cos(azimuth), math.sin(azimuth), 0])
    up = np.array([math.sin(azimuth) * math.sin(angle),
                   -math.cos(azimuth) * math.sin(angle), math.cos(angle)])
    iso = np.stack([right, up]).T
    for ax, projection, title in (
        (axes[0], np.eye(3)[:, :2], "Plan"),
        (axes[1], iso, "Isometric wireframe"),
    ):
        edges = {"Wall": [], "Default": []}
        for material, points in faces:
            vertices_2d = np.asarray(points) @ projection
            group = "Default" if material.lower() == "default" else "Wall"
            edges[group].extend(pairwise(np.vstack([vertices_2d, vertices_2d[:1]])))
        for group, color in (("Wall", "#273b42"), ("Default", "#274899")):
            ax.add_collection(LineCollection(edges[group], colors=color, linewidths=0.65, alpha=0.8))
        ax.set_title(title, fontsize=10, loc="left")
        ax.autoscale()
    return len(faces)


def render(path, image):
    if path.suffix.lower() == ".eps":
        encoded = subprocess.run([
            "gs", "-q", "-dSAFER", "-dBATCH", "-dNOPAUSE", "-dEPSCrop",
            "-sDEVICE=pngalpha", "-r360", "-sOutputFile=%stdout", "-",
        ], input=path.read_bytes(), stdout=subprocess.PIPE, check=True).stdout
        with Image.open(io.BytesIO(encoded)) as opened:
            background = Image.new("RGB", opened.size, "white")
            background.paste(opened, mask=opened.getchannel("A"))
        background.save(image)
        return "Ghostscript"
    if path.suffix.lower() in {".lwob", ".rpl"} or path.name.endswith("Model.dxf") or path.name.endswith("Flip-Y.dxf"):
        reader = {".lwob": lwob, ".rpl": rpl, ".dxf": dxf_model}[path.suffix.lower()]
        fig, axes = plt.subplots(1, 2, figsize=(9.4, 4), layout="constrained")
        result = model_views(reader(path), axes)
    else:
        fig, ax = plt.subplots(figsize=(6.5, 4.8), layout="constrained")
        axes = [ax]
        result = (hpgl if path.suffix.lower() == ".hpgl" else dxf_plan)(path, ax)
    for ax in axes:
        ax.set_aspect("equal")
        ax.axis("off")
        ax.margins(0.08)
    fig.savefig(image, dpi=145, facecolor="white")
    plt.close(fig)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("drawing_dir", type=Path)
    parser.add_argument("--screens", type=Path)
    args = parser.parse_args()
    picture_dir = args.drawing_dir / "pictures"
    picture_dir.mkdir(exist_ok=True, parents=True)
    if args.screens:
        for path in sorted(args.screens.glob("Pump-Shed*.png")):
            with Image.open(path) as screen:
                picture = screen.crop((126, 56, 1216, 852))
                picture.resize((1600, 640), Image.Resampling.NEAREST).save(picture_dir / path.name)
    for path in sorted(args.drawing_dir.iterdir()):
        if path.suffix.lower() in {".dxf", ".eps", ".hpgl", ".lwob", ".rpl"}:
            print(path.name, render(path, picture_dir / (path.name + ".png")))


if __name__ == "__main__":
    main()
