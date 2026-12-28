#!/usr/bin/env python3
"""Export each installed Claris CAD format to Basilisk II's Unix volume."""

import argparse
from pathlib import Path

from take import Take


def save_as(guest, target, choice):
    guest.menu(65, 22, 79, 137)
    guest.rest(0.8)
    guest.click(613, 296)
    guest.click(413, 262, 2)
    guest.rest(0.65)
    guest.menu(413, 369, *choice)
    guest.rest(0.85)
    guest.drag((549, 396), (375, 396), 0.34)
    guest.type(target, 70)
    guest.click(613, 347)
    guest.rest(1.05)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    parser.add_argument("display")
    parser.add_argument("format", choices=["stationery", "pict", "macdraw", "data"])
    args = parser.parse_args()
    guest = Take(args.work.resolve(), args.display, record=True)
    # Start each export with the 125% native drawing active at the top of the page.
    if args.format == "stationery":
        save_as(guest, "Screen-Stationery", (420, 385))
    elif args.format == "pict":
        save_as(guest, "Screen-PICT", (408, 400))
        guest.click(642, 324)
    elif args.format == "macdraw":
        save_as(guest, "Screen-MacDraw", (445, 448))
    else:
        guest.click(398, 189)
        guest.menu(151, 22, 172, 73)
        guest.click(151, 290, 2)
        guest.type("1")
        guest.key("Return")
        guest.click(90, 92)
        save_as(guest, "Screen-Data", (433, 417))
        guest.click(551, 324)
    guest.rest(1.15)


if __name__ == "__main__":
    main()
