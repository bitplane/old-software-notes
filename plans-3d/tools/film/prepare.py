#!/usr/bin/env python3
"""Restore the same model at a chapter boundary before recording a pickup."""

import argparse
from pathlib import Path
from time import sleep

from controls import Plans
from record import BLOCK, HIDE, rexx


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    parser.add_argument("display", type=int)
    parser.add_argument("model", type=Path)
    parser.add_argument("until", choices=("stringers", "projection"))
    args = parser.parse_args()
    p = Plans(f":{args.display}")
    exchange = args.work / f"plans-film-{args.display}" / "exchange"
    commands = args.model.read_text().splitlines()
    p.dismiss()
    p.menu(BLOCK)
    p.key("Escape")
    for y, number in [(330, "6"), (349, "32"), (368, "6"), (588, "2")]:
        p.click(670, y)
        p.clear()
        p.type(number, 65)
    p.click(489, 686)
    p.move(340, 205)
    rexx(exchange, commands[1:4])
    p.key("f")
    rexx(exchange, commands[4:5])
    if args.until == "stringers":
        p.move(641, 672)
        return
    rexx(exchange, commands[5:6])
    p.key("f")
    rexx(exchange, commands[6:])
    p.menu(HIDE)
    sleep(6)
    p.wait_for_pointer()
    p.move(754, 483)


if __name__ == "__main__":
    main()
