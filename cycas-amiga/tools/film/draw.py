#!/usr/bin/env python3
"""Rehearse or record the pump shed through CYCAS's Amiga interface."""
import argparse
import os
import re
import time
from pathlib import Path

from PIL import ImageGrab

from point import find_pointer, xdotool

DISPLAY = os.environ.get("DISPLAY", "")
PAUSE = 0.18


def wait(seconds=PAUSE):
    time.sleep(seconds)


def relative(dx, dy):
    xdotool("mousemove", 640, 448)
    wait(0.035)
    xdotool("mousemove_relative", "--", round(dx / 1.55), round(dy / 1.55))
    wait(0.08)


def move(x, y):
    current = None
    for index in range(12):
        try:
            current = find_pointer(DISPLAY)
        except SystemExit:
            relative(38, -22)
            continue
        dx, dy = x - current[0], y - current[1]
        if max(abs(dx), abs(dy)) <= 4:
            return
        # Keep the pointer's approach to its target visible in the recording.
        distance = max(abs(dx), abs(dy))
        if distance > 130 and index < 5:
            relative(dx * 0.64, dy * 0.64)
        else:
            relative(dx, dy)
    raise RuntimeError(f"Pointer at {current}; wanted {(x, y)}")


def click(x, y, button=1):
    move(x, y)
    xdotool("mousedown", button)
    wait(0.09)
    xdotool("mouseup", button)
    wait()


def press(key):
    xdotool("keydown", key)
    wait(0.09)
    xdotool("keyup", key)
    wait(0.10)


def enter(value):
    xdotool("type", "--delay", 95, str(value))
    wait(0.12)
    press("Return")


def field(x, y, value, erase=8):
    click(x, y)
    press("End")
    for _ in range(erase):
        press("BackSpace")
    for _ in range(erase):
        press("Delete")
    enter(value)


def offset(direction, value):
    press(direction)
    enter(value)


def corner(x, y, *offsets):
    click(x, y)
    press("Return")
    for direction, value in offsets:
        offset(direction, value)
    press("Return")


def cue(_name):
    """Production replaces this hook with the narration clock."""


def registration():
    click(500, 517)
    enter("CYCAS")
    click(500, 612)
    enter("548200795")
    click(480, 684)
    wait(2)


def front():
    cue("zoom")
    for _ in range(3):
        click(645, 815)
    cue("wall-preset")
    click(1050, 152)
    click(1051, 413)
    wait(0.8)
    click(244, 399)
    click(227, 230)
    cue("wall-first")
    click(1051, 295)
    click(330, 715)
    press("Return")
    cue("wall-size")
    offset("Right", 4.8)
    offset("Up", 0.25)
    press("Return")


def walls():
    cue("sides")
    corner(331, 669, ("Right", 0.25), ("Up", 2.5))
    corner(820, 669, ("Left", 0.25), ("Up", 2.5))
    cue("back")
    corner(331, 198, ("Right", 4.8), ("Up", 0.25))
    cue("connect")
    click(1051, 486)


def door():
    cue("door-height")
    click(1155, 153)
    click(1051, 318)
    wait(0.6)
    field(524, 375, 2.1)
    click(550, 565)
    cue("door-width")
    field(1198, 342, 1.4)
    cue("door-place")
    click(1051, 295)
    click(448, 715)
    click(331, 715)
    offset("Right", 1.7)
    press("Return")
    click(560, 715)
    click(560, 760)


def window():
    cue("window")
    click(1051, 485)
    click(741, 715)
    click(648, 715)
    offset("Right", 0.4)
    press("Return")
    click(790, 715)
    click(790, 760)


def tank():
    cue("tank-center")
    click(1051, 224)
    click(1125, 746)
    click(1048, 769)
    click(1051, 555)
    click(505, 715)
    offset("Right", 0.7)
    offset("Up", 1.45)
    press("Return")
    cue("tank-size")
    for value in (0.6, 0, 1.6, 24):
        enter(value)
    relative(70, -35)


def dimension():
    cue("label")
    click(1154, 176)
    click(1051, 318)
    click(454, 270)
    press("Return")
    enter("TANK DIA. 1.20 m")
    press("Return")
    cue("route")
    click(1051, 127)
    click(1125, 746)
    click(1074, 769)
    click(1051, 295)
    move(576, 621)
    corner(576, 553, ("Down", 0.44))
    cue("dim-settings")
    click(1051, 176)
    click(1051, 532)
    wait(0.9)
    field(273, 378, 4)
    wait(0.9)
    click(546, 589)
    cue("dim-place")
    click(1051, 318)
    click(577, 762)
    press("Return")
    click(505, 715)
    press("Return")
    click(648, 715)
    press("Return")
    click(1021, 831, button=3)
    click(1051, 224)
    cue("plan-check")
    move(576, 575)
    wait(3.0)
    move(505, 710)
    wait(1.0)
    move(648, 710)
    wait(1.0)
    move(700, 740)


def elevation():
    cue("front-view")
    click(1051, 224)
    click(1098, 343)
    click(703, 815)
    cue("head-check")
    move(560, 460)
    wait(3.0)
    move(560, 365)
    wait(1.2)
    move(680, 476)


def layer(row):
    click(1001, 815)
    click(269, row)
    click(616, 542)
    click(703, 815)


def hidden():
    cue("iso")
    click(1138, 343)
    click(703, 815)
    click(1048, 746)
    click(1048, 769)
    click(1051, 413)
    for _ in range(90):
        pixel = ImageGrab.grab(xdisplay=DISPLAY).convert("RGB").getpixel((315, 194))
        if pixel == (0, 200, 200):
            break
        wait(0.5)
    else:
        raise RuntimeError("Hidden-line Output mode did not open")


def isometry():
    hidden()
    store_isometry()


def store_isometry():
    cue("iso-layer")
    click(394, 207)
    enter(1)
    wait(2)
    click(1098, 319)
    layer(305)


def save():
    cue("save-native")
    layer(282)
    click(1051, 106)
    wait(1)
    click(1051, 390)
    wait(0.7)


def screenshot(path):
    ImageGrab.grab(xdisplay=DISPLAY).save(path)


ACTIONS = {
    "register": registration,
    "front": front,
    "walls": walls,
    "door": door,
    "window": window,
    "tank": tank,
    "dimension": dimension,
    "elevation": elevation,
    "isometry": isometry,
    "save": save,
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=ACTIONS, nargs="+")
    parser.add_argument("--shots", type=Path)
    args = parser.parse_args()
    if not re.fullmatch(r":98[0-9]", DISPLAY):
        parser.error("DISPLAY must be one of the assigned hidden displays :980–:989")
    for action in args.action:
        try:
            ACTIONS[action]()
        finally:
            if args.shots:
                screenshot(args.shots / (action + ".png"))


if __name__ == "__main__":
    main()
