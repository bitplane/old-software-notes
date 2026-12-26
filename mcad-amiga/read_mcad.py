#!/usr/bin/env python3
"""Read mCAD 1.2.5 ASCII drawings and parts into connected polylines."""

import argparse
import json
from dataclasses import asdict, dataclass
from math import isfinite
from pathlib import Path


@dataclass(frozen=True)
class Polyline:
    points: tuple[tuple[float, float], ...]
    color: int | None
    line_type: int | None


@dataclass(frozen=True)
class Drawing:
    # Save order. An ungrouped primitive occupies a one-element group.
    groups: tuple[tuple[Polyline, ...], ...]


def loads(text: str) -> Drawing:
    """Read native coordinates and trailer directives, discarding comments.

    Blank lines delimit objects. A *>, in that object's trailer, joins
    it to the next object. Omitted pen and line type are represented by None.
    """
    groups = []
    group = []
    points = []
    color = line_type = None
    join_next = trailer = False

    def finish_object():
        nonlocal color, line_type, join_next, trailer
        if not points:
            return
        group.append(Polyline(tuple(points), color, line_type))
        if not join_next:
            groups.append(tuple(group))
            group.clear()
        points.clear()
        color = line_type = None
        join_next = trailer = False

    for number, line in enumerate(text.splitlines(), 1):
        fields = line.split()
        if not fields:
            finish_object()
            continue

        tag = fields[0]
        if tag in {"*>", "*C", "*L"}:
            if not points:
                raise ValueError(f"line {number}: {tag} has no preceding points")
            trailer = True
            if tag == "*>":
                join_next = True
                continue
            try:
                value = int(fields[1], 10)
            except (IndexError, ValueError) as exc:
                raise ValueError(f"line {number}: {tag} needs an integer") from exc
            if tag == "*C":
                color = value
            else:
                line_type = value
            continue

        if tag.startswith("*"):
            raise ValueError(f"line {number}: unknown directive {tag}")
        try:
            x = float(tag)
        except ValueError:
            continue  # A nonnumeric line is a comment.
        try:
            y = float(fields[1])
        except (IndexError, ValueError) as exc:
            raise ValueError(f"line {number}: expected a coordinate pair") from exc
        if not isfinite(x) or not isfinite(y):
            raise ValueError(f"line {number}: coordinates must be finite")
        if trailer:
            # Accept input with the blank line after an explicit trailer omitted.
            finish_object()
        points.append((x, y))

    finish_object()
    if group:
        raise ValueError("the final object joins to a missing next object")
    return Drawing(tuple(groups))


def read(path: str | Path) -> Drawing:
    return loads(Path(path).read_text(encoding="ascii"))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("drawing", type=Path)
    args = parser.parse_args()
    try:
        drawing = read(args.drawing)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"{args.drawing}: {exc}\n")
    print(json.dumps(asdict(drawing), indent=2))


if __name__ == "__main__":
    main()
