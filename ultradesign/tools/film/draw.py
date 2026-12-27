#!/usr/bin/env python3
"""Drive the real UltraDesign window on an assigned Xvfb display."""
import argparse
import math
import os
from pathlib import Path
import re
import subprocess
import time


def command(*args, **kw):
    return subprocess.run(args, check=True, **kw)


class Amiga:
    def __init__(self, display):
        if not re.fullmatch(r":\d{3,}", display):
            raise ValueError("Use an assigned hidden X display")
        os.environ["DISPLAY"] = display
        windows = self.x("search", "--onlyvisible", "--class", "fs-uae",
                         capture_output=True).stdout.decode().split()
        if len(windows) != 1:
            raise ValueError("Expected one FS-UAE window")
        window = windows[0]
        geometry = dict(line.split("=", 1) for line in
                        self.x("getwindowgeometry", "--shell", window,
                               capture_output=True).stdout.decode().splitlines())
        if (geometry["WIDTH"], geometry["HEIGHT"]) != ("960", "720"):
            raise ValueError("Expected a 960 by 720 FS-UAE window")
        self.x0, self.y0 = int(geometry["X"]), int(geometry["Y"])
        self.x("windowfocus", window)
        location = dict(line.split("=", 1) for line in
                        self.x("getmouselocation", "--shell",
                               capture_output=True).stdout.decode().splitlines())
        self.cursor = (int(location["X"]) - self.x0,
                       int(location["Y"]) - self.y0)

    @staticmethod
    def x(*args, **kw):
        return command("xdotool", *map(str, args), **kw)

    def move(self, x, y, seconds=None):
        start_x, start_y = self.cursor
        if seconds is None:
            seconds = min(1.0, 0.24 + math.hypot(x - start_x, y - start_y) / 850)
        steps = max(1, round(seconds * 33))
        begin = time.monotonic()
        for i in range(1, steps + 1):
            f = i / steps
            s = f * f * (3 - 2 * f)
            px = round(start_x + (x - start_x) * s) + self.x0
            py = round(start_y + (y - start_y) * s) + self.y0
            self.x("mousemove", px, py)
            time.sleep(max(0, begin + i * seconds / steps - time.monotonic()))
        self.cursor = (x, y)
        time.sleep(0.19)

    def button(self, button=1):
        self.x("mousedown", button)
        time.sleep(0.16)
        self.x("mouseup", button)
        time.sleep(0.28)

    def click(self, x, y, button=1):
        self.move(x, y)
        self.button(button)

    def menu(self, heading, x, y, hover=0.75):
        self.move(heading, 25)
        self.x("mousedown", 3)
        time.sleep(0.28)
        self.move(heading, y, 0.36)
        self.move(x, y, 0.30)
        time.sleep(hover)
        self.x("mouseup", 3)
        time.sleep(0.35)

    def draw(self, y, hover=0.75):
        self.menu(286, 335, y, hover)

    def type(self, value, delay=95):
        self.x("type", "--clearmodifiers", "--delay", delay, value)

    def key(self, *keys):
        self.x("key", "--clearmodifiers", "--delay", 105, *keys)

    def wait_requester(self, present=True):
        # Save and Load share the same grey file requester.
        location = f"1x1+{self.x0 + 800}+{self.y0 + 235}"
        deadline = time.monotonic() + 8
        while time.monotonic() < deadline:
            color = command("import", "-window", "root", "-crop", location,
                            "-depth", "8", "rgb:-", capture_output=True).stdout
            if (color == bytes((119, 119, 119))) == present:
                return
            time.sleep(0.22)
        raise RuntimeError("File requester did not " + ("open" if present else "close"))

    def screenshot(self, path):
        command("import", "-window", "root",
                "-crop", f"960x720+{self.x0}+{self.y0}", str(path))


OUTLINE = [(183, 410), (700, 410), (700, 393), (773, 393), (800, 375),
           (800, 348), (773, 329), (700, 329), (700, 313), (183, 313),
           (183, 410)]
CENTERS = [(276, 362), (408, 362), (541, 362)]
RADII = [(286, 353), (428, 347), (571, 341)]


