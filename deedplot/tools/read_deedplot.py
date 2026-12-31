#!/usr/bin/env python3
"""Read DeedPlot PLT survey calls and draw the saved station coordinates."""

from __future__ import annotations

import argparse
import csv
import re
from dataclasses import asdict, dataclass
from html import escape
import json
from math import isfinite
from pathlib import Path


Point = tuple[float, float]
Segment = tuple[Point, Point]
SIGNATURE = '"Data for DEEDPLT0.'


@dataclass
class Call:
    to: str
    from_station: str
    azimuth_deg: float
    distance_ft: float
    original: str
    north_increment_ft: float
    east_increment_ft: float
    north_ft: float
    east_ft: float
    remark: str
    typed_direction: str = ""
    direction_mode: str = ""
    typed_distance: str = ""
    distance_unit: str = ""
    declination_east_negative: float | None = None
    title: str = ""

    @property
    def xy(self) -> Point:
        return self.east_ft, self.north_ft


@dataclass
class Traverse:
    header: tuple[str, str, str, str]
    opened: str
    header_coordinates: tuple[float, float, float, float]
    schema: str
    calls: list[Call]


def fields(line: str) -> tuple[str, str, str, str]:
    row = next(csv.reader([line], skipinitialspace=True, strict=True), [])
    if len(row) != 4:
        raise ValueError("expected four comma-separated fields")
    first, second, third, fourth = row
    return first, second, third, fourth


# A station name is written between quotes with no escaping, so line 1 is not CSV.
CALL_LINE = re.compile(r'^"(.*)","(.*)",([^,]*),([^,]*)$')


def call_fields(line: str) -> tuple[str, str, str, str]:
    match = CALL_LINE.match(line)
    if not match:
        raise ValueError("not a station line")
    return match.group(1), match.group(2), match.group(3), match.group(4)


def typed(line: str, start: bool) -> dict:
    """Line 2: the text as typed. Rejected entries stay in, so take the last c and t tokens.

    In the start station's record the title follows the declination with no
    separator; a title that begins with a digit cannot be split off with certainty.
    """
    head, mark, tail = line.rpartition("\u03b4")
    if not mark:
        return {}
    # QuickBASIC writes the number with a sign column: " 0", " 10", "-10".
    pattern = r"[ -](?:\d*\.)?\d+"
    number = re.match(r" 0(?!\.)|" + pattern if start else pattern, tail)
    value = float(number.group(0)) if number else None
    result = {"declination_east_negative": value}
    if start and number:
        result["title"] = tail[number.end():]
    directions = re.findall(r"(?:^|\s)c(\S*?)([AQGMRS])(?=\s|$)", head)
    distances = re.findall(r"(?:^|\s)t(\S*?)([FMPRGNTY]|U\{[^}]*\})(?=\s|$)", head)
    if directions:
        result["typed_direction"], result["direction_mode"] = directions[-1]
    if distances:
        result["typed_distance"], result["distance_unit"] = distances[-1]
    return result


def numbers(*values: str) -> tuple[float, ...]:
    converted = tuple(float(value) for value in values)
    if not all(map(isfinite, converted)):
        raise ValueError("non-finite number")
    return converted


def read_plt(path: Path) -> list[Traverse]:
    data = path.read_bytes()
    # DOS text I/O recognizes Ctrl-Z as EOF. Keep blank remarks between CRLFs.
    lines = data.partition(b"\x1a")[0].decode("cp437").split("\n")
    if lines[-1] == "":
        lines.pop()
    lines = [line.removesuffix("\r") for line in lines]

    traverses = []
    offset = 0
    while offset < len(lines):
        if offset + 4 > len(lines):
            raise ValueError(f"line {offset + 1}: incomplete four-line record")
        first, second, third, fourth = lines[offset : offset + 4]
        try:
            if first.startswith(SIGNATURE):
                header = fields(first)
                dn, de, north, east = numbers(*fields(third))
                traverses.append(Traverse(header, second, (dn, de, north, east), fourth, []))
            elif traverses:
                to, from_station, azimuth, distance = call_fields(first)
                traverses[-1].calls.append(
                    Call(
                        to, from_station, *numbers(azimuth, distance), second,
                        *numbers(*fields(third)), fourth,
                        **typed(second, to == from_station and not traverses[-1].calls),
                    )
                )
            else:
                raise ValueError("missing DeedPlot drawing header")
        except (ValueError, csv.Error) as error:
            raise ValueError(f"line {offset + 1}: {error}") from error
        offset += 4

    if not traverses:
        raise ValueError("empty DeedPlot drawing")
    return traverses


def linework(traverses: list[Traverse]) -> tuple[list[Segment], list[str]]:
    stations: dict[str, Point] = {}
    segments = []
    warnings = []
    for traverse in traverses:
        for call in traverse.calls:
            if call.to in stations:
                warnings.append(f"Duplicate station {call.to!r}")
            if call.to != call.from_station:
                start = stations.get(call.from_station)
                if start is None:
                    warnings.append(f"{call.to!r} refers to missing station {call.from_station!r}")
                else:
                    segments.append((start, call.xy))
            stations[call.to] = call.xy
    return segments, warnings


def svg(segments: list[Segment], title: str) -> str:
    if not segments:
        raise ValueError("drawing has no resolved segments")
    xs, ys = zip(*(point for segment in segments for point in segment))
    left, right = min(xs), max(xs)
    bottom, top = min(ys), max(ys)
    span = max(right - left, top - bottom, 1)
    padding = span * 0.06
    width = right - left + 2 * padding
    height = top - bottom + 2 * padding
    view_box = f"{left - padding:g} {-top - padding:g} {width:g} {height:g}"
    lines = [
        f'<line x1="{x1:.12g}" y1="{-y1:.12g}" x2="{x2:.12g}" y2="{-y2:.12g}"/>'
        for (x1, y1), (x2, y2) in segments
    ]
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view_box}">',
        f"<title>{escape(title)}</title>",
        f'<g stroke="#172f4c" stroke-width="{span / 320:g}" stroke-linecap="round">',
        *lines,
        "</g>",
        "</svg>",
        "",
    ])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("drawing", type=Path)
    parser.add_argument("--svg", metavar="PATH", type=Path, help="write a plot of the saved positions")
    args = parser.parse_args()
    try:
        traverses = read_plt(args.drawing)
        segments, warnings = linework(traverses)
        if args.svg:
            args.svg.write_text(svg(segments, args.drawing.stem), encoding="utf-8")
    except (OSError, ValueError) as error:
        parser.exit(1, f"{args.drawing}: {error}\n")

    print(json.dumps({
        "length_unit": "US survey foot",
        "axes": ["east", "north"],
        "traverses": [asdict(traverse) for traverse in traverses],
        "segments": segments,
        "warnings": warnings,
    }, indent=2))


if __name__ == "__main__":
    main()
