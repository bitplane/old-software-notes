"""Mouse, keyboard and frame grabs on the assigned FelixCAD Xvfb display."""
import os
import subprocess
import time

DISPLAY = os.environ.get("DISPLAY", ":1731")
if DISPLAY not in {f":{number}" for number in range(1730, 1740)}:
    raise SystemExit(f"Choose an assigned hidden display, got {DISPLAY}")
os.environ["DISPLAY"] = DISPLAY

SPEED = 1.0


def pause(seconds):
    time.sleep(seconds * SPEED)


def xdo(*args):
    subprocess.run(["xdotool", *map(str, args)], check=True)


def point(x, y):
    """Show the whole trip to a control, including the approach."""
    location = subprocess.check_output(["xdotool", "getmouselocation", "--shell"], text=True)
    start_x = int(location.splitlines()[0].split("=")[1])
    start_y = int(location.splitlines()[1].split("=")[1])
    path = []
    for step in range(1, 15):
        t = step / 14
        ease = t * (2 - t)
        path.extend(("mousemove", round(start_x + (x - start_x) * ease),
                     round(start_y + (y - start_y) * ease), "sleep", 0.025 * SPEED))
    xdo(*path)


def click(x, y):
    point(x, y)
    xdo("click", 1)
    pause(0.27)


def key(*keys):
    xdo("key", "--clearmodifiers", *keys)
    pause(0.20)


def type_text(value):
    xdo("type", "--clearmodifiers", "--delay", round(46 * SPEED), "--", value)


def entry(*values):
    for value in values:
        if value:
            type_text(value)
            pause(0.21)
        key("Return")
        pause(0.15)


def replace(value):
    key("Home", "shift+End")
    type_text(value)
    pause(0.20)


def field(x, y, value):
    click(x, y)
    replace(value)


def frame(path):
    subprocess.run(["import", "-window", "root", str(path)], check=True)
