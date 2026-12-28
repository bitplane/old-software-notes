#!/usr/bin/env python3
"""Capture the running Amiga and replay the drawing at narration pace."""
import argparse
from contextlib import contextmanager
import json
import os
from pathlib import Path
import re
import selectors
import subprocess
import threading
import time

WIDE = (0, 0, 832, 480)
PLAN = (30, 28, 688, 440)
DOOR_SHEET = (472, 284, 354, 226)
DOOR_PLAN = (214, 268, 384, 206)
WINDOW_SHEET = (280, 173, 534, 304)
WINDOW_PLAN = (390, 18, 428, 240)
DESK_SHEET = (8, 15, 390, 225)
DESK_PLAN = (51, 125, 390, 240)
SHELF_SHEET = (460, 220, 358, 260)
SHELF_PLAN = (40, 20, 540, 304)
TABLE_SHEET = (10, 14, 444, 250)
TABLE_PLAN = (322, 28, 462, 318)
NEAR_CHAIR = (374, 143, 438, 308)
CHAIR_SHEET = (431, 49, 386, 217)
SAVE_DIALOG = (96, 93, 634, 358)

OUTER = [
    ((138, 91), (569, 91)), ((749, 91), (803, 91)),
    ((803, 91), (803, 507)), ((803, 507), (520, 507)),
    ((398, 507), (138, 507)), ((138, 507), (138, 91)),
]
INNER = [
    ((159, 112), (569, 112)), ((749, 112), (783, 112)),
    ((783, 112), (783, 486)), ((783, 486), (520, 486)),
    ((398, 486), (159, 486)), ((159, 486), (159, 112)),
]


class Screen:
    def __init__(self, display):
        self.environment = dict(os.environ, DISPLAY=display)
        self.display = display
        window = self.x("search", "--onlyvisible", "--name", "FS-UAE",
                        capture_output=True).stdout.decode().strip()
        if not window.isdecimal():
            raise RuntimeError(f"Expected one FS-UAE window on {display}")
        self.x("windowfocus", window)
        pointer = self.x("getmouselocation", "--shell", capture_output=True).stdout
        x, y = re.findall(rb"^[XY]=(\d+)$", pointer, re.MULTILINE)
        self.point = (int(x), int(y))

    def x(self, *args, **kwargs):
        return subprocess.run(["xdotool", *map(str, args)], check=True,
                              env=self.environment, **kwargs)

    def move(self, x, y, duration=0.38):
        x0, y0 = self.point
        steps = max(1, round(duration * 28))
        start = time.monotonic()
        for step in range(1, steps + 1):
            u = step / steps
            ease = u * u * (3 - 2 * u)
            self.x("mousemove", round(x0 + (x - x0) * ease), round(y0 + (y - y0) * ease))
            time.sleep(max(0, start + u * duration - time.monotonic()))
        self.point = (x, y)
        time.sleep(.1)

    def click(self, x, y):
        self.move(x, y)
        self.x("mousedown", "1", "sleep", ".22", "mouseup", "1")
        time.sleep(.36)

    def key(self, key):
        self.x("keydown", key, "sleep", ".12", "keyup", key)
        time.sleep(.26)

    def drag(self, start, end, duration=1.0):
        self.move(*start)
        self.x("mousedown", 1)
        try:
            time.sleep(.19)
            self.move(*end, duration=duration)
            time.sleep(.15)
        finally:
            self.x("mouseup", 1)
        time.sleep(.36)

    def line(self, start, end, duration=.58):
        self.key("l")
        self.drag(start, end, duration)

    def stamp(self, x, y, duration=.75):
        self.key("p")
        self.move(x, y, duration=duration)
        time.sleep(.38)
        self.click(x, y)

    def heading(self):
        return subprocess.check_output(
            ["import", "-window", "root", "-crop", "158x16+100+66",
             "+repage", "-depth", "8", "gray:-"], env=self.environment)

    def room(self, y):
        self.click(891, 134)
        time.sleep(.6)
        chooser = self.heading()
        self.click(435, y)
        time.sleep(1.35)
        if self.heading() == chooser:
            self.click(435, y)
            time.sleep(1.35)
        if self.heading() == chooser:
            raise RuntimeError("Load Room chooser stayed open")


