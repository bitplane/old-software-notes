"""Send mouse and keyboard input to the isolated Amiga screen."""

import os
import re
import subprocess
from time import monotonic, sleep

import numpy as np
from PIL import ImageGrab


class Plans:
    def __init__(self, display):
        if not re.fullmatch(r":(?:135[0-9])", display):
            raise ValueError("Use an assigned X display from :1350 through :1359")
        self.display = display
        self.env = dict(os.environ, DISPLAY=display)

    def xdo(self, *args):
        subprocess.run(["xdotool", *map(str, args)], env=self.env, check=True, timeout=15)

    def screen(self):
        return ImageGrab.grab(xdisplay=self.display).convert("RGB")

    def pointer(self):
        pixels = np.asarray(self.screen())
        red = (pixels == [238, 68, 68]).all(axis=2)
        cream = (pixels == [238, 238, 204]).all(axis=2)
        # The red diagonal has a cream outline above it, unlike the caret.
        ys, xs = np.nonzero(red[3:] & cream[:-3])
        if len(xs):
            return int(xs[0]), int(ys[0] + 3)
        raise RuntimeError("The red Amiga pointer is outside the picture")

    def wait_for_pointer(self):
        deadline = monotonic() + 12
        while True:
            try:
                return self.pointer()
            except RuntimeError:
                if monotonic() >= deadline:
                    raise
                sleep(.14)

    def move(self, x, y, pace=45):
        last = None
        for _ in range(36):
            px, py = self.wait_for_pointer()
            dx, dy = x - px, y - py
            if abs(dx) <= 3 and abs(dy) <= 3:
                return
            steps = max(1, abs(dx) / pace, abs(dy) / pace)
            # Park the X pointer centrally so relative travel never hits the X edge.
            self.xdo("mousemove", 640, 480, "sleep", ".025",
                     "mousemove_relative", "--", round(dx / steps / 1.63),
                     round(dy / steps / 1.68), "sleep", ".055")
            last = px, py
        raise RuntimeError(f"Pointer at {last}, target {(x, y)}")

    def click(self, x, y):
        self.move(x, y)
        self.xdo("mousedown", 1, "sleep", ".115", "mouseup", 1, "sleep", ".17")

    def key(self, keys):
        self.xdo("keydown", keys, "sleep", ".08", "keyup", keys, "sleep", ".11")

    def type(self, value, delay=118):
        # XTEST sends the actual keystrokes to the Amiga, including punctuation.
        self.xdo("type", "--delay", delay, value)
        sleep(.14)

    def clear(self):
        self.key("Shift_L+Delete")
        self.key("Shift_L+BackSpace")

    def menu(self, points, hold=.46):
        self.move(*points[0])
        self.xdo("mousedown", 3)
        try:
            sleep(.25)
            for point in points[1:]:
                self.move(*point)
                sleep(.23)
            sleep(hold)
        finally:
            self.xdo("mouseup", 3)
        sleep(.32)

    def dismiss(self):
        for x in [564, 644, 608, 324, 468]:
            self.click(x, 156)

    def command(self, value, delay=108, hold=.55):
        self.key("Return")
        self.clear()
        self.type(value, delay)
        sleep(hold)
        self.key("Return")
