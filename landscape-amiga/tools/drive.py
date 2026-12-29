#!/usr/bin/env python3
"""Drive the LandScape guest on a hidden display using screenshot coordinates."""

import os
from pathlib import Path
import subprocess
import sys
import time

XTE = "~/oldcad-data/shared/amiga/root/usr/bin/xte"
SCALE = 1.3875
ORIGIN = (37, 29)
WINDOW_CROP = "960x768+160+128"
display, *actions = sys.argv[1:]
if display not in {str(number) for number in range(1580, 1590)}:
    raise SystemExit("Use a job display from 1580 to 1589.")
env = dict(os.environ, DISPLAY=f":{display}")


def xte(*commands):
    subprocess.run(
        [XTE], input="\n".join(commands) + "\n", text=True, env=env, check=True
    )


def relative(dx, dy):
    commands = []
    while dx or dy:
        step_x = max(-35, min(35, dx))
        step_y = max(-35, min(35, dy))
        commands.extend((f"mousermove {step_x} {step_y}", "usleep 25000"))
        dx -= step_x
        dy -= step_y
    if commands:
        xte(*commands)


def point(value):
    x, y = map(float, value.split(","))
    return tuple(round((coordinate - offset) / SCALE)
                 for coordinate, offset in zip((x, y), ORIGIN))


def position(value):
    xte(*(["mousermove -100 -100", "usleep 25000"] * 9))
    relative(*point(value))
    time.sleep(0.1)


def press(button):
    xte(f"mousedown {button}", "usleep 90000", f"mouseup {button}", "usleep 220000")


for action in actions:
    name, _, value = action.partition(":")
    if name in {"at", "click", "double"}:
        position(value)
        if name == "click":
            press(1)
        elif name == "double":
            xte("mousedown 1", "usleep 60000", "mouseup 1", "usleep 80000",
                "mousedown 1", "usleep 60000", "mouseup 1", "usleep 300000")
    elif name in {"menu", "hover"}:
        start, *destinations = value.split(">")
        position(start)
        xte("mousedown 3", "usleep 240000")
        x, y = point(start)
        for destination in destinations:
            next_x, next_y = point(destination)
            relative(next_x - x, next_y - y)
            x, y = next_x, next_y
            time.sleep(0.2)
        if name == "menu" and destinations:
            xte("mouseup 3", "usleep 250000")
    elif name == "down" or name == "up":
        xte(f"mouse{name} {int(value)}", "usleep 130000")
    elif name == "key":
        xte(f"key {value}", "usleep 120000")
    elif name == "reset":
        xte("keydown Control_L", "keydown Super_L", "keydown Super_R",
            "usleep 260000", "keyup Super_R", "keyup Super_L", "keyup Control_L")
        time.sleep(5)
    elif name == "shortcut":
        xte("keydown Super_R", f"key {value}", "keyup Super_R", "usleep 220000")
    elif name == "text":
        if "\n" in value:
            raise SystemExit("Use key:Return for newlines.")
        xte(*[part for character in value for part in (f"str {character}", "usleep 65000")])
    elif name == "wait":
        time.sleep(float(value))
    elif name == "shot":
        subprocess.run(
            ["import", "-window", "root", "-crop", WINDOW_CROP, "+repage", str(Path(value))],
            env=env, check=True,
        )
    else:
        raise SystemExit(f"Unknown action {name!r}")
