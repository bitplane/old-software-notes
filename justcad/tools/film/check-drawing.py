#!/usr/bin/env python3
"""Check the filmed drawing and its two JustCad exports."""

import argparse
from collections import Counter
import importlib.util
from math import isclose
from pathlib import Path


LABELS = {
    '12.000"', '6.000"', '1.500"', '1/2 IN. HOLE',
    "MASON'S LINE WINDER", "1/2 IN. PLYWOOD", "BOTH NOTCHES",
}
PROFILE = Counter(line=6, arc=2, circle=1)


def close(actual, expected):
    if not isclose(actual, expected, abs_tol=0.001):
        raise ValueError(f"Expected {expected}, got {actual}")


def point(actual, expected):
    for value, target in zip(actual, expected, strict=True):
        close(value, target)


def profile_checks(entities, origin):
    def relative(coordinates):
        return [value - base for value, base in zip(coordinates, origin, strict=True)]

    arcs = sorted((item for item in entities if item["type"] == "arc"), key=lambda item: item["center"])
    for arc, x, middle in zip(arcs, (0, 12), (1.5, 10.5), strict=True):
        point(relative(arc["center"]), (x, 3))
        point(relative(arc["midpoint"]), (middle, 3))
        close(arc["radius"], 1.5)
    hole, = (item for item in entities if item["type"] == "circle")
    point(relative(hole["center"]), (6, 5))
    close(hole["radius"], 0.25)

    expected_edges = {
        ((0, 0), (12, 0)), ((0, 6), (12, 6)),
        ((0, 0), (0, 1.5)), ((0, 4.5), (0, 6)),
        ((12, 0), (12, 1.5)), ((12, 4.5), (12, 6)),
    }
    edges = set()
    for item in entities:
        if item["type"] == "line":
            ends = [tuple(round(value, 3) for value in relative(item[key])) for key in ("start", "end")]
            edges.add(tuple(sorted(ends)))
    if edges != expected_edges:
        raise ValueError(f"Unexpected profile edges: {edges}")


def dxf_records(path):
    lines = path.read_text(encoding="ascii").splitlines()
    section = None
    records = []
    version = None
    for code, value in zip(lines[::2], lines[1::2], strict=True):
        code, value = int(code), value.strip()
        if code == 2 and value == "ENTITIES":
            section = "entities"
        elif code == 0 and value == "ENDSEC":
            section = None
        elif code == 1 and value == "AC1009":
            version = value
        elif section == "entities":
            if code == 0:
                records.append((value, {}))
            else:
                records[-1][1][code] = value
    if version != "AC1009":
        raise ValueError("DXF is not R12.")
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    parser.add_argument("drawing_dir", type=Path)
    args = parser.parse_args()
    spec = importlib.util.spec_from_file_location(
        "justcad", args.repo / "programs/justcad/new/read_justcad.py",
    )
    reader = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(reader)

    directory = args.drawing_dir
    native = reader.read_justcad((directory / "winder.jcd").read_bytes(), "jcd")["entities"]
    counts = Counter(item["type"] for item in native)
    if counts != PROFILE + Counter(linear_dimension=2, radial_dimension=1, leader=1, text=3):
        raise ValueError(f"Unexpected native entities: {counts}")
    if {item["text"] for item in native if "text" in item} != LABELS:
        raise ValueError("Unexpected native lettering or dimensions.")
    ends = [item[key] for item in native if item["type"] == "line" for key in ("start", "end")]
    origin = [min(coordinates) for coordinates in zip(*ends, strict=True)]
    profile_checks(native, origin)

    associate = reader.read_justcad((directory / "Winder.jca").read_bytes(), "jca")["entities"]
    if Counter(item["type"] for item in associate) != PROFILE:
        raise ValueError("Unexpected Associate entities.")
    profile_checks(associate, (0, 0))

    records = dxf_records(directory / "winder.dxf")
    if Counter(kind for kind, _ in records) != Counter(LINE=39, ARC=2, CIRCLE=1, TEXT=7):
        raise ValueError("Unexpected DXF entities.")
    if {fields[8] for _, fields in records} != {"clay"}:
        raise ValueError("Unexpected DXF layers.")
    if {fields[1] for kind, fields in records if kind == "TEXT"} != LABELS:
        raise ValueError("Unexpected DXF lettering or dimensions.")
    arcs = sorted((fields for kind, fields in records if kind == "ARC"), key=lambda fields: float(fields[10]))
    for arc, x, start, end in zip(arcs, (0, 12), (270, 90), (90, 270), strict=True):
        point((float(arc[10]) - origin[0], float(arc[20]) - origin[1]), (x, 3))
        close(float(arc[40]), 1.5)
        close(float(arc[50]), start)
        close(float(arc[51]), end)
    hole, = (fields for kind, fields in records if kind == "CIRCLE")
    point((float(hole[10]) - origin[0], float(hole[20]) - origin[1]), (6, 5))
    close(float(hole[40]), 0.25)

    print("Verified the 12 × 6-inch JCD, nine-object JCA and R12 DXF.")


if __name__ == "__main__":
    main()
