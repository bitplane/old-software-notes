"""Drive and record AutoSketch on the film job's hidden X display."""
import os
from pathlib import Path
import re
import signal
import subprocess as sp
import time

ROOT = Path(__file__).resolve().parent
DISPLAY = os.environ.get("DISPLAY", "")
if not re.fullmatch(r":175[0-9]", DISPLAY):
    raise SystemExit("Set DISPLAY to a display assigned to film-autosketch (:1750 to :1759).")

PACE = float(os.environ.get("AUTOSKETCH_PACE", "1"))
OVERLAY = Path(os.environ.get("AUTOSKETCH_OVERLAY", ROOT / "lower-wine-overlay.py"))


def wait(seconds):
    time.sleep(seconds * PACE)


def x(*args):
    sp.run(["xdotool", *map(str, args)], check=True, stdout=sp.DEVNULL)


def cursor():
    reply = sp.check_output(["xdotool", "getmouselocation", "--shell"], text=True)
    lines = reply.splitlines()
    return tuple(int(line.split("=")[1]) for line in lines[:2])


def move(px, py):
    start_x, start_y = cursor()
    dx, dy = px - start_x, py - start_y
    duration = min(.67, .16 + (dx * dx + dy * dy) ** .5 / 1300)
    steps = max(1, round(duration * PACE * 40))
    for step in range(1, steps + 1):
        fraction = step / steps
        eased = fraction * fraction * (3 - 2 * fraction)
        x("mousemove", round(start_x + dx * eased), round(start_y + dy * eased))
        wait(duration / steps)


def lower():
    sp.run(["python3", OVERLAY, DISPLAY], check=True)


def click(px, py, count=1, settle=.22):
    lower()
    move(px, py)
    wait(.09)
    x("click", "--repeat", count, "--delay", 90, 1)
    wait(settle)


def hover(px, py, settle=.33):
    move(px, py)
    wait(settle)


def drag(x1, y1, x2, y2):
    lower()
    move(x1, y1)
    x("mousedown", 1)
    wait(.18)
    move(x2, y2)
    wait(.22)
    x("mouseup", 1)
    wait(.28)


def key(*keys):
    x("key", "--delay", max(20, int(95 * PACE)), *keys)
    wait(.16)


def type_text(value):
    x("type", "--clearmodifiers", "--delay", max(14, int(65 * PACE)), "--", str(value))


def replace(value):
    key("Home", "shift+End")
    type_text(value)


def point(xx, yy):
    replace(f"{xx}in")
    key("Tab")
    replace(f"{yy}in")
    key("Return")


def menu(top, group, command=None, submenu=350):
    click(top, 36)
    hover(top + 13, group)
    if command is None:
        click(top + 25, group)
    else:
        hover(submenu, group)
        click(submenu, command)


def draw(group, command=None):
    menu(174, group, command, submenu=393)


def exact():
    key("a")


def windows():
    return sp.check_output(["wmctrl", "-l"], text=True)


def leave():
    if "Enter 2D Coordinate" in windows():
        click(741, 430, settle=.72)
    key("Escape")
    wait(.25)


def fit():
    key("ctrl+e", "ctrl+r")


def shot(filename):
    sp.run(["import", "-window", "root", filename], check=True)


def start_capture(filename):
    process = sp.Popen([
        "ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "warning",
        "-f", "x11grab", "-framerate", "30", "-video_size", "1280x960",
        "-i", DISPLAY, "-an", "-c:v", "libx264rgb", "-threads", "3",
        "-preset", "ultrafast", "-crf", "0", "-y", str(filename),
    ])
    time.sleep(.55)
    if process.poll() is not None:
        raise RuntimeError("Screen recording did not start")
    return process


def stop_capture(process):
    process.send_signal(signal.SIGINT)
    process.wait(timeout=10)
