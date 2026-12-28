#!/usr/bin/env python3
"""Use WinRail's Save As dialog to write every layout export from the open plan."""

import argparse
import os
import re
from pathlib import Path

from take import click, field, key, menu, wait_for

FORMATS = ("BMP", "PCX", "JPG", "PNG", "WMF", "EMF", "DXF")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("display", help="assigned hidden Xvfb display number")
    parser.add_argument("windows_draw", type=Path, help="host directory mapped as C:\\DRAW")
    parser.add_argument("stem", help="base filename, without an extension")
    parser.add_argument("formats", nargs="*", choices=FORMATS)
    options = parser.parse_args()
    if not re.fullmatch(r"\d{3,5}", options.display):
        parser.error("supply an assigned hidden X display number")
    os.environ["DISPLAY"] = ":" + options.display

    for extension in options.formats or FORMATS:
        name = options.stem + "." + extension
        destination = options.windows_draw / name
        if destination.exists():
            raise FileExistsError(destination)
        menu(17, 63, 107)
        wait_for("speichern unter")
        click(739, 422)
        key("Home", *(["Down"] * (1 + FORMATS.index(extension))), "Return")
        field(630, 394, name)
        click(804, 394)
        wait_for("WinRail -", timeout=6)
        if not destination.is_file() or destination.stat().st_size == 0:
            raise RuntimeError(f"WinRail did not write {name}")
        print(f"{name}  {destination.stat().st_size} bytes", flush=True)


if __name__ == "__main__":
    main()
