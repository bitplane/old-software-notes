#!/usr/bin/env python3
"""Draw the boot wash with MTcad's own mouse, menus and typed coordinates."""
import ctypes as ct
import os
from pathlib import Path
import re
import subprocess as sp
import sys
import time

WORK = Path(os.environ.get("MT_WORK", Path.cwd()))
DRIVE = WORK / "runtime/box/pfx/drive_c"
SHOTS = WORK / "shots"
FREE = (560, 560)
MENUS = (0, 18, 53, 81, 115, 162, 203, 237, 271, 306, 341, 375, 413, 457, 491)
PACED = "--paced" in sys.argv
PLAN = Path(__file__).with_name("cues.json")

def pause(seconds):
    time.sleep(seconds if PACED else min(seconds, .18))

def x(*args):
    sp.run(["xdotool", *map(str, args)], check=True, timeout=10)

def key(*keys):
    x("key", "--delay", 55, *keys)
    pause(.12)

def type_text(text):
    x("type", "--delay", 75 if PACED else 12, "--", str(text))

# XTest gives the recorded pointer a visible, smooth trip to each control.
xlib = ct.CDLL("libX11.so.6")
xtest = ct.CDLL("libXtst.so.6")
xlib.XOpenDisplay.restype = ct.c_void_p
xlib.XDefaultRootWindow.argtypes = (ct.c_void_p,)
xlib.XDefaultRootWindow.restype = ct.c_ulong
xlib.XQueryPointer.argtypes = (ct.c_void_p, ct.c_ulong, *([ct.c_void_p] * 7))
xlib.XFlush.argtypes = (ct.c_void_p,)
xtest.XTestFakeMotionEvent.argtypes = (ct.c_void_p, ct.c_int, ct.c_int, ct.c_int, ct.c_ulong)
xtest.XTestFakeButtonEvent.argtypes = (ct.c_void_p, ct.c_uint, ct.c_int, ct.c_ulong)
screen = xlib.XOpenDisplay(None)
if not screen:
    raise SystemExit("Start the private hidden display and use session.sh env.")

def move(point):
    root, child = ct.c_ulong(), ct.c_ulong()
    x0, y0, wx, wy = ct.c_int(), ct.c_int(), ct.c_int(), ct.c_int()
    mask = ct.c_uint()
    xlib.XQueryPointer(screen, xlib.XDefaultRootWindow(screen),
                       *map(ct.byref, (root, child, x0, y0, wx, wy, mask)))
    dx, dy = point[0] - x0.value, point[1] - y0.value
    if not (dx or dy):
        return
    steps = min(21, max(3, round((dx * dx + dy * dy) ** .5 / 26))) if PACED else 1
    for step in range(1, steps + 1):
        t = step / steps
        f = t * t * (3 - 2 * t)
        xtest.XTestFakeMotionEvent(screen, -1, round(x0.value + f * dx), round(y0.value + f * dy), 0)
        xlib.XFlush(screen)
        if PACED:
            time.sleep(.023)

def click(point, button=1):
    move(point)
    pause(.20)
    xtest.XTestFakeButtonEvent(screen, button, 1, 0)
    xlib.XFlush(screen)
    time.sleep(.045)
    xtest.XTestFakeButtonEvent(screen, button, 0, 0)
    xlib.XFlush(screen)
    pause(.28)

def screenshot(name, crop="1100x775+0+25"):
    SHOTS.mkdir(exist_ok=True)
    sp.run(["import", "-window", "root", "-crop", crop, "+repage",
            str(SHOTS / (name + ".png"))], check=True, timeout=15)

def windows():
    tree = sp.check_output(["xwininfo", "-root", "-tree"], text=True, errors="replace", timeout=5)
    for row in tree.splitlines():
        match = re.search(r'^\s*(0x\w+) "([^"]+)": \("mtcw32.exe"[^)]*\)\s+'
                          r'(\d+)x(\d+)\+\S+\s+\+(-?\d+)\+(-?\d+)', row)
        if not match:
            continue
        ident, name, width, height, left, top = match.groups()
        if int(width) >= 1000 or name.startswith("鳥瞰図"):
            continue
        info = sp.check_output(["xwininfo", "-id", ident], text=True, errors="replace", timeout=5)
        if "IsViewable" in info:
            yield name, int(left), int(top), int(width), int(height)

def find_dialog(fragment):
    return next((entry for entry in windows() if fragment in entry[0]), None)

def dialog(fragment):
    deadline = time.monotonic() + 5
    while time.monotonic() < deadline:
        entry = find_dialog(fragment)
        if entry:
            return entry
        time.sleep(.08)
    screenshot("missing-dialog")
    raise RuntimeError(f"Missing {fragment!r}. Visible dialogs {list(windows())}")