class Take:
    def __init__(self, screen, path):
        self.screen = screen
        self.path = path
        self.cues = []
        self.views = []

    @contextmanager
    def recording(self):
        command = [
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "warning",
            "-stats_period", "0.15", "-progress", "pipe:1", "-f", "x11grab",
            "-framerate", "30", "-draw_mouse", "0", "-video_size", "832x520",
            "-probesize", "262144", "-i", self.screen.display + ".0+96,52",
            "-an", "-c:v", "libx264", "-preset", "ultrafast", "-threads", "2",
            "-tune", "zerolatency", "-crf", "10", "-pix_fmt", "yuv444p",
            "-g", "30", str(self.path.with_suffix(".mkv")),
        ]
        with self.path.with_suffix(".log").open("w") as errors:
            process = subprocess.Popen(command, stdin=subprocess.PIPE,
                                       stdout=subprocess.PIPE, stderr=errors)
            try:
                with selectors.DefaultSelector() as selector:
                    selector.register(process.stdout, selectors.EVENT_READ)
                    buffer = b""
                    deadline = time.monotonic() + 12
                    while time.monotonic() < deadline:
                        if not selector.select(timeout=.4):
                            continue
                        data = os.read(process.stdout.fileno(), 8192)
                        if not data:
                            break
                        buffer += data
                        match = re.search(rb"out_time_us=(\d+)\n", buffer)
                        if match and int(match[1]):
                            self.epoch = time.monotonic() - int(match[1]) / 1_000_000
                            break
                    else:
                        raise RuntimeError("No x11grab frames")
                    if not hasattr(self, "epoch"):
                        raise RuntimeError("x11grab stopped before recording")
                    # Quiet lead at the first edit, with a few spare raw frames.
                    time.sleep(.65)
                    # Progress is no longer needed. Drain it to keep ffmpeg running.
                    threading.Thread(target=process.stdout.read, daemon=True).start()
                    yield
                    self.end = self.now()
                    time.sleep(.6)
            finally:
                if process.poll() is None:
                    process.stdin.write(b"q\n")
                    process.stdin.flush()
                    process.wait(timeout=10)
                if process.returncode:
                    raise RuntimeError(f"ffmpeg recording failed. See {errors.name}")
        self.path.with_suffix(".json").write_text(json.dumps(
            {"cues": self.cues, "views": self.views, "end": self.end}, indent=2) + "\n")

    def now(self):
        return time.monotonic() - self.epoch

    def frame(self, crop):
        if not self.views or self.views[-1][1] != crop:
            self.views.append((self.now(), crop))

    @contextmanager
    def cue(self, name, duration, crop=WIDE):
        self.frame(crop)
        start = self.now()
        self.cues.append((name, start))
        print(f"{self.path.name} {start:7.2f} {name}", flush=True)
        yield
        self.at(duration)

    def at(self, seconds):
        time.sleep(max(0, self.cues[-1][1] + seconds - self.now()))


def introduce(take):
    s = take.screen
    s.move(445, 495)
    with take.recording():
        with take.cue("intro", 12.0, PLAN):
            take.at(2.3)
            s.move(458, 422, 1.0)
            take.at(4.3)
            s.move(277, 258, 1.4)
            take.at(7.3)
            s.move(655, 286, 1.5)
        with take.cue("program", 9.0, PLAN):
            take.at(7.0)
            s.move(170, 115, 1.0)


def build_walls(take):
    s = take.screen
    with take.recording():
        with take.cue("line", 12.0):
            take.at(2.8)
            s.click(845, 419)
            take.at(5.35)
            s.drag(*OUTER[0], duration=1.75)
            take.at(8.6)
            s.line(*OUTER[1])
        with take.cue("outer", 12.0):
            s.line(*OUTER[2], duration=1.0)
            s.line(*OUTER[3], duration=.95)
            take.at(5.9)
            s.line(*OUTER[4], duration=.9)
            s.line(*OUTER[5], duration=1.15)
        with take.cue("inner", 17.0):
            take.at(.65)
            for stroke in INNER:
                s.line(*stroke)
        with take.cue("jambs", 7.0, DOOR_PLAN):
            s.line((398, 486), (398, 507))
            s.line((520, 486), (520, 507))
        with take.cue("walls", 8.8):
            take.at(.85)
            s.room(91)
        with take.cue("door_size", 7.0, DOOR_SHEET):
            s.move(817, 536, .8)
        with take.cue("door_clip", 6.4, DOOR_SHEET):
            # Back to the panel-safe crop before the sheet closes.
            s.move(728, 393, .8)
            s.x("mousedown", 1)
            try:
                time.sleep(.25)
                s.move(859, 521, 1.6)
                time.sleep(.35)
                take.frame(WIDE)
                time.sleep(.2)
            finally:
                s.x("mouseup", 1)
        with take.cue("door_paste", 10.0):
            take.at(.55)
            s.key("p")
            s.move(565, 414, .9)
            take.frame(DOOR_PLAN)
            s.move(459, 425, 1.5)
            take.at(4.2)
            s.click(459, 425)
            take.at(7.1)
            s.move(518, 478, .75)
        with take.cue("window_clip", 9.3, WINDOW_SHEET):
            s.key("c")
            time.sleep(.45)
            s.move(782, 363, .75)
            take.at(5.5)
            s.drag((679, 317), (863, 345), 1.25)
        with take.cue("window_paste", 8.5):
            s.key("p")
            s.move(688, 202, .55)
            take.frame(WINDOW_PLAN)
            s.move(660, 102, 1.2)
            s.click(660, 102)
            take.at(5.8)
            s.move(742, 111, .6)


