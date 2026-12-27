#!/usr/bin/env python3
"""Aim FS-UAE's Amiga pointer on the private 1280x896 rehearsal X display."""
import argparse
import os
import re
import subprocess
import time

import numpy as np
from PIL import ImageGrab


def find_pointer(display):
    image = np.array(ImageGrab.grab(xdisplay=display).convert("RGB"))
    canvas = image[100:800, 127:1033]
    yellow = (canvas == [252, 216, 49]).all(axis=2)
    # Vote for the center of the yellow crosshair, including when it
    # overlaps the much shallower diagonals of the opening preview.
    if yellow.any():
        wide = yellow | np.roll(yellow, -1, axis=1) | np.roll(yellow, 1, axis=1)
        votes = np.zeros_like(yellow, dtype=np.uint8)
        for dy in (8, 14, 20, 26, 31, -8, -14, -20, -26, -31):
            dx = round(abs(dy) * 0.55)
            votes += np.roll(wide, (-dy, -dx), axis=(0, 1))
            votes += np.roll(wide, (-dy, dx), axis=(0, 1))
        if votes.max() >= 14:
            positions = np.argwhere(votes == votes.max())
            y, x = positions[len(positions) // 2]
            return 127 + int(x), 100 + int(y)

    red = (image == [238, 68, 68]).all(axis=2)
    cream = (image == [238, 238, 204]).all(axis=2)
    arrow = np.argwhere(red[3:] & ~red[:-3] & cream[:-3])
    if len(arrow):
        y, x = arrow[0]
        return int(x), int(y)

    outline = (
        yellow
        | (canvas == [136, 16, 16]).all(axis=2)
    )
    # The snap outline is about 18 by 33 host pixels. Require its corners and sides.
    for width in (16, 17, 18):
        for height in (30, 31, 32, 33, 34):
            rectangle = np.argwhere(
                outline[:-height, :-width] & outline[:-height, width:]
                & outline[height:, :-width] & outline[height:, width:]
                & outline[height // 4:-height + height // 4, :-width]
                & outline[3 * height // 4:-height + 3 * height // 4, width:]
            )
            if len(rectangle):
                y, x = rectangle[0]
                return int(x) + 127 + width // 2, int(y) + 100 + height // 2
    raise SystemExit("Pointer is hidden or has changed shape. Move it visibly with a relative motion.")


def xdotool(*arguments):
    subprocess.run(["xdotool", *map(str, arguments)], check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("x", type=int)
    parser.add_argument("y", type=int)
    parser.add_argument("--click", choices=(1, 3), type=int)
    args = parser.parse_args()
    display = os.environ.get("DISPLAY", "")
    if not re.fullmatch(r":[1-9][0-9]{2,4}", display):
        parser.error("set DISPLAY to the assigned hidden display, for example :982")
    for _ in range(9):
        x, y = find_pointer(display)
        dx, dy = args.x - x, args.y - y
        if max(abs(dx), abs(dy)) <= 4:
            if args.click:
                xdotool("mousedown", args.click)
                time.sleep(0.08)
                xdotool("mouseup", args.click)
            return
        # Warp the host pointer away from screen edges without moving the guest.
        xdotool("mousemove", 640, 448)
        time.sleep(0.04)
        xdotool("mousemove_relative", "--", round(dx / 1.55), round(dy / 1.55))
        time.sleep(0.10)
    raise SystemExit(f"Amiga pointer stopped at {(x, y)}. Target was {(args.x, args.y)}.")


if __name__ == "__main__":
    main()
