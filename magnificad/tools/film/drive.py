#!/usr/bin/env python3
"""Operate the MagnifiCAD GUI on the assigned, hidden FS-UAE display."""
import math
import os
from pathlib import Path
import subprocess
import sys
import time

from PIL import ImageGrab

WORK = Path(os.environ.get("MAG_WORK", Path.cwd()))
ROOT = Path(os.environ.get("MAG_ROOT", "/data/gaz/tmp/oldcad-data"))
DISPLAY = os.environ.get("MAG_DISPLAY", ":1230")
XTE = ROOT / "shared/amiga/root/usr/bin/xte"
STATE = WORK / "pointer"
ENV = {**os.environ, "DISPLAY": DISPLAY}
SCALE_X = 1.388
SCALE_Y = 1.373

def run(*events):
    subprocess.run([XTE], input="\n".join(events) + "\n", text=True, env=ENV, check=True)

def wait(seconds):
    time.sleep(seconds)

def reset():
    # The guest screen clamps at its top-left pixel.
    run(*(["mousermove -120 -120", "usleep 65000"] * 12))
    STATE.write_text("56 39\n")

def set_pointer(x, y):
    STATE.write_text(f"{x} {y}\n")

def go(x, y):
    old_x, old_y = map(float, STATE.read_text().split())
    dx = round((x - old_x) / SCALE_X)
    dy = round((y - old_y) / SCALE_Y)
    count = max(1, math.ceil(math.hypot(dx, dy) / 15))
    events = []
    prev_x, prev_y = 0, 0
    for step in range(1, count + 1):
        cur_x = round(dx * step / count)
        cur_y = round(dy * step / count)
        events.extend((f"mousermove {cur_x-prev_x} {cur_y-prev_y}", "usleep 34000"))
        prev_x, prev_y = cur_x, cur_y
    run(*events, "usleep 180000")
    set_pointer(old_x + dx * SCALE_X, old_y + dy * SCALE_Y)

def down(button=1):
    run(f"mousedown {button}", "usleep 160000")

def up(button=1):
    run(f"mouseup {button}", "usleep 240000")

def click(x, y):
    go(x, y)
    down()
    up()

def drag(x, y, x2, y2):
    go(x, y)
    down()
    go(x2, y2)
    up()

def menu(x, y, item_x=None, hold=0.55):
    go(x, 45)
    down(3)
    go(item_x or x, y)
    wait(hold)
    up(3)

def key(name):
    run(f"keydown {name}", "usleep 90000", f"keyup {name}", "usleep 130000")

def type_text(value):
    names = {" ": "space", ".": "period", "-": "minus", "/": "slash", ":": "semicolon"}
    for char in value:
        name = names.get(char, char.lower())
        if char.isupper() or char == ":":
            run("keydown Shift_L", "usleep 50000", f"keydown {name}", "usleep 66000",
                f"keyup {name}", "usleep 50000", "keyup Shift_L", "usleep 80000")
        else:
            run(f"keydown {name}", "usleep 66000", f"keyup {name}", "usleep 82000")

def field(x, y, value, enter=False):
    click(x, y)
    run("keydown Shift_L", "usleep 50000", "keydown BackSpace", "usleep 90000",
        "keyup BackSpace", "usleep 55000", "keydown Delete", "usleep 90000",
        "keyup Delete", "keyup Shift_L")
    type_text(value)
    if enter:
        key("Return")

def shot(name):
    ImageGrab.grab(xdisplay=DISPLAY).save(WORK / f"{name}.png")

if __name__ == "__main__":
    for command in sys.argv[1:]:
        action, _, args = command.partition(":")
        if action in {"go", "click", "drag", "menu", "set_pointer"}:
            globals()[action](*(int(part) for part in args.split(",")))
        elif action in {"down", "up"}:
            globals()[action](*([int(args)] if args else []))
        elif action == "field":
            x, y, value, *enter = args.split(",")
            field(int(x), int(y), value, bool(enter))
        elif action == "wait":
            wait(float(args))
        elif action == "reset":
            reset()
        else:
            globals()[action](args)
