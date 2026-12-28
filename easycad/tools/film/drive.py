#!/usr/bin/env python3
"""Drive the mouse and keyboard in the 640-by-480 EasyCAD guest."""
import ctypes
import os
from pathlib import Path
import subprocess
import sys
import time

import numpy as np
from PIL import ImageGrab

HERE = Path(__file__).resolve().parent
SIZE = (640, 480)

# Windows 3.1's arrow. Use only opaque pixels for tracking on any background.
ARROW = [
    "X",
    "XoX",
    "XooX",
    "XoooX",
    "XooooX",
    "XoooooX",
    "XooooooX",
    "XoooooooX",
    "XooooooooX",
    "XoooooooooX",
    "XooooooXXXXX",
    "XoooXooX",
    "XooXXooX",
]


class Guest:
    def __init__(self):
        os.environ["DISPLAY"] = ":" + os.environ["EC_DISPLAY"]
        os.environ["XAUTHORITY"] = str(HERE / "xauthority")
        self.x11 = ctypes.CDLL("libX11.so.6")
        self.test = ctypes.CDLL("libXtst.so.6")
        self.x11.XOpenDisplay.argtypes = [ctypes.c_char_p]
        self.x11.XOpenDisplay.restype = ctypes.c_void_p
        self.x11.XFlush.argtypes = [ctypes.c_void_p]
        self.test.XTestFakeRelativeMotionEvent.argtypes = [
            ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_ulong
        ]
        self.display = self.x11.XOpenDisplay(None)
        if not self.display:
            raise RuntimeError("Could not open the hidden display")
        self.position = (320, 240)

    def desk(self, *args):
        return subprocess.check_output(["xdotool", *map(str, args)], text=True).strip()

    def key(self, *keys):
        self.desk("key", "--clearmodifiers", *keys)
        time.sleep(.16)

    def entry(self, *tokens):
        for token in tokens:
            if token:
                self.desk("type", "--clearmodifiers", "--delay", "85", "--", token)
            self.key("Return")

    def replace(self, value, tab=False):
        self.key("Home", "Shift+End")
        self.desk("type", "--clearmodifiers", "--delay", "60", "--", value)
        if tab:
            self.key("Tab")

    def frame(self):
        return ImageGrab.grab(xdisplay=os.environ["DISPLAY"]).convert("RGB")

    def arrow(self):
        pixels = np.asarray(self.frame())
        white = np.all(pixels == 255, axis=2)
        black = np.all(pixels == 0, axis=2)
        w, h = SIZE[0] - 12, SIZE[1] - len(ARROW)
        match = np.ones((h, w), dtype=bool)
        for dy, row in enumerate(ARROW):
            for dx, mark in enumerate(row):
                mask = white if mark == "o" else black
                match &= mask[dy:dy+h, dx:dx+w]
        ys, xs = match.nonzero()
        if len(xs) == 1:
            return int(xs[0]), int(ys[0])
        if len(xs):
            x, y = self.position
            i = np.argmin((xs-x)**2 + (ys-y)**2)
            return int(xs[i]), int(ys[i])
        return None

    def pickbox(self):
        pixels = np.asarray(self.frame())
        white = np.all(pixels == 255, axis=2)
        # Entity selection uses a nine-pixel square. Some edges can cross linework.
        white = white[40:451, 22:616]
        h, w = white.shape[0] - 8, white.shape[1] - 8
        score = np.zeros((h, w), dtype=np.uint8)
        for offset in range(9):
            score += white[:h, offset:offset+w]
            score += white[8:8+h, offset:offset+w]
        for offset in range(1, 8):
            score += white[offset:offset+h, :w]
            score += white[offset:offset+h, 8:8+w]
        y, x = np.unravel_index(score.argmax(), score.shape)
        return (int(x) + 26, int(y) + 44) if score[y, x] >= 27 else None

    def relative(self, dx, dy):
        steps = max(1, (max(abs(dx), abs(dy)) + 5) // 6)
        last_x, last_y = 0, 0
        for i in range(1, steps + 1):
            x, y = round(dx * i / steps), round(dy * i / steps)
            self.test.XTestFakeRelativeMotionEvent(
                self.display, x - last_x, y - last_y, 0
            )
            self.x11.XFlush(self.display)
            last_x, last_y = x, y
            time.sleep(.024)
        time.sleep(.075)

    def move(self, x, y, tolerance=2, pick=False):
        locate = self.pickbox if pick else self.arrow
        for _ in range(8):
            seen = locate()
            if seen is None:
                raise RuntimeError(f"Guest pointer missing on the way to {(x, y)}")
            self.position = seen
            dx, dy = x-seen[0], y-seen[1]
            if max(abs(dx), abs(dy)) <= tolerance:
                return
            self.relative(round(dx/2) or dx, round(dy/2) or dy)
        raise RuntimeError(f"Guest pointer at {locate()}, aiming for {(x, y)}")

    def click(self, x=None, y=None, button=1, pick=False):
        if x is not None:
            self.move(x, y, pick=pick)
        self.desk("click", button)
        time.sleep(.23)

    def grab(self):
        window = self.desk("search", "--onlyvisible", "--class", "dosbox").splitlines()[0]
        self.desk("windowmove", "--sync", window, 0, 0, "windowfocus", "--sync", window)
        title = self.desk("getwindowname", window)
        if "release" not in title.lower():
            self.desk("mousemove", 320, 240, "click", 1)
            time.sleep(.4)


if __name__ == "__main__":
    guest = Guest()
    action, *args = sys.argv[1:]
    if action in {"click", "move", "relative"}:
        getattr(guest, action)(*map(int, args))
    elif action == "shot":
        guest.frame().save(args[0])
    elif action in {"entry", "key", "grab"}:
        getattr(guest, action)(*args)
    elif action == "arrow":
        print(guest.arrow())
    else:
        sys.exit("Use click, move, relative, shot, entry, key, grab or arrow.")
