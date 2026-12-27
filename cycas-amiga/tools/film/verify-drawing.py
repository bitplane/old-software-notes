#!/usr/bin/env python3
"""Validate the native pump-shed geometry and its CYCAS part and symbol."""
from collections import Counter
from math import isclose
from pathlib import Path
import argparse
import importlib.util
import struct


def load_reader(path):
    spec = importlib.util.spec_from_file_location("read_cycas178", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.read


def close(actual, expected):
    if not isclose(actual, expected, abs_tol=0.0001):
        raise ValueError(f"Expected {expected}, got {actual}")


def bounds(points):
    return [(min(axis), max(axis)) for axis in zip(*points)]


def check(master):
    entities = master["entities"]
    counts = Counter((row["layer"], row["kind"]) for row in entities)
    walls = [row for row in entities if row["type"] == 5]
    lines = [row for row in entities if row["type"] == 1 and row["layer"] == 0]
    iso = [row for row in entities if row["layer"] == 1]
    if len(walls) != 4 or len(lines) != 1 or not iso or any(row["type"] != 1 for row in iso):
        raise ValueError(f"Unexpected native content: {counts}")
    shell = bounds(point for wall in walls for point in wall["corners"])
    for (lo, hi), length in zip(shell, (4.8, 3.0, 2.5)):
        close(hi - lo, length)
    front, = [wall for wall in walls if wall["opening_count"] == 2]
    record = bytes.fromhex(front["hex"])
    start = 302 + len(front["plan_edges"]) * 36
    for index, (position, width, sill, head) in enumerate(((1.7, 1.4, 0, 2.1), (3.5, 1.01, 1, 2.26))):
        opening = bounds(struct.unpack_from(">3d", record, start + index * 244 + item * 26) for item in range(8))
        close(opening[0][0] - shell[0][0], position)
        close(opening[0][1] - opening[0][0], width)
        close(opening[2][0], sill)
        close(opening[2][1], head)
    tank, = [row for row in entities if row["type"] == 9]
    model = bounds(tank["vertices"])
    if len(tank["vertices"]) != 48:
        raise ValueError("Tube is not the 24-sided tank")
    for axis, toward in enumerate((2.4, 1.45)):
        lo, hi = model[axis]
        close(hi - lo, 1.2)
        close((lo + hi) / 2 - shell[axis][0], toward)
    close(model[2][0], 0)
    close(model[2][1], 1.6)
    dash, = lines
    close(dash["start"][0], dash["end"][0])
    close(dash["start"][0], sum(model[0]) / 2)
    close(dash["start"][1], model[1][0])
    close(dash["start"][1] - dash["end"][1], 0.44)
    text, = [row for row in entities if row["type"] == 3]
    if text["text"] != "TANK DIA. 1.20 m":
        raise ValueError(f"Unexpected tank label {text['text']!r}")
    dim, = [row for row in entities if row["type"] == 4]
    if len(dim["points"]) != 2:
        raise ValueError("The plan should have exactly two dimension witnesses")
    close(dim["letter_height_mm"], 4)
    close(dim["points"][1]["preceding_value"], 1.4)
    print(f"Master verified. {len(iso)} hidden-line segments; opening 1.40 × 2.10 m; tank 1.20 × 1.60 m.")
    return len(iso)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reader", type=Path)
    parser.add_argument("drawings", type=Path)
    args = parser.parse_args()
    read = load_reader(args.reader)
    load = lambda name: read((args.drawings / name).read_bytes(), include_raw=True)
    segments = check(load("Pump-Shed.CYC"))
    for name, kind in (("Pump-Shed-Isometry.part", "part"), ("Pump-Shed-Isometry.sym", "symbol")):
        if (args.drawings / name).exists():
            data = load(name)
            if data["kind"] != kind or len(data["entities"]) != segments:
                raise ValueError(f"Unexpected {kind} framing or line count")
            if any(row["type"] != 1 for row in data["entities"]):
                raise ValueError(f"Unexpected {kind} geometry")
            print(f"{name} verified. {segments} lines.")
    if (args.drawings / "Pump-Shed.prefs").exists():
        data = load("Pump-Shed.prefs")
        if data["kind"] != "preferences":
            raise ValueError("Expected standalone CYCAS preferences")
        print("Pump-Shed.prefs verified.")


if __name__ == "__main__":
    main()
