#!/usr/bin/env python3
"""Drive the 640x400 Hatari display made by start.sh (adapted from drafix-atari). Use --desktop here."""
import argparse
import os
from pathlib import Path
import re
import struct
import subprocess
import time


def control(work, command):
    fd = os.open(work / "hatari.fifo", os.O_WRONLY | os.O_NONBLOCK)
    with os.fdopen(fd, "w") as fifo:
        fifo.write(command + "\n")


def position(work, desktop=False):
    # EmuTOS 1.3 ROM. Desktop uses Line-A _GCURX/_GCURY. Drafix puts
    # its application cursor through VDI, whose displayed point is here.
    start, stop = ("21EC", "21F0") if desktop else ("C794", "C798")
    coord_pattern = start.encode().rjust(8, b"0") + rb": ((?:[0-9A-Fa-f]{2} ){4})"
    with (work / "hatari.log").open("rb") as log:
        log.seek(0, os.SEEK_END)
        control(work, f"hatari-debug m b ${start}-${stop}")
        for _ in range(240):
            time.sleep(0.025)
            line = log.readline()
            while line:
                match = re.match(coord_pattern, line)
                if match:
                    return struct.unpack(">HH", bytes.fromhex(match[1].decode()))
                line = log.readline()
    raise RuntimeError("No pointer position returned by Hatari. Is start.sh running?")


def xdo(display, *args):
    subprocess.run(["xdotool", *map(str, args)], check=True, env={**os.environ, "DISPLAY": display})


def move(work, display, x, y, desktop=False):
    scale = 1 if desktop else 2
    previous = None
    for _ in range(12):
        old_x, old_y = position(work, desktop)
        dx = x - old_x
        dy = y - old_y
        if abs(dx) < scale and abs(dy) < scale:
            time.sleep(0.1)
            return
        dx = int(dx / scale)
        dy = int(dy / scale)
        if not desktop and previous == (old_x, old_y):
            # After a display mode change, VDI can retain the last visible
            # point while the underlying Line-A pointer is at an edge.
            raw_x, raw_y = position(work, desktop=True)
            if raw_x in (0, 639):
                dx = 8 if raw_x == 0 else -8
            if raw_y in (0, 399):
                dy = 8 if raw_y == 0 else -8
        previous = old_x, old_y
        # SDL fullscreen accepts relative XTEST motion. Centering the host
        # pointer first leaves room to move, even if guest and host differ.
        xdo(display, "mousemove", 320, 200, "mousemove_relative", "--",
            max(-112, min(112, dx)), max(-112, min(112, dy)))
        time.sleep(0.07)
    raise RuntimeError(f"Guest pointer could not reach ({x}, {y}) from ({old_x}, {old_y})")


def press_button(display, button):
    xdo(display, "mousedown", button, "sleep", "0.25", "mouseup", button)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    parser.add_argument("display")
    parser.add_argument("--desktop", action="store_true", help="read the GEM desktop cursor")
    commands = parser.add_subparsers(dest="command", required=True)
    for action in ("move", "click"):
        pointer = commands.add_parser(action)
        pointer.add_argument("x", type=int)
        pointer.add_argument("y", type=int)
        if action == "click":
            pointer.add_argument("button", type=int, choices=(1, 2, 3), default=1, nargs="?")
    commands.add_parser("pos")
    button = commands.add_parser("button", help="press a mouse button at the current position")
    button.add_argument("number", type=int, choices=(1, 2, 3))
    for action in ("key", "text", "shot", "ctl"):
        command = commands.add_parser(action)
        command.add_argument("value")
    args = parser.parse_args()
    if not re.fullmatch(r":(?:[2-9]|[1-9][0-9]+)", args.display):
        parser.error("Use a hidden display such as :1560.")
    if args.command in ("move", "click"):
        if not (0 <= args.x < 640 and 0 <= args.y < 400):
            parser.error("The Atari screen is 640×400.")
        move(args.work, args.display, args.x, args.y, args.desktop)
        if args.command == "click":
            press_button(args.display, args.button)
    elif args.command == "button":
        press_button(args.display, args.number)
    elif args.command == "pos":
        print(*position(args.work, args.desktop))
    elif args.command == "key":
        xdo(args.display, "key", "--delay", "55", args.value)
    elif args.command == "text":
        xdo(args.display, "type", "--delay", "55", "--", args.value)
    elif args.command == "shot":
        subprocess.run(["import", "-display", args.display, "-window", "root", args.value], check=True)
    elif args.command == "ctl":
        control(args.work, args.value)


if __name__ == "__main__":
    main()
