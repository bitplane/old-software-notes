#!/usr/bin/env python3
"""Save the other JIL2D drawing formats and reopen disposable copies."""
import argparse
from pathlib import Path
import shutil

from record import Atari, WIDE, pause


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    parser.add_argument("display", type=int)
    parser.add_argument("state", type=Path)
    args = parser.parse_args()
    if args.display < 661:
        parser.error("Use an assigned hidden display")
    work = args.work.resolve()
    state = args.state.resolve()
    drive = state / "drive"
    drawing = work / "drawing"
    if not (drawing / "WRENCH.DWG").is_file():
        parser.error("The first DWG save must be preserved before exporting")
    app = Atari(args.display, state, work / "take-shots")
    app.ready()
    app.end_line()

    for extension, command in (("FIG", ".write-binary all"), ("MON", "write-mon"),
                               ("PI3", "write-mon")):
        name = f"WRENCH.{extension}"
        app.command(f"{command} {name}")
        shutil.copyfile(drive / name, drawing / name)

    app.commands("delete all", ".read-binary WRENCH.FIG", "unselectall", WIDE, "redraw")
    app.move(522, 326)
    app.shot("reopened-fig")

    for extension in ("MON", "PI3"):
        app.ready()
        app.key("Insert")
        app.type(f"read-mon WRENCH.{extension}")
        app.key("Return")
        pause(1.3)
        app.shot(f"reopened-{extension.lower()}")
        app.click(520, 323)
        app.ready()


if __name__ == "__main__":
    main()
