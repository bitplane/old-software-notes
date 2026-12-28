#!/usr/bin/env python3
"""Operate Claris CAD on the assigned display and log edit points for the live take."""

import argparse
import json
import os
from pathlib import Path
import signal
import subprocess
import time
import wave


HERE = Path(__file__).resolve().parent
FPS = 30
# Crop rectangles in Xvfb root coordinates, as x, y, width, height.
SHOTS = {
    "sheet": (12, 14, 684, 570),
    "full": (12, 14, 1000, 716),
    "info": (72, 71, 486, 397),
    "rulers": (269, 170, 488, 287),
    "dialog": (328, 171, 377, 276),
    "mesh": (134, 152, 424, 322),
    "sizes": (123, 144, 484, 379),
    "save": (12, 14, 742, 686),
    "result": (133, 75, 615, 623),
}


class Take:
    def __init__(self, work, display, record, speed=1):
        self.work = work
        self.env = dict(os.environ, DISPLAY=display)
        self.record = record
        self.speed = speed
        self.capture_fps = FPS * speed
        self.pointer = (76, 84)
        self.capture = None
        self.events = []
        self.voice = []

    def x(self, *args):
        subprocess.run(["xdotool", *map(str, args)], env=self.env, check=True)

    def rest(self, seconds):
        time.sleep(max(seconds / self.speed, 0.15) if self.record else min(seconds / 4, 0.30))

    def move(self, x, y, seconds=0.46):
        sx, sy = self.pointer
        steps = max(2, round(seconds * 32)) if self.record else 2
        for step in range(1, steps + 1):
            t = step / steps
            eased = t * t * (3 - 2 * t)
            self.x("mousemove", round(sx + (x - sx) * eased), round(sy + (y - sy) * eased))
            time.sleep(seconds / (steps * self.speed) if self.record else 0.07)
        self.pointer = (x, y)

    def click(self, x, y, count=1):
        self.move(x, y)
        self.x("click", "--repeat", count, "--delay", 115, 1)
        self.rest(0.24)

    def key(self, key):
        self.x("key", "--clearmodifiers", key)
        self.rest(0.28)

    def type(self, text, delay=120):
        self.x("type", "--clearmodifiers", "--delay", round(delay / self.speed) if self.record else 35, text)
        self.rest(0.22)

    def press(self):
        self.x("mousedown", 1)
        self.rest(0.24)

    def release(self):
        self.x("mouseup", 1)
        self.rest(0.30)

    def menu(self, x, y, item_x, item_y, hover=0.42):
        self.move(x, y)
        self.press()
        self.move(item_x, item_y, 0.48)
        self.rest(hover)
        self.release()

    def drag(self, start, end, travel=1.0, snap=False):
        self.move(*start)
        if snap:
            self.key("e")
            self.rest(0.48)
        self.press()
        self.move(*end, travel)
        if snap:
            self.key("e")
        self.rest(0.45)
        self.release()

    def picture(self, name):
        subprocess.run(
            ["import", "-window", "root", str(self.work / "footage" / (name + ".png"))],
            env=self.env,
            check=True,
        )

    def frame(self):
        return round((time.monotonic() - self.started) * self.capture_fps)

    def shot(self, name):
        if self.capture:
            self.events.append((self.frame(), name))

    def begin(self):
        self.x("mousemove", *self.pointer)
        self.work.joinpath("footage").mkdir(parents=True, exist_ok=True)
        if self.record:
            log = self.work / "footage" / "capture.log"
            with log.open("w") as errors:
                self.started = time.monotonic()
                self.capture = subprocess.Popen(
                    [
                        "ffmpeg", "-n", "-loglevel", "warning", "-f", "x11grab",
                        "-framerate", str(self.capture_fps), "-video_size", "1024x768",
                        "-draw_mouse", "1", "-i", self.env["DISPLAY"],
                        "-an", "-c:v", "libx264", "-pix_fmt", "yuv444p", "-preset",
                        "ultrafast", "-crf", "12", "-threads", "3",
                        str(self.work / "footage" / "live.mkv"),
                    ],
                    stdout=errors,
                    stderr=errors,
                )
            time.sleep(1.4)
            if self.capture.poll() is not None:
                raise RuntimeError(f"Screen capture could not start. See {log}.")
            self.shot("sheet")

    def stop_capture(self, completed):
        if self.capture and self.capture.poll() is None:
            end = self.frame()
            self.capture.send_signal(signal.SIGINT)
            self.capture.wait(timeout=20)
            if completed:
                self.work.joinpath("footage", "edit.json").write_text(
                    json.dumps(
                        {"end": end, "capture_fps": self.capture_fps,
                         "shots": self.events, "voice": self.voice},
                        indent=2,
                    ) + "\n"
                )

    def run(self, cues):
        self.begin()
        completed = False
        try:
            for name, seconds, _line in cues:
                print(name, flush=True)
                begin = time.monotonic()
                if self.record:
                    self.voice.append((self.frame(), name))
                    with wave.open(str(self.work / "audio" / (name + ".wav"))) as sound:
                        duration = sound.getnframes() / sound.getframerate()
                getattr(self, name.replace("-", "_"))()
                self.picture(name)
                if self.record:
                    elapsed = time.monotonic() - begin
                    hold = max(seconds, duration + 0.85) / self.speed - elapsed
                    time.sleep(max(0.14, hold))
            completed = True
        finally:
            self.stop_capture(completed)

    def intro(self):
        pass

    def cupboard(self):
        self.rest(4)
        self.move(543, 431, 1.8)
        self.rest(1.8)
        self.move(152, 22, 1.2)

    def scale(self):
        self.menu(151, 22, 160, 233)
        self.shot("rulers")
        self.rest(2.0)
        self.click(628, 304, 2)
        self.type("3")
        self.rest(2.8)
        self.click(620, 406)
        self.shot("sheet")
        self.move(387, 60)

    def outside(self):
        self.rest(6.5)
        self.click(28, 113, 2)
        self.drag((153, 165), (537, 453), 2.1)

    def inside(self):
        self.rest(4.8)
        self.drag((189, 201), (501, 417), 2.0)

    def info(self):
        self.click(28, 61)
        self.click(343, 165)
        self.menu(151, 22, 172, 73)
        self.move(291, 179)
        self.shot("info")
        self.rest(5.8)
        self.click(90, 92)
        self.shot("sheet")
        self.click(608, 511)

    def first_miter(self):
        self.rest(3.0)
        self.click(28, 96, 2)
        self.move(154, 167)
        self.rest(3.0)
        self.drag((154, 167), (190, 200), 1.25, snap=True)
        self.move(253, 260)

    def other_miters(self):
        self.rest(5.3)
        self.drag((537, 165), (501, 201), 0.78)
        self.rest(0.55)
        self.drag((537, 453), (501, 417), 0.78)
        self.rest(0.55)
        self.drag((153, 453), (189, 417), 0.78)
        self.click(28, 61)

    def hatch_spacing(self):
        self.rest(2.0)
        self.menu(263, 22, 289, 265)
        self.rest(0.35)
        self.shot("dialog")
        self.rest(4.65)
        self.type("0.25")

    def hatch_definition(self):
        self.click(620, 378)
        self.rest(1.25)
        self.type("0")
        self.rest(1.5)
        self.click(448, 339)
        self.type("90")
        self.rest(3.0)
        self.drag((572, 370), (487, 370), 0.44)
        self.type("Screen Mesh")
        self.rest(0.75)
        self.click(620, 404)

    def hatch_angle(self):
        self.rest(0.65)
        self.click(446, 365, 2)
        self.type("45")
        self.rest(2.9)
        self.click(620, 409)

    def hatch_apply(self):
        self.shot("sheet")
        self.click(346, 201)
        self.rest(1.0)
        self.menu(263, 22, 279, 249)
        self.rest(1.2)
        self.click(600, 539)
        self.move(540, 437)
        self.shot("mesh")

    def overall(self):
        self.shot("sheet")
        self.click(28, 214, 2)
        self.rest(3.7)
        self.drag((347, 453), (347, 497), 1.55)
        self.rest(2.5)
        self.drag((537, 309), (586, 309), 1.3)

    def dimension_format(self):
        self.click(28, 61)
        self.click(445, 497)
        self.move(586, 360)
        self.x("keydown", "Shift_L", "click", 1, "keyup", "Shift_L")
        self.menu(151, 22, 170, 90)
        self.rest(2.0)
        self.click(354, 192)
        self.menu(427, 266, 446, 284, 0.65)

    def dimension_size(self):
        self.menu(342, 22, 346, 114, 0.65)
        self.click(353, 134)
        self.click(620, 523)
        self.rest(1.1)
        self.menu(151, 22, 181, 57)
        self.move(598, 506)

    def dimension_check(self):
        self.shot("sizes")
        self.rest(1.0)
        self.move(378, 494, 1.0)
        self.rest(2.2)
        self.move(586, 327, 1.0)

    def rail_span(self):
        self.shot("sheet")
        self.click(28, 215, 2)
        self.rest(3.0)
        self.key("m")
        self.rest(2.4)
        self.drag((153, 207), (189, 207), 1.5)
        self.rest(1.2)
        self.click(176, 135)
        self.move(276, 150)

    def rail_arrows(self):
        self.rest(2.4)
        self.click(28, 61)
        self.click(170, 135)
        self.menu(151, 22, 170, 90)
        self.rest(0.9)
        self.click(355, 162)
        self.click(354, 135)
        self.click(620, 563)
        self.click(177, 135)
        self.drag((175, 135), (240, 135), 1.2)
        self.click(618, 532)

    def caption(self):
        self.click(28, 78)
        self.menu(342, 22, 349, 130)
        self.menu(383, 22, 391, 57)
        self.click(153, 106)
        self.type("SEED-DRYING SCREEN")
        self.key("KP_Enter")
        self.click(28, 61)
        self.click(620, 552)

    def notes(self):
        self.click(28, 78)
        self.menu(342, 22, 349, 96)
        self.menu(382, 22, 405, 41)
        self.click(153, 539)
        self.type("13 x 9 in. clear opening", 84)
        self.key("Return")
        self.type("1/8 in. clearance at each cabinet edge", 84)
        self.key("KP_Enter")

    def pen(self):
        self.click(28, 61)
        self.click(630, 580)
        self.click(344, 165)
        self.rest(1.0)
        self.menu(263, 22, 288, 105)
        self.click(620, 570)

    def cut_check(self):
        self.move(542, 169)
        self.rest(4.0)
        self.move(474, 475, 1.5)

    def save(self):
        self.shot("full")
        self.menu(151, 22, 178, 314)
        self.click(40, 725, 2)
        self.type("125")
        self.key("Return")
        self.drag((1000, 401), (1000, 87), 1.2)
        self.rest(1.1)
        self.shot("save")
        self.menu(65, 22, 73, 121)
        self.rest(1.45)
        self.type("Seed-Drying Screen", 105)
        self.rest(0.85)
        self.click(613, 347)
        self.move(768, 648)

    def finish(self):
        self.shot("result")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    parser.add_argument("display")
    parser.add_argument("--record", action="store_true")
    parser.add_argument("--speed", type=int, choices=[1, 2], default=1)
    args = parser.parse_args()
    cues = [
        line.split("\t", 2)
        for line in HERE.joinpath("script.tsv").read_text().splitlines()
    ]
    Take(args.work.resolve(), args.display, args.record, args.speed).run(
        [(name, int(seconds), words)
         for name, seconds, words in cues]
    )


if __name__ == "__main__":
    main()
