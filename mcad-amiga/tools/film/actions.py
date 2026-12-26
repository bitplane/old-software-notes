#!/usr/bin/env python3
"""Run individual film cues on the private Xvfb screen from run-hidden.sh."""

import argparse
import io
import os
import subprocess
import time

from PIL import Image

MENU_X = {
    "Project": 195, "Part": 253, "Options": 332, "Draw": 400,
    "Edit": 472, "Colors": 547, "LineType": 669,
}
FILENAME = "Results:VANE.cad"
OUTLINE = (
    (257, 284), (451, 284), (674, 229), (674, 409),
    (451, 352), (257, 352), (257, 284), (257, 284),
)
NOTES = (
    (430, "15 X 8 IN   NECK 7 X 3 IN"),
    (453, "4 HOLES   1/2 IN DIA"),
    (476, "FIRST PAIR 1 1/2 IN FROM LEFT"),
    (499, "2 IN ACROSS   3 IN BETWEEN PAIRS"),
)


class Screen:
    def __init__(self, beat):
        self.beat = beat

    def xdo(self, *args):
        subprocess.run(["xdotool", *map(str, args)], check=True)
        time.sleep(0.22)

    def values(self, *args):
        output = subprocess.check_output(["xdotool", *args], text=True)
        return dict(line.split("=", 1) for line in output.splitlines())

    def check_window(self):
        windows = subprocess.check_output(
            ["xdotool", "search", "--onlyvisible", "--name", "FS-UAE"],
            text=True,
        ).split()
        if len(windows) != 1:
            raise RuntimeError("Expected one visible FS-UAE window")
        dimensions = self.values("getwindowgeometry", "--shell", windows[0])
        if tuple(int(dimensions[key]) for key in ("X", "Y", "WIDTH", "HEIGHT")) != (
            136, 98, 752, 572
        ):
            raise RuntimeError(f"Unexpected FS-UAE window placement: {dimensions}")

    def pointer(self):
        # SDL uses relative mouse input. Track the tip of the Amiga pen sprite.
        png = subprocess.check_output(["import", "-window", "root", "png:-"])
        with Image.open(io.BytesIO(png)) as frame:
            pixels = frame.convert("RGB").load()
            for y in range(105, 661):
                for x in range(138, 880):
                    r, g, b = pixels[x, y]
                    if (
                        105 <= r <= 205 and 58 <= g <= 150 and 17 <= b <= 85
                        and r - g >= 32 and g - b >= 26
                    ):
                        return x, y
        raise RuntimeError("The brown mCAD pen pointer is outside the expected area")

    def move(self, x, y):
        for _ in range(13):
            px, py = self.pointer()
            dx, dy = x - px, y - py
            if abs(dx) <= 3 and abs(dy) <= 1:
                return
            host = self.values("getmouselocation", "--shell")
            hx, hy = int(host["X"]), int(host["Y"])
            sx = max(-100, min(100, round(dx / 1.10)))
            sy = max(-100, min(100, round(dy / 1.10)))
            if 140 < hx + sx < 880 and 104 < hy + sy < 664:
                self.xdo("mousemove_relative", "--", sx, sy)
            else:
                # Leave the SDL window and re-enter in the middle to gain room.
                outside_x = 120 if hx + sx <= 140 else 900 if hx + sx >= 880 else hx
                outside_y = 85 if hy + sy <= 104 else 680 if hy + sy >= 664 else hy
                self.xdo("mousemove", outside_x, outside_y)
                self.xdo("mousemove", 510, 380)
        px, py = self.pointer()
        if abs(x - px) > 4 or abs(y - py) > 4:
            raise RuntimeError(f"Pen tip reached {(px, py)} instead of {(x, y)}")

    def button(self, button):
        self.xdo("mousedown", button)
        self.xdo("mouseup", button)

    def left(self, *points):
        for point in points:
            self.move(*point)
            time.sleep(self.beat)
            self.button(1)

    def menu(self, title, y, x=None):
        heading = MENU_X[title]
        self.move(heading, 112)
        self.xdo("mousedown", 3)
        try:
            self.move(heading if x is None else x, y)
            time.sleep(self.beat)
        finally:
            self.xdo("mouseup", 3)
        time.sleep(0.18)

    def text(self, x, y, value):
        self.menu("Draw", 184)
        self.left((x, y))
        self.xdo("type", "--delay", 75, value)

    def size(self, first, second):
        self.menu("Draw", 175)
        self.left(first, second)

    def enter_file(self, filename=FILENAME):
        time.sleep(0.38)
        # The file requester can put its insertion point at either end.
        self.xdo("key", "--delay", 26, *(["Delete"] * 42), *(["BackSpace"] * 42))
        self.xdo("type", "--delay", 58, filename)
        self.xdo("keydown", "Return")
        self.xdo("keyup", "Return")
        time.sleep(0.40)


