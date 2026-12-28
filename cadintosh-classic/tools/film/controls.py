"""Drive the Classic Mac canvas on the assigned hidden X display."""
import os
from pathlib import Path
import subprocess
import time

DISPLAY = os.environ.get("CAD_DISPLAY", ":1293")
LEFT, TOP = map(int, os.environ.get("CAD_OFFSET", "250,277").split(","))
ENV = {**os.environ, "DISPLAY": DISPLAY}
PACE = float(os.environ.get("CAD_PACE", "1"))
CROP = f"800x600+{LEFT}+{TOP}"


def xdo(*args):
    subprocess.run(["xdotool", *map(str, args)], env=ENV, check=True)


def pause(seconds):
    time.sleep(seconds)


def move(x, y, seconds=0.48):
    old = subprocess.check_output(["xdotool", "getmouselocation", "--shell"], env=ENV, text=True)
    data = dict(line.split("=") for line in old.splitlines())
    a, b = int(data["X"]), int(data["Y"])
    x, y = x + LEFT, y + TOP
    steps = max(1, round(seconds * 30 * max(0.3, PACE)))
    args = []
    for i in range(1, steps + 1):
        t = i / steps
        t = t * t * (3 - 2 * t)
        args.extend(("mousemove", round(a + (x-a)*t), round(b + (y-b)*t), "sleep", "0.024"))
    xdo(*args)


def click(x, y, seconds=0.48):
    move(x, y, seconds)
    xdo("mousedown", 1, "sleep", 0.085, "mouseup", 1)
    pause(0.18)


def double(x, y):
    move(x, y)
    xdo("click", "--repeat", 2, "--delay", 170, 1)
    pause(0.45)


def key(*keys):
    xdo("key", "--delay", 95, *keys)
    pause(0.22)


def type_text(value, delay=85):
    xdo("type", "--delay", max(35, round(delay * PACE)), "--", str(value))


def enter(*values):
    for value in values:
        type_text(value)
        pause(0.20)
        key("Return")


def menu(x, y, linger=0.55):
    click(x, 10)
    pause(linger)
    click(x + 14, y)


def pan(x, y, target_x, target_y):
    move(x, y)
    xdo("keydown", "Shift", "mousedown", "1")
    move(target_x, target_y, 0.8)
    xdo("mouseup", 1, "keyup", "Shift")
    pause(0.3)


def snap(name="guest.png"):
    subprocess.run(
        ["import", "-window", "root", "-crop", CROP, "+repage", str(Path(name))],
        env=ENV, check=True,
    )
