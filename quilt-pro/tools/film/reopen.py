#!/usr/bin/env python3
"""Open the two filmed native files in a newly started copy of Quilt-Pro."""
import argparse
from pathlib import Path
import subprocess

from record import guest, prepare_blank, shot


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("take", type=Path)
    parser.add_argument("display", type=int)
    args = parser.parse_args()
    args.take = args.take.resolve()
    for name in ("BLOCKS/PINWHEEL.BLK", "PROJECTS/ROCKER.PRJ"):
        if not (args.take / "C/QUILTPRO" / name).is_file():
            parser.error(f"Missing the filmed file {name}")
    launcher = subprocess.Popen(["./run-hidden", str(args.display)], cwd=args.take)
    try:
        prepare_blank(args, launcher)
        guest(args, "click", 106, 27, "click", 127, 63, "click", 135, 252,
              "click", 408, 320, "wait", 1, "click", 612, 106, "move", 410, 391, step=45)
        shot(args, "PINWHEEL")
        guest(args, "click", 19, 27, "click", 54, 64, "click", 135, 252,
              "click", 408, 320, "wait", 1, "move", 425, 363, step=45)
        shot(args, "ROCKER")
    finally:
        launcher.terminate()
        launcher.wait(timeout=10)


if __name__ == "__main__":
    main()
