#!/usr/bin/env python3
"""Check the measured geometry in the FloorPlan Plus DXF export (inches)."""
import argparse
from collections import Counter
from pathlib import Path


def records(path):
    lines = path.read_text(encoding="ascii").splitlines()
    fields = {}
    entity = ""
    drawing = False
    for code, value in zip(lines[::2], lines[1::2]):
        if not drawing:
            drawing = (int(code), value) == (2, "ENTITIES")
            continue
        if int(code) == 0:
            if entity:
                yield entity, fields
            if value == "ENDSEC":
                return
            entity, fields = value, {}
        else:
            fields[int(code)] = value.strip()
    raise ValueError("DXF ENTITIES section is incomplete")


def location(fields, point=0):
    return float(fields[10 + point]), float(fields[20 + point])


def bounds(points):
    x, y = zip(*points)
    return min(x), min(y), max(x), max(y)


def close(actual, expected):
    if abs(actual - expected) > .02:
        raise ValueError(f"Expected {expected:g} inches, got {actual:g}")


def size(rectangle):
    x1, y1, x2, y2 = rectangle
    return x2 - x1, y2 - y1


def preview(path, target):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    colors = {0: "#191919", 4: "#008399", 5: "#2224bf", 7: "#272727",
              10: "#742428", 13: "#b87a7a"}
    figure, axes = plt.subplots(figsize=(8, 7.4), dpi=155)
    axes.set_aspect("equal")
    axes.axis("off")
    for kind, fields in records(path):
        color = colors.get(int(fields.get(62, 0)), "#202020")
        if kind == "SOLID":
            corners = [location(fields, i) for i in (0, 1, 3, 2)]
            axes.add_patch(plt.Polygon(corners, color=color, linewidth=0))
        elif kind == "LINE":
            axes.plot(*zip(location(fields), location(fields, 1)), color=color, linewidth=.85)
        elif kind == "POLYLINE":
            path_color = color
            closed = int(fields.get(70, 0)) & 1
            points = []
        elif kind == "VERTEX":
            points.append(location(fields))
        elif kind == "SEQEND":
            if closed:
                points.append(points[0])
            axes.plot(*zip(*points), color=path_color, linewidth=.85)
        elif kind == "TEXT":
            axes.text(*location(fields), fields[1], color=color,
                      fontsize=float(fields[40]) * 1.3, rotation=float(fields.get(50, 0)),
                      rotation_mode="anchor", va="baseline", ha="left")
    axes.autoscale_view()
    figure.savefig(target, bbox_inches="tight", pad_inches=.22)
    plt.close(figure)


def main(path):

    labels = Counter()
    measurements = {}
    fine_lines = []
    walls = []
    polylines = []
    route = []
    for kind, fields in records(path):
        if kind == "SOLID":
            walls.append([location(fields, i) for i in range(4)])
        elif kind == "TEXT":
            label = fields[1]
            labels[label] += 1
            if label.endswith("'"):
                measurements[label] = location(fields)
        elif kind == "POLYLINE":
            poly = []
            polylines.append((int(fields[62]), poly))
        elif kind == "VERTEX":
            poly.append(location(fields))
        elif kind == "LINE" and fields.get(62) == "5":
            route.append((location(fields), location(fields, 1)))
        elif kind == "LINE" and fields.get(62) == "0":
            fine_lines.append((location(fields), location(fields, 1)))

    assert len(walls) == 4
    close(abs(walls[0][1][0] - walls[0][0][0]), 288)
    close(abs(walls[1][1][1] - walls[1][0][1]), 192)
    close(size(bounds(walls[0]))[1], 6)

    bench, left, right = [bounds(points) for color, points in polylines if color == 5]
    close(size(bench)[0], 144)
    close(size(bench)[1], 24)
    close(size(left)[0], 108)
    close(size(left)[1], 48)
    close(size(right)[0], 108)
    close(size(right)[1], 48)
    close(right[0] - left[2], 48)
    assert len(route) == 3
    base, tip = route[0]
    close(base[0], tip[0])
    assert left[2] < tip[0] < right[0] and tip[1] > base[1]

    door, = [bounds(points) for color, points in polylines if color == 10]
    swing, = [bounds(points) for color, points in polylines if color == 7]
    window, = [bounds(points) for color, points in polylines if color == 4]
    close(swing[2] - door[0], 48)
    assert swing[1] < bounds(walls[2])[1]
    close(size(window)[0], 60)

    assert labels == Counter({
        "PACKING BENCH": 1, "SACKS": 2, "SEED PACKING ROOM": 1,
        "24'": 1, "16'": 1, "4'": 1,
    }), labels
    for label, expected in [("24'", (walls[0][0][0], walls[0][1][0])),
                            ("4'", (left[2], right[0]))]:
        tick_y = measurements[label][1] + 6
        ticks = sorted(
            x0 for (x0, y0), (x1, y1) in fine_lines
            if abs(x0 - x1) < .02 and abs(abs(y1 - y0) - 12) < .02
            and abs((y0 + y1) / 2 - tick_y) < .02
        )
        assert len(ticks) == 2, (label, ticks)
        for position, target in zip(ticks, expected):
            close(position, target)

    shared_clearance = min(right[0], swing[2]) - max(left[2], door[0])
    assert shared_clearance > 30
    print(f"Room 288 × 192 in with 6 in walls. Bench 144 × {size(bench)[1]:g} in.")
    print("Racks 108 × 48 in each. Aisle and door both 48 in wide. Window 60 in wide.")
    print(f"Aligned clear span shared by the door and the aisle is {shared_clearance:g} in.")
    print("Checked the labels, all three dimension figures, and the horizontal dimension ticks.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("--preview", type=Path)
    args = parser.parse_args()
    if args.preview:
        preview(args.source, args.preview)
    main(args.source)
