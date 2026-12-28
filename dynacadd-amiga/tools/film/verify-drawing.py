#!/usr/bin/env python3
"""Check the film's native geometry, dimensions and transfer entity counts."""
import argparse
from collections import Counter
import importlib.util
import math
import sys
from pathlib import Path

MODEL = Counter({(0, "3D_Line"): 28, (0, "3D_Face"): 26,
                 (1, "3D_Line"): 16, (1, "3D_Face"): 12})
SHEET = Counter({(2, "2D_Line"): 280, (3, "2D_Line"): 1,
                 (3, "2D_Text"): 5, (3, "2D_Circle"): 1})
LABELS = {"24 CM DIA.", "12 CM DECK CLEARANCE", "END VIEW", "ISOMETRIC", "CREAM CAN CRADLE"}


def load_reader(location):
    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location("read_dynacadd", location)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def check(condition, message):
    if not condition:
        raise ValueError(message)


def counts(entities):
    return Counter((item["layer"], item["entity"]) for item in entities)


def bounds(entities, layer):
    points = (point for entity in entities if entity["layer"] == layer
              for point in entity["values"])
    return tuple((round(min(axis) * 2.54, 6), round(max(axis) * 2.54, 6))
                 for axis in zip(*points))


def check_native(root, reader):
    model = reader.read_native((root / "Cradle.PRT").read_bytes())
    sheet = reader.read_native((root / "Cradle/Sheet.DPT").read_bytes())
    check(counts(model) == MODEL, f"Unexpected model content {counts(model)}")
    check(counts(sheet) == SHEET, f"Unexpected sheet content {counts(sheet)}")
    check(bounds(model, 0) == ((-18, 18), (-25, 0), (0, 16)), "Board extents differ")
    check(bounds(model, 1) == ((-15, 15), (-27, 2), (-3, 0)), "Skid extents differ")
    check(LABELS == {item["text"] for item in sheet if "text" in item}, "Sheet labels differ")
    for item in sheet:
        if "text" in item:
            size = (.48, .6) if item["text"] == "CREAM CAN CRADLE" else (.39, .47)
            check(tuple(round(value * 2.54, 5) for value in item["values"][2:4]) == size,
                  f"Lettering dimensions differ for {item['text']}")
    circle = next(item for item in sheet if item["entity"] == "2D_Circle")
    x, y, radius, *_ = (value * 2.54 for value in circle["values"])
    check(all(math.isclose(a, b, abs_tol=1e-6)
              for a, b in zip((x, y, radius), (7.3, 13.52999, 4.08))),
          "Can section differs")
    deck = next(item for item in sheet if item["layer"] == 3 and item["entity"] == "2D_Line")
    first, last = [[round(value*2.54, 6) for value in point] for point in deck["values"]]
    check((first, last) == ([0.92, 5.38], [13.85, 5.38]), "Deck line differs")
    check(math.isclose((y - radius - first[1]) / 0.34, 11.97056, abs_tol=1e-5),
          "Deck clearance differs")
    check((root / "Cradle/Sheet.DWG").stat().st_size > 0, "Sheet settings absent")
    print("Native drawing agrees with the model, layers and clearance.")


def read_dxf(path):
    lines = [line.strip() for line in path.read_text(encoding="ascii").splitlines()]
    pairs = list(zip(lines[::2], lines[1::2]))
    start = pairs.index(("2", "ENTITIES"))
    end = pairs.index(("0", "ENDSEC"), start)
    return Counter(value for code, value in pairs[start+1:end] if code == "0")


def check_transfers(root, reader):
    drawing = reader.read_def((root / "transfer/Cradle.DEF").read_bytes())
    check(counts(drawing["entities"]) == MODEL + SHEET, "DEF object counts differ")
    check(read_dxf(root / "transfer/Cradle2.DXF") == Counter(LINE=281, CIRCLE=1, TEXT=5),
          "DXF 2D object counts differ")
    check(read_dxf(root / "transfer/Cradle3.DXF") == Counter(LINE=44, **{"3DFACE": 38}),
          "DXF 3D object counts differ")
    figure = reader.read_native((root / "transfer/Cradle.FIG").read_bytes())
    check(Counter(item["entity"] for item in figure) ==
          Counter({"2D_Line": 281, "2D_Text": 5, "2D_Circle": 1}), "Figure object counts differ")
    print("DEF, DXF and figure exports carry the expected entities.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture", type=Path)
    parser.add_argument("reader", type=Path)
    parser.add_argument("--native-only", action="store_true")
    args = parser.parse_args()
    reader = load_reader(args.reader)
    check_native(args.fixture, reader)
    if not args.native_only:
        check_transfers(args.fixture, reader)


if __name__ == "__main__":
    main()
