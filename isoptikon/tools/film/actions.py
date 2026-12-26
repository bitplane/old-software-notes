#!/usr/bin/env python3
"""Drive Isoptikon on the assigned hidden display. Times are in seconds."""
import argparse
import os
from pathlib import Path
import re
import subprocess
import time

ROOT = Path(__file__).resolve().parent.parent
DISPLAY = os.environ.get("ISO_CAPTURE_DISPLAY", ":751")
ENV = dict(os.environ, DISPLAY=DISPLAY)
OUT = ROOT / os.environ.get("ISO_BOX", "boxes/free") / "pfx/drive_c/film-out"
WINDOW = (1, 22, 768, 576)
ORIGIN = (355, 329)
UNIT = 40
PACED = False

def run(*args, **kwargs):
    return subprocess.run(args, env=ENV, timeout=10, check=True, **kwargs)

def x(*args):
    run("xdotool", *map(str, args))

def wait(seconds):
    time.sleep(seconds)

def pointer():
    line = run("xdotool", "getmouselocation", capture_output=True, text=True).stdout
    return tuple(map(int, re.search(r"x:(\d+) y:(\d+)", line).groups()))

def move(px, py, duration=0.38):
    if not PACED:
        x("mousemove", px, py)
        return
    start_x, start_y = pointer()
    steps = max(3, round(duration * 24))
    args = []
    for i in range(1, steps + 1):
        fraction = i / steps
        f = fraction * fraction * (3 - 2 * fraction)
        args += ["mousemove", round(start_x + (px - start_x) * f),
                 round(start_y + (py - start_y) * f), "sleep", duration / steps]
    x(*args)

def click(px, py, count=1):
    move(px, py)
    x("click", "--repeat", count, "--delay", 95, 1)
    wait(0.21)

def press(*keys):
    x("key", "--clearmodifiers", *keys)
    wait(0.20)

def type_text(value, delay=40):
    x("type", "--clearmodifiers", "--delay", delay, "--", value)
    wait(0.18)

def point(coords):
    return (round(ORIGIN[0] + coords[0] * UNIT), round(ORIGIN[1] - coords[1] * UNIT))

def at(coords, count=1):
    click(*point(coords), count)

def trace(coords, duration=0.85):
    move(*point(coords), duration=duration)

def drag(start, end):
    move(*point(start))
    x("mousedown", 1)
    wait(0.10)
    move(*point(end), duration=0.8)
    wait(0.12)
    x("mouseup", 1)
    wait(0.28)

def menu(popup, y, submenu=None):
    click({"File": 17, "Drawing": 130, "Settings": 237}[popup], 63)
    if submenu is None:
        click({"File": 39, "Drawing": 159, "Settings": 267}[popup], y)
    else:
        move(150, y)
        wait(0.28)
        x("mousemove", 285, y)
        wait(0.36)
        x("mousemove", 303, y)
        click(335, submenu)

def tool(name):
    buttons = {"arrow": 22, "segment": 45, "circle": 160, "text": 204}
    if name in buttons:
        click(buttons[name], 86)
    else:
        row, choice = {"rectangle": (160, 177), "arc": (194, 194), "half": (194, 211), "through": (211, 451)}[name]
        menu("Drawing", row, choice)

def palette(which, color):
    click({"line": 352, "fill": 370, "text": 389}[which], 560)
    click({"black": 20, "gray": 57, "teal": 208, "navy": 246,
           "red": 114, "brick": 97, "none": 324}[color], 560)

def width(n):
    click(750, 149 + 22 * (n - 1))

def dash(n):
    click(750, 313 + 22 * n)

def clear():
    tool("arrow")
    click(703, 507)

def size(pos, value):
    click(*pos)
    press("End", "shift+Home")
    type_text(str(value), delay=75 if PACED else 12)

def field(pos, value):
    size(pos, value)

def sheet():
    menu("Settings", 126)

def setup_first():
    sheet()
    for pos, value in (
        ((207, 230), 710), ((207, 254), 440),
        ((391, 241), 40), ((391, 266), 40),
    ):
        field(pos, value)
    click(542, 421)
    wait(0.45)

def setup_origin():
    sheet()
    field((207, 300), 370)
    field((207, 324), 221)
    if not marked(326, 362, 7, 7):
        click(329, 365)
    click(542, 421)
    wait(0.40)
    calibrate()

def toggle_axes():
    for _ in range(2):
        sheet()
        click(329, 366)
        click(542, 421)
        wait(0.35)
        if not marked(ORIGIN[0] - 1, ORIGIN[1] + 45, 3, 15, threshold=222):
            return
    raise RuntimeError("The drawing axes are still showing")


def marked(left, top, w, h, threshold=80):
    data = run("import", "-window", "root", "-crop", f"{w}x{h}+{left}+{top}",
               "-depth", "8", "rgb:-", capture_output=True).stdout
    return sum(max(data[i:i+3]) < threshold for i in range(0, len(data), 3)) > 3

def matching_off():
    click(237, 63)
    if marked(214, 77, 12, 12):
        click(266, 83)
    else:
        press("Escape")

def still(path, crop=WINDOW):
    x1, y1, w, h = crop
    run("import", "-window", "root", "-crop", f"{w}x{h}+{x1}+{y1}", "+repage", str(path))

