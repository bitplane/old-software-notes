#!/usr/bin/env python3
"""Reopen the film master or export drawings from the English CYCAS 1.78 GUI."""
import argparse
from pathlib import Path
import re

from PIL import ImageGrab

import draw
from draw import click, enter, field, move, press, screenshot, wait, xdotool

DRAWER = "Work:Fixtures/"
SW = (326, 715)


def replace(x, y, value):
    click(x, y)
    xdotool("keydown", "Shift_L")
    try:
        press("BackSpace")
        press("Delete")
    finally:
        xdotool("keyup", "Shift_L")
    enter(value)


def wait_for(points, color, label, attempts=40):
    for _ in range(attempts):
        view = ImageGrab.grab(xdisplay=draw.DISPLAY).convert("RGB")
        if all(view.getpixel(point) == color for point in points):
            return
        wait(0.25)
    raise RuntimeError(f"CYCAS did not show {label}")


def request(name, *, drawer=True):
    wait_for(((326, 550), (326, 603), (195, 120)), (255, 255, 255),
             "its file requester")
    if drawer:
        replace(500, 571, DRAWER)
        wait(0.5)
    # Return in the Amiga ASL file gadget confirms the entire requester.
    replace(520, 625, name)
    wait(1.4)


def project():
    click(1051, 106)


def reopen():
    project()
    click(1051, 366)
    request("Pump-Shed.CYC")
    click(703, 815)
    wait(1.1)


def select_all():
    wait(0.65)
    click(1051, 579)
    wait(0.65)
    click(1051, 699)


def origin():
    click(*SW)
    press("Return")


def dxf_choice():
    project()
    wait(0.5)
    for attempt in range(3):
        click(1052, 487)
        try:
            wait_for(((150, 130), (155, 155)), (0, 200, 200), "the DXF format choice", attempts=7)
            return
        except RuntimeError:
            if attempt == 2:
                raise


def dxf_2d():
    dxf_choice()
    click(183, 205)
    wait(0.6)
    select_all()
    request("Pump-Shed-Plan.dxf")


def dxf_model(option, name):
    dxf_choice()
    click(option, 205)
    wait(0.8)
    wait_for(((150, 130), (155, 155)), (0, 200, 200), "the DXF output mode")
    click(328, 205)
    wait(0.8)
    origin()
    request(name)


def dxf_3d():
    dxf_model(313, "Pump-Shed-Model.dxf")


def dxf_flip():
    dxf_model(507, "Pump-Shed-Flip-Y.dxf")


def prefs():
    project()
    click(1051, 579)
    request("Pump-Shed.prefs")


def menu(title_x, item_x, item_y):
    move(title_x, 73)
    xdotool("mousedown", 3)
    try:
        wait(0.25)
        move(item_x, item_y)
        wait(0.25)
    finally:
        xdotool("mouseup", 3)
    wait(0.55)


def eps():
    menu(360, 395, 357)
    select_all()
    request("Pump-Shed-Plan.eps")


def model(ordinate, name):
    menu(360, 405, ordinate)
    wait_for(((150, 130), (155, 155)), (0, 200, 200), "the model output mode")
    click(328, 205)
    wait(0.8)
    origin()
    request(name)


def lwob():
    model(274, "Pump-Shed.lwob")


def rpl():
    model(308, "Pump-Shed.rpl")


def plot():
    menu(360, 399, 142)
    field(286, 276, DRAWER + "Pump-Shed.hpgl", erase=36)
    click(458, 820)
    menu(360, 357, 109)
    click(172, 312)
    origin()
    click(452, 205)
    wait(2)


def part():
    draw.layer(305)
    menu(166, 179, 325)
    select_all()
    request("Pump-Shed-Isometry")
    draw.layer(282)


def symbol():
    draw.layer(305)
    click(1143, 106)
    click(1051, 342)
    select_all()
    click(622, 765)
    press("Return")
    request("Pump-Shed-Isometry.sym")
    draw.layer(282)


def plan_pictures(target):
    project()
    move(1050, 106)
    screenshot(target / "Pump-Shed.CYC.png")
    draw.elevation()
    move(1051, 225)
    screenshot(target / "Pump-Shed-elevation.png")
    click(1098, 319)
    draw.layer(305)
    project()
    move(1050, 106)
    screenshot(target / "Pump-Shed-isometry.png")
    draw.layer(282)


def blank():
    project()
    click(1051, 722)
    wait(0.75)
    pixels = ImageGrab.grab(xdisplay=draw.DISPLAY).convert("RGB")
    if pixels.getpixel((292, 112)) == (0, 200, 200):
        # The unsaved working copy may be cleared. The master and exports are on disk.
        click(185, 263)
    wait(0.75)


def check_part(target):
    blank()
    menu(166, 179, 292)
    request("Pump-Shed-Isometry.part")
    click(1021, 831, button=3)
    project()
    click(703, 815)
    wait(1.5)
    move(1049, 107)
    screenshot(target / "Pump-Shed-Isometry.part.png")


def check_symbol(target):
    blank()
    click(1143, 106)
    click(1051, 319)
    request("Pump-Shed-Isometry.sym")
    click(581, 705)
    press("Return")
    press("Return")
    project()
    click(703, 815)
    wait(1.5)
    move(1049, 107)
    screenshot(target / "Pump-Shed-Isometry.sym.png")


def check_prefs(target):
    blank()
    reopen()
    project()
    click(1051, 555)
    request("Pump-Shed.prefs")
    click(1051, 176)
    click(1051, 532)
    wait(1.2)
    move(698, 281)
    screenshot(target / "Pump-Shed.prefs.png")


CHECKS = {"check-part": check_part, "check-symbol": check_symbol, "check-prefs": check_prefs}


ACTIONS = {
    "reopen": reopen,
    "dxf2d": dxf_2d,
    "dxf3d": dxf_3d,
    "dxfflip": dxf_flip,
    "prefs": prefs,
    "eps": eps,
    "lwob": lwob,
    "rpl": rpl,
    "plot": plot,
    "part": part,
    "symbol": symbol,
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("actions", choices=list(ACTIONS) + list(CHECKS) + ["pictures"], nargs="+")
    parser.add_argument("--pictures", type=Path)
    args = parser.parse_args()
    if not re.fullmatch(r":98[0-9]", draw.DISPLAY):
        parser.error("set DISPLAY to an assigned hidden display :980–:989")
    for name in args.actions:
        if name == "pictures" or name in CHECKS:
            if not args.pictures:
                parser.error(f"{name} requires --pictures DIR")
            args.pictures.mkdir(parents=True, exist_ok=True)
            (plan_pictures if name == "pictures" else CHECKS[name])(args.pictures)
        else:
            print(name, flush=True)
            ACTIONS[name]()


if __name__ == "__main__":
    main()
