#!/usr/bin/env python3
"""Drive the on-screen light pen and C64 keys on the film's private X display."""
import math
import os
from pathlib import Path
import subprocess
import time

os.environ["DISPLAY"] = ":" + os.environ.get("FLEX_DISPLAY", "1570")
X, Y = 160, 74  # Raster origin on the 1024x768 hidden display.
work = Path(os.environ.get("FLEX_WORK", Path.home() / "tmp/oc-film-flexidraw-c64"))


def xd(*args):
    subprocess.run(["xdotool", *map(str, args)], check=True)


def focus():
    xd("search", "--onlyvisible", "--name", r"^VICE \(C64SC\)", "windowactivate", "--sync", "%@", "windowfocus", "%@")


def location():
    info = subprocess.check_output(["xdotool", "getmouselocation", "--shell"], text=True)
    fields = dict(line.split("=", 1) for line in info.splitlines())
    return int(fields["X"]), int(fields["Y"])


def move(x, y, duration=None):
    """Ease the visible pointer into position before bringing the pen down."""
    start_x, start_y = location()
    if duration is None:
        duration = min(.66, .18 + math.hypot(x - start_x, y - start_y) / 850)
    steps = max(1, round(duration * 32))
    run = time.monotonic()
    for step in range(1, steps + 1):
        portion = step / steps
        eased = portion * portion * (3 - 2 * portion)
        xd("mousemove", round(start_x + (x - start_x) * eased),
           round(start_y + (y - start_y) * eased))
        time.sleep(max(0, run + portion * duration - time.monotonic()))


def click(x, y, pause=.23, hold=.16):
    move(x, y)
    time.sleep(.11)
    xd("mousedown", 1)
    time.sleep(hold)
    xd("mouseup", 1)
    time.sleep(pause)


def key(name, pause=.20):
    modifiers, _, base = name.rpartition("+")
    if modifiers:
        xd("keydown", modifiers)
        time.sleep(.055)
    xd("keydown", base)
    time.sleep(.12)
    xd("keyup", base)
    if modifiers:
        time.sleep(.035)
        xd("keyup", modifiers)
    time.sleep(pause)


def type_text(value):
    keys = {" ": "space", ".": "period", "-": "minus", "/": "slash", "^": "asciicircum"}
    for char in value:
        if char.isupper():
            key("Shift_L+" + char.lower(), .09)
        else:
            key(keys.get(char, char), .09)


def pen(x, y, pause=.23):
    click(X + round(60 + 1.875 * (x + .5)), Y + 95 + 2 * y, pause)


def menu(row, pause=.28):
    click(X + 615, Y + 101 + 32 * row, pause)


def two(x1, y1, x2, y2):
    pen(x1, y1)
    key("End")
    pen(x2, y2)


def shot(name):
    subprocess.run(["import", "-window", "root", str(work / "shots" / (name + ".png"))],
                   check=True)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("actions", nargs="+")
    args = parser.parse_args()
    focus()
    for action in args.actions:
        op, _, value = action.partition(":")
        operations = {
            "k": lambda: key(value), "t": lambda: type_text(value),
            "p": lambda: pen(*map(int, value.split(":"))),
            "m": lambda: menu(int(value)), "c": lambda: click(*map(int, value.split(":"))),
            "w": lambda: time.sleep(float(value)), "s": lambda: shot(value),
        }
        operations[op]()
