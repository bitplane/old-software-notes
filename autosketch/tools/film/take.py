"""Reproduce the filmed harness sign in AutoSketch 5.01."""
import argparse
from contextlib import contextmanager
import json
from pathlib import Path
import time

from narrate import duration
from screen import (
    click, drag, draw, exact, fit, hover, key, leave, menu, move, point,
    replace, shot, start_capture, stop_capture, type_text, wait, windows, x,
)

HERE = Path(__file__).resolve().parent
FULL = None
MENUS = (704, 396, 0, 0)
SCALE = (896, 504, 192, 232)
XY = (704, 396, 280, 280)
WHOLE = (1216, 684, 12, 214)
OPENING_HOLES = (864, 486, 186, 217)
HOLES = (896, 504, 180, 222)
SPACING = (832, 468, 195, 230)
WIDTH = (1216, 684, 12, 243)
HEIGHT = (864, 486, 346, 312)
DIAMETER = (640, 360, 598, 251)
SAVE_FIELDS = (576, 324, 352, 514)


def pen(color=None, width=None):
    if color:
        click(193, 92)
        hover(215, {"black": 153, "red": 324}[color], .55)
        click(215, {"black": 153, "red": 324}[color])
    if width:
        click(297, 92)
        click(314, {"thinnest": 153, "thin": 172}[width])


def labels(text, xx, yy):
    draw(219)
    exact()
    point(xx, yy)
    type_text(text)
    key("Return")
    leave()


def open_scale():
    click(135, 36)
    hover(194, 74, .6)
    click(194, 74)
    click(554, 300)


class Take:
    def __init__(self, folder, voice):
        self.folder = folder
        self.voice = voice
        self.timeline = []
        self.section = None
        self.origin = 0
        self.crop = FULL

    def elapsed(self):
        return time.monotonic() - self.origin

    @contextmanager
    def chapter(self, section):
        self.section = section
        self.crop = FULL
        started = time.monotonic()
        process = start_capture(self.folder / f"{section}.mkv")
        # x11grab timestamps its first frame as zero. Account for ffmpeg startup.
        self.origin = started + .15
        try:
            yield
        finally:
            stop_capture(process)
            (self.folder / "timeline.json").write_text(
                json.dumps(self.timeline, indent=2) + "\n")

    @contextmanager
    def beat(self, name, crop=FULL, lead=.35, tail=1.25):
        start = self.elapsed()
        frames = [{"at": start, "crop": crop}]
        self.beat_frames = frames
        self.crop = crop
        print(f"{self.section} {name} at {start:.2f}", flush=True)
        yield
        if "Wine Debugger" in windows() or "Program Error" in windows():
            raise RuntimeError(f"AutoSketch stopped during cue {name}")
        length = duration(self.voice / f"{name}.wav")
        target = start + lead + length + tail
        time.sleep(max(.16, target - self.elapsed()))
        self.timeline.append({
            "cue": name,
            "source": self.section,
            "start": start,
            "end": self.elapsed(),
            "voice": lead,
            "frames": frames,
        })

    def frame(self, crop):
        if crop != self.crop:
            self.beat_frames.append({"at": self.elapsed(), "crop": crop})
            self.crop = crop


def opening(take):
    key("ctrl+o")
    replace(r"C:\FILM\opening-face.skf")
    key("Return")
    wait(1)
    fit()
    move(1159, 372)
    with take.chapter("A"):
        with take.beat("A1", WHOLE, lead=.65, tail=1.4):
            wait(3.3)
            take.frame(OPENING_HOLES)
            hover(334, 428, 1.1)
            hover(904, 428, 1.6)
        with take.beat("A2", WHOLE, tail=2.15):
            move(1167, 768)
    click(1271, 35)
    wait(.75)


def outline(take):
    with take.chapter("BCD"):
        with take.beat("B1", lead=.35, tail=1.25):
            wait(2.7)
            take.frame(MENUS)
            open_scale()
        with take.beat("B2", SCALE, tail=1.55):
            hover(646, 490, 2.2)
            click(758, 490)
            replace("5in")
            key("Tab")
            hover(760, 490, 1.65)
            click(711, 688)
        with take.beat("C1", MENUS, tail=1.05):
            wait(2.6)
            draw(74, 74)
            wait(.95)
            take.frame(FULL)
            exact()
        with take.beat("C2", XY, tail=1.25):
            hover(558, 473, .6)
            point(7, 14)
            hover(607, 537, 1.15)
        with take.beat("C3", XY, lead=.2, tail=1.2):
            point(31, 14)
            take.frame(FULL)
            wait(1.7)
            point(7, 2)
            point(31, 2)
            leave()
        with take.beat("D1", MENUS, tail=.9):
            wait(.6)
            draw(100, 100)
            take.frame(FULL)
            exact()
            take.frame(XY)
            point(31, 2)
            wait(.65)
            point(37, 8)
        with take.beat("D2", FULL, tail=.6):
            point(31, 14)
            wait(1)
            point(7, 14)
            point(1, 8)
            point(7, 2)
            leave()
        with take.beat("D3", FULL, tail=1.55):
            wait(2.2)
            click(96, 36)
            hover(129, 220, .8)
            click(129, 220)
            key("ctrl+r")
            take.frame(WHOLE)
            move(40, 286)


