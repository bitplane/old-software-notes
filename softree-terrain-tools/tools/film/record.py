#!/usr/bin/env python3
"""Drive and record the 640 x 480 Terrain 3.111B guest on an assigned X display."""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import time

import numpy as np

# Black outline samples and opaque white interior samples, relative to
# the Windows arrow's corner or the Terrain selection pointer's tip.
ARROW_BLACK = [(0, n) for n in range(0, 16, 2)] + [(n+1, n) for n in range(10)] + [(7, 10), (11, 10), (8, 13), (10, 17), (9, 19)]
ARROW_WHITE = [(1, 2), (1, 7), (2, 8), (3, 8), (5, 8), (6, 9)]
TRIANGLE_BLACK = [(0, 0), (-3, 1), (-6, 2), (-9, 3), (-12, 4), (-15, 5), (-18, 6), (-19, 7), (-2, 3), (-3, 7), (-5, 12), (-7, 19)]
TRIANGLE_WHITE = []


class Guest:
    def __init__(self, directory, fast):
        self.directory = directory
        self.fast = fast
        self.pointer = (320, 240)
        self.shots = []
        self.lines = []
        self.epoch = time.monotonic()

    def stamp(self):
        return time.monotonic() - self.epoch

    def pause(self, seconds):
        time.sleep(min(seconds, 0.23) if self.fast else seconds)

    def xdo(self, *args):
        subprocess.run(["xdotool", *map(str, args)], check=True, stdout=subprocess.DEVNULL)

    def key(self, *keys):
        self.xdo("key", "--clearmodifiers", "--delay", 120 if self.fast else 175, *keys)
        time.sleep(0.18)

    def type(self, value):
        self.xdo("type", "--clearmodifiers", "--delay", 85 if self.fast else 165, "--", value)
        time.sleep(0.15)

    def replace(self, value):
        self.key("Home", "shift+End")
        self.type(value)

    def frame(self):
        pixels = subprocess.check_output(
            ["import", "-window", "root", "-crop", "640x480+0+0", "-depth", "8", "rgb:-"]
        )
        return np.frombuffer(pixels, dtype=np.uint8).reshape(480, 640, 3)

    def spot(self):
        frame = self.frame()
        black = np.all(frame == 0, axis=2)
        white = np.all(frame == 255, axis=2)
        candidates = []
        for dark, light in [(ARROW_BLACK, ARROW_WHITE), (TRIANGLE_BLACK, TRIANGLE_WHITE)]:
            matches = np.ones((440, 600), dtype=bool)
            for dx, dy in dark:
                matches &= black[20+dy:460+dy, 20+dx:620+dx]
            for dx, dy in light:
                matches &= white[20+dy:460+dy, 20+dx:620+dx]
            rows, cols = matches.nonzero()
            candidates.extend(zip(cols + 20, rows + 20))
        if not candidates:
            return None
        def distance(point):
            return (point[0]-self.pointer[0])**2 + (point[1]-self.pointer[1])**2

        nearest = min(candidates, key=distance)
        if distance(nearest) <= 55**2:
            return nearest
        return None

    def move(self, x, y, tolerance=3):
        for _ in range(24):
            current = self.spot()
            if current is not None:
                self.pointer = current
            dx, dy = x - self.pointer[0], y - self.pointer[1]
            if max(abs(dx), abs(dy)) <= tolerance:
                return
            n = min(8, max(1, round(max(abs(dx), abs(dy)) / 10)))
            for i in range(n):
                remaining = n - i
                sx = max(-5, min(5, round(dx / (2 * remaining))))
                sy = max(-5, min(5, round(dy / (2 * remaining))))
                if sx or sy:
                    self.xdo("mousemove_relative", "--", sx, sy)
                    dx -= 2 * sx
                    dy -= 2 * sy
                    time.sleep(0.023 if self.fast else 0.044)
                    self.pointer = (self.pointer[0] + 2*sx, self.pointer[1] + 2*sy)
            time.sleep(.10)
        self.snapshot("pointer-error")
        raise RuntimeError(f"Pointer could not reach {(x, y)}. Last estimate {self.pointer}")

    def click(self, x, y, tolerance=3):
        self.move(x, y, tolerance)
        self.xdo("mousedown", 1)
        time.sleep(.12)
        self.xdo("mouseup", 1)
        time.sleep(.23)

    def shot(self, name, frame="full"):
        print(f"{self.stamp():6.2f}  {name}", flush=True)
        self.shots.append((self.stamp(), frame, name))
        if self.fast:
            self.snapshot(name)

    def snapshot(self, name):
        subprocess.run(
            ["import", "-window", "root", "-crop", "640x480+0+0", str(self.directory / f"{name}.png")],
            check=True,
        )

    def start_line(self, cue):
        self.lines.append((self.stamp(), cue))
        return self.stamp() + NARRATION[cue][1]

    def finish_line(self, until):
        self.pause(max(0, until - self.stamp()))

    def say(self, cue):
        self.finish_line(self.start_line(cue))

    def begin(self):
        windows = subprocess.check_output(
            ["xdotool", "search", "--onlyvisible", "--class", "dosbox-x"], text=True
        )
        window = windows.splitlines()[-1]
        self.xdo("windowmove", window, 0, 0)
        self.xdo("windowfocus", window)
        self.xdo("mousemove", 320, 240, "click", 1)
        for _ in range(12):
            frame = self.frame()
            if np.all(frame[[125, 227, 295, 345], [235, 451, 330, 525]] == 255):
                return
            self.key("Return", "Tab", "Return")
            time.sleep(.72)
        self.snapshot("startup-error")
        raise RuntimeError("Terrain did not reach the blank plan after startup.")

    def open_lane(self, filmed=False):
        self.key("alt+f", "o")
        self.type(r"C:\FILM\LANE.TER")
        if filmed:
            self.pause(1.2)
            self.shot("24a-loading", "skip")
        self.key("Return")
        time.sleep(.95)
        for _ in range(30):
            frame = self.frame()
            if np.all(frame[78, 210] == [0, 0, 170]):
                region = frame[189:242, 258:524]
                if np.count_nonzero(np.all(region == [0, 0, 170], axis=2)) > 190:
                    return
            time.sleep(.24)
        self.snapshot("reopen-error")
        raise RuntimeError("The saved plan did not redraw after Open.")

    def survey(self):
        self.shot("01-blank")
        line = self.start_line("ascii")
        self.pause(2.9)
        self.click(25, 27)
        self.pause(.55)
        self.click(70, 143)
        self.finish_line(line)
        self.key("Home", "Down")
        self.shot("02-import-type")
        self.say("rows")
        self.key("Return")
        self.pause(.65)
        self.type(r"C:\FILM\SURVEY.TXT")
        self.pause(.8)
        self.key("Return")
        time.sleep(.9)
        self.shot("03-survey")
        self.pause(1.3)
        self.key("alt+v", "Return")
        self.shot("04-scale", "scale")
        line = self.start_line("scale")
        self.pause(.9)
        self.replace("900")
        self.pause(.65)
        self.key("Tab", "Tab", "Tab", "Tab", "space")
        self.finish_line(line)
        self.key("Return")
        self.pause(.9)
        self.shot("05-north-arrow")
        self.click(488, 376)
        self.shot("05a-survey-detail", "map")
        line = self.start_line("barn")
        self.move(300, 335)
        self.pause(1.0)
        self.move(357, 243)
        self.finish_line(line)
        line = self.start_line("swale")
        self.move(553, 163)
        self.finish_line(line)

    def ditch(self):
        self.key("ctrl+f")
        self.shot("06-new-feature", "new")
        line = self.start_line("feature")
        self.pause(.75)
        self.type("ditch")
        self.finish_line(line)
        line = self.start_line("connected")
        self.move(278, 174)
        self.pause(2.5)
        self.move(308, 304)
        self.finish_line(line)
        self.click(308, 304)
        self.shot("07-point-dialog", "coordinate")
        self.point("20", "73", "102.40", "Head 102.40", "headxy", "headz", "comment")
        self.key("alt+a")
        self.pause(.9)
        self.shot("08-head-added", "coordinate")
        self.say("add")
        self.point("56", "65", "101.75", "Bend 101.75", "bendxy", "bendz", None)
        self.key("alt+a")
        self.pause(.8)
        self.shot("09-bend-added", "coordinate")
        self.point("96", "59", "101.10", "Outlet 101.10", "outletxy", "outletz", None)
        self.move(589, 380)
        self.shot("10-last-row", "coordinate")
        line = self.start_line("commit")
        self.pause(2.85)
        self.click(589, 380)
        self.finish_line(line)
        self.shot("11-ditch-drawn")
        self.pause(1.3)

    def point(self, x, y, z, comment, xy_cue, z_cue, comment_cue):
        self.lines.append((self.stamp(), xy_cue))
        self.type(x)
        self.key("Tab")
        self.pause(.9)
        self.type(y)
        self.key("Tab")
        self.pause(2.2)
        self.lines.append((self.stamp(), z_cue))
        self.type(z)
        self.pause(NARRATION[z_cue][1] - 1.2)
        self.key("Tab")
        if comment_cue:
            self.lines.append((self.stamp(), comment_cue))
        self.type(comment)
        self.pause(NARRATION[comment_cue][1] - 1.8 if comment_cue else 1.0)

    def labels(self):
        self.key("ctrl+l")
        self.shot("12-line-format", "line")
        line = self.start_line("blue")
        self.pause(.8)
        self.key("alt+Down", "Down", "Down", "Down", "Down")
        self.finish_line(line)
        self.key("Return")
        self.pause(.5)
        self.key("alt+e", "m", "Down", "Return")
        self.shot("13-label-format", "labels")
        line = self.start_line("comments")
        self.click(196, 302)
        self.replace("2")
        self.finish_line(line)
        self.click(319, 377)
        self.shot("14-advanced", "advanced")
        line = self.start_line("offset")
        self.click(348, 193)
        self.replace("0.55")
        self.pause(1.2)
        if np.any(np.all(self.frame()[289:294, 439:444] == 0, axis=2)):
            self.click(442, 291)
        self.finish_line(line)
        self.click(456, 122)
        self.shot("15-angle-and-font", "labels")
        line = self.start_line("angle")
        if not np.any(np.all(self.frame()[272:277, 272:277] == 0, axis=2)):
            self.click(275, 275)
        self.click(348, 302)
        self.replace("90")
        self.pause(.75)
        self.click(507, 270)
        self.replace("13")
        self.shot("16-labels-ready", "labels")
        self.finish_line(line)
        self.click(499, 377)
        self.pause(.8)
        self.shot("17-line-styled")
        self.click(488, 376)
        self.pause(2.0)

    def grade(self):
        self.move(260, 192, 2)
        self.click(260, 192, 2)
        self.shot("18-head", "stations")
        self.say("readhead")
        self.key("ctrl+n")
        self.shot("19-bend", "stations")
        self.say("readbend")
        self.key("ctrl+n")
        self.shot("20-outlet", "stations")
        self.say("readoutlet")
        self.shot("21-outlet-wide")
        self.say("fall")
        self.click(488, 376)
        self.shot("22-clear")
        self.pause(.7)

    def save(self):
        self.key("alt+f", "a")
        self.shot("23-save")
        self.lines.append((self.stamp(), "save"))
        self.type(r"C:\FILM\LANE.TER")
        self.pause(1.5)
        self.key("Return")
        self.pause(2.4)
        self.shot("24-saved")
        self.lines.append((self.stamp(), "reopen"))
        self.open_lane(filmed=True)
        self.shot("25-reopened")
        self.pause(3.9)
        self.shot("26-finished-detail", "map")
        self.say("final")
        self.pause(2.3)
        self.snapshot("filmed-reopen")

    def opener(self):
        self.move(235, 122)
        self.shot("opening-full")
        self.say("problem")
        self.shot("opening-map", "map")
        line = self.start_line("opening-swale")
        self.move(560, 146)
        self.finish_line(line)
        self.move(235, 122)
        self.shot("opening-title")
        self.say("intro")
        self.pause(.85)

    def capture(self, scene):
        self.shots.clear()
        self.lines.clear()
        raw = self.directory / f"{scene}.mkv"
        if raw.exists():
            raise FileExistsError(raw)
        with (self.directory / f"{scene}-capture.log").open("w") as log:
            recorder = subprocess.Popen(
                ["ffmpeg", "-hide_banner", "-loglevel", "info", "-n", "-f", "x11grab",
                 "-draw_mouse", "0", "-framerate", "30", "-video_size", "640x480",
                 "-i", f"{os.environ['DISPLAY']}+0,0", "-an", "-c:v", "libx264rgb",
                 "-threads", "3", "-preset", "ultrafast", "-crf", "0", str(raw)],
                stdin=subprocess.PIPE, stdout=log, stderr=log,
            )
            try:
                time.sleep(.5)
                if recorder.poll() is not None:
                    raise RuntimeError(f"Capture failed. See {log.name}")
                self.epoch = time.monotonic() - .5
                if scene == "opener":
                    self.opener()
                else:
                    self.survey()
                    self.ditch()
                    self.labels()
                    self.grade()
                    self.save()
                self.shots.append((self.stamp(), "end", "end"))
            finally:
                if recorder.poll() is None:
                    recorder.communicate(b"q\n", timeout=15)
        if recorder.returncode:
            raise RuntimeError(f"Capture failed. See {log.name}")
        (self.directory / f"{scene}.json").write_text(
            json.dumps({"shots": self.shots, "lines": self.lines}, indent=2) + "\n"
        )


