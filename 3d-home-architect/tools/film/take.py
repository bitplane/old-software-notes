#!/usr/bin/env python3
"""Perform the summer-kitchen drawing against the private 640×480 DOSBox-X guest.

Start with both application windows maximized and the mouse captured.
Run with --rehearse to shorten holds, or use --from to retry at a known state.
"""
import argparse
import io
import os
from pathlib import Path
import re
import subprocess
import time

import numpy as np
from PIL import Image

parser = argparse.ArgumentParser()
parser.add_argument("--rehearse", action="store_true")
parser.add_argument("--from", dest="start", default="walls")
parser.add_argument("--through", dest="end", default="reopen")
parser.add_argument("--pace", type=float, default=1.0)
parser.add_argument("--checkpoint", action="store_true")
parser.add_argument("--stills", type=Path, default=Path("stills"))
args = parser.parse_args()
pace = 0.36 if args.rehearse else args.pace

if not re.fullmatch(r":176[0-9]", os.environ.get("DISPLAY", "")):
    raise SystemExit("Set DISPLAY to the assigned hidden display")
window = subprocess.check_output(
    ["xdotool", "search", "--onlyvisible", "--name", "DOSBox-X"], text=True
).split()[-1]

args.stills.mkdir(exist_ok=True)
sections = ("walls", "room", "openings", "cabinets", "fixtures", "labels",
            "dimensions", "save", "overview", "camera", "reopen")
section_range = sections[sections.index(args.start):sections.index(args.end) + 1]
origin = None
position = (0, 0)
ARROW = (
    "##", "# #", "#  #", "#   #", "#    #", "#     #", "#      #", "#       #",
    "#        #", "#         #", "#      #####", "#   #  #", "#  ##  #",
    "# # ##  #", "##   #  #", "#     #  #", "      #  #", "       #  #",
    "       #  #", "        ##",
)
ARROW_BLACK = [(x, y) for y, row in enumerate(ARROW) for x, ch in enumerate(row) if ch == "#"]
ARROW_WHITE = [(1, 4), (1, 8), (2, 6), (2, 9), (3, 8), (5, 9)]
CROSS = [(d, 0) for d in range(-9, 10)] + [(0, d) for d in range(-9, 10) if d]


def xdo(*command):
    subprocess.run(["xdotool", *map(str, command)], check=True)


def locate_pointer(x, y):
    """Read the Win16 software cursor from the DOSBox-X client."""
    screen = subprocess.check_output(["import", "-window", window, "png:-"])
    pixels = np.asarray(Image.open(io.BytesIO(screen)).convert("RGB"))
    black = np.all(pixels == 0, axis=2)
    white = np.all(pixels == 255, axis=2)
    for radius in (16, 58):
        x0, x1 = max(0, x - radius), min(640, x + radius + 1)
        y0, y1 = max(0, y - radius), min(480, y + radius + 1)
        dark = np.pad(black, 20)
        light = np.pad(white, 20)
        candidates = []
        for shape, interior in ((ARROW_BLACK, ARROW_WHITE), (CROSS, ())):
            mask = np.ones((y1 - y0, x1 - x0), dtype=bool)
            for dx, dy in shape:
                mask &= dark[y0 + 20 + dy:y1 + 20 + dy, x0 + 20 + dx:x1 + 20 + dx]
            for dx, dy in interior:
                mask &= light[y0 + 20 + dy:y1 + 20 + dy, x0 + 20 + dx:x1 + 20 + dx]
            for row, column in zip(*np.nonzero(mask)):
                px, py = int(x0 + column), int(y0 + row)
                candidates.append((px, py))
        if candidates:
            return min(candidates, key=lambda point: (point[0] - x)**2 + (point[1] - y)**2)
    return None


def relative(dx, dy):
    for step in (1, 2, 3):
        mx = int(dx * step / 3) - int(dx * (step - 1) / 3)
        my = int(dy * step / 3) - int(dy * (step - 1) / 3)
        xdo("mousemove_relative", "--", mx, my)
        time.sleep(0.087)


