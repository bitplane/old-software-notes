#!/usr/bin/env python3
"""Save the other GFA-DRAFT outputs and capture the reopened drawings."""

import argparse
from pathlib import Path
import time

from atari import align, click, key, menu, move, picked, shot, type_text, xdo
from perform import editor, open_file, park, reopen, save_no


def wait_file(path, trailer, seconds):
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        if path.is_file() and path.read_bytes().endswith(trailer):
            # Give GEM time to return to its output dialog.
            time.sleep(0.75)
            return
        time.sleep(0.2)
    raise RuntimeError(f"{path.name} did not reach its trailer")


def printer(guest):
    open_file(155)
    save_no()
    time.sleep(1.4)
    click(500, 89)
    click(75, 360)
    wait_file(guest / "GFADRAFT/FILM/FRONT.PRN", b"\x1bA\x0c\x1bA\x0c", 65)
    click(565, 360)
    editor()


def store_symbol(guest, pictures):
    move(79, 49)
    xdo("mousedown", 1)
    time.sleep(0.3)
    move(627, 388, stride=11)
    time.sleep(0.5)
    xdo("mouseup", 1)
    time.sleep(0.4)
    menu(283, 311, 27)
    picked()
    time.sleep(1.1)
    xdo("key", "--repeat", 14, "BackSpace")
    type_text("FRONT.SYM")
    shot(pictures / "symbol-save.png")
    key("Return")
    end = time.monotonic() + 8
    symbol = guest / "FRONT.SYM"
    while not symbol.exists() and time.monotonic() < end:
        time.sleep(0.3)
    if symbol.stat().st_size < 1900:
        raise RuntimeError("The symbol did not capture the whole sheet")
    editor()

    open_file(59)
    reopen()
    # FRONT and START are the first two numbered files in this guest folder.
    click(252, 198)
    key("Return")
    editor()
    menu(283, 314, 43)
    picked()
    time.sleep(1.1)
    shot(pictures / "symbol-load.png")
    key("Return")
    time.sleep(1.2)
    move(79, 388)
    time.sleep(0.55)
    click(79, 388)
    time.sleep(0.5)
    park()
    shot(pictures / "symbol.png")


def gem(guest, pictures):
    # On boot the utility starts with the usual plotter-style form.
    align()
    click(321, 297)
    time.sleep(0.55)
    click(85, 128)
    picked()
    time.sleep(1.5)
    click(253, 182)
    key("Return")
    time.sleep(0.75)
    click(67, 336)
    click(75, 361)
    wait_file(guest / "GFADRAFT/FILM/FRONT.GEM", b"\xff\xff", 18)
    shot(pictures / "gem-utility.png")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("printer", "symbol", "gem"))
    parser.add_argument("guest", type=Path)
    parser.add_argument("pictures", type=Path)
    parser.add_argument("--startup", action="store_true",
                        help="open the suggested FRONT.000 in the startup picker first")
    args = parser.parse_args()
    args.pictures.mkdir(parents=True, exist_ok=True)
    try:
        if args.startup:
            picked()
            time.sleep(0.75)
            key("Return")
            editor()
            align()
            shot(args.pictures / "native.png")
        if args.mode == "printer":
            printer(args.guest)
        elif args.mode == "symbol":
            store_symbol(args.guest, args.pictures)
        else:
            gem(args.guest, args.pictures)
    except Exception:
        shot(args.pictures / f"{args.mode}-error.png")
        raise


if __name__ == "__main__":
    main()
