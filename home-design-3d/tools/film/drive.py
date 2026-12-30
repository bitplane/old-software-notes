#!/usr/bin/env python3
"""Move the captured Windows pointer and replay drawing commands inside tools/box."""
import argparse
import os
from pathlib import Path
import shlex
import subprocess
import time

from PIL import Image, ImageGrab

WORK = Path(os.environ.get("HD3_WORK", Path.home() / "tmp/oc-film-home-design-3d"))
DISPLAY = os.environ.get("HD3_DISPLAY", "1520")
if DISPLAY not in {str(number) for number in range(1520, 1530)}:
    raise SystemExit("Use an assigned hidden display from 1520 to 1529")
os.environ["DISPLAY"] = ":" + DISPLAY
POINTER = WORK / "pointer"


def x(*args):
    return subprocess.check_output(["xdotool", *map(str, args)], text=True).strip()


class Guest:
    def __init__(self):
        self.scale = float(os.environ.get("HD3_MOUSE_FACTOR", "2"))
        self.position = tuple(map(int, POINTER.read_text().split())) if POINTER.exists() else None

    def remember(self, px, py):
        self.position = px, py
        POINTER.write_text(f"{px} {py}\n")

    def move(self, dx, dy, speed=550):
        # The guest drops single-count motion on the minor axis of a diagonal.
        # Accumulate it in four-count increments and apply the remainder at the end.
        count = max(1, (max(abs(dx), abs(dy)) + 11) // 12)
        last_x = last_y = 0
        for i in range(1, count + 1):
            next_x = dx if i == count else 4 * round(dx * i / count / 4)
            next_y = dy if i == count else 4 * round(dy * i / count / 4)
            sx, sy = next_x - last_x, next_y - last_y
            if sx or sy:
                x("mousemove_relative", "--", sx, sy)
                time.sleep(max(.028, self.scale * max(abs(sx), abs(sy)) / speed))
            last_x, last_y = next_x, next_y
        time.sleep(.12)

    def home(self):
        self.move(-700, -550, 1500)
        self.remember(0, 0)

    def arrow_position(self, sx, sy):
        left, top = max(0, sx - 18), max(0, sy - 18)
        right, bottom = min(640, sx + 28), min(480, sy + 28)
        patch = ImageGrab.grab(bbox=(left, top, right, bottom), xdisplay=":" + DISPLAY).convert("L")
        pixels = patch.load()
        matches = []
        for py in range(patch.height - 10):
            for px in range(patch.width - 10):
                if pixels[px, py] or pixels[px + 1, py]:
                    continue
                if all(pixels[px, py + row] == pixels[px + row + 1, py + row] == 0
                       and pixels[px + 1, py + row] == 255 for row in range(1, 9)):
                    matches.append((left + px, top + py))
        return min(matches, key=lambda point: abs(point[0] - sx) + abs(point[1] - sy), default=None)

    def align(self):
        window = x("search", "--onlyvisible", "--class", "dosbox-x").splitlines()[0]
        x("windowmove", window, 0, 0)
        x("windowfocus", window)
        x("mousemove", "--window", window, 320, 230)
        time.sleep(.3)
        x("click", 1)
        time.sleep(.4)
        self.home()

    def point(self, sx, sy, speed=550):
        if self.position is None:
            raise RuntimeError("Run align before the first drawing command")
        sx, sy, speed = int(sx), int(sy), int(speed)
        dx = round((sx - self.position[0]) / self.scale)
        dy = round((sy - self.position[1]) / self.scale)
        self.move(dx, dy, speed)
        expected = (round(self.position[0] + dx * self.scale),
                    round(self.position[1] + dy * self.scale))
        actual = self.arrow_position(*expected)
        if actual is None:
            self.remember(*expected)
            return
        dx, dy = round((sx - actual[0]) / self.scale), round((sy - actual[1]) / self.scale)
        if dx or dy:
            self.move(dx, dy, speed)
        self.remember(round(actual[0] + dx * self.scale), round(actual[1] + dy * self.scale))

    def click(self, sx, sy):
        self.point(sx, sy)
        x("mousedown", 1)
        time.sleep(.085)
        x("mouseup", 1)
        time.sleep(.26)

    def double(self, sx, sy):
        self.point(sx, sy)
        x("click", "--repeat", 2, "--delay", 100, 1)
        time.sleep(.3)

    def clicks(self, sx, sy, count):
        self.point(sx, sy)
        x("click", "--repeat", int(count), "--delay", 180, 1)
        time.sleep(.4)

    def drag(self, x1, y1, x2, y2, speed="102"):
        self.point(x1, y1)
        x("mousedown", 1)
        try:
            time.sleep(.24)
            self.point(x2, y2, speed)
            time.sleep(.20)
        finally:
            x("mouseup", 1)
        time.sleep(.30)

    def eye_at_entry(self):
        # Reposition scrolls the plan to suit the current camera. The cyan
        # front wall beside the gap gives the entrance's screen ordinate.
        patch = ImageGrab.grab(bbox=(20, 84, 610, 418), xdisplay=":" + DISPLAY).convert("RGB")
        pixels = patch.load()
        for y in reversed(range(patch.height)):
            wall = [x + 20 for x in range(patch.width) if pixels[x, y] == (0, 255, 255)]
            if len(wall) < 45:
                continue
            left, right = max(zip(wall, wall[1:]), key=lambda pair: pair[1] - pair[0])
            if 50 <= right - left <= 85:
                center, front = (left + right) // 2, y + 84
                self.drag(center, min(front + 43, 426), center, max(front - 104, 80), "130")
                return
        raise RuntimeError("The entrance opening is outside the repositioning plan")

    def eye_height(self, target):
        # The Win16 scrollbar thumb has a white upper edge across its track.
        track = ImageGrab.grab(bbox=(626, 84, 639, 415), xdisplay=":" + DISPLAY).convert("L")
        pixels = track.load()
        edges = [y + 84 for y in range(track.height)
                 if all(pixels[x, y] == 255 for x in range(track.width))]
        if not edges:
            raise RuntimeError("The eye-height scrollbar is not visible")
        start = edges[0] + 7
        self.drag(632, start, 632, int(target), "142")

    def view_ready(self):
        deadline = time.monotonic() + 30
        while time.monotonic() < deadline:
            view = ImageGrab.grab(bbox=(50, 70, 600, 440), xdisplay=":" + DISPLAY).convert("RGB")
            colors = view.resize((110, 74), Image.Resampling.NEAREST).getcolors(maxcolors=256)
            counts = {color: count for count, color in colors}
            if counts.get((0, 255, 255), 0) > 500 and counts.get((134, 138, 142), 0) > 120:
                time.sleep(.4)
                return
            time.sleep(.5)
        raise RuntimeError("The 3D view did not finish drawing")

    def key(self, *keys):
        x("key", "--clearmodifiers", "--delay", 145, *keys)
        time.sleep(.32)

    def type(self, message):
        x("type", "--clearmodifiers", "--delay", 75, "--", message)
        time.sleep(.25)

    def shot(self, name):
        subprocess.run(["import", "-window", "root", "-crop", "640x480+0+0", "+repage",
                        str(WORK / "shots" / f"{name}.png")], check=True)

    def wait(self, seconds):
        time.sleep(float(seconds))

    def execute(self, line):
        command, *args = shlex.split(line)
        allowed = {"align", "home", "point", "click", "double", "clicks", "drag",
                   "eye_at_entry", "eye_height", "view_ready", "key", "type", "shot", "wait"}
        if command not in allowed:
            raise ValueError(f"Unknown action: {command}")
        getattr(self, command)(*args)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("commands", nargs="+", help="one quoted command per argument")
    args = parser.parse_args()
    guest = Guest()
    for line in args.commands:
        guest.execute(line)
