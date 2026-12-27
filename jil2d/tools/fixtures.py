#!/usr/bin/env python3
"""Write short JIL macro inputs for the original JIL2D test drawings."""
import argparse
from pathlib import Path


BASE = "add (1 2) (4 2) (4 5)"
OUTLINE = "add (1 2) (5 2) (5 3.5);add-pt 2.5 4.5;add-pt 1 4;add-pt 1 2"
ARC = "add (4 2) (3 3) (2 2);arc3"
RESET = (
    ".delete all;newln;set-layer current 0;set-style current 1;"
    "set UNITS in;set DWGSCALE 1;.draw-scale 1;"
)

DRAWINGS = {
    "EMPTY": "",
    "POINT": "add (-1.25 2.5)",
    "BASE": BASE,
    "ENDX": "add (1 2) (5.25 2) (4 5)",
    "OFFSET": "add (3 5) (6 5) (6 8)",
    "ENDED": f"{BASE};newln",
    "TWO": f"{BASE};newln;add (-1.25 -0.5) (0.75 1)",
    "LAYER": f"{BASE};set-layer current 19",
    "DASH": f"{BASE};set-style current 3",
    "STYLES": ";".join(
        f"add (1 {style * 0.4:.1f}) (4 {style * 0.4:.1f});"
        f"set-style current {style};newln"
        for style in range(1, 8)
    ),
    "CONSTR": f"{BASE};.set-constln",
    "OUTLINE": OUTLINE,
    "CIRCLE": "add (2.75 3.25);circle 1.25",
    "ARC": ARC,
    "ARC2": f"{ARC};reverse",
    "MEASURE": "add (1 2) (5 2) (3 3.25);hdims",
    "VDIM": "add (1 2) (1 5) (2.75 4);vdims",
    "SKDIM": "add (1 2) (5 4) (2 5);skdims",
    "UNITS": f"set UNITS mm;{BASE}",
    "SCALE": f"set DWGSCALE 2;.draw-scale 2;{BASE}",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("drive", type=Path, help="writable Atari C drive")
    args = parser.parse_args()
    for name, geometry in DRAWINGS.items():
        commands = [RESET]
        if geometry:
            commands.append(geometry + ";")
        commands.extend([
            f".write-binary all {name}.DWG DWGSCALE;",
            f".write-binary all {name}.FIG;",
            f"echo Finished {name};",
        ])
        path = args.drive / f"M{name[:7]}.JIL"
        path.write_text("\n".join(commands) + "\n", encoding="ascii")


if __name__ == "__main__":
    main()
