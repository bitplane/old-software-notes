#!/usr/bin/env python3
"""Verify the ramp scene and render previews of the exported 32086 paths."""
import argparse
from collections import Counter
from pathlib import Path
import sys

from PIL import Image, ImageDraw

STEM = "Loading-ramps"
BOUNDS = [(-40, 40, -40, -20, 0, 20), (-40, 40, 10, 30, 0, 20), (-50, -40, -43, 33, 0, 20)]


def vertices(model):
    return Counter(tuple(round(value, 4) for value in point["xyz"]) for point in model["points"])


def preview(paths, palette, output):
    width, height = 1200, 900
    all_points = [point for path in paths for point in path["points"]]
    xs, ys = zip(*all_points)
    center_x, center_y = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
    scale = min((width - 120) / (max(xs) - min(xs)), (height - 120) / (max(ys) - min(ys)))
    image = Image.new("RGB", (width, height), "#101010")
    draw = ImageDraw.Draw(image)
    for path in paths:
        color, *_, filled = path["attributes"]
        rgb = tuple(value * 17 for value in palette[color])
        points = [(width / 2 + (x - center_x) * scale, height / 2 - (y - center_y) * scale)
                  for x, y in path["points"]]
        if filled:
            draw.polygon(points, fill=rgb)
        else:
            draw.line(points, fill=rgb, width=2, joint="curve")
    image.save(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reader_directory", type=Path)
    parser.add_argument("files", type=Path)
    parser.add_argument("previews", type=Path)
    args = parser.parse_args()
    sys.path.insert(0, str(args.reader_directory))
    from read_design3d import read_native, read_projected, read_vso

    args.previews.mkdir(parents=True, exist_ok=True)
    native = read_native((args.files / STEM).read_bytes())
    assert len(native["points"]) == 20 and len(native["facets"]) == 16
    frames = [tuple(round(v, 4) for v in obj["bounds"]) for obj in native["objects"]]
    assert Counter(frames) == Counter(BOUNDS), frames
    for obj in native["objects"]:
        first, last = obj["point_range"]
        points = native["points"][first - 1:last]
        xyz = list(zip(*(p["xyz"] for p in points)))
        bounds = tuple(round(v, 4) for axis in xyz for v in (min(axis), max(axis)))
        assert bounds == tuple(round(v, 4) for v in obj["bounds"])
    part = read_native((args.files / f"{STEM}.part").read_bytes())
    assert len(part["points"]) == 20 and len(part["facets"]) == 16
    assert vertices(native) == vertices(part)
    assert native["facets"] == part["facets"] and native["palette_rgb4"] == part["palette_rgb4"]
    vso = read_vso((args.files / f"{STEM}.vso").read_bytes())
    assert len(vso["points"]) == 20 and len(vso["facets"]) == 32
    assert vertices(native) == Counter(tuple(round(v, 4) for v in p) for p in vso["points"])
    for suffix, count, fills in [("wire", 64, 0), ("solid", 32, 16)]:
        name = f"{STEM}-{suffix}"
        paths = read_projected((args.files / name).read_bytes())["paths"]
        assert len(paths) == count and sum(path["attributes"][-1] for path in paths) == fills
        preview(paths, native["palette_rgb4"], args.previews / f"{name}.png")
    iff = (args.files / f"{STEM}.iff").read_bytes()
    assert iff[:4] == b"FORM" and iff[8:12] == b"ILBM"
    print("Verified 3 objects, 20 vertices, 16 facets, three object bounds, both mesh exports, both vector exports and ILBM.")


if __name__ == "__main__":
    main()