def control(fragment, point):
    _, left, top, _, _ = dialog(fragment)
    click((left + point[0], top + point[1]))

def field(text):
    key("Home", "shift+End")
    type_text(text)

def edit(fragment, point, text):
    control(fragment, point)
    field(text)

def select_first(fragment, point, index=0):
    control(fragment, point)
    key("Escape", "Home", *(["Down"] * index))

def menu(which, item):
    left = MENUS[which]
    click((left, 37))
    click((left + 19, 57 + 17 * (item - 1)))

def submenu(which, item, x_goal, subitem):
    left = MENUS[which]
    y = 57 + 17 * (item - 1)
    click((left, 37))
    move((left + 19, y))
    time.sleep(.48)
    move((x_goal, y))
    time.sleep(.31)
    click((x_goal, y + 17 * (subitem - 1)))

def at(point, hold=.43, cursor=FREE):
    move(cursor)
    key("asterisk")
    dialog("座標")
    field(f"{point[0]},{point[1]}")
    pause(hold)
    key("Return")

def snap(number):
    click((11 + 23 * (number - 1), 61))

def color(number):
    click((575, 61))
    click((541, 74 + int(20.3 * (number - 1))))

def right():
    click(FREE, 3)

def new():
    key("Escape")
    submenu(1, 1, 215, 1)
    if find_dialog("確認"):
        key("Return")

def filename(fragment, name):
    dialog(fragment)
    field(name)
    pause(.65)
    key("Return")
    pause(.70)

def open_native(name):
    submenu(1, 1, 215, 3)
    if find_dialog("確認"):
        key("Return")
    filename("呼出", f"c:\\d\\{name}")
    key("Home")

def save_native(name):
    submenu(1, 1, 215, 7)
    filename("保存", f"c:\\d\\{name}")
    if not (DRIVE / "d" / name).exists():
        screenshot("save-failure")
        raise RuntimeError(f"MTcad did not write {name}")

def unit_open():
    menu(13, 11)
    dialog("単位等設定")

def unit_set():
    name = "単位等設定"
    select_first(name, (38, 68))
    select_first(name, (102, 68))
    pause(.6)
    control(name, (60, 151))

def sheet_open():
    menu(13, 10)
    dialog("図面枠")

def sheet_set():
    name = "図面枠"
    edit(name, (70, 45), 1)
    edit(name, (140, 45), 20)
    control(name, (20, 95))
    control(name, (155, 98))
    key("Home", "Down", "Down", "Down", "Down", "Return")
    pause(.7)
    control(name, (60, 182))
    color(7)
    click((621, 61))
    click((661, 72))
    snap(1)
    key("Home")

def walls_open():
    menu(3, 2)
    right()
    dialog("二重線")

def checked(fragment, point, desired):
    """Read a standard Windows checkbox's central 7 pixels before clicking it."""
    from io import BytesIO
    from PIL import Image
    _, left, top, _, _ = dialog(fragment)
    x0, y0 = left + point[0], top + point[1]
    pixels = sp.check_output(["import", "-window", "root", "-crop",
                             f"7x7+{x0 - 3}+{y0 - 3}", "png:-"], timeout=5)
    stamp = Image.open(BytesIO(pixels)).convert("L")
    if any(value < 64 for value in stamp.tobytes()) != desired:
        control(fragment, point)

def walls_set(join=False):
    name = "二重線"
    control(name, (21, 57))
    control(name, (119, 57))
    control(name, (182, 81))
    edit(name, (38, 138), 150)
    edit(name, (116, 138), 0)
    checked(name, (20, 165), join)
    checked(name, (93, 165), False)
    pause(.55)
    control(name, (202, 160))

def shell():
    for point in ((600, 700), (4800, 700), (4800, 3700), (600, 3700), (600, 700)):
        at(point)
        pause(.70)
    right()
    key("Home")

def corner_open():
    menu(3, 13)
    right()
    dialog("包絡")

def corner_set():
    name = "包絡"
    control(name, (21, 89))
    checked(name, (21, 153), True)
    for point in ((93, 62), (140, 62), (93, 87), (140, 87)):
        checked(name, point, True)
    control(name, (104, 189))

def corner_draw():
    at((800, 900), cursor=(240, 640))
    at((490, 590), cursor=(240, 640))
    move((128, 733))
    pause(1.4)
    screenshot("corner")

def partition():
    snap(2)
    click((468, 737))
    pause(.75)
    snap(7)
    click((468, 152))
    pause(.65)
    screenshot("partition")

def door_open():
    snap(1)
    menu(13, 12)
    right()
    dialog("ドア")