def furnish_checkout(take):
    s = take.screen
    with take.recording():
        with take.cue("office", 8.2):
            s.room(423)
            s.move(270, 245, .7)
        with take.cue("desk_clip", 8.0, DESK_SHEET):
            take.at(3.0)
            s.drag((129, 72), (341, 181), 1.5)
        with take.cue("desk_paste", 7.4, DESK_PLAN):
            s.stamp(276, 354, 1.45)
            take.at(4.1)
            s.move(276, 259)
        with take.cue("desk_flip", 14.0):
            s.key("c")
            time.sleep(.45)
            s.drag((129, 268), (216, 347), 1.1)
            take.at(4.5)
            s.click(891, 465)
            time.sleep(1.6)
            s.key("p")
            s.move(442, 261, .65)
            take.frame(DESK_PLAN)
            s.move(276, 254, .95)
            s.click(276, 254)
            s.move(359, 342, .85)
        with take.cue("shelf_clip", 9.4, SHELF_SHEET):
            s.key("c")
            time.sleep(.45)
            s.move(684, 509, .7)
            take.at(4.8)
            s.drag((638, 311), (703, 480), 1.7)
        with take.cue("shelf_turn", 10.8):
            s.click(891, 421)
            # Give the Amiga time to redraw its rotated clip.
            take.at(3.0)
            s.move(187, 76, .85)
            take.at(9.0)
        with take.cue("shelf_paste", 10.4, SHELF_PLAN):
            s.stamp(250, 146, 1.15)
            take.at(3.9)
            s.stamp(425, 146, 1.2)
            take.at(7.5)
            s.move(337, 147, .65)


def furnish_reading(take):
    s = take.screen
    with take.recording():
        with take.cue("dining", 10.4):
            s.room(153)
            s.move(414, 253, .7)
            take.frame(TABLE_SHEET)
            take.at(6.6)
            s.drag((317, 70), (489, 242), 1.35)
        with take.cue("table_paste", 7.3, TABLE_PLAN):
            s.stamp(655, 290, 1.5)
            take.at(4.85)
            s.move(655, 174, .8)
        with take.cue("chair_paste", 11.6, CHAIR_SHEET):
            s.key("c")
            time.sleep(.45)
            s.move(786, 235, .6)
            take.at(3.4)
            s.drag((757, 146), (827, 220), 1.15)
            take.frame(TABLE_PLAN)
            s.stamp(655, 167, 1.25)
        with take.cue("chair_flip", 11.5):
            s.click(891, 465)
            time.sleep(1.6)
            s.key("p")
            s.move(707, 400, .85)
            take.frame(NEAR_CHAIR)
            s.move(655, 414, 1.1)
            s.click(655, 414)
            take.at(8.5)
            take.frame(PLAN)
            s.move(742, 341, .7)
        with take.cue("route", 13.0, PLAN):
            s.move(436, 499, 1.3)
            s.move(422, 415, 1.2)
            s.move(276, 262, 1.0)
            take.at(4.7)
            s.move(419, 319, 1.0)
            s.move(548, 309, 1.2)
            take.at(8.2)
            s.move(478, 248, .9)
            s.move(486, 163, .9)
            s.move(415, 145, .9)
        with take.cue("save", 10.4):
            s.click(891, 220)
            take.frame(SAVE_DIALOG)
            take.at(3.2)
            s.click(490, 253)
            s.x("type", "--clearmodifiers", "--delay", "98", "Drawings:DepotLibrary")
            take.at(7.0)
            s.key("Return")
            time.sleep(.75)
            take.frame(WIDE)
        with take.cue("finish", 8.2, PLAN):
            s.move(511, 363, 1.0)
            take.at(4.0)
            s.move(794, 475, 1.7)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    scenes = {"intro": introduce, "walls": build_walls,
              "checkout": furnish_checkout, "reading": furnish_reading}
    parser.add_argument("scene", choices=scenes)
    parser.add_argument("display", help="assigned hidden display, such as :1253")
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    if not re.fullmatch(r":[1-9]\d*", args.display) or args.display == ":1":
        parser.error("use an assigned hidden X display")
    if not Path("/tmp/.X11-unix", "X" + args.display[1:]).is_socket():
        parser.error("the hidden X display is unavailable")
    args.directory.mkdir(parents=True, exist_ok=True)
    take = Take(Screen(args.display), args.directory / args.scene)
    scenes[args.scene](take)
