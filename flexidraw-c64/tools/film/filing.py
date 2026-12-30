"""Flexidraw and VICE disk operations. Attachments are made between shots."""
import subprocess
import time

from pen import click, focus, key, move, shot, type_text, work, xd


def warp(wait):
    key("Alt_L+w")
    time.sleep(wait)
    key("Alt_L+w")


def active_window():
    return subprocess.check_output(["xdotool", "getactivewindow", "getwindowname"],
                                   text=True).strip()


def attach(name):
    disk = work / "disks" / name
    if not disk.is_file():
        raise FileNotFoundError(disk)
    if active_window() != "Attach a disk image":
        key("Alt_L+8", .5)
    try:
        chooser = subprocess.check_output(
            ["xdotool", "search", "--sync", "--onlyvisible", "--name", "^Attach a disk image$"],
            text=True, timeout=12).splitlines()[-1]
    except subprocess.TimeoutExpired as error:
        shot("disk-dialog-not-open")
        raise RuntimeError("VICE's disk chooser did not open") from error
    xd("windowactivate", "--sync", chooser)
    key("ctrl+l", .5)
    key("ctrl+a", .2)
    xd("type", "--delay", 30, str(disk))
    key("Return", 2.5)
    if active_window() == "Attach a disk image":
        click(691, 740, 2.5)
    if not active_window().startswith("VICE (C64SC)"):
        shot("disk-dialog-still-open")
        raise RuntimeError(f"VICE did not attach {disk.name}")
    focus()
    move(185, 620)


def filer():
    key("Shift_L+F7", .75)


def return_to_drawing():
    key("space", .55)
    key("7", .8)


def font(name, slot):
    filer()
    key("3", .5)
    type_text(name)
    key("Return", .5)
    key(str(slot), .4)
    key("Return")
    warp(3.5)
    shot(f"times-slot-{slot}")
    return_to_drawing()


def request_picture(option):
    key(option, .6)
    type_text("berries")
    key("Return", .65)


def light_pen_input():
    for _ in range(3):
        key("Down")