def door_set(width):
    name = "ドア"
    control(name, (20, 57))
    control(name, (77, 81))
    control(name, (135, 81))
    control(name, (198, 81))
    control(name, (130, 140))
    edit(name, (62, 144), width)
    edit(name, (55, 195), 0)
    pause(.6)
    control(name, (155, 195))

def yard_door():
    at((600, 2100), cursor=(275, 400))
    snap(2)
    click((135, 466))
    pause(.85)
    click((104, 466))
    move((275, 415))

def inner_door():
    snap(1)
    right()
    edit("ドア", (62, 144), 800)
    pause(.75)
    control("ドア", (155, 195))
    at((2300, 2800), cursor=(370, 265))
    snap(2)
    click((484, 322))
    pause(.70)
    click((453, 322))
    key("Escape")

def trough():
    snap(1)
    color(3)
    menu(4, 3)
    for point in ((900, 1700), (1800, 2200), (950, 1750), (1750, 2150)):
        at(point, cursor=(330, 575))
        pause(.40)

def move_open():
    menu(10, 3)
    right()
    dialog("範囲移動")

def move_set():
    name = "範囲移動"
    control(name, (20, 63))
    control(name, (83, 63))
    for point in ((166, 63), (166, 88), (166, 114), (13, 260)):
        checked(name, point, False)
    control(name, (175, 260))

def move_trough():
    for point in ((850, 1675), (1850, 2230), (900, 1700), (900, 1050)):
        at(point, cursor=(352, 645))
        pause(.55)
    key("Escape")
    move((340, 611))

def dim_open():
    snap(1)
    color(6)
    menu(7, 4)
    right()
    dialog("寸法線")

def dim_set():
    name = "寸法線"
    for point in ((20, 57), (83, 57), (151, 96), (235, 57), (20, 146), (119, 146)):
        control(name, point)
    edit(name, (50, 226), "115,145")
    edit(name, (130, 226), 0)
    checked(name, (172, 223), False)
    control(name, (255, 228))

DIMS = {
    "dim_entry": ((525, 1650), (525, 2550), (250, 2100), (245, 405)),
    "dim_inner": ((2225, 2400), (2225, 3200), (1940, 2800), (349, 260)),
    "dim_setback": ((1575, 1650), (1800, 1550), (2060, 1600), (352, 620)),
    "dim_width": ((525, 625), (4875, 625), (2700, 380), (560, 665)),
}

def dimension(name):
    p1, p2, placement, cursor = DIMS[name]
    for point in (p1, p2, placement):
        at(point, cursor=cursor)
        pause(.58)

LABELS = (
    ("DAIRY BOOT WASH", "155,185", (665, 3990)),
    ("BOOT WASH", "100,135", (925, 3230)),
    ("WASHROOM", "115,140", (3060, 2040)),
    ("TROUGH", "95,115", (1050, 1225)),
)

def label(index):
    text, size, point = LABELS[index]
    name = "文字配置"
    key("Escape")
    if index in (0, 3):
        color(7 if index == 0 else 3)
    menu(6, 1)
    if not find_dialog(name):
        right()
    edit(name, (150, 48), text)
    edit(name, (45, 106), size)
    if index == 0:
        edit(name, (125, 106), 0)
        edit(name, (190, 106), 0)
        select_first(name, (118, 170))
        select_first(name, (210, 170))
        checked(name, (208, 140), False)
        checked(name, (260, 140), False)
    pause(.65)
    control(name, (303, 207))
    at(point)
    key("Escape")

def finish():
    for index in range(4):
        label(index)
    key("Escape", "Home")
    move((1005, 103))
    screenshot("rehearse-final")

def rehearse_dimensions():
    key("Escape", "Escape")
    start_set()
    walls_open()
    walls_set()
    shell()
    screenshot("shell")
    corner_open()
    corner_set()
    corner_draw()
    walls_open()
    checked("二重線", (20, 165), True)
    control("二重線", (202, 160))
    partition()
    door_open()
    door_set(900)
    yard_door()
    inner_door()
    trough()
    screenshot("trough-clash")
    move_open()
    move_set()
    move_trough()
    screenshot("trough-moved")
    dim_open()
    dim_set()
    for name in DIMS:
        dimension(name)
    key("Escape", "Delete", "Home")
    move((985, 103))

def rehearse():
    rehearse_dimensions()
    finish()
    save_native("rehearse.dra")

def restore_for_lettering():
    nag = find_dialog("ご利用")
    if nag:
        control("ご利用", (213, 170))
    open_native("viewport.dra")
    rehearse_dimensions()
    screenshot("resumed-dimensions")


def start_set():
    if find_dialog("ご利用"):
        control("ご利用", (213, 170))
    new()
    unit_open()
    unit_set()
    sheet_open()
    sheet_set()

if __name__ == "__main__":
    globals()[sys.argv[1]]()
