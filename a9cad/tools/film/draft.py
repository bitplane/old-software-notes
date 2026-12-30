#!/usr/bin/env python3
"""Drive A9CAD's normal menus, tools and prompts. Run inside the workshop box."""
import argparse
import os
import subprocess
import time

os.environ["DISPLAY"] = ":1540"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("section", nargs="?", default="all",
                    choices=("all", "outline", "holes", "style", "sizes", "finish", "closing"))
parser.add_argument("--live", action="store_true", help="keep time with the narration")
args = parser.parse_args()
start = time.monotonic()


def x(*commands):
    subprocess.run(["xdotool", *map(str, commands)], check=True)


def pause(seconds):
    time.sleep(seconds if args.live else min(seconds, 0.28))


def at(seconds):
    if args.live:
        time.sleep(max(0, start + seconds - time.monotonic()))


def move(px, py):
    if not args.live:
        x("mousemove", px, py)
        return
    mouse = subprocess.check_output(["xdotool", "getmouselocation"], text=True).split()
    x0, y0 = (int(part.split(":")[1]) for part in mouse[:2])
    distance = ((px-x0)**2 + (py-y0)**2)**0.5
    count = max(4, min(22, int(distance / 13)))
    path = []
    for step in range(1, count + 1):
        progress = step / count
        eased = progress * progress * (3 - 2 * progress)
        path.extend(("mousemove", round(x0+(px-x0)*eased), round(y0+(py-y0)*eased),
                     "sleep", ".018"))
    x(*path)


def click(px, py, button=1):
    move(px, py)
    pause(0.19)
    x("click", button)
    pause(0.22)


def key(*keys):
    x("key", "--delay", 95, *keys)
    pause(0.18)


def type_text(value):
    x("type", "--delay", 115 if args.live else 30, "--", value)


def enter(value):
    type_text(value)
    pause(0.35)
    key("Return")


def field(px, py, value):
    click(px, py)
    key("Home", "shift+End")
    type_text(value)


def menu(px, item_x, item_y):
    click(px, 38)
    pause(0.46)
    click(item_x, item_y)


def tool(y, inputs=(), cues=()):
    click(13, y)
    for index, value in enumerate(inputs):
        if index < len(cues):
            at(cues[index])
        pause(0.7)
        enter(value)


def zoom():
    click(332, 66)
    pause(0.8)


def outline():
    at(23)
    move(13, 164)
    at(27)
    move(155, 620)
    at(32.5)
    menu(130, 148, 116)
    at(35.5)
    enter("0,0")
    at(39.5)
    enter("3")
    at(46.0)
    enter("0")
    at(49.3)
    enter("180")
    at(54.5)
    zoom()
    at(64.6)
    tool(164, ("0,0", "1.5", "0", "180"), (66, 69.5, 73.3, 76.5))
    at(84)
    click(420, 66)
    at(86.6)
    tool(122, ("3,0", "3,-2", "1.5,-2", "1.5,0"), (90.0, 95.5, 100, 105))
    at(111.0)
    key("Escape")
    at(120.0)
    tool(122, ("-3,0", "-3,-2", "-1.5,-2", "-1.5,0"), (122.0, 127.3, 132.4, 137.1))
    key("Escape")
    at(144.0)
    zoom()


def holes():
    at(153)
    tool(185, ("1.35,1.8", ".25"), (156.0, 163))
    at(170)
    tool(185, ("2.25,-1.2", ".25"), (173.0, 176.8))
    at(182)
    click(630, 188)
    at(187)
    key("Escape")
    menu(171, 190, 60)
    click(630, 188)
    click(711, 458)
    click(730, 448, button=3)
    at(195)
    menu(171, 189, 317)
    at(200)
    enter("0,-2")
    at(204)
    enter("0,3")
    at(208)
    enter("n")
    at(215)
    move(842, 105)


def style():
    at(221.5)
    click(539, 66)
    at(224)
    field(479, 199, "Dimensions")
    click(346, 199)
    click(358, 257)
    click(807, 354)
    type_text("131")
    click(641, 449)
    click(807, 502)
    at(231)
    menu(131, 200, 280)
    at(235)
    field(148, 183, "0.17")
    at(239)
    field(155, 270, "2")
    at(243)
    field(350, 302, "0.32")
    click(393, 366)
    click(268, 398)
    click(320, 418)


def sizes():
    at(250.5)
    click(131, 38)
    move(231, 236)
    pause(0.4)
    move(325, 236)
    click(347, 274)
    at(253.3)
    enter("-3,0")
    at(257)
    enter("3,0")
    at(261)
    enter("0,3.55")
    zoom()
    at(266.5)
    tool(339, ("-1.5,-2", "1.5,-2", "0,-2.62"), (269.0, 272.6, 276.2))
    zoom()
    at(282.2)
    tool(318, ("-3,-2", "0,3", "-3.65,0"), (285.0, 288.8, 292.5))
    zoom()
    at(296.9)
    tool(381, ("2.5,-1.2",), (300,))
    zoom()


def finish():
    at(309.5)
    menu(130, 197, 317)
    click(232, 55)
    field(321, 142, ".31")
    click(335, 387)
    menu(131, 155, 194)
    at(315.5)
    enter("-3.40,4.32")
    at(317.5)
    enter("0")
    at(319.2)
    enter("BELL ROPE GUIDE PLATE / INCHES")
    zoom()
    at(323.0)
    menu(32, 68, 116)
    pause(1.05)
    if args.live:
        key("Home", "shift+End")
        type_text("Bell Rope Guide Plate")
        key("Return")
    at(333)
    menu(94, 116, 79)
    click(420, 66)
    at(337)
    move(854, 66)
    at(349)


def closing():
    move(815, 113)
    at(6.8)
    move(511, 160)
    at(9.4)
    move(515, 468)
    at(12.2)
    move(630, 398)
    at(15.7)
    move(790, 121)
    at(20)


sections = {"outline": outline, "holes": holes, "style": style,
            "sizes": sizes, "finish": finish}
if args.section == "all":
    for section in sections.values():
        section()
elif args.section == "closing":
    closing()
else:
    sections[args.section]()
