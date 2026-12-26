#!/usr/bin/env python3
"""Drive the live CAD window using the visible Amiga pointer as feedback."""
import argparse
from pathlib import Path
import os
import subprocess
import time
import wave

import numpy as np
from PIL import ImageGrab

CLIENT = (160, 90, 1120, 810)
CROSSHAIR = (263, 102, [])
SMALL = (764, 59, [(724, 59), (680, 59), (680, 147)])
LARGE = (764, 59, [(724, 59), (680, 59), (680, 125)])
ALL_LEVELS = (263, 188, [])
STOP = (76, 97)


class CAD:
    def __init__(self, shots, voice=None, events=None):
        self.shots = shots
        self.voice = voice
        self.events = events
        self.shots.mkdir(parents=True, exist_ok=True)
        display = os.environ.get("DISPLAY")
        if display not in {f":{number}" for number in range(960, 970)}:
            raise ValueError("Use an assigned hidden display from :960 through :969.")

    def x(self, *args):
        subprocess.run(["xdotool", *map(str, args)], check=True)

    def grab(self):
        return ImageGrab.grab(bbox=CLIENT)

    def screenshot(self, name):
        self.grab().save(self.shots / f"{name}.png")

    def pointer(self):
        frame = np.asarray(self.grab())
        red = (frame[:, :, 0] == 238) & (frame[:, :, 1] == 68) & (frame[:, :, 2] == 68)
        rows, cols = np.nonzero(red)
        if not 30 < len(rows) < 350:
            raise RuntimeError(f"Amiga pointer not found in client ({len(rows)} red pixels)")
        return int(cols.min()), int(rows.min())

    def move(self, tx, ty, tolerance=2):
        x, y = self.pointer()
        for _ in range(24):
            dx, dy = tx - x, ty - y
            distance = max(abs(dx), abs(dy))
            if distance <= tolerance:
                return
            factor = min(.75, 55 / distance)
            self.x("mousemove_relative", "--", round(dx * factor), round(dy * factor))
            time.sleep(.18)
            x, y = self.pointer()
        raise RuntimeError(f"Pointer stalled at {(x, y)} moving to {(tx, ty)}")

    def point(self, x, y):
        # Give the drafting window one distinct final motion event. Small
        # pointer nudges can leave its crosshair at the prior coordinate.
        self.move(x - 21, y - 16)
        old_x, old_y = self.pointer()
        self.x("mousemove_relative", "--", round((x - old_x) * .75), round((y - old_y) * .75))
        time.sleep(.35)

    def click(self, x, y, tolerance=2):
        self.move(x, y, tolerance=tolerance)
        self.tap()

    def tap(self):
        self.x("mousedown", 1, "sleep", .10, "mouseup", 1)
        time.sleep(.16)

    def menu(self, x, y, path):
        self.move(x, 30)
        self.x("mousedown", 3)
        time.sleep(.24)
        try:
            self.move(x, y)
            time.sleep(.23)
            for point in path:
                self.move(*point)
                time.sleep(.26)
        finally:
            self.x("mouseup", 3)
        time.sleep(.36)

    def drag(self, y1, y2):
        self.move(480, y1)
        self.x("mousedown", 1)
        time.sleep(.15)
        try:
            self.move(480, y2)
        finally:
            self.x("mouseup", 1)
        time.sleep(.24)

    def activate(self):
        self.click(148, 133)

    def key(self, keys):
        self.x("key", "--delay", 115, keys)
        time.sleep(.17)

    def field(self, text, point=None):
        if point:
            self.click(*point)
        self.key("ctrl+x")
        self.x("type", "--delay", 105, text)
        self.key("Return")

    def file_fields(self):
        self.field("Test:", (468, 445))
        self.field("FarmFinal", (462, 476))
        self.click(656, 447)

    def at(self, seconds):
        if self.voice:
            time.sleep(max(0, self.started + seconds - time.monotonic()))

    def mark(self, name):
        if self.voice:
            line = f"{name} {time.time():.6f}"
            print(line, flush=True)
            if self.events:
                print(line, file=self.events, flush=True)

    def cue(self, name, actions):
        if self.voice:
            with wave.open(str(self.voice / f"{name}.wav")) as clip:
                duration = clip.getnframes() / clip.getframerate()
            self.started = time.monotonic()
            self.mark(name)
        actions()
        if self.voice:
            self.at(duration + 1.8)
            self.mark(f"{name}-end")
        else:
            self.screenshot(name)

    def compose(self, first, last):
        scenes = [
            ("01a", self.intro),
            ("01b", self.menu_demo),
            ("02a", self.setup_view),
            ("02b", self.first_corner),
            ("02c", self.last_corner),
            ("03a", self.window_menu),
            ("03b", self.window_picks),
            ("04a", self.door_menu),
            ("04b", self.door_picks),
            ("05a", self.settings),
            ("05b", self.ridge),
            ("05c", self.eaves),
            ("06a-save", self.save),
            ("06a-open", self.reopen),
            ("06b", self.elevations),
            ("07a", self.item_estimate),
            ("07b", self.quantities),
            ("07c", self.total_estimate),
            ("08", self.close),
        ]
        names = [name for name, _ in scenes]
        for name, action in scenes[names.index(first):names.index(last) + 1]:
            self.cue(name, action)

    def intro(self):
        self.move(300, 230)

    def menu_demo(self):
        self.at(3.8)
        self.move(260, 30)
        self.x("mousedown", 3)
        self.at(5.8)
        self.move(610, 30)
        self.at(7.6)
        self.move(609, 59)
        self.at(8.6)
        self.move(609, 30)
        self.x("mouseup", 3)

    def setup_view(self):
        self.menu(*CROSSHAIR)
        self.at(3.2)
        self.menu(*SMALL)
        self.at(8)
        self.move(139, 117)
        self.move(102, 212)

    def first_corner(self):
        self.at(.5)
        self.menu(608, 59, [])
        self.at(3.2)
        self.point(221, 158)
        time.sleep(.3)
        self.screenshot("wall-origin")
        self.at(7.7)
        self.tap()

    def last_corner(self):
        self.at(.6)
        self.point(701, 438)
        time.sleep(.35)
        self.screenshot("wall-size")
        self.at(8.8)
        self.tap()

    def window_menu(self):
        self.at(.3)
        self.move(460, 436)
        self.at(4.5)
        self.menu(608, 209, [(648, 209), (470, 209), (470, 316)])

    def window_picks(self):
        self.at(.3)
        self.point(395, 438)
        self.at(3.7)
        self.tap()
        self.at(5.5)
        self.click(472, 491)
        self.at(12.4)
        self.click(*STOP)

    def door_menu(self):
        self.at(.3)
        self.move(704, 300)
        self.at(2.5)
        self.menu(608, 252, [(642, 252), (454, 252), (454, 123)])
        self.at(6.3)
        self.point(707, 263)
        self.tap()

    def door_picks(self):
        self.at(.6)
        self.click(648, 307)
        self.at(4.4)
        self.click(674, 280)
        self.at(8.4)
        self.click(*STOP)

    def settings(self):
        self.menu(185, 128, [])
        self.move(450, 296)
        for _ in range(10):
            self.tap()
        self.move(376, 337)
        for _ in range(2):
            self.tap()
        self.screenshot("height")
        self.at(6.3)
        self.click(266, 312)
        self.at(8.2)
        self.menu(185, 171, [])
        self.click(376, 296)
        self.screenshot("pitch")
        self.at(12.3)
        self.click(266, 312)

    def ridge(self):
        self.menu(552, 171, [(574, 171), (722, 171)])
        self.at(3.4)
        self.point(202, 297)
        self.tap()
        self.at(6.2)
        self.point(721, 297)
        self.at(9.1)
        self.tap()

    def eaves(self):
        self.at(.4)
        self.point(277, 302)
        time.sleep(.3)
        self.screenshot("roof-width")
        self.at(6.1)
        self.tap()
        self.at(7.3)
        self.click(*STOP)
        self.at(8.1)
        self.menu(*ALL_LEVELS)

    def save(self):
        self.menu(96, 171, [])
        self.at(2.3)
        self.file_fields()
        self.move(760, 480)

    def prepare_reopen(self):
        self.menu(*CROSSHAIR)
        self.menu(*SMALL)

    def reopen(self):
        self.at(3.1)
        self.menu(96, 86, [])
        self.file_fields()
        self.menu(*ALL_LEVELS)
        self.move(758, 480)
        self.screenshot("reopened")

    def elevations(self):
        self.menu(*LARGE)
        self.at(3.8)
        self.click(844, 245)
        self.at(6.6)
        self.click(853, 360)
        self.drag(537, 205)
        self.screenshot("front")
        self.mark("front-in")
        self.at(11.5)
        self.mark("front-out")
        self.drag(205, 537)
        self.click(853, 416)
        self.drag(537, 216)
        self.screenshot("left")
        self.mark("left-in")

    def item_estimate(self):
        self.drag(216, 537)
        self.click(872, 245)
        self.activate()
        self.menu(*SMALL)
        self.at(4.9)
        self.menu(686, 82, [])
        time.sleep(.9)
        self.at(8.0)
        self.point(222, 296)
        self.screenshot("cost-pick")
        self.tap()
        time.sleep(1.3)
        self.at(11.9)
        self.drag(537, 169)
        self.mark("item-in")

    def quantities(self):
        self.move(772, 193)
        self.screenshot("item-cost")

    def total_estimate(self):
        self.drag(169, 537)
        self.activate()
        self.menu(686, 59, [])
        self.at(4.3)
        self.drag(537, 185)
        self.move(760, 205)
        self.screenshot("total-cost")
        self.mark("summary-in")

    def close(self):
        self.drag(185, 537)
        self.activate()
        self.move(755, 473)
        self.screenshot("closing-plan")


    def execute_workbench(self, command):
        self.click(285, 350)
        self.menu(110, 84, [])
        self.field(command)

    def export(self, projects):
        # Outside the take, recover the printer report and run the disk's
        # ScreenSave utility against the clean overhead screen.
        self.activate()
        self.menu(686, 166, [])
        time.sleep(1.4)
        self.point(222, 296)
        self.tap()
        time.sleep(2.5)
        self.key("Super_L+n")
        self.screenshot("workbench-after-print")
        self.execute_workbench("Copy RAM:item.file TO Test:FarmFinal-wall.txt")
        time.sleep(1.5)
        (projects / "TakeIFF").write_text(
            "Run >NIL: CadEaseLib:screensave <Test:iff-input >Test:iff-log\n"
            "Wait 2 SEC\nRX Test:show-top.rexx\n"
        )
        (projects / "iff-input").write_text("Test:FarmFinal.iff\n\n\n")
        (projects / "show-top.rexx").write_text(
            "/* Show the clean overhead screen. */\naddress 'hbc2'\n'SEETOP'\n'VIEWBACK'\n"
        )
        self.execute_workbench("Execute Test:TakeIFF")
        for _ in range(25):
            time.sleep(1)
            log = projects / "iff-log"
            if log.exists() and "Icon saved" in log.read_text(errors="replace"):
                self.screenshot("clean-overhead")
                break
        for name in ("FarmFinal-wall.txt", "FarmFinal.iff", "FarmFinal.iff.info"):
            if not (projects / name).is_file():
                print(f"Export requires verification: {name}", flush=True)



if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("first")
    parser.add_argument("last")
    parser.add_argument("--shots", type=Path, required=True)
    parser.add_argument("--voice", type=Path)
    args = parser.parse_args()
    CAD(args.shots, args.voice).compose(args.first, args.last)
