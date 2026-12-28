#!/usr/bin/env python3
"""Move the FS-UAE guest pointer on the private 1280 by 1024 display."""

import os
import re
import subprocess
import sys
import time

import numpy as np
from PIL import Image


def xdotool(*args):
    subprocess.run(["xdotool", *map(str, args)], timeout=4, check=True)


def screen():
    data = subprocess.check_output(
        ["import", "-window", "root", "-depth", "8", "rgb:-"], timeout=4
    )
    return np.asarray(Image.frombytes("RGB", (1280, 1024), data))


def pointer():
    frame = screen()
    red, green, blue = frame.transpose(2, 0, 1)
    ys, xs = np.nonzero((red > 215) & (green < 120) & (blue < 120))
    if len(xs):
        return int(xs.min()), int(ys.min())
    # The modal file selector can retain the cream watch sprite.
    ys, xs = np.nonzero((red == 238) & (green == 238) & (blue == 204))
    if 100 < len(xs) < 1500 and np.ptp(xs) < 55 and np.ptp(ys) < 60:
        return int(np.median(xs)), int(np.median(ys))

    # The drawing crosshair is the only ink that spans the canvas.
    canvas = frame[166:897, 344:1136]
    ink = (canvas[:, :, 0] < 165) & (canvas[:, :, 2] < 190)
    columns, rows = ink.sum(axis=0), ink.sum(axis=1)
    if columns.max() > 145 and rows.max() > 220:
        return int(columns.argmax()) + 344, int(rows.argmax()) + 166
    raise RuntimeError("Cannot locate the guest cursor. Let the screen finish updating.")


def go(x, y):
    for _ in range(34):
        try:
            px, py = pointer()
        except RuntimeError:
            time.sleep(0.16)
            continue
        dx, dy = x - px, y - py
        if max(abs(dx), abs(dy)) <= 5:
            return
        step = [max(-65, min(65, round(delta * 0.62))) for delta in (dx, dy)]
        xdotool("mousemove_relative", "--", *step)
        time.sleep(0.125)
    raise RuntimeError(f"Guest pointer did not reach ({x}, {y})")


def click():
    xdotool("mousedown", 1, "sleep", 0.30, "mouseup", 1)
    time.sleep(0.24)


def set_flag(x, y, desired):
    go(530, 700)
    for _ in range(3):
        colors = screen()[y-9:y+9, x-15:x+15].astype(int)
        blue_pixels = np.count_nonzero(colors[:, :, 2] - colors[:, :, 0] > 16)
        if (blue_pixels > 14) == bool(desired):
            return
        go(x, y)
        time.sleep(0.20)
        click()
        time.sleep(0.35)
        go(530, 700)
    raise RuntimeError(f"Option did not reach the requested state at ({x}, {y})")


def main(args):
    display = os.environ.get("FILM_DISPLAY", "")
    if not re.fullmatch(r":[0-9]+", display) or int(display[1:]) < 661:
        raise SystemExit("Set FILM_DISPLAY to the assigned private Xvfb display.")
    os.environ["DISPLAY"] = display
    for arg in args:
        action, value = arg.split(":", 1)
        if action in {"go", "click"}:
            go(*map(int, value.split(",")))
            if action == "click":
                click()
        elif action == "flag":
            set_flag(*map(int, value.split(",")))
        elif action in {"down", "up"}:
            xdotool("mousedown" if action == "down" else "mouseup", value)
        elif action == "wait":
            time.sleep(float(value))
        else:
            raise SystemExit(f"Unknown action {action!r}")


if __name__ == "__main__":
    main(sys.argv[1:])
