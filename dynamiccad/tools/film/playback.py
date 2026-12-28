#!/usr/bin/env python3
"""Reload the on-camera native pair after the emulator has restarted."""
import argparse
from pathlib import Path
from time import sleep

from record import Take


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    parser.add_argument("display")
    parser.add_argument("destination", type=Path)
    parser.add_argument("reference", type=Path)
    args = parser.parse_args()
    args.scene = "playback"
    take = Take(args)
    c = take.controls

    take.ready()
    c.home()
    c.menu("file", 2)
    sleep(1.5)
    c.pick(440, 224)
    c.keys(*(["BackSpace"] * 18))
    c.type("Drawings:")
    c.keys("Return")
    sleep(1.4)
    row = take.file_row()
    c.pick(160, row)
    c.pick(144, 263)
    sleep(3.8)
    c.point(852, 590)
    take.still("letterbox-reopened")

    c.menu("plot", 5)
    sleep(.85)
    c.pick(260, 99)
    c.type("Drawings:letterbox")
    c.keys("Return")
    c.pick(191, 126)
    sleep(2.5)
    picture = args.work / "out/letterbox.pic"
    if picture.read_bytes()[:4] != b"FORM":
        raise RuntimeError("Plot Save Screen did not write the expected IFF bitmap.")
    c.point(852, 590)


if __name__ == "__main__":
    main()
