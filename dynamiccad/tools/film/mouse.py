"""Relative Amiga mouse and keyboard input on an assigned hidden display."""
from math import ceil
from pathlib import Path
import os
import re
import subprocess

from PIL import ImageGrab


class Controls:
    def __init__(self, work, display):
        if not re.fullmatch(r":123[0-9]", display):
            raise ValueError("Use an assigned hidden display from :1230 to :1239.")
        self.display = display
        self.xte = Path(work) / "bin/xte"
        self.env = {**os.environ, "DISPLAY": display}
        subprocess.run(["xdpyinfo"], env=self.env, check=True,
                       stdout=subprocess.DEVNULL, timeout=2)
        self.x = self.y = 0

    def send(self, commands):
        subprocess.run([self.xte], env=self.env, check=True, timeout=20,
                       input="\n".join(commands) + "\n", text=True)

    def home(self):
        # Move to the top-left limit to reestablish the relative origin.
        self.send(["mousermove -75 -75", "usleep 44000"] * 11)
        self.x = self.y = 0

    def move(self, dx, dy, seconds=None):
        distance = max(abs(dx), abs(dy))
        if not distance:
            return
        if seconds is None:
            seconds = min(1.5, .28 + distance / 395)
        steps = max(4, ceil(seconds / .038), ceil(distance / 22))
        dx_sent = dy_sent = 0
        commands = []
        for i in range(1, steps + 1):
            t = i / steps
            eased = t * t * (3 - 2 * t)
            x = round(dx * eased)
            y = round(dy * eased)
            if (x, y) != (dx_sent, dy_sent):
                commands.append(f"mousermove {x - dx_sent} {y - dy_sent}")
            commands.append(f"usleep {round(seconds * 1_000_000 / steps)}")
            dx_sent, dy_sent = x, y
        commands.append("usleep 115000")
        self.send(commands)
        self.x += dx
        self.y += dy

    def point(self, x, y, seconds=None):
        self.move(round((x - 85) / 1.355) - self.x,
                  round((y - 56) / 1.38) - self.y, seconds)

    def click(self):
        self.send(["mousedown 1", "usleep 105000", "mouseup 1", "usleep 180000"])

    def pick(self, x, y):
        self.point(x, y)
        self.click()

    def menu(self, title, row):
        x = {"file": 24, "parameters": 89, "plot": 174}[title]
        self.move(-self.x, -self.y)
        dx = 24 if title == "file" else 30
        dy = 10 * row - 1
        self.home()
        self.send(["mousedown 3", "usleep 250000"])
        try:
            advance = [f"mousermove {min(x, 95)} 4"]
            if x > 95:
                advance.extend(["usleep 110000", f"mousermove {x - 95} 0"])
            self.send(advance + ["usleep 650000"])
            self.send([f"mousermove {dx} {dy}", "usleep 750000"])
            menu = ImageGrab.grab((85, 71, 509, 200), xdisplay=self.display)
            colors = menu.getcolors(32768) or []
            if sum(count for count, color in colors if color == (153, 85, 51)) < 120:
                raise RuntimeError(f"The {title} menu row {row} is not highlighted.")
        finally:
            self.send(["mouseup 3", "usleep 580000"])
        self.x, self.y = x + dx, 4 + dy

    def keys(self, *keys):
        commands = []
        for key in keys:
            commands.extend([f"keydown {key}", "usleep 75000",
                             f"keyup {key}", "usleep 115000"])
        self.send(commands)

    def type(self, text):
        commands = []
        symbols = {" ": "space", ":": "semicolon", "/": "slash"}
        current_shift = False
        for char in text:
            shift = char.isupper() or char == ":"
            if shift != current_shift:
                commands.extend([f"{'keydown' if shift else 'keyup'} Shift_L",
                                 "usleep 35000"])
                current_shift = shift
            key = symbols.get(char, char.lower())
            commands.extend([f"keydown {key}", "usleep 62000",
                             f"keyup {key}", "usleep 57000"])
        if current_shift:
            commands.append("keyup Shift_L")
        self.send(commands)