def paint_and_holes(take):
    with take.chapter("EF"):
        with take.beat("E1", WHOLE, tail=.6):
            hover(214, 366, 1.5)
            take.frame(MENUS)
            pen("red", "thin")
        with take.beat("E2", FULL, tail=.95):
            draw(74, 74)
            exact()
            point(7, 13.5)
            point(31, 13.5)
            point(7, 2.5)
            point(31, 2.5)
            leave()
        with take.beat("E3", FULL, tail=.95):
            draw(100, 100)
            exact()
            point(31, 2.5)
            point(36.5, 8)
            point(31, 13.5)
            point(7, 13.5)
            point(1.5, 8)
            point(7, 2.5)
            leave()
            take.frame(WHOLE)
            wait(1)
        with take.beat("F1", MENUS, tail=.8):
            pen("black", "thinnest")
            draw(117, 117)
            take.frame(FULL)
            exact()
        with take.beat("F2", XY, tail=1.15):
            point(10, 12)
            wait(1.7)
            point(10.25, 12)
            leave()
            take.frame(HOLES)
            hover(359, 433, 1.25)
        with take.beat("F3", FULL, tail=.82):
            click(343, 430)
            take.frame(MENUS)
            menu(62, 305, 399, submenu=284)
            wait(.7)
            click(13, 123)
            hover(31, 123, .62)
        with take.beat("F4", XY, tail=1.6):
            exact()
            click(565, 473)
            point(19, 5)
            wait(.75)
            point(19, 12)
            leave()
            take.frame(HOLES)
            hover(919, 429, 1.4)


def lettering(take):
    with take.chapter("G"):
        with take.beat("G1", FULL, tail=.9):
            pen("red")
            labels("HARNESS", 19, 7.2)
        with take.beat("G2", FULL, tail=.8):
            click(633, 574)
            take.frame(MENUS)
            click(203, 124)
            key("g", "Down", "Return")
            wait(.9)
            click(250, 124)
            replace("0.65in")
            key("Return")
        with take.beat("G3", MENUS, tail=1.25):
            click(427, 124)
            hover(477, 164, .75)
            click(477, 164)
            key("Escape", "ctrl+r")
            take.frame(WHOLE)
        with take.beat("G4", FULL, tail=.85):
            labels("R E P A I R", 19, 4.5)
            click(625, 660)
            click(285, 124)
            replace("0.28in")
            key("Return", "Escape", "ctrl+r")
            take.frame(WHOLE)
        with take.beat("G5", FULL, tail=2):
            pen(width="thin")
            draw(74, 74)
            exact()
            point(8, 5.2)
            point(13.25, 5.2)
            point(24.75, 5.2)
            point(30, 5.2)
            leave()
            take.frame(WHOLE)


def dimensions(take):
    with take.chapter("H"):
        with take.beat("H1", MENUS, tail=.65):
            pen("black", "thinnest")
            wait(1.7)
            draw(236, 236)
            take.frame(FULL)
            exact()
        with take.beat("H2", XY, tail=1.75):
            hover(702, 586, 1.25)
            click(702, 586)
            take.frame(SPACING)
            hover(343, 430, 1.15)
            click(343, 430)
            hover(913, 430, 1.2)
            click(913, 430)
            leave()
            move(957, 458)
        with take.beat("H3", FULL, tail=.85):
            draw(236, 236)
            exact()
            point(37, 8)
            point(1, 8)
            leave()
            take.frame(WIDTH)
        with take.beat("H4", WIDTH, tail=1.3):
            click(420, 714, count=2)
            key("s")
            wait(2.2)
            drag(420, 714, 420, 820)
            leave()
            key("ctrl+r")
        with take.beat("H5", FULL, tail=1.4):
            draw(236, 253)
            exact()
            point(31, 14)
            point(31, 2)
            leave()
            click(96, 36)
            click(123, 99)
            click(620, 556)
            key("Escape")
            take.frame(HEIGHT)
            click(890, 515, count=2)
            key("s")
            drag(890, 515, 945, 515)
            leave()
            fit()
        with take.beat("H6", FULL, tail=1.8):
            draw(236, 355)
            take.frame(DIAMETER)
            hover(830, 445, .55)
            x("keydown", "Control_L")
            try:
                click(830, 445)
            finally:
                x("keyup", "Control_L")
            leave()
            click(945, 402, count=2)
            key("s")
            drag(863, 404, 875, 341)
            leave()
            key("ctrl+r")
            hover(982, 338, .75)


def closing(take, name):
    with take.chapter("I"):
        with take.beat("I1", SAVE_FIELDS, tail=2.0):
            key("ctrl+s")
            wait(.65)
            replace(name)
            wait(.78)
            key("Return")
            wait(.65)
            take.frame(FULL)
            click(1271, 35)
            take.frame(SAVE_FIELDS)
            key("ctrl+o")
            wait(.45)
            replace(name)
            wait(.58)
            key("Return")
            wait(.7)
            fit()
            take.frame(WHOLE)
        with take.beat("I2", WHOLE, tail=4.5):
            move(1219, 870)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--capture", type=Path, required=True)
    parser.add_argument("--voice", type=Path, default=HERE / "voice")
    parser.add_argument("--name", default="harness-sign.skf")
    parser.add_argument("--part", choices=("all", "first", "last"), default="all")
    args = parser.parse_args()
    args.capture.mkdir(parents=True, exist_ok=True)
    take = Take(args.capture, args.voice)
    if args.part in {"all", "first"}:
        for chapter in (opening, outline, paint_and_holes):
            chapter(take)
    if args.part == "last":
        take.timeline = json.loads((args.capture / "timeline.json").read_text())
    if args.part in {"all", "last"}:
        lettering(take)
        dimensions(take)
        closing(take, args.name)
        shot(str(args.capture / "reopened.png"))


if __name__ == "__main__":
    main()
