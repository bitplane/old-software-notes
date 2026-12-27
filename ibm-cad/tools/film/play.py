#!/usr/bin/env python3
"""Operate the DOS editor on an assigned hidden display and time each cue."""

import argparse
from io import BytesIO
import json
import math
import os
from pathlib import Path
import subprocess
import time

from PIL import Image

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("mode", choices=("layout", "details", "export", "preview", "calibrate"))
parser.add_argument("--quick", action="store_true", help="rehearse at a faster pace")
parser.add_argument("--shots", type=Path, default=Path("shots"))
parser.add_argument("--timing", type=Path, default=Path("cues.jsonl"))
args = parser.parse_args()
if os.environ.get("DISPLAY") not in {f":{i}" for i in range(1090, 1100)}:
    parser.error("use an assigned hidden display :1090 through :1099")

args.shots.mkdir(exist_ok=True)
position = None
pitch_x, pitch_y = 0.630, 0.618
cue_start = 0.0
rate = 0.27 if args.quick else 1.0


def x(*keys):
    subprocess.run(["xdotool", *map(str, keys)], check=True, timeout=15)


def wait(seconds):
    time.sleep(seconds * rate)


def screen():
    data = subprocess.check_output(["import", "-window", "root", "png:-"])
    return Image.open(BytesIO(data)).convert("RGB")


def tracker(near=None):
    frame = screen()
    pixels = frame.load()
    if near:
        cx, cy = map(round, near)
        left, right = max(5, cx - 10), min(525, cx + 11)
        top, bottom = max(38, cy - 10), min(453, cy + 11)
    else:
        left, right, top, bottom = 5, 525, 38, 453
    green = (0, 255, 0)
    for y in range(top, bottom):
        for i in range(left, right):
            if (pixels[i-3, y] == pixels[i+3, y] == pixels[i, y-3]
                    == pixels[i, y+3] == green):
                return i, y
    return None


def move(px, py):
    global position
    if position is None:
        position = tracker()
        if position is None:
            raise RuntimeError("Capture the mouse and park the tracker in the canvas.")
    start_x, start_y = position
    dx = round((px - start_x) / pitch_x)
    dy = round((py - start_y) / pitch_y)
    steps = max(1, math.ceil(max(abs(dx), abs(dy)) / (75 if args.quick else 28)))
    prev_x = prev_y = 0
    for i in range(1, steps + 1):
        fraction = i / steps
        next_x = round(dx * fraction)
        next_y = round(dy * fraction)
        x("mousemove_relative", "--", next_x - prev_x, next_y - prev_y)
        time.sleep(0.023 if args.quick else 0.039)
        prev_x, prev_y = next_x, next_y
    position = (start_x + dx * pitch_x, start_y + dy * pitch_y)
    if 12 < px < 516 and 44 < py < 445:
        actual = tracker(position)
        if actual:
            position = actual
            if abs(px - actual[0]) > 1 or abs(py - actual[1]) > 1:
                x("mousemove_relative", "--", round((px - actual[0]) / pitch_x),
                  round((py - actual[1]) / pitch_y))
                time.sleep(0.055)
                position = tracker((px, py)) or (px, py)


def click(px, py):
    move(px, py)
    if 528 <= px and position[0] < 528:
        raise RuntimeError(f"Menu pick outside its panel: {position}")
    wait(0.19)
    x("mousedown", 1, "sleep", 0.15, "mouseup", 1)
    time.sleep(0.22 if args.quick else 0.34)


def enter(value):
    delay = 26 if args.quick else (83 if len(value) < 11 else 62)
    x("type", "--clearmodifiers", "--delay", delay, "--", value)
    wait(0.31)
    x("key", "Return")
    time.sleep(0.22 if args.quick else 0.38)


def values(*items):
    for item in items:
        enter(item)


def menu(name):
    row = {"draw": 54, "dimension": 70, "files": 86, "plot": 102,
           "text": 118, "customize": 134}[name]
    click(582, 21)
    click(552, row)


def still(name):
    screen().save(args.shots / f"{name}.png")


def cue(name):
    global cue_start
    cue_start = time.monotonic()
    wall_clock = time.time()
    print(name, flush=True)
    with args.timing.open("a") as handle:
        handle.write(json.dumps({"id": name, "clock": wall_clock}) + "\n")


def at(seconds):
    time.sleep(max(0, cue_start + seconds * rate - time.monotonic()))


def end(seconds, name=None):
    at(seconds)
    if name:
        still(name)


def dimension_pick(px, py, name):
    move(px, py)
    wait(0.5)
    if args.quick:
        still(name)
    click(px, py)


def plot():
    menu("plot")
    click(552, 134)
    if args.quick:
        still("plot-area-menu")
    click(430, 358)
    at(4.95)
    click(558, 70)


