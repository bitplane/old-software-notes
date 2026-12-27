#!/usr/bin/env python3
"""Replay individual film cues on the tested 1280 × 960 hidden DOSBox-X window."""
import argparse
import math
import os
from pathlib import Path
import re
import subprocess
import time

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("display", type=int, help="assigned hidden Xvfb display number")
parser.add_argument("cues", nargs="+", help="cue names from commands.txt, in order")
parser.add_argument("--key-delay", type=int, default=65, metavar="MS")
parser.add_argument("--pause", type=float, default=0.25, metavar="SECONDS")
parser.add_argument("--spread", type=float, default=0, help="extra hold before each action")
args = parser.parse_args()
if args.display < 2 or args.key_delay < 0 or args.pause < 0 or args.spread < 0:
    parser.error("use a hidden display number and nonnegative delays")

env = dict(os.environ, DISPLAY=f":{args.display}")

def xdotool(*tokens):
    return subprocess.check_output(["xdotool", *map(str, tokens)], env=env, text=True)

windows = xdotool("search", "--onlyvisible", "--class", "dosbox").split()
if len(windows) != 1:
    raise SystemExit("Expected one visible DOSBox-X window on the assigned display.")
window = windows[0]
geometry = xdotool("getwindowgeometry", window)
if "Geometry: 1280x960" not in geometry:
    raise SystemExit("Wait for the 1280 × 960 Generic CADD editor.")
xdotool("windowmove", window, 0, 0)
xdotool("windowfocus", window)

def key(name):
    xdotool("keydown", name, "sleep", "0.07", "keyup", name)
    time.sleep(args.pause)

def move(x, y):
    location = xdotool("getmouselocation", "--shell")
    start = [int(value) for value in re.findall(r"^[XY]=(\d+)$", location, re.M)]
    steps = max(8, round(math.dist(start, (x, y)) / 32))
    path = []
    for index in range(1, steps + 1):
        fraction = index / steps
        eased = fraction * fraction * (3 - 2 * fraction)
        xx = round(start[0] + (x - start[0]) * eased)
        yy = round(start[1] + (y - start[1]) * eased)
        path.extend(("mousemove", xx, yy, "sleep", "0.024"))
    xdotool(*path)
    time.sleep(0.22)

def screen_y(native_y):
    # The DOS mouse driver maps Y into a slightly shorter range than VGA.
    return round((native_y + 32) / 0.481)

def click(button):
    xdotool("mousedown", button, "sleep", "0.035", "mouseup", button)
    time.sleep(args.pause)

cue_actions = {}
for line in Path(__file__).with_name("commands.txt").read_text().splitlines():
    line = line.strip()
    if not line or line.startswith("#"):
        continue
    if line.startswith("[") and line.endswith("]"):
        actions = cue_actions.setdefault(line[1:-1], [])
    else:
        actions.append(line.split(maxsplit=1))

for cue in args.cues:
    name, _, bounds = cue.partition(":")
    if name not in cue_actions:
        parser.error(f"unknown cue {name}")
    actions = cue_actions[name]
    if bounds:
        first, last = map(int, bounds.split("-"))
        if not 1 <= first <= last <= len(actions):
            parser.error(f"invalid action range in {cue}")
        actions = actions[first - 1:last]
    for action, value in actions:
        time.sleep(args.spread)
        if action in ("type", "value"):
            xdotool("type", "--delay", args.key_delay, "--", value)
            if action == "value":
                time.sleep(0.09)
                key("Return")
            else:
                time.sleep(args.pause)
        elif action == "key":
            key(value)
        elif action == "menu":
            row = int(value.split()[0])
            move(1200, screen_y(row))
            click(2)
        elif action in ("pick", "move"):
            x, y = map(int, value.split())
            move(round(x * 1280 / 535), screen_y(y))
            if action == "pick":
                click(1)
        elif action == "wait":
            time.sleep(float(value))
        else:
            raise SystemExit(f"Unknown action {action!r} in cue {cue}")
