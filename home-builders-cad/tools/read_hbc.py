#!/usr/bin/env python3
"""Read Home Builders CAD coordinate sets and item estimate CSVs."""

import argparse
import json
from pathlib import Path

PROJECT_SUFFIXES = (".COORDINATES", ".CUSTOM", ".TEXT", ".TYPES")
UNITS_PER_INCH = 60


def _files(path):
    """Resolve the basename or any companion, including mixed-case Amiga names."""
    stem = path.stem if path.suffix.upper() in PROJECT_SUFFIXES else path.name
    found = {}
    for candidate in path.parent.iterdir():
        suffix = candidate.suffix.upper()
        if suffix not in PROJECT_SUFFIXES or candidate.stem.casefold() != stem.casefold():
            continue
        if suffix in found:
            raise ValueError(f"More than one {suffix} file for {path.parent / stem}")
        found[suffix] = candidate
    if ".COORDINATES" not in found:
        raise FileNotFoundError(f"No .COORDINATES file for {path.parent / stem}")
    return found


def _lines(path):
    # Preserve the full byte range of Amiga text and split on actual newlines.
    with path.open(encoding="latin-1", newline=None) as source:
        for number, line in enumerate(source, 1):
            line = line.removesuffix("\n")
            if line.strip():
                yield number, line


def _geometry(path):
    rows = []
    for number, line in _lines(path):
        try:
            values = [int(field) for field in line.split(",")]
            if len(values) != 11:
                raise ValueError
        except ValueError as exc:
            raise ValueError(f"{path}:{number}: expected 11 comma-separated integers") from exc
        rows.append(values)
    return rows


def _text(path):
    rows = []
    for number, line in _lines(path):
        try:
            item, byte_count, label = line.split(",", 2)
            item, byte_count = int(item), int(byte_count)
        except ValueError as exc:
            raise ValueError(f"{path}:{number}: expected an item ID, length and label") from exc
        rows.append({"id": item, "byte_count": byte_count, "label": label})
    return rows


def read_project(path):
    """Read a basename or an individual companion. Raw numeric rows keep their order."""
    files = _files(Path(path))
    return {
        "units_per_inch": UNITS_PER_INCH,
        "coordinates": _geometry(files[".COORDINATES"]),
        "custom": _geometry(files[".CUSTOM"]) if ".CUSTOM" in files else None,
        "text": _text(files[".TEXT"]) if ".TEXT" in files else None,
        "types": [line for _, line in _lines(files[".TYPES"])] if ".TYPES" in files else None,
    }


def read_estimate(path):
    """Read the seven-column Estimate.file written by the item-cost workflow."""
    rows = []
    for number, line in _lines(Path(path)):
        try:
            part, description, quantity, material, labor, overhead, total = line.split(",")
            row = {
                "part": int(part),
                "description": description,
                "quantity": float(quantity),
                "material": float(material),
                "labor": float(labor),
                "overhead": float(overhead),
                "total": float(total),
            }
        except ValueError as exc:
            raise ValueError(f"{path}:{number}: invalid seven-column estimate row") from exc
        rows.append(row)
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("--estimate", action="store_true", help="read an Estimate.file CSV")
    args = parser.parse_args()
    try:
        data = read_estimate(args.path) if args.estimate else read_project(args.path)
        output = json.dumps(data, indent=2, allow_nan=False)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"{exc}\n")
    print(output)


if __name__ == "__main__":
    main()
