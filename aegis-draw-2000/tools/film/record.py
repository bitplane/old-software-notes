#!/usr/bin/env python3
"""Record the Amiga drawing, with timed input and narration cues."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import time
import wave


CHAPTERS = {
    "opening": "The split cover",
    "start": "A blank sheet",
    "format": "Set out the sheet",
    "arc": "Cut the round edge",
    "notch": "Cut the notch",
    "holes": "Drill for the handle",
    "hanger": "Check the hanger",
    "dimensions": "Mark the sizes",
    "notes": "Write the shop notes",
    "save": "Save and reopen",
}
ZOOMS = {
    "full": (50, 18, 858, 510),
    "hanger": (224, 48, 232, 142),
    "width": (218, 48, 244, 148),
    "span": (211, 215, 258, 154),
}


# Added over the repeated projection entries and the title rule.
PICKUPS = {
    "With Line, I'll carry the two hole centers down a little. That gives the measurement a clear place to sit.": (
        8.4, "projection-angle.wav", "Ninety degrees at the end sends each line straight up."),
    "Two shorter lines carry the sides of the notch up above the cut.": (
        6.3, "projection-points.wav", "Use the same X values as the notch sides. Five point one, and seven point nine."),
    "Smaller letters will do for the shop notes. I'll put a thin rule under the title.": (
        9.7, "title-rule.wav", "The rule starts at twelve, just to the right of the lid. Zero degrees keeps it level."),
}


def ffmpeg(*args):
    return ["ffmpeg", "-hide_banner", "-loglevel", "warning", *map(str, args)]


class Draw:
    def __init__(self):
        self.x, self.y = map(int, self.position())

    def position(self):
        output = subprocess.check_output(["xdotool", "getmouselocation"], text=True)
        return [field.split(":")[1] for field in output.split()[:2]]

    def xdo(self, *args):
        subprocess.run(["xdotool", *map(str, args)], check=True, timeout=20)

    def move(self, x, y, seconds=0.38):
        if (self.x, self.y) == (x, y):
            return
        steps = max(4, round(seconds / 0.035))
        args = []
        for index in range(1, steps + 1):
            progress = index / steps
            ease = progress * progress * (3 - 2 * progress)
            args += ["mousemove", round(self.x + (x-self.x)*ease),
                     round(self.y + (y-self.y)*ease), "sleep", seconds / steps]
        self.xdo(*args)
        self.x, self.y = x, y

    def click(self, x, y):
        self.move(x, y)
        self.xdo("mousedown", 1, "sleep", 0.12, "mouseup", 1)
        time.sleep(0.24)

    def keys(self, *args):
        subprocess.run(["tools/input.py", *args], check=True)

    def text(self, value):
        self.keys("@" + value)

    def field(self, x, y, value):
        self.click(x, y)
        self.keys("ctrl+x", "@" + value)
        time.sleep(0.35)

    def menu(self, heading, y, item_x=None, child=None):
        self.move(heading, 25)
        self.xdo("mousedown", 3)
        time.sleep(0.55)
        self.move(item_x or heading, y, 0.48)
        time.sleep(0.55)
        if child:
            x, child_y = child
            self.move(x, y, 0.35)
            self.move(x, child_y, 0.35)
            time.sleep(0.48)
        self.xdo("mouseup", 3)
        time.sleep(0.45)

    def tool(self, y):
        self.menu(258, y, 278)

    def weight(self, y):
        self.menu(455, 51, 469, (600, y))

    def color(self, x, y):
        self.menu(704, y, x)

    def number(self, value, readback=0.75):
        self.move(340, 216)
        self.keys("Escape")
        time.sleep(0.4)
        self.field(440, 42, value)
        time.sleep(readback)
        self.keys("Return")
        time.sleep(0.65)

    def font(self, width, height):
        self.menu(455, 158)
        self.field(182, 136, width)
        self.field(380, 136, height)
        self.click(124, 172)

    def layer(self, x):
        self.menu(605, 38, 550)
        self.click(x, 86)
        self.click(327, 200)

    def letter(self, y, value):
        self.click(551, y)
        self.text(value)
        self.keys("Return")
        time.sleep(0.55)

    def drawer(self):
        self.field(635, 89, "Data:Drawings")
        self.keys("Return")
        time.sleep(0.8)

    def filename(self):
        self.field(560, 176, "SAPLID")
        self.click(322, 234)
        time.sleep(1.2)


class Take:
    def __init__(self, directory, speak, mode):
        self.directory = directory
        self.speak = speak
        self.mode = mode
        self.ui = Draw() if mode == "record" else None
        self.clips = []
        self.cues = []
        self.chapter = mode
        self.started = time.monotonic()

    def elapsed(self):
        return time.monotonic() - self.started

    def frame(self, name="full"):
        self.clips.append({"time": round(self.elapsed(), 3), "view": name})

    def beat(self, text, action=None, *, delay=0.4, tail=0.6):
        print(f"{self.elapsed():6.1f} {self.chapter}: {text}", flush=True)
        if self.mode == "prepare":
            self.cues.append({"chapter": self.chapter, "text": text})
            return
        index = len(self.cues) + 1
        wav = self.directory / "voice" / f"{index:02}.wav"
        with wave.open(str(wav)) as sound:
            duration = sound.getnframes() / sound.getframerate()
        start = self.elapsed() + 0.30
        self.cues.append({"chapter": self.chapter, "time": round(start, 3),
                          "file": wav.name, "text": text})
        if action:
            time.sleep(delay)
            action()
        time.sleep(max(tail, start + duration + tail - self.elapsed()))

    def run(self, sequence):
        if self.mode == "prepare":
            sequence(self)
            voice = self.directory / "voice"
            voice.mkdir(parents=True, exist_ok=True)
            with (self.directory / "voice.log").open("w") as log:
                for index, cue in enumerate(self.cues, 1):
                    subprocess.run([self.speak, voice / f"{index:02}.wav", cue["text"], "1.07"],
                                   stdout=log, stderr=log, check=True)
            return

        capture = self.directory / "capture.mkv"
        if capture.exists():
            raise SystemExit(f"Move the earlier take first: {capture}")
        log = (self.directory / "capture.log").open("w")
        command = ffmpeg(
            "-thread_queue_size", 256, "-f", "x11grab", "-framerate", 30,
            "-video_size", "960x720", "-draw_mouse", 0, "-i", os.environ["DISPLAY"],
            "-an", "-c:v", "libx264", "-threads", 4, "-preset", "ultrafast", "-crf", 12,
            "-pix_fmt", "yuv444p", capture
        )
        process = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=log, stderr=log)
        self.started = time.monotonic()
        try:
            time.sleep(1.0)
            if process.poll() is not None:
                raise RuntimeError(f"Capture failed. See {log.name}.")
            self.frame()
            sequence(self)
            end = round(self.elapsed(), 3)
        finally:
            if process.poll() is None:
                process.communicate(input=b"q\n", timeout=15)
            log.close()
        if process.returncode:
            raise RuntimeError(f"Capture failed. See {log.name}.")
        (self.directory / "timeline.json").write_text(json.dumps(
            {"clips": self.clips, "cues": self.cues, "end": end}, indent=2) + "\n")


def opening(take):
    ui = take.ui
    take.chapter = "opening"
    take.beat("The lid split on the maple sap bucket. I'll cut a fresh one. It's ten inches across.",
              lambda: ui.move(565, 163, 1.05), tail=0.65)
    take.beat("The notch goes on the tree side where the hanger comes through. The two small holes are for a wire handle.",
              lambda: (ui.move(337, 120, 0.9), time.sleep(2.0), ui.move(262, 257, 0.85),
                       time.sleep(0.9), ui.move(418, 257, 0.9)), tail=0.9)


def drawing(take):
    ui = take.ui
    take.chapter = "start"
    take.beat("This is Aegis Draw Two Thousand, version one, on the Amiga. I'll draw the lid flat, then see how much room there is around the old hanger.",
              lambda: ui.move(339, 211, 0.85))
    take.chapter = "format"
    take.beat("Hold the right mouse button to bring down the menus. Under Options, choose Format.",
              lambda: ui.menu(455, 145), delay=2.65)
    take.beat("Nineteen by thirteen and a half gives me room for the lid and a few notes. Each unit is an inch.",
              lambda: (ui.field(181, 136, "19"), ui.field(382, 136, "13.5"),
                       time.sleep(1.0), ui.click(126, 170)))
    take.beat("Under Display, choose Full Display to fit the sheet. Then take out the grid.",
              lambda: (ui.menu(350, 51, 357), time.sleep(0.8), ui.menu(350, 65, 357)))
    take.beat("Under Preferences, turn off Grid Snap and Data Snap. I'll want the pointer free when I place the lettering.",
              lambda: (ui.menu(605, 78, 553, (660, 92)), ui.menu(605, 92, 553, (660, 105))))
    take.chapter = "arc"
    take.beat("Pick a white pen and set the line one step heavier. Under Tools, take Arc.",
              lambda: (ui.color(697, 106), ui.weight(57), ui.tool(91)))
    take.beat("With the pointer over the sheet, press Escape. The strip asks for a center, a radius, and the start and end angles.",
              lambda: (ui.move(340, 216), ui.keys("Escape")), delay=1.0)
    take.beat("The center goes at six and a half each way. A five-inch radius gives us ten inches across.",
              lambda: ui.field(440, 42, "6.5,6.5,5,"))
    take.beat("These angles start left of the top and go the long way round to the right. Press Return and there's the round edge.",
              lambda: (ui.text("106.2602,73.7398"), time.sleep(2.4), ui.keys("Return")), tail=1.0)
    take.chapter = "notch"
    take.beat("Now take Polygon. I'll give it four points, starting at the left end of the arc.",
              lambda: (ui.tool(65), ui.move(340, 216), ui.keys("Escape"),
                       time.sleep(0.43), ui.field(440, 42, "5.1,11.3,")))
    take.beat("Come down, go across, and go back up to the other end. Four points make the three sides.",
              lambda: ui.text("5.1,9.75,7.9,9.75,7.9,11.3"))
    take.beat("Leave the first point off the end of the list. That keeps a line from closing the mouth of the notch.",
              lambda: (ui.keys("Return"), time.sleep(1.0), ui.move(286, 88), ui.move(286, 141, 0.65),
                       ui.move(395, 141, 0.85), ui.move(395, 89, 0.65)), delay=1.8)
    take.chapter = "holes"
    take.beat("Choose Circle and press Escape again. The left hole goes two inches from the middle. One eighth for the radius makes a quarter-inch drill hole.",
              lambda: (ui.tool(105), time.sleep(1.2), ui.number("4.5,6.5,0.125", 1.45),
                       ui.move(262, 257, 0.75)), tail=1.0)
    take.beat("Make the same hole two inches to the right. Both are on the same line, so the legs of the wire will be four inches apart.",
              lambda: (ui.number("8.5,6.5,0.125", 1.25), ui.move(418, 257, 0.75)))
    take.chapter = "hanger"
    take.beat("The cut is on A zero. Under Preferences, choose Layer and put the hanger on B zero. Give it a blue pen and a thin line.",
              lambda: (ui.layer(310), ui.color(783, 64), ui.weight(51)), delay=1.8)
    take.beat("Take Rectangle. Give it the lower left corner, then the width and height. The hanger is two and a half inches wide.",
              lambda: (ui.tool(51), ui.number("5.25,10.25,2.5,1.5", 1.25)))
    take.frame("hanger")
    take.beat("There's fifteen hundredths of an inch on each side, and half an inch below.",
              lambda: (ui.move(288, 103, 0.6), time.sleep(1.1), ui.move(391, 103, 0.75),
                       time.sleep(0.75), ui.move(338, 131, 0.6)), tail=0.55)
    take.frame()
    take.beat("I'll put the sizes on C zero. Under Display, choose Layers Shown and take B zero out of the view. The hanger stays in the drawing.",
              lambda: (ui.layer(326), ui.menu(350, 131, 357), time.sleep(0.55), ui.click(311, 86),
                       ui.click(326, 200), time.sleep(1.2)))
    take.chapter = "dimensions"
    take.beat("Pick a peach pen. In Options, set the Font Size to point two eight wide and point four nine high.",
              lambda: (ui.color(783, 86), ui.font("0.28", "0.49")))
    take.beat("With Line, I'll carry the two hole centers down a little. That gives the measurement a clear place to sit.",
              lambda: (ui.tool(38), ui.number("4.5,5.18,0.95,90"), ui.number("8.5,5.18,0.95,90")))
    take.beat("Two shorter lines carry the sides of the notch up above the cut.",
              lambda: (ui.number("5.1,11.38,0.57,90"), ui.number("7.9,11.38,0.57,90")))
    take.beat("Under Tools, take Dimension. Give it the first point, the length, and zero for straight across.",
              lambda: (ui.tool(145), ui.number("4.5,5.35,4,0", 1.15)))
    take.frame("span")
    take.beat("There's four inches from the center of one hole to the center of the other.",
              lambda: (ui.move(262, 283, 0.55), ui.move(419, 283, 1.0), ui.move(454, 317, 0.5)))
    take.frame()
    take.beat("Do the same across the mouth of the notch, using two point eight for the length.",
              lambda: ui.number("5.1,11.78,2.8,0", 1.25))
    take.frame("width")
    take.beat("There's the two point eight above the cut. The blue hanger we measured was two and a half.",
              lambda: (ui.move(286, 72, 0.65), ui.move(394, 72, 0.95), ui.move(428, 130, 0.65)))
    take.frame()
    take.chapter = "notes"
    take.beat("The drawing needs a name. Set the letters a little bigger, and choose Text.",
              lambda: (ui.font("0.40", "0.78"), ui.tool(131)))
    take.beat("Click where the first letter goes. Type Sap Bucket Lid and press Return.",
              lambda: ui.letter(130, "SAP BUCKET LID"), tail=0.9)
    take.beat("Smaller letters will do for the shop notes. I'll put a thin rule under the title.",
              lambda: (ui.font("0.29", "0.55"), ui.tool(38), ui.number("12,9.65,6.2,0"), ui.tool(131)))
    take.beat("Ten inches for the blank. Two point eight for the notch.",
              lambda: (ui.letter(179, "10 IN. ROUND BLANK"), ui.letter(215, "2.8 IN. NOTCH")))
    take.beat("Two quarter-inch drill holes. Four inches on center for the handle.",
              lambda: (ui.letter(251, "2 X 1/4 IN. DRILL"), ui.letter(286, "4 IN. ON CENTER")))
    take.chapter = "save"
    take.beat("Under Project, choose Save As, then Drawing. Set the drawer to Data, Drawings. I'll call the file Sap Lid.",
              lambda: (ui.menu(94, 78, child=(220, 78)), ui.drawer(), ui.filename()))
    take.beat("Now choose Open, then Drawing. I've saved it, so I can let the program close the copy on the screen.",
              lambda: (ui.menu(90, 51, child=(220, 51)), time.sleep(0.45), ui.click(92, 120)))
    take.beat("Back in the same drawer, open Sap Lid. The cut, the dimensions, and the notes all came back.",
              lambda: (ui.drawer(), ui.click(314, 104), ui.click(322, 234),
                       time.sleep(1.2), ui.move(62, 519)), tail=0.95)
    take.beat("I'll lay out the two holes from the middle. Before I cut the notch, I'll hold the blank right up to the hanger and see where it lands.",
              tail=2.4)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("prepare", "record"))
    parser.add_argument("sequence", choices=("opening", "drawing"))
    parser.add_argument("--speak", type=Path, required=True)
    parser.add_argument("--directory", type=Path, required=True)
    args = parser.parse_args()
    args.directory.mkdir(parents=True, exist_ok=True)
    Take(args.directory, args.speak, args.mode).run({"opening": opening, "drawing": drawing}[args.sequence])
    if args.mode == "prepare" and args.sequence == "drawing":
        for _, filename, text in PICKUPS.values():
            subprocess.run([args.speak, args.directory / "voice" / filename, text, "1.07"], check=True)


if __name__ == "__main__":
    main()