def calibrate():
    global ORIGIN
    left, top, w, h = 120, 190, 480, 270
    data = run("import", "-window", "root", "-crop", f"{w}x{h}+{left}+{top}",
               "-depth", "8", "rgb:-", capture_output=True).stdout
    gray = lambda offset: data[offset] in range(160, 222) and data[offset:offset+3] == bytes([data[offset]]) * 3
    column = next(i for i in range(w) if sum(gray((j*w+i)*3) for j in range(0, h, 2)) > h/3)
    row = next(j for j in range(h) if sum(gray((j*w+i)*3) for i in range(0, w, 2)) > w/3)
    ORIGIN = (left + column, top + row)
    print(f"Origin {ORIGIN}", flush=True)
    assert 315 <= ORIGIN[0] <= 430 and 313 <= ORIGIN[1] <= 348, ORIGIN

def arc(center, start, end):
    drag(center, start)
    drag(center, end)

def typed_box(start, end, words):
    tool("text")
    drag(start, end)
    type_text(words, delay=115 if PACED else 18)
    clear()

def font(value):
    sizes = (8, 9, 10, 11, 12, 14, 16, 18, 20, 22, 24, 26, 28, 32)
    click(404, 116)
    press("Home", *(["Down"] * sizes.index(value)), "Return")

def save(name, on_dialog=None):
    menu("File", 126)
    if not window_exists("Save As"):
        raise RuntimeError("Save As dialog did not open")
    if on_dialog:
        on_dialog()
    press("End", "shift+Home")
    type_text("C:\\film-out\\" + name, delay=30)
    press("Return")
    if window_exists("^Isoptikon$", seconds=0.4):
        press("Left", "Return")
    deadline = time.monotonic() + 4
    while not (OUT / name).exists() and time.monotonic() < deadline:
        require_app()
        wait(0.15)
    assert (OUT / name).exists(), name

def window_exists(pattern, seconds=2):
    deadline = time.monotonic() + seconds
    while True:
        result = subprocess.run(["xdotool", "search", "--onlyvisible", "--name", pattern],
                                env=ENV, capture_output=True, timeout=3)
        if result.returncode == 0:
            return True
        if time.monotonic() >= deadline:
            return False
        wait(0.10)

def require_app():
    if not window_exists(" - Isoptikon$", seconds=0.1):
        raise RuntimeError("Isoptikon window is gone")

def new():
    press("Escape", "ctrl+n")
    if window_exists("^Isoptikon$", seconds=0.45):
        press("n")
    require_app()

def check_window():
    result = run("xdotool", "search", "--onlyvisible", "--name", " - Isoptikon$",
                 "getwindowgeometry", capture_output=True, text=True).stdout
    if "Geometry: 768x576" not in result:
        raise RuntimeError(result)

PIVOT = (-3, 0.4)
LOW = (1, -2.6)
MID = (2, 0.4)
HIGH = (1, 3.4)

def pin(center):
    drag(center, (center[0] + 0.4, center[1]))

def outline():
    tool("rectangle")
    drag((-6.5, 4.5), (6.5, -4.5))

def measure_circle():
    tool("arrow")
    at((-3, -4.6), 2)

def remove_circle():
    press("Escape")
    tool("arrow")
    at((-8, 0.4))
    press("Delete")
    clear()

def clear_pivot():
    clear()
    palette("line", "teal")
    width(1)
    dash(1)

def finish_lines():
    clear()
    palette("line", "navy")
    width(2)
    dash(0)

def start_dims():
    clear()
    palette("line", "brick")
    width(1)
    dash(0)
    tool("segment")

def data():
    require_app()
    return run("xdotool", "search", "--onlyvisible", "--name", ".", "getwindowname", "%@",
               capture_output=True, text=True).stdout.strip()

def prototype():
    press("Escape", "Escape")
    setup_first()
    setup_origin()
    toggle_axes()
    matching_off()
    clear()
    palette("line", "navy")
    palette("fill", "none")
    width(2)
    outline()
    for cx, cy in [(-5.5, 3.5), (5.5, 3.5), (5.5, -3.5), (-5.5, -3.5)]:
        tool("circle")
        drag((cx, cy), (cx + .3, cy))
    clear_pivot()
    tool("circle")
    drag(PIVOT, (-2.7, .4))
    tool("segment")
    for stop in (LOW, MID, HIGH):
        drag(PIVOT, stop)
    tool("circle")
    for stop in (LOW, MID, HIGH):
        pin(stop)
    clear()
    palette("line", "red")
    tool("through")
    drag(LOW, MID)
    drag((0.5, 2), HIGH)
    clear()
    still(ROOT / "shots/prototype-circle.png")
    save("Checked Circle.iso")
    measure_circle()
    still(ROOT / "shots/prototype-info.png")
    remove_circle()
    clear_pivot()
    tool("arc")
    arc(PIVOT, LOW, HIGH)
    finish_lines()
    tool("arc")
    for start, end in [((.6, -2.3), (.6, 3.1)), ((1.4, -2.9), (1.4, 3.7))]:
        arc(PIVOT, start, end)
    arc(HIGH, (.6, 3.1), (1.4, 3.7))
    arc(LOW, (1.4, -2.9), (.6, -2.3))
    clear()
    still(ROOT / "shots/prototype-arcs.png")
    save("Checked Arcs.iso")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["prototype", "data"])
    args = parser.parse_args()
    check_window()
    if args.command == "prototype":
        prototype()
    else:
        print(data())
