#!/usr/bin/env python3
"""Draw the pie safe panel through Thinking2D's menus and canvas."""
import argparse
from contextlib import contextmanager
import ctypes as c
import json
import math
import os
from pathlib import Path
import re
import subprocess
import time


class Pointer:
    def __init__(self):
        self.x11 = c.CDLL("libX11.so.6")
        self.xtest = c.CDLL("libXtst.so.6")
        self.x11.XOpenDisplay.argtypes = [c.c_char_p]
        self.x11.XOpenDisplay.restype = c.c_void_p
        self.x11.XFlush.argtypes = [c.c_void_p]
        self.xtest.XTestFakeMotionEvent.argtypes = [
            c.c_void_p, c.c_int, c.c_int, c.c_int, c.c_ulong
        ]
        self.xtest.XTestFakeButtonEvent.argtypes = [
            c.c_void_p, c.c_uint, c.c_int, c.c_ulong
        ]
        self.display = self.x11.XOpenDisplay(None)
        if not self.display:
            raise RuntimeError("Cannot open the hidden display")
        location = subprocess.check_output(["xdotool", "getmouselocation"], text=True)
        self.x, self.y = (int(value) for value in re.findall(r"[xy]:(-?\d+)", location))

    def move(self, x, y, duration):
        steps = max(1, round(duration * 45))
        start = time.monotonic()
        for i in range(1, steps + 1):
            time.sleep(max(0, start + duration * i / steps - time.monotonic()))
            fraction = (1 - math.cos(math.pi * i / steps)) / 2
            px = round(self.x + (x - self.x) * fraction)
            py = round(self.y + (y - self.y) * fraction)
            self.xtest.XTestFakeMotionEvent(self.display, 0, px, py, 0)
            self.x11.XFlush(self.display)
        self.x, self.y = x, y

    def button(self, down):
        self.xtest.XTestFakeButtonEvent(self.display, 1, int(down), 0)
        self.x11.XFlush(self.display)


def xdotool(*args):
    return subprocess.check_output(["xdotool", *args], text=True).strip()


def title():
    return xdotool("getactivewindow", "getwindowname")


def point(x, y):
    return 2 + round(x * 96 / 2540), 90 + round(y * 96 / 2540)