def move(x, y, count=14, held=False):
    global position
    dx = int((x - position[0]) / 2)
    dy = int((y - position[1]) / 2)
    last_x = last_y = 0
    pause = 0.056 if args.rehearse else 0.066 * count / 10
    for step in range(1, 11):
        next_x, next_y = int(dx * step / 10), int(dy * step / 10)
        xdo("mousemove_relative", "--", next_x - last_x, next_y - last_y)
        last_x, last_y = next_x, next_y
        time.sleep(pause)
    expected = (position[0] + 2 * dx, position[1] + 2 * dy)
    measured = locate_pointer(*expected)
    if measured is None and not held:
        home()
        relative(x // 2, y // 2)
        measured = locate_pointer(x, y)
        expected = (x // 2 * 2, y // 2 * 2)
    position = measured or expected
    for _ in range(2):
        dx, dy = (round((x - position[0]) / 2), round((y - position[1]) / 2))
        if not (dx or dy):
            break
        xdo("mousemove_relative", "--", dx, dy)
        time.sleep(0.12)
        expected = (position[0] + dx * 2, position[1] + dy * 2)
        position = locate_pointer(*expected) or expected


def home():
    global position
    relative(-330, -250)
    position = (0, 0)


def click(x, y, count=1):
    move(x, y)
    xdo("click", "--repeat", count, "--delay", 96, 1)
    time.sleep(0.19)


def drag(x, y, target_x, target_y, show_length=False):
    move(x, y)
    xdo("mousedown", 1)
    time.sleep(0.18)
    try:
        if show_length:
            move(334, y, 25, held=True)
            time.sleep(0.45 if args.rehearse else 1.0)
        move(target_x, target_y, 26, held=True)
        if show_length:
            time.sleep(0.4 if args.rehearse else 1.2)
    finally:
        xdo("mouseup", 1)
    time.sleep(0.22)


def key(*keys):
    xdo("key", "--clearmodifiers", "--delay", 110, *keys)
    time.sleep(0.18)


def type_text(value):
    xdo("type", "--clearmodifiers", "--delay", 50, value)
    time.sleep(0.18)


def still(name):
    subprocess.run(["import", "-window", window, str(args.stills / f"{name}.png")], check=True)
    print(f"{time.monotonic() - origin:.2f} {name}", flush=True)


def at(seconds):
    time.sleep(max(0, origin + seconds * pace - time.monotonic()))


def build_walls():
    at(0.5)
    click(36, 50)
    click(476, 50)
    at(5)
    drag(120, 144, 520, 144, show_length=True)
    at(13)
    drag(520, 144, 520, 380)
    at(19)
    drag(520, 380, 120, 380)
    at(24)
    drag(120, 380, 120, 144)
    move(85, 201)
    still("walls")


def name_room():
    at(30)
    click(12, 50)
    click(260, 248, 2)
    still("room-dialog")
    at(35)
    click(238, 87)
    click(147, 141)
    still("room-kitchen")
    at(42)
    click(30, 164)
    click(321, 93)
    still("room")


def place_openings():
    at(49)
    click(60, 50)
    click(120, 330)
    at(56)
    click(520, 330)
    still("doorways")
    at(61)
    click(12, 50)
    click(120, 330)
    still("door-handles")
    at(66)
    drag(120, 360, 184, 360)
    still("door-swing")
    at(77)
    click(84, 50)
    click(244, 145)
    still("window")


def place_cabinets():
    at(86)
    click(108, 50)
    click(244, 166)
    at(93)
    click(12, 50)
    click(244, 170, 2)
    still("cabinet-dialog")
    at(99)
    click(157, 252)
    key("Home", "shift+End")
    type_text("30")
    still("cabinet-width")
    at(107)
    click(270, 308)
    at(110)
    click(110, 27)
    key("Down", "Down", "Down", "Right", "Return")
    click(291, 166)
    still("cabinets")


def place_fixtures():
    at(119)
    click(132, 50)
    click(180, 204)
    at(124)
    click(70, 202)
    click(231, 203)
    still("sink-library")
    at(133)
    click(304, 92)
    click(244, 168)
    still("sink")
    at(143)
    click(132, 50)
    click(284, 205)
    click(70, 202)
    click(70, 202)
    click(62, 203)
    still("range-library")
    at(154)
    click(304, 92)
    click(332, 167)
    click(12, 50)
    move(244, 170)
    at(162)
    move(291, 170)
    at(164)
    move(332, 170)
    still("fixtures")


def label_route():
    at(169)
    click(165, 27)
    key("Return")
    still("show-items-before")
    for y in (96, 116, 176):
        click(52, y)
    still("show-items-after")
    at(178)
    click(66, 404)
    at(184)
    key("alt+b", "t")
    click(216, 344)
    type_text("TO YARD")
    click(160, 216)
    key("Home", "shift+End")
    type_text("8")
    click(291, 111)
    at(194)
    key("alt+b", "t")
    click(433, 344)
    type_text("TO HOUSE")
    click(160, 216)
    key("Home", "shift+End")
    type_text("8")
    click(291, 111)
    still("labels")


def dimension_shell():
    at(204)
    click(165, 27)
    key(*(["Down"] * 5), "Return")
    still("dimension-dialog")
    at(211)
    click(32, 75)
    click(32, 96)
    click(155, 187)
    key("Home", "shift+End")
    type_text("8")
    still("dimension-height")
    at(219)
    click(285, 92)
    key("alt+b", "Up", "Right", "Down", "Return")
    time.sleep(0.65)
    click(12, 50)
    move(324, 430)
    still("dimensioned")
    at(229)
    move(101, 330)
    at(232)
    move(320, 330, 25)
    at(235)
    move(532, 330, 25)


def save_drawing(filename):
    key("alt+f", *(["Down"] * 5), "Return")
    time.sleep(0.55)
    still("save-dialog")
    key("Home", "shift+End")
    type_text(filename)
    key("Return")
    time.sleep(0.7)
    still("saved")


def save_plan():
    at(240)
    save_drawing(r"C:\FILM\SUMMER.PL1")


def show_overview():
    at(249)
    click(232, 27)
    key("Down", "Return")
    time.sleep(1.8)
    still("overview-initial")
    at(257)
    click(232, 27)
    key("Down", "Down", "Return")
    still("view-angle")
    at(261)
    drag(31, 126, 31, 110)
    drag(138, 137, 138, 159)
    click(221, 95)
    time.sleep(2)
    still("overview")
    at(273)
    move(245, 232)
    move(370, 236, 20)
    still("overview-sweep")


def show_camera():
    at(280)
    key("alt+f", "Down", "Down", "Return")
    time.sleep(0.45)
    click(232, 27)
    key("Return")
    at(285)
    drag(445, 330, 276, 174)
    time.sleep(2)
    move(586, 420)
    still("camera")


def reopen_plan():
    at(302)
    key("alt+f", "Down", "Down", "Return")
    time.sleep(0.45)
    at(306)
    key("alt+f", "Down", "Down", "Return")
    time.sleep(0.45)
    still("closed")
    at(311)
    key("alt+f", "Down", "Return")
    time.sleep(0.55)
    type_text(r"C:\FILM\SUMMER.PL1")
    key("Return")
    time.sleep(0.65)
    still("reopened")
    at(320)
    move(103, 331)
    move(535, 331, 40)
    still("ending")
    at(332)


handlers = (build_walls, name_room, place_openings, place_cabinets, place_fixtures,
            label_route, dimension_shell, save_plan, show_overview, show_camera, reopen_plan)
starts = (0, 30, 49, 86, 119, 169, 204, 240, 249, 280, 302)
home()
origin = time.monotonic()
origin -= starts[sections.index(args.start)] * pace
print(f"action clock {origin:.6f} unix {time.time() + origin - time.monotonic():.6f} pace {pace}", flush=True)
for section, handler in zip(sections, handlers):
    if section in section_range:
        handler()

if args.checkpoint:
    at(172)
    save_drawing(r"C:\FILM\STAGE.PL1")
