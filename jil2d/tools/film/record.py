#!/usr/bin/env python3
"""Drive a blank JIL2D sheet on a private display and record the narrated take."""
import argparse
from io import BytesIO
import json
import math
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import time
import wave

from PIL import Image, ImageChops

WIDE = ".zoom 5.25 2.65 0.60"
READY_BOX = (563, 379, 621, 394)


class Atari:
    def __init__(self, display, state, shots):
        self.state = state
        self.shots = shots
        shots.mkdir(exist_ok=True)
        self.env = dict(os.environ, DISPLAY=f":{display}",
                        XAUTHORITY=str(state / f"display-{display}.auth"))
        (window,) = self.xdo("search", "--onlyvisible", "--name", "^Hatari").split()
        self.xdo("windowfocus", window)
        self.ready_sample = self.image().crop(READY_BOX)

    def xdo(self, *args):
        return subprocess.check_output(["xdotool", *map(str, args)], env=self.env,
                                       text=True, timeout=15)

    def image(self):
        data = subprocess.check_output(["import", "-window", "root", "png:-"],
                                       env=self.env, timeout=5)
        return Image.open(BytesIO(data)).convert("L")

    def shot(self, label):
        self.image().save(self.shots / f"{label}.png")

    def ready(self):
        deadline = time.monotonic() + 12
        while True:
            tile = self.image().crop(READY_BOX)
            if ImageChops.difference(tile, self.ready_sample).getbbox() is None:
                return
            if time.monotonic() > deadline:
                self.shot("unexpected-prompt")
                raise RuntimeError("JIL2D did not return to READY")
            time.sleep(0.15)

    def move(self, x, y, duration=0.40):
        fields = dict(re.findall(r"(X|Y)=(\d+)", self.xdo("getmouselocation", "--shell")))
        start_x, start_y = int(fields["X"]), int(fields["Y"])
        steps = max(1, round(duration / 0.026))
        path = []
        for step in range(1, steps + 1):
            fraction = (1 - math.cos(math.pi * step / steps)) / 2
            path.extend(["mousemove", round(start_x + (x - start_x) * fraction),
                         round(start_y + (y - start_y) * fraction), "sleep", duration / steps])
        self.xdo(*path)
        time.sleep(0.15)

    def button(self, state, number):
        self.xdo(f"mouse{state}", number)

    def click(self, x, y):
        self.move(x, y)
        self.xdo("mousedown", 1, "sleep", 0.12, "mouseup", 1)
        time.sleep(0.45)

    def key(self, name):
        self.xdo("keydown", name, "sleep", 0.07, "keyup", name)
        time.sleep(0.20)

    def type(self, line):
        fields = line.split("-")
        for index, field in enumerate(fields):
            if index:
                self.key("KP_Subtract")
            if field:
                self.xdo("type", "--clearmodifiers", "--delay", 78, field)
        time.sleep(0.15)

    def command(self, line):
        self.ready()
        self.key("Insert")
        self.type(line)
        self.key("Return")
        self.ready()

    def commands(self, *lines):
        for line in lines:
            self.command(line)

    def menu(self, title_x, item_x, item_y, pause=0.45):
        self.move(title_x, 8)
        time.sleep(0.45)
        self.move(item_x, 27, 0.22)
        self.move(item_x, item_y, 0.40)
        time.sleep(pause)
        self.click(item_x, item_y)
        self.move(310, 58, 0.38)
        time.sleep(0.65)

    def end_line(self):
        self.ready()
        self.key("s")
        self.ready()


def pause(seconds):
    time.sleep(seconds)


