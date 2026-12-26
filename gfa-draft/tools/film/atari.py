"""Mouse, keyboard and screen capture for the hidden Atari ST display."""

import ctypes as C
import os
from pathlib import Path
import re
import subprocess
import time

from PIL import ImageGrab

DISPLAY = os.environ.get("DISPLAY", "")
if not re.fullmatch(r":92[0-9]", DISPLAY):
    raise SystemExit("Set DISPLAY to the assigned hidden display, :920 through :929")

x11 = C.CDLL("libX11.so.6")
xtest = C.CDLL("libXtst.so.6")
pointer = C.c_void_p
x11.XOpenDisplay.restype = pointer
x11.XDefaultRootWindow.argtypes = [pointer]
x11.XDefaultRootWindow.restype = C.c_ulong
x11.XFlush.argtypes = [pointer]
x11.XQueryPointer.argtypes = [
    pointer, C.c_ulong, C.POINTER(C.c_ulong), C.POINTER(C.c_ulong),
    *([C.POINTER(C.c_int)] * 4), C.POINTER(C.c_uint),
]
xtest.XTestFakeMotionEvent.argtypes = [pointer, C.c_int, C.c_int, C.c_int, C.c_ulong]
display = x11.XOpenDisplay(None)
if not display:
    raise SystemExit(f"Cannot open {DISPLAY}")
root = x11.XDefaultRootWindow(display)


def position():
    window, child = C.c_ulong(), C.c_ulong()
    x, y, wx, wy = (C.c_int() for _ in range(4))
    mask = C.c_uint()
    x11.XQueryPointer(display, root, C.byref(window), C.byref(child),
                      C.byref(x), C.byref(y), C.byref(wx), C.byref(wy), C.byref(mask))
    return x.value, y.value


def move(x, y, stride=16):
    start_x, start_y = position()
    steps = max(1, (max(abs(x - start_x), abs(y - start_y)) + stride - 1) // stride)
    for step in range(1, steps + 1):
        target_x = round(start_x + (x - start_x) * step / steps)
        target_y = round(start_y + (y - start_y) * step / steps)
        xtest.XTestFakeMotionEvent(display, -1, target_x, target_y, 0)
        x11.XFlush(display)
        time.sleep(0.028)


def xdo(*args):
    subprocess.run(["xdotool", *map(str, args)], check=True)


def click(x, y):
    move(x, y)
    time.sleep(0.15)
    xdo("mousedown", 1)
    time.sleep(0.095)
    xdo("mouseup", 1)
    time.sleep(0.24)


def key(*keys):
    xdo("key", *keys)
    time.sleep(0.16)


def screen():
    return ImageGrab.grab(bbox=(0, 0, 640, 400)).convert("RGB")


def shot(path):
    screen().save(Path(path))


def wait_for(points, seconds=10):
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        picture = screen()
        if all((picture.getpixel((x, y))[0] < 64) == black for x, y, black in points):
            return
        time.sleep(0.12)
    raise RuntimeError(f"Screen did not reach expected state on {DISPLAY}: {points}")


SELECTOR = [(157, 45, True), (157, 362, True), (232, 385, True), (478, 300, True)]
SAVE_QUERY = [(253, 158, True), (253, 173, True), (384, 245, True), (386, 240, True)]


def picked():
    wait_for(SELECTOR)


def align():
    move(0, 0)
    move(0, 399)
    move(639, 399)
    move(525, 28)
    time.sleep(0.4)


def menu(x, item_x, item_y):
    move(x, 27)
    move(x, 8)
    time.sleep(0.28)
    if screen().getpixel((x - 8, 1))[0] > 128:
        move(x, 27)
        move(x, 8)
        time.sleep(0.44)
    move(x, item_y)
    click(item_x, item_y)
    if screen().getpixel((x - 8, 1))[0] < 64:
        click(item_x, item_y)


def type_text(text, *, command=False, delay=138):
    punctuation = {" ": "space", ",": "comma", ".": "period", ";": "shift+comma", "/": "shift+7"}
    keys = [punctuation.get(char, "shift+" + char.lower() if char.isupper() else char)
            for char in text]
    if command:
        key(keys.pop(0))
        time.sleep(0.50)
    xdo("key", "--delay", delay, *keys)
