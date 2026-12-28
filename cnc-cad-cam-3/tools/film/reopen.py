#!/usr/bin/env python3
"""Reopen each saved paddle file in a clean emulator launch and take its picture."""

import argparse
from pathlib import Path
import subprocess
import time

from record import open_list, launch, layout, pixels, wait_for


def save_view(guest, path):
    time.sleep(0.65)
    guest.screenshot(path)


def close_drawing(guest):
    guest.press("Escape")
    time.sleep(0.55)
    guest.exit_with("mousemove", "--window", guest.window, "83", "438",
                        "sleep", "0.2", "mousedown", "1", "sleep", "0.13", "mouseup", "1")


def verify_source(workshop, take, display, images):
    with launch(workshop, take, display, "draw") as guest:
        layout(guest, "full")
        guest.click(132, 243)
        time.sleep(0.8)
        # A yellow registration box masks part of the pane on first file access.
        if pixels(guest).getpixel((200, 200)) != (18, 18, 18):
            guest.press("Escape")
        time.sleep(0.45)
        # Clear the previous name, if any. Extra Backspaces are harmless.
        guest.xdo("key", "--repeat", "8", "--delay", "65", "BackSpace")
        guest.xdo("type", "--delay", "135", "PADDLE")
        guest.click(30, 310)
        time.sleep(0.6)
        guest.move(413, 345)
        save_view(guest, images / "PADDLE-src.png")
        close_drawing(guest)


def editor_load(guest, filename=None):
    guest.press("F6")
    time.sleep(0.6)
    if filename:
        guest.xdo("key", "--repeat", "16", "--delay", "70", "BackSpace")
        guest.xdo("type", "--delay", "135", filename)
    guest.press("Return")
    layout(guest, "code")


def leave_editor(guest):
    guest.press("Escape")
    time.sleep(0.4)
    guest.press("e")
    layout(guest, "list")


def verify_code(workshop, take, display, images):
    with launch(workshop, take, display, "list") as guest:
        time.sleep(1.6)
        open_list(guest)
        editor_load(guest)
        save_view(guest, images / "PADDLE-cnc.png")
        leave_editor(guest)
        editor_load(guest, "PADDLE.@01")
        save_view(guest, images / "PADDLE-at01.png")
        leave_editor(guest)
        guest.exit_with("key", "Escape")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workshop", type=Path)
    parser.add_argument("take", type=Path)
    parser.add_argument("display", choices=[f":{n}" for n in range(1710, 1720)])
    args = parser.parse_args()
    take = args.take.resolve()
    workshop = args.workshop.resolve()
    images = take / "reopened"
    images.mkdir(exist_ok=True)
    verify_source(workshop, take, args.display, images)
    wait_for(lambda: closed(args.display), 8, "Drawing session did not close")
    verify_code(workshop, take, args.display, images)


def closed(display):
    return subprocess.run(
        ["xdpyinfo", "-display", display],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    ).returncode != 0


if __name__ == "__main__":
    main()
