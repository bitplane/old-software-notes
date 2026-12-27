#!/usr/bin/env python3
"""Write the IBM CAD/3SX startup macro used to make original test drawings."""
import argparse
from pathlib import Path

DRAWINGS = {
    "EMPTY": [],
    "LINEA": ["Line", (1.25, 0.75), (2, 1.5)],
    "LINEB": ["Line", (1.25, 0.75), (2.5, 1.5)],
    "BOX": ["Box", (0.75, 0.5), (2.5, 1.5)],
    "CIRCLE": ["Arcs", (2.25, 2), (0.625, 0)],
    "CIRC2": ["Arcs", (2.25, 2), (0.875, 0)],
    "POINT": ["Point", (1.375, 2.125)],
    "WORD": ["Text", (1.125, 1.75), '" SLOT " TEXT-INPUT'],
    "RED": ["Color", "Lines", "Red", "Draw", "Line", (1.25, 0.75), (2, 1.5)],
    "GREEN": ["Color", "Lines", "Green", "Draw", "Line", (1.25, 0.75), (2, 1.5)],
    "VIEWS": ["Line", (1.25, 0.75), (2, 1.5), "Level", "NEW_VIEW", "NAME",
              '" SIDE " TEXT-INPUT', "Line", (1, 2.5), (2, -1)],
    "HATCH": ["Box", (0.75, 0.5), (2.5, 1.5), "Xhatch", "CROSS_HATCH",
              '" 0.25 " NUMBER-INPUT', '" 45 " NUMBER-INPUT',
              "0 >RELATIVE-SHAPE ?SHAPE-PICK"],
    "POLY": ["Polygn", '" 5 " NUMBER-INPUT', "RADIUS_TO_FLATS", (2.25, 2), (0.75, 0)],
    "PLATE": ["Box", (0.75, 0.5), (4, 2.5), "Arcs", (1.375, 1.125), (0.25, 0),
              (3.875, 2.375), (0.375, 0), "Line", (2.375, 2.875), (1.75, 0)],
    "DASH": ["Customize", "Line_Type", "CHECK-LIST SHORT-DASH", "Draw",
             "Line", (1.25, 0.75), (2, 1.5)],
}


def fixture(name, operations):
    commands = ["Files", "New_Drawing", "YES", "Color", "Lines", "White", "Draw"]
    for operation in operations:
        if isinstance(operation, tuple):
            x, y = operation
            commands.append(f'" {x} {y} " XY-INPUT')
        else:
            commands.append(operation)
    return commands + ["Files", "Compress+Save", f'" {name}.DWG " TEXT-INPUT']


def write_macro(path, commands):
    lines = ["FAST-MACRO", *commands, "End_Macro"]
    path.write_bytes(("\r\n".join(lines) + "\r\n\x1a").encode("ascii"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("macro", type=Path)
    parser.add_argument("names", nargs="*")
    args = parser.parse_args()
    commands = []
    for name in args.names or DRAWINGS:
        commands.extend(fixture(name, DRAWINGS[name]))
    write_macro(args.macro, commands)


if __name__ == "__main__":
    main()
