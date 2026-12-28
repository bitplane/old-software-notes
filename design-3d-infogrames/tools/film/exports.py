#!/usr/bin/env python3
"""Save and reopen Design 3D exports from the film's native model."""
import argparse
from pathlib import Path
from time import sleep

from take import angle, click, load_menu, requester, save_menu, shot, ui

SAVE_ROWS = {"part": 217, "vso": 249, "iff": 281, "wire": 313, "solid": 345}
NAMES = {
    "part": "Loading-ramps.part", "vso": "Loading-ramps.vso",
    "iff": "Loading-ramps.iff", "wire": "Loading-ramps-wire",
    "solid": "Loading-ramps-solid",
}


def vso_requester():
    click(357, 274)
    sleep(.4)
    requester(NAMES["vso"], clear=9)


def save(kind, work):
    filename = work / NAMES[kind]
    if filename.exists():
        raise FileExistsError(filename)
    save_menu(SAVE_ROWS[kind])
    if kind == "vso":
        vso_requester()
        if not filename.is_file():
            click(396, 307)
            click(464, 544)
    else:
        requester(NAMES[kind])
    if not filename.is_file() or not filename.stat().st_size:
        shot(f"failed-{kind}")
        raise RuntimeError(f"Save did not create {filename.name}")
    print(f"{filename.name}: {filename.stat().st_size} bytes", flush=True)


def load(kind):
    if kind == "part":
        load_menu(249)
        requester(NAMES[kind])
    elif kind == "vso":
        load_menu(281)
        vso_requester()
        click(396, 307)
        click(464, 544)
    elif kind == "ascii":
        load_menu()
        requester("ASCII-reopen")
    else:
        load_menu()
        requester("Loading-ramps")
    ui.move(864, 177)
    shot(f"reopen-{kind}")


def hero():
    ui.menu(354, 249)
    angle(241, "35")
    angle(342, "-14")
    click(1015, 571)
    sleep(.8)
    click(653, 870)
    click(367, 904)
    click(367, 904)
    click(1124, 638)
    sleep(1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=["save", "load", "hero"])
    parser.add_argument("work", type=Path)
    parser.add_argument("kinds", nargs="*")
    args = parser.parse_args()
    if args.operation == "hero":
        hero()
        return
    for kind in args.kinds:
        if args.operation == "save":
            save(kind, args.work)
        else:
            load(kind)


if __name__ == "__main__":
    main()