class Take:
    def __init__(self, session, work, plan, rehearse):
        self.session = session
        self.work = work
        self.plan = plan
        self.rehearse = rehearse
        self.pace = .27 if rehearse else 1
        self.pointer = Pointer()
        self.beat_start = time.monotonic()
        self.beat_length = 0
        self.drawing = session / "prefix/drive_c/DRAW/piesafe.2d"
        self.events = []

    def wait(self, seconds):
        time.sleep(seconds * self.pace)

    def event(self, kind, name=""):
        self.events.append({"time": time.monotonic(), "kind": kind, "name": name})
        if kind == "voice":
            print(f"Cue {name}", flush=True)

    def beat(self, cue, length, shot=None):
        self.sync(self.beat_length)
        self.beat_start = time.monotonic()
        self.beat_length = length
        if shot:
            self.event("shot", shot)
        self.event("voice", cue)

    def sync(self, seconds):
        time.sleep(max(0, self.beat_start + seconds * self.pace - time.monotonic()))

    def ready(self):
        subprocess.run([self.plan / "tools/input-ready.sh"], check=True)

    def move(self, x, y, duration=.48):
        self.pointer.move(x, y, max(.08, duration * self.pace))

    def click(self, x, y, duration=.48):
        self.move(x, y, duration)
        self.pointer.button(True)
        time.sleep(.055)
        self.pointer.button(False)
        time.sleep(.13)

    def menu(self, x, item_x, item_y):
        self.click(x, 32)
        self.wait(.25)
        self.click(item_x, item_y)

    def drag(self, start, end, pull=.55, hold=.15, approach=.45):
        self.move(*start, approach)
        self.pointer.button(True)
        time.sleep(.08)
        self.move(*end, pull)
        self.wait(hold)
        self.pointer.button(False)
        time.sleep(.12)

    def pen_width(self, width):
        self.menu(343, 379, 120)
        time.sleep(.29)
        self.ready()
        self.event("shot", "options")
        self.click(485 if width == 3 else 499, 311)
        keys = ["Home", "Right", "Right"] if width == 3 else ["Home"]
        xdotool("key", "--delay", "330", *keys)
        self.wait(1.35 if width == 3 else .52)
        self.click(637, 582)
        self.ready()
        self.event("shot", "full")

    def color(self, name):
        swatches = {"gray": (592, 427), "teal": (540, 358), "black": (462, 427)}
        self.click(653, 76)
        time.sleep(.28)
        self.ready()
        self.event("shot", "palette")
        self.click(*swatches[name])
        self.click(487, 562)
        self.ready()
        self.event("shot", "full")

    def mark(self, x, y, approach=.4, pull=.28):
        self.drag(point(x, y), point(x + 250, y), pull, .06, approach)

    def mark_row(self, centers, interval):
        deadline = time.monotonic()
        for x, y in centers:
            time.sleep(max(0, deadline - time.monotonic()))
            self.mark(x, y)
            deadline += interval * self.pace

    def checkpoint(self, name, always=False):
        if self.rehearse or always:
            subprocess.run(["import", "-window", "root", self.work / f"{name}.png"],
                           check=True)

    def measure_label(self, text):
        self.click(518, 419)
        xdotool("key", "Home", "shift+End")
        xdotool("type", "--delay", "145", text)
        self.wait(.8)
        self.click(655, 437)
        self.ready()
        self.event("shot", "full")

    @contextmanager
    def picker(self):
        self.event("skip")
        yield
        self.event("resume")

    def filename(self):
        time.sleep(.48)
        self.ready()
        self.click(542, 499, .22)
        xdotool("key", "Home", "shift+End")
        xdotool("type", "--clearmodifiers", r"C:\DRAW\piesafe.2d")
        xdotool("key", "Return")
        time.sleep(.55)
        self.ready()

    def prepare(self):
        self.ready()
        if "Tip of the Day" in title():
            self.click(413, 543)
            self.click(676, 543)
            time.sleep(.8)
        if title() == "Thinking2D - Thought1":
            xdotool("mousemove", "390", "10", "click", "--repeat", "2", "1")
            time.sleep(.4)
            self.ready()
            self.click(1089, 106)
            time.sleep(.35)
        self.ready()
        if title() != "Thinking2D - [Thought1]":
            raise RuntimeError(f"Expected a maximized blank drawing, got {title()!r}")
        if self.drawing.exists():
            raise RuntimeError(f"Choose a fresh session without {self.drawing.name}")
        self.move(680, 270)
        self.checkpoint("blank")

    def construct(self):
        self.beat("02.1", 11, "units")
        self.click(343, 32)
        self.move(345, 52, .3)
        self.move(449, 52)
        time.sleep(.42)
        self.move(502, 52, .7)
        self.checkpoint("units-menu", always=True)
        self.sync(8)
        self.click(505, 52)
        self.checkpoint("high-metric")

        self.beat("02.2", 12, "full")
        self.click(203, 52)
        self.sync(2.5)
        self.move(370, 250)
        self.move(390, 250, .75)
        self.event("shot", "snap")
        self.wait(1.7)
        self.move(399, 250, 1.35)
        self.wait(1.5)
        self.event("shot", "full")
        self.click(97, 32)
        self.checkpoint("view-menu")
        self.click(119, 120)
        self.checkpoint("medium-grid")

        self.beat("03.1", 9)
        self.pen_width(3)

        self.beat("03.2", 7.5)
        self.click(70, 76)
        self.sync(1.6)
        self.move(*point(7250, 1500), .95)
        self.pointer.button(True)
        time.sleep(.11)
        self.move(*point(18000, 14250), 3.7)
        self.event("shot", "status")
        self.move(*point(20750, 16500), 1.65)

        self.beat("03.3", 9)
        self.sync(3.9)
        self.checkpoint("outline-readout")
        self.pointer.button(False)
        self.event("shot", "full")

        self.beat("04.1", 10)
        self.pen_width(1)
        self.click(226, 76)
        self.sync(5.9)
        self.mark(8250, 2500, approach=1.25, pull=.95)

        self.beat("04.2", 7.5)
        self.mark_row([(19750, 2500), (8250, 9000), (19750, 9000),
                       (8250, 15500), (19750, 15500)], 1.28)
        self.checkpoint("nails")

        self.beat("04.3", 7)
        self.move(314, 676, 1)
        self.event("shot", "nail")
        self.move(276, 676, 1.5)
        self.sync(5.3)
        self.move(405, 642, 1)

        self.beat("05.1", 9, "full")
        self.color("gray")
        self.menu(284, 268, 69)
        self.menu(172, 222, 120)

        self.beat("05.2", 10)
        for x, y in [(14000, 4000), (19000, 9000), (14000, 14000), (9000, 9000),
                     (14000, 4000)]:
            self.click(*point(x, y), 1.23)
            self.wait(.42)

        self.beat("06.1", 8)
        self.click(226, 76)
        self.move(*point(14000, 9000), 1.25)
        self.beat("06.2", 9)
        self.drag(point(14000, 9000), point(16500, 9000), 2.35, .9)
        self.checkpoint("guides")

        self.beat("07.1", 10)
        self.color("teal")
        self.menu(222, 247, 52)
        self.menu(284, 277, 52)
        self.click(249, 76)
        self.sync(6.5)
        self.mark(14000, 9000, approach=1, pull=.65)

        self.beat("07.2", 13)
        self.event("shot", "pattern")
        self.mark_row([(14000, 6500), (15500, 7000), (16000, 7500), (16500, 9000),
                       (16000, 10500), (15500, 11000), (14000, 11500), (12500, 11000),
                       (12000, 10500), (11500, 9000), (12000, 7500), (12500, 7000)], 1.02)
        self.checkpoint("ring")

        self.beat("07.3", 5)
        self.move(*point(14000, 9000), 1.2)
        self.wait(.9)
        self.move(675, 587, 1.15)

        self.beat("08.1", 10, "pattern")
        self.mark_row([(14000 + i * 1000, 4000 + i * 1000) for i in range(5)], 1.68)
        self.beat("08.2", 19)
        self.mark_row([(19000 - i * 1000, 9000 + i * 1000) for i in range(5)], 1.2)
        self.mark_row([(14000 - i * 1000, 14000 - i * 1000) for i in range(5)], 1.2)
        self.mark_row([(9000 + i * 1000, 9000 - i * 1000) for i in range(5)], 1.2)
        self.beat("08.3", 6, "full")
        self.move(774, 430, 1.15)
        self.move(774, 642, 1.45)

        self.beat("09.1", 8)
        self.click(295, 52)
        self.move(921, 698, 1.1)
        self.sync(6)
        self.click(295, 52, .9)

        self.beat("09.2", 12)
        self.color("gray")
        self.click(18, 76)
        for start, end in [((7250, 16750), (7250, 18000)),
                           ((20750, 16750), (20750, 18000)),
                           ((21000, 1500), (22750, 1500)),
                           ((21000, 16500), (22750, 16500))]:
            self.drag(point(*start), point(*end), pull=.65, approach=1)
            self.wait(.3)

        self.beat("09.3", 9)
        self.color("black")
        self.click(751, 76)
        self.move(*point(7250, 17750), 1.15)
        self.sync(5.8)
        self.drag(point(7250, 17750), point(20750, 17750), 2.45, .25)
        time.sleep(.29)
        self.ready()
        self.checkpoint("width-dialog")

        self.beat("10.1", 9, "measure")
        self.move(515, 419, .85)
        self.beat("10.2", 8)
        self.measure_label("270 mm")
        self.event("shot", "width")
        self.move(814, 743, .85)

        self.beat("10.3", 15, "full")
        self.drag(point(22500, 1500), point(22500, 16500), 2.15, .2, 1.25)
        time.sleep(.29)
        self.ready()
        self.event("shot", "measure")
        self.checkpoint("height-dialog")
        self.wait(1.25)
        self.measure_label("300 mm")
        self.move(892, 554)
        self.event("shot", "height")
        self.sync(12)
        self.event("shot", "full")
        self.click(295, 52)
        self.move(920, 650)
        self.checkpoint("completed")

    def history(self):
        self.beat("11.1", 16)
        self.move(64, 52, .95)
        self.wait(.4)
        with self.picker():
            self.click(64, 52, .08)
            self.checkpoint("save-picker")
            self.filename()
            if not self.drawing.is_file():
                self.checkpoint("save-error", always=True)
                raise RuntimeError("Thinking2D did not save piesafe.2d")
        self.menu(31, 50, 86)
        self.move(41, 52)
        self.wait(.4)
        with self.picker():
            self.click(41, 52, .08)
            self.checkpoint("open-picker")
            self.filename()
            if title() == "Thinking2D - piesafe.2d":
                # When the file is floating, its title is lower than Thought1's.
                self.checkpoint("floating")
                xdotool("mousemove", "425", "135", "click", "--repeat", "2", "1")
                time.sleep(.34)
                self.ready()
            if title() != "Thinking2D - [piesafe.2d]":
                self.checkpoint("open-error", always=True)
                raise RuntimeError(f"Could not maximize the reopened file: {title()!r}")
        self.click(295, 52)
        self.checkpoint("reopened-first")
        self.move(503, 76, 1.1)

        self.beat("11.2", 11)
        self.click(503, 76)
        self.wait(2.35)
        for _ in range(6):
            self.click(503, 76, .08)
            self.wait(.72)
        self.checkpoint("reopened-seven")

        self.beat("12.1", 6)
        self.click(525, 76)
        self.wait(.45)
        self.move(922, 133, .72)
        self.checkpoint("piesafe-reopened", always=True)
        self.event("clean")
        self.wait(2)
        self.move(443, 52, 1.05)
        self.wait(.4)

        self.beat("12.2", 14)
        self.click(443, 52, .08)
        self.move(920, 133, .85)
        time.sleep(13.4)
        self.checkpoint("after-play")
        self.event("end")

    def run(self):
        self.prepare()
        self.construct()
        self.history()
        self.write_events()

    def write_events(self):
        (self.work / "events.json").write_text(json.dumps(self.events, indent=2) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("display")
    parser.add_argument("session", type=Path)
    parser.add_argument("work", type=Path)
    parser.add_argument("plan", type=Path)
    parser.add_argument("--rehearse", action="store_true")
    args = parser.parse_args()
    args.work.mkdir(parents=True, exist_ok=True)
    os.environ["DISPLAY"] = args.display
    os.environ["XAUTHORITY"] = str(args.session / "xauth")
    Take(args.session, args.work, args.plan, args.rehearse).run()


if __name__ == "__main__":
    main()