# Speech is broken at the actions it describes. The second value is the
# time allowed for the utterance, including a beat before the next action.
NARRATION = {
    "problem": ("Every hard rain takes a little more gravel out of this lane. Before we open a ditch, I want to see where it'll empty.", 11.5),
    "opening-swale": ("That crooked line at the far end is the swale we have to reach.", 6.8),
    "intro": ("This is Softree Terrain Tools three point eleven, for Windows three point one, from the year two thousand.", 8.8),
    "ascii": ("I've got the field survey in a text file. Under File, I'll choose Import.", 6.5),
    "rows": ("Here's Softree Terrain ASCII. Each row gives the line a name, then the station, two map coordinates, and a height. Terrain joins the rows that belong to the same line.", 13.0),
    "barn": ("There's the barn and its drive. The two long lines are the edges of the lane.", 7.8),
    "scale": ("I'll bring the view in to one to nine hundred, and put north on the plan.", 7.5),
    "swale": ("The water has to get to the swale at the east end.", 5.5),
    "feature": ("I'll make one new feature and call it ditch.", 4.4),
    "connected": ("Connected gives me a line through the points. Elevations lets me give each one a height. I'll use the keyboard for the numbers.", 9.8),
    "headxy": ("Twenty east, seventy-three north.", 3.7),
    "headz": ("At the head, the ditch bottom is a hundred and two point four zero metres.", 7.0),
    "comment": ("I'll put that height in the comment, too. That's what I want printed beside the point.", 8.4),
    "add": ("Add takes the point into the list and gives me another row.", 5.8),
    "bendxy": ("Fifty-six east, sixty-five north.", 3.7),
    "bendz": ("The bottom at the bend is a hundred and one point seven five.", 6.5),
    "outletxy": ("Ninety-six east, fifty-nine north.", 3.7),
    "outletz": ("That's where the swale starts. The survey puts it at a hundred and one point one zero.", 7.9),
    "commit": ("That's the last point. I choose O K to take it into the drawing.", 6.5),
    "blue": ("I'll give the ditch a blue line so I can tell it from the survey.", 7.2),
    "comments": ("In Labels I'll use the comments at the feature points.", 5.4),
    "angle": ("Ninety degrees from vertical lays the words across the plan. A size of thirteen makes them easier to read.", 9.2),
    "offset": ("In Advanced, I lift the words a little and turn off the connector, so the words sit clear of the line.", 9.3),
    "readhead": ("I pick the head. Station zero. The exact height is in the label, a hundred and two point four zero.", 9.3),
    "readbend": ("Control N moves to the next point. At the bend the bottom is sixty-five centimetres lower. I check the middle to make sure there isn't a hump.", 12.0),
    "readoutlet": ("Control N again. The outlet is sixty-five centimetres lower still, at station seventy-seven point three.", 8.5),
    "fall": ("That's a metre and thirty centimetres of fall over the two reaches. The ditch meets the swale at the surveyed height.", 9.4),
    "save": ("I'll save the plan as Lane.", 3.2),
    "reopen": ("I'll open it again and see whether the line and all three marks came back.", 7.4),
    "final": ("There they are. The next man can find the head, the bend, and the height where the ditch comes out.", 8.4),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("action", choices=["rehearse", "film", "opener", "clean"])
    args = parser.parse_args()
    if not re.fullmatch(r":\d{2,}", os.environ.get("DISPLAY", "")):
        parser.error("Set DISPLAY to your assigned hidden X display.")
    guest = Guest(args.directory, args.action in {"rehearse", "clean"})
    guest.begin()
    if args.action == "clean":
        guest.open_lane()
        guest.snapshot("cold-reopen")
    elif args.action == "opener":
        guest.open_lane()
        guest.capture("opener")
    elif args.action == "film":
        guest.capture("film")
        guest.capture("opener")
    else:
        guest.survey()
        guest.ditch()
        guest.labels()
        guest.grade()
        guest.save()


if __name__ == "__main__":
    main()
