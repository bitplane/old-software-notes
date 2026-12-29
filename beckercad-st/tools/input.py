#!/usr/bin/env python3
"""Drive the 640 by 400 Hatari window at (0, 0) on an assigned display.

Commands: home; m:X,Y; c:X,Y[,BUTTON]; b:BUTTON; k:KEY; t:TEXT;
w:SECONDS; s:PATH.png. Use X11 key names and buttons 1 (left), 3 (right).
"""
import argparse
import math
import os
import shlex
import subprocess
import time


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("display", type=int, choices=range(1570, 1580))
    parser.add_argument("actions", nargs="+")
    options = parser.parse_args()
    env = dict(os.environ, DISPLAY=f":{options.display}")

    def command(*args, **kwargs):
        return subprocess.run(args, env=env, check=True, **kwargs)

    def move(x, y):
        location = command("xdotool", "getmouselocation", "--shell", capture_output=True, text=True)
        coordinates = dict(field.split("=", 1) for field in shlex.split(location.stdout))
        x0, y0 = int(coordinates["X"]), int(coordinates["Y"])
        steps = max(1, math.ceil(max(abs(x - x0), abs(y - y0)) / 24))
        for step in range(1, steps + 1):
            command("xdotool", "mousemove", str(round(x0 + (x - x0) * step / steps)),
                    str(round(y0 + (y - y0) * step / steps)))
            time.sleep(0.025)

    def click(button):
        time.sleep(0.12)
        command("xdotool", "mousedown", button, "sleep", "0.16", "mouseup", button)

    for action in options.actions:
        kind, _, value = action.partition(":")
        if kind == "home":
            for point in [(639, 399), (0, 0), (639, 399), (0, 0)]:
                move(*point)
                time.sleep(0.12)
        elif kind in {"m", "c"}:
            x, y, *button = value.split(",")
            move(int(x), int(y))
            if kind == "c":
                click(button[0] if button else "1")
        elif kind == "b":
            click(value)
        elif kind == "k":
            command("xdotool", "key", "--delay", "105", value)
        elif kind == "t":
            command("xdotool", "type", "--delay", "100", "--", value)
        elif kind == "s":
            command("import", "-window", "root", "-crop", "640x400+0+0", "+repage", value)
        elif kind == "w":
            time.sleep(float(value))
        else:
            parser.error(f"unknown action {action!r}")
        time.sleep(0.13)


if __name__ == "__main__":
    main()