def beats(app, drawing):
    """Each beat gives the start offset, the minimum length, and the screen action."""
    def first_view():
        app.command(WIDE)
        pause(0.7)
        app.command("redraw")

    def grid():
        app.menu(98, 95, 42)
        app.menu(167, 173, 43)
        app.move(233, 104)
        app.ready()
        app.shot("grid")

    def circle_tool():
        app.key("2")
        x, y = 295, 207
        app.move(x, y)
        idle = app.image()
        app.button("down", 3)
        pause(0.45)
        x, y = x + 32, y + 10
        app.move(x, y, 0.65)
        for attempt in range(5):
            delta = ImageChops.difference(idle, app.image())
            tiles = []
            for row in range(11):
                for column in range(3):
                    left, top = 546 + 32 * column, 21 + 32 * row
                    changed = sum(delta.crop((left, top, left + 29, top + 28)).histogram()[1:])
                    tiles.append((changed, row, column))
            changed, row, column = max(tiles)
            if changed >= 650 and (row, column) == (4, 0):
                break
            if changed >= 650:
                x = min(620, max(20, x - 32 * column))
                y = min(392, max(5, y + 32 * (4 - row)))
            else:
                x += 24
            app.move(x, y, 0.55)
        else:
            app.shot("wrong-icon")
            raise RuntimeError("The right-button drag did not select Circle")
        pause(3.1)
        app.shot("circle-hint")
        app.button("up", 3)
        pause(0.65)
        app.shot("diameter-prompt")

    def circle_size():
        app.type("0.375")
        app.key("Return")
        app.ready()
        app.end_line()
        app.shot("circle")
        # JIL2D restored the guest cross. Bring the host and guest pointers
        # back to the same origin before the next menu actions.
        app.xdo("mousemove", 639, 399, "sleep", 0.30, "mousemove", 0, 0)
        pause(0.32)
        app.click(385, 8)
        app.move(234, 75)

    def show_jaws():
        app.commands(".zoom 1.55 3 1.15", "redraw")
        app.move(91, 65)

    def jaw_size():
        app.command("vdims")
        app.end_line()
        app.shot("jaw-size")

    def length_size():
        app.command("hdims")
        app.end_line()
        pause(0.8)
        app.command("set-dimformt 6")

    def leader():
        app.commands("add (9.4375 3) (9.25 3) (8.25 4.35)", "diamdim 1")
        app.end_line()

    def show_hole():
        app.commands(".zoom 8.6 3.6 1.15", "redraw")
        app.move(488, 63)
        app.shot("hole-size")

    def fit():
        app.menu(98, 89, 123)
        app.menu(98, 92, 43)
        app.menu(160, 164, 75)
        app.ready()
        app.shot("fit")

    def file_name():
        app.click(260, 119)
        app.type("WRENCH")
        pause(0.9)
        app.click(220, 360)
        pause(1.1)

    def save():
        app.menu(98, 92, 75)
        app.menu(163, 166, 75)
        app.shot("save-selector")
        file_name()
        app.shot("save-confirm")
        app.click(340, 232)
        app.ready()
        source = app.state / "drive" / "WRENCH.DWG"
        if not source.is_file():
            # Some Hatari GEMDOS mounts retain the file selector's newline.
            source = source.with_name("WRENCH.DWG\n")
        shutil.copyfile(source, drawing / "WRENCH.DWG")

    def reopen():
        app.menu(163, 166, 43)
        app.shot("edit-selector")
        file_name()
        app.shot("edit-confirm")
        app.click(292, 240)
        app.ready()

    def finish():
        app.commands("unselectall", WIDE, "redraw")
        app.move(522, 326)
        app.shot("reopened-dwg")

    return [
        (0, 10, lambda: app.move(280, 239)),
        (0, 10, lambda: app.move(210, 136)),
        (3.0, 13, grid),
        (0.4, 10, first_view),
        (4.0, 16, lambda: app.command("add (1 4.25) (1 3.78) (2.5 3.78)")),
        (2.1, 12, lambda: app.command("add (2.5 2.22) (1 2.22) (1 1.75)")),
        (0.7, 10, lambda: app.command("add (2 1.5) (3.25 1.5)")),
        (0.8, 13, lambda: app.command("add (4.5 2.5) (9.5 2.5) (10 2.75)")),
        (0.6, 11, lambda: app.command("add (10 3.25) (9.5 3.5) (4.5 3.5)")),
        (0.1, 10, lambda: (app.command("add (3.25 4.5) (2 4.5) (1 4.25)"),
                           pause(1), app.end_line(), app.shot("outline"))),
        (1.0, 10, lambda: app.command("add (9.25 3)")),
        (0.5, 12, circle_tool),
        (2.8, 11, circle_size),
        (0.2, 8, show_jaws),
        (0.2, 9, lambda: app.command("add (1 2.22) (1 3.78) (0.35 3)")),
        (1.7, 13, jaw_size),
        (0.1, 14, lambda: (first_view(), app.command("add (1 1.75) (10 2.75) (5.5 0.8)"))),
        (0.2, 11, length_size),
        (0.1, 11, leader),
        (0.1, 10, show_hole),
        (0.2, 14, fit),
        (0.1, 17, save),
        (0.2, 16, reopen),
        (0.1, 20, finish),
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    parser.add_argument("display", type=int)
    parser.add_argument("state", type=Path)
    parser.add_argument("--first", type=int, choices=(1, 12, 24), default=1)
    parser.add_argument("--name", default="take")
    args = parser.parse_args()
    if args.display < 661:
        parser.error("Use an assigned hidden display")
    work = args.work.resolve()
    drawing = work / "drawing"
    drawing.mkdir(exist_ok=True)
    app = Atari(args.display, args.state.resolve(), work / "take-shots")
    timeline = work / ("timeline.json" if args.name == "take" else f"{args.name}.json")
    marks = []
    log = (work / f"{args.name}.log").open("w")
    ffmpeg = subprocess.Popen(
        ["ffmpeg", "-nostdin", "-y", "-hide_banner", "-loglevel", "warning",
         "-f", "x11grab", "-framerate", "30", "-video_size", "640x400",
         "-draw_mouse", "0", "-i", f":{args.display}.0",
         "-an", "-c:v", "ffv1", "-threads", "2", str(work / f"{args.name}.mkv")],
        env=app.env, stdout=log, stderr=log,
    )
    try:
        origin = time.monotonic()
        pause(2.0)
        for cue, (offset, minimum, action) in enumerate(beats(app, drawing), 1):
            if cue < args.first:
                continue
            start = time.monotonic()
            with wave.open(str(work / "voice" / f"{cue:02}.wav"), "rb") as clip:
                voice_length = clip.getnframes() / clip.getframerate()
            marks.append({"cue": cue, "start": round(start - origin, 3)})
            timeline.write_text(json.dumps(marks, indent=2) + "\n")
            print(f"{start - origin:6.2f}  cue {cue:02}", flush=True)
            pause(offset)
            action()
            pause(max(0.8, start + max(voice_length + 1.1, minimum) - time.monotonic()))
        marks.append({"end": round(time.monotonic() - origin, 3)})
        timeline.write_text(json.dumps(marks, indent=2) + "\n")
    finally:
        ffmpeg.send_signal(signal.SIGINT)
        ffmpeg.wait(timeout=15)
        log.close()


if __name__ == "__main__":
    main()