def layout():
    cue("01b")
    at(5.6)
    move(499, 48)
    at(6.8)
    click(582, 21)
    at(8.4)
    click(545, 54)
    end(12, "01-draw-menu")

    cue("02a")
    at(0.7)
    click(616, 86)
    at(2.0)
    enter("8,4.5")
    at(4.3)
    enter("0.46")
    end(10, "02-zoom")

    cue("02b")
    at(0.5)
    click(545, 166)
    at(3.4)
    enter("4.75,3.375")
    at(6.6)
    enter("-2.75,-0.625")
    end(13)

    cue("02c")
    at(2.5)
    enter("A2,2")
    at(5.8)
    enter("A10.5,2")
    at(8.8)
    enter("A14,3")
    end(13)

    cue("02d")
    at(0.7)
    enter("A14,6")
    at(3.1)
    enter("A10.5,7")
    at(5.5)
    enter("A2,7")
    at(8.1)
    enter("A2,6.25")
    at(10.6)
    enter("A4.75,5.625")
    end(15, "02-outline")

    cue("03a")
    at(0.6)
    click(545, 198)
    at(2.6)
    click(412, 470)
    at(4.8)
    click(367, 246)
    at(7.3)
    enter("-90,90")
    end(12, "03-arc-angles")

    cue("03b")
    at(0.6)
    enter("4.75,4.5")
    at(3.5)
    enter("1.125,0")
    at(7.2)
    move(369, 260)
    end(11, "03-jaw")

    cue("04a")
    at(2)
    click(545, 198)
    at(5.0)
    values("6.75,3.25", "0.25,0")
    at(9.0)
    values("6.75,3.25", "0.125,0")
    end(14)

    cue("04b")
    at(1.15)
    enter("6.75,5.75")
    at(4.1)
    enter("0.25,0")
    at(7.1)
    enter("6.75,5.75")
    at(10.1)
    enter("0.125,0")
    end(14, "04-holes")

    cue("05a")
    at(0.45)
    menu("customize")
    if args.quick:
        still("customize-menu")
    at(2.65)
    click(552, 54)
    if args.quick:
        still("line-type-menu")
    at(4.1)
    click(368, 342)
    at(6.2)
    menu("draw")
    click(545, 166)
    at(10.1)
    values("6.25,2", "0,5")
    at(13.0)
    click(545, 166)
    at(14.8)
    values("7.25,2", "0,5")
    end(19, "05-riser")

    cue("06a")
    at(0.45)
    menu("dimension")
    click(552, 70)
    at(3.4)
    click(219, 102)
    enter("0.34")
    at(5.3)
    click(219, 118)
    enter("0.26")
    at(7.4)
    click(165, 422)
    at(9.0)
    click(551, 278)
    at(10.2)
    click(236, 470)
    at(12.5)
    dimension_pick(56, 332, "06-first")
    at(15.5)
    dimension_pick(471, 297, "06-second")
    end(18)

    cue("06b")
    at(0.45)
    enter("A8,0.7")
    at(4.8)
    click(551, 278)
    click(296, 470)
    at(7.8)
    dimension_pick(56, 307, "06-mouth-first")
    at(10.2)
    dimension_pick(56, 185, "06-mouth-second")
    at(12.65)
    enter("A0.72,4.5")
    end(16)

    cue("06c")
    at(0.75)
    dimension_pick(351, 332, "06-width-first")
    at(3.3)
    dimension_pick(351, 159, "06-width-second")
    at(6)
    enter("A15,4.5")
    end(11, "06-dimensions")

    cue("07a")
    at(0.45)
    menu("text")
    if args.quick:
        still("text-menu")
    click(569, 310)
    if args.quick:
        still("justification-menu")
    click(336, 246)
    click(552, 70)
    enter("0.34")
    click(552, 102)
    enter("0.5")
    at(9.4)
    menu("draw")
    click(545, 214)
    values("2,8.25", "BOOT JACK")
    end(16, "07-title")
    if args.quick:
        move(480, 95)
    cue("end")


def details():
    cue("07b")
    at(0.5)
    menu("text")
    click(552, 70)
    enter("0.23")
    click(552, 102)
    enter("0.34")
    click(554, 262)
    enter("0.50")
    at(7.8)
    menu("draw")
    click(545, 214)
    enter("8,5.05")
    at(11.0)
    enter("2 HOLES .25 THRU")
    at(13.4)
    enter(".50 C'SINK AT FACE")
    at(15.9)
    enter("2.50 C-C")
    end(20, "07-drill-note")

    cue("07c")
    at(0.55)
    click(545, 214)
    values("5,7.35", "RISER BELOW")
    at(5.8)
    click(545, 214)
    values("9,8.25", "PLAN / INCHES")
    end(13, "07-labels")

    cue("08a")
    at(0.50)
    click(616, 86)
    at(2)
    values("3.375,4.5", "0.95")
    move(91, 116)
    end(13, "08-mouth")

    cue("08b")
    at(0.65)
    values("7.9,4.5", "0.9")
    move(472, 376)
    end(13, "08-riser")

    cue("09a")
    at(0.35)
    values("7.85,4.65", "0.43")
    at(3.2)
    menu("files")
    click(575, 134)
    at(7.5)
    enter("BOOTJACK.DWG")
    end(13, "09-saved")

    cue("09b")
    at(0.65)
    click(554, 150)
    at(3.4)
    click(486, 470)
    at(6.0)
    enter("BOOTJACK.DWG")
    end(13, "09-retrieved")

    cue("09c")
    at(0.6)
    plot()
    move(498, 403)
    end(17, "09-plotted")
    cue("end")


def export():
    menu("files")
    click(553, 118)
    still("raster-menu")
    click(386, 470)
    enter("BOOTJACK.TIF")
    time.sleep(1)
    still("raster-saved")


def preview():
    move(484, 90)
    cue("01a")
    end(12, "fresh-reopen")
    cue("end")


if args.mode == "calibrate":
    print(tracker())
else:
    globals()[args.mode]()