def run(guest, cue, shot, name):
    def click(t, point):
        cue(t, guest.click, *point)

    def move(t, point):
        cue(t, guest.move, *point)

    def draw(t, y):
        cue(t, guest.draw, y)

    def key(t, *keys):
        cue(t, guest.key, *keys)

    def type_text(t, value, delay=95):
        cue(t, guest.type, value, delay)

    # The blank sheet is already at Zoom Full before the camera rolls.
    cue(2.8, guest.menu, 570, 605, 38, 1.0)
    move(6.3, (440, 272))
    move(8.4, (735, 272))
    move(11.0, (735, 351))
    shot("01-margins")
    click(14.4, (590, 465))
    move(16.2, OUTLINE[0])
    draw(20.0, 51)
    click(24.0, OUTLINE[0])
    move(25.5, OUTLINE[1])
    click(29.1, OUTLINE[1])
    move(33.4, OUTLINE[2])
    click(36.4, OUTLINE[2])
    click(40.0, OUTLINE[3])
    move(44.0, OUTLINE[4])
    click(46.2, OUTLINE[4])
    click(48.5, OUTLINE[5])
    click(51.4, OUTLINE[6])
    click(54.3, OUTLINE[7])
    click(56.8, OUTLINE[8])
    move(60.9, OUTLINE[9])
    click(63.3, OUTLINE[9])
    click(66.7, OUTLINE[10])
    cue(70.1, guest.click, 250, 475, 3)
    move(73.7, (77, 380))
    shot("02-outline")

    draw(77.0, 65)
    click(82.8, CENTERS[0])
    move(88.0, RADII[0])
    shot("03-radii")
    click(96.0, RADII[0])
    move(100.0, (76, 454))
    click(103.6, (76, 454))
    shot("04-first-hole")
    click(111.0, CENTERS[1])
    move(116.0, RADII[1])
    click(119.0, RADII[1])
    click(123.3, (76, 454))
    click(130.0, CENTERS[2])
    move(134.0, RADII[2])
    click(137.0, RADII[2])
    click(141.3, (76, 454))
    move(146.0, CENTERS[0])
    move(148.2, CENTERS[1])
    move(150.2, CENTERS[2])
    shot("05-three-holes")

    draw(155.0, 91)
    click(159.1, CENTERS[0])
    click(161.7, CENTERS[1])
    move(165.7, (342, 275))
    shot("06-dim-preview")
    click(171.6, (342, 275))
    click(176.6, (76, 488))
    click(181.0, CENTERS[1])
    click(183.6, CENTERS[2])
    click(188.3, (475, 275))
    click(193.0, (76, 488))
    move(197.0, (76, 435))
    shot("07-dimensioned")

    draw(202.0, 78)
    click(206.3, (76, 256))
    type_text(211.0, "SEED METERING SLIDE", 125)
    key(215.2, "Return")
    click(219.4, (492, 240))
    click(224.7, (76, 516))

    for t, label, position in [
        (229.0, "DIA 6", (276, 441)),
        (239.0, "DIA 12", (408, 441)),
        (248.0, "DIA 18", (541, 441)),
        (257.0, "ALL IN MM", (719, 441)),
    ]:
        click(t, (76, 256))
        cue(t + 1.2, guest.x, "key", "--repeat", 22, "--delay", 45, "BackSpace")
        type_text(t + 2.7, label)
        key(t + 4.3, "Return")
        click(t + 5.1, position)
        click(t + 7.15, (76, 516))

    draw(267.0, 51)
    shot("08-finished")
    move(269.2, (900, 190))
    key(270.6, "r")

    cue(282.0, guest.menu, 99, 100, 51, 1.0)
    guest.wait_requester()
    shot("09-save-requester")
    click(286.2, (300, 458))
    type_text(287.6, name)
    key(290.0, "Return")
    click(292.0, (332, 479))
    guest.wait_requester(False)
    shot("10-saved")
    cue(300.0, guest.menu, 99, 87, 38, 0.95)
    guest.wait_requester()
    shot("11-load-requester")
    # In a dedicated Test: drawer the UVW is the first visible draw file.
    click(305.2, (290, 301))
    click(308.5, (332, 479))
    guest.wait_requester(False)
    cue(314.2, guest.move, 76, 84)
    shot("12-reopened")

    # Cold open. This is a live pass over the just-reopened take.
    move(321.5, (230, 361))
    move(324.6, (276, 362))
    move(327.9, (408, 362))
    move(331.0, (541, 362))
    move(334.3, (790, 358))
    move(337.8, (76, 83))
    cue(340.0, time.sleep, 0)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("display")
    p.add_argument("work", type=Path)
    p.add_argument("mode", choices=("rehearse", "record"))
    p.add_argument("--name", default="metering-slide")
    args = p.parse_args()
    args.work.mkdir(parents=True, exist_ok=True)
    guest = Amiga(args.display)
    guest.move(269, 360)
    guest.key("f")
    time.sleep(1.25)

    capture = None
    start = time.monotonic()
    if args.mode == "record":
        width, height = 960, 720
        x, y = guest.x0, guest.y0
        capture = subprocess.Popen([
            "ffmpeg", "-hide_banner", "-loglevel", "warning", "-n",
            "-f", "x11grab", "-framerate", "30", "-video_size", f"{width}x{height}",
            "-draw_mouse", "0", "-i", f"{args.display}+{x},{y}", "-an",
            "-c:v", "libx264rgb", "-preset", "ultrafast", "-crf", "0",
            "-threads", "3", str(args.work / "take.mkv"),
        ], stdin=subprocess.PIPE, text=True)
        # The visual timeline uses the start of the capture process.
        time.sleep(1.2)

    def cue(t, action, *parameters):
        if capture:
            delay = start + t - time.monotonic()
            if delay < -0.35:
                print(f"Cue {t:.1f} ran {-delay:.2f}s late", flush=True)
            time.sleep(max(0, delay))
            if capture.poll() is not None:
                raise RuntimeError("Screen recorder stopped")
        action(*parameters)

    def shot(name):
        if args.mode == "rehearse":
            time.sleep(1.05)
            guest.screenshot(args.work / f"{name}.png")
        print(name, flush=True)

    try:
        run(guest, cue, shot, args.name)
    finally:
        if capture:
            if capture.poll() is None:
                capture.communicate("q\n", timeout=15)
            if capture.returncode:
                raise RuntimeError(f"Screen recorder exited {capture.returncode}")


if __name__ == "__main__":
    main()