def cues(page):
    def clone_pick():
        page.menu("Draw", 166)
        page.left((394, 275))
        time.sleep(page.beat)
        page.button(3)
        time.sleep(page.beat)
        page.left((394, 275))

    return {
        "02": lambda: page.menu("Options", 184),
        "03a": lambda: (page.menu("Draw", 124), page.left(*OUTLINE[:3])),
        "03b": lambda: (page.left(*OUTLINE[3:]), page.move(730, 448)),
        "04": lambda: (page.menu("Options", 132), page.left((228, 263), (438, 374))),
        "05": lambda: (page.menu("Draw", 141), page.left((394, 275), (417, 275))),
        "06a": clone_pick,
        "06b": lambda: (page.left((394, 423)), page.move(484, 456)),
        "07": lambda: (page.menu("Part", 150), page.left((354, 243), (437, 454))),
        "08a": clone_pick,
        "08b": lambda: (page.left((670, 275)), page.move(806, 464)),
        "09": lambda: (
            page.menu("Options", 149), page.menu("Options", 132),
            page.left((507, 318), (507, 318)), page.move(760, 485),
        ),
        "10": lambda: (
            page.menu("Colors", 151, 563), page.menu("LineType", 144),
            page.menu("Draw", 124), page.left((334, 320), (680, 320), (680, 320)),
        ),
        "11a": lambda: (
            page.menu("LineType", 127), page.size((234, 432), (249, 409)),
            page.text(334, 208, "WINDMILL TAIL VANE"),
        ),
        "11b-size": lambda: page.size((234, 450), (246, 433)),
        **{f"11b-{i}": lambda y=y, label=label: page.text(334, y, label)
           for i, (y, label) in enumerate(NOTES, 1)},
        "12-clean": lambda: (
            page.menu("Options", 167), page.menu("Options", 124), page.move(754, 511),
        ),
        "12-save": lambda: (page.menu("Project", 151), page.enter_file()),
        "12-open": lambda: page.menu("Project", 133),
        "12-erase": lambda: page.left((192, 160)),
        "12-load": lambda: (page.enter_file(), page.move(837, 528)),
        "plot": lambda: page.menu("Project", 158),
        "one-pen": lambda: page.menu("Project", 167),
        "print": lambda: page.menu("Project", 175),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--display", type=int, required=True, help="private Xvfb display number")
    parser.add_argument("--beat", type=float, default=0, help="additional seconds on each target")
    parser.add_argument("cue", nargs="+", help="cue IDs in steps.md")
    args = parser.parse_args()
    if args.display < 10 or args.beat < 0:
        parser.error("Use your assigned hidden display and a nonnegative beat")
    os.environ["DISPLAY"] = f":{args.display}"
    page = Screen(args.beat)
    actions = cues(page)
    for name in args.cue:
        if name not in actions:
            parser.error(f"Unknown cue {name}. Use {', '.join(actions)}")
    page.check_window()
    for name in args.cue:
        print(name, flush=True)
        actions[name]()


if __name__ == "__main__":
    main()
