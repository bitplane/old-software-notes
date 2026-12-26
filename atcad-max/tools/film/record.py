#!/usr/bin/env python3
"""Record timed ATcad Max takes from the FS-UAE window on a hidden display."""
import argparse
from contextlib import contextmanager
import math
import os
from pathlib import Path
import queue
import re
import subprocess
from threading import Thread
from time import monotonic, sleep
import wave

SCRIPTS = Path(__file__).resolve().parent
FPS = 30
LEAD = 0.30


def xdo(*args):
    return subprocess.check_output(["xdotool", *map(str, args)], text=True).strip()


class Editor:
    def __init__(self, window):
        self.window = window
        xdo("windowfocus", window)
        self.position = (115, 23)
        xdo("mousemove", "--window", self.window, *self.position)

    def move(self, x, y, speed=1):
        dx, dy = x - self.position[0], y - self.position[1]
        length = math.hypot(dx, dy)
        if length == 0:
            return
        span = min(0.84, 0.13 + length / 1700) / speed
        steps = max(1, round(span * 54))
        events = []
        for step in range(1, steps + 1):
            t = step / steps
            eased = t * t * (3 - 2 * t)
            px = round(self.position[0] + dx * eased)
            py = round(self.position[1] + dy * eased)
            events.extend(["mousemove", "--window", self.window, px, py, "sleep", span / steps])
        xdo(*events)
        self.position = x, y

    def jump(self, x, y):
        xdo("mousemove", "--window", self.window, x, y)
        self.position = x, y

    def click(self, x, y):
        self.move(x, y)
        xdo("sleep", 0.12, "mousedown", 1, "sleep", 0.11, "mouseup", 1, "sleep", 0.14)

    def key(self, *keys):
        xdo("key", "--delay", 90, *keys)

    def type(self, value, delay=72):
        xdo("type", "--clearmodifiers", "--delay", delay, "--", value)

    def tool(self, x, y):
        self.move(115, 23, speed=1.5)
        sleep(0.18)
        self.click(x, y)

    def point(self, x, y, pause=0.12):
        self.click(1187, 695)
        self.type(str(x))
        self.key("Return")
        sleep(pause)
        self.type(str(y))
        self.key("Return")
        sleep(0.15)

    def circle(self, radius, pause=0.45):
        self.point(265, 155)
        sleep(pause)
        self.point(265 + radius, 155)

    def field(self, x, y, value):
        self.click(x, y)
        self.type(str(value))
        self.key("Return")
        sleep(0.15)

    def file_name(self, value):
        self.click(128, 127)
        self.key("Super_R+x")
        self.type(value)
        self.click(68, 143)
        sleep(0.38)

    def insert(self, after_tool=lambda: None):
        self.tool(70, 22)
        after_tool()
        self.point(265, 155)
        sleep(0.25)
        self.file_name("spoke.ats")

    def precise_point(self, x, y):
        # The editor polls the mouse while entering numbers. Arrive at the
        # status field without passing across the active drawing area.
        self.jump(1187, 695)
        xdo("sleep", 0.16, "mousedown", 1, "sleep", 0.12, "mouseup", 1, "sleep", 0.12)
        self.type(str(x), 40)
        self.key("Return")
        sleep(0.10)
        self.type(str(y), 40)
        self.key("Return")
        sleep(0.13)

    def rotate_box(self):
        self.point(265, 155)
        sleep(0.37)
        self.point(370, 220)

    def angle(self, angle, hold=0.30):
        self.click(540, 343)
        self.type(str(angle), 110)
        sleep(hold)
        self.key("Return")
        sleep(0.22)

    def text_format(self, height, width):
        self.tool(491, 22)
        self.field(660, 319, height)
        self.field(660, 335, width)
        self.click(583, 375)

    def label(self, y, value):
        self.tool(10, 126)
        self.point(425, y)
        self.field(540, 343, value)

    def screenshot(self, destination):
        subprocess.run(["import", "-window", self.window, destination], check=True)


class Take:
    def __init__(self, root, name, clock, cues):
        self.root, self.name, self.clock = root, name, clock
        self.cues = iter(cues)
        self.timeline = (root / f"takes/{name}.tsv").open("w", buffering=1)

    def mark(self, cue):
        time = monotonic() - self.clock
        self.timeline.write(f"@{cue}\t{time:.5f}\n")

    @contextmanager
    def scene(self, cue):
        expected = next(self.cues)
        if expected != cue:
            raise ValueError(f"Script calls for {expected}, got {cue}")
        with wave.open(str(self.root / f"wavs/{cue}.wav")) as wav:
            voice = wav.getnframes() / wav.getframerate()
        start = monotonic()
        print(cue, flush=True)
        sleep(LEAD)
        yield
        sleep(max(0.55, voice + LEAD + 0.7 - (monotonic() - start)))
        self.timeline.write(f"{cue}\t{start - self.clock:.5f}\t{monotonic() - self.clock:.5f}\n")

    def finish(self):
        if extra := next(self.cues, None):
            raise ValueError(f"Recording ended before {extra}")
        self.timeline.close()


def opening(ed, take):
    with take.scene("old-rim"):
        sleep(1.4)
        ed.move(474, 370)
        sleep(2.9)
        ed.move(232, 400)
    with take.scene("new-wheel"):
        sleep(1.4)
        ed.move(808, 428)
        sleep(1.3)
        ed.move(975, 427)
        sleep(0.9)
        ed.move(1130, 582)


def build(ed, take):
    with take.scene("grid"):
        sleep(0.8)
        ed.tool(1268, 326)
        ed.move(323, 40)
    with take.scene("circle-tool"):
        ed.tool(250, 22)
        sleep(0.6)
        ed.tool(10, 106)
        sleep(1.1)
        ed.move(1187, 695)
    with take.scene("center"):
        ed.click(1187, 695)
        sleep(1.4)
        ed.type("265", 170)
        sleep(0.85)
        ed.key("Return")
        sleep(0.68)
        ed.type("155", 170)
        sleep(0.85)
        ed.key("Return")
    with take.scene("outer-rim"):
        sleep(2.5)
        ed.point(390, 155, pause=0.63)
        ed.move(831, 360)
    with take.scene("inner-rim"):
        ed.point(265, 155)
        sleep(1.1)
        ed.point(377, 155)
        ed.move(771, 363)
    with take.scene("hub"):
        ed.circle(33, pause=1.25)
        ed.move(614, 361)
    with take.scene("bore"):
        ed.circle(10, pause=1.0)
        ed.move(572, 363)
    with take.scene("edge-tool"):
        ed.tool(410, 22)
        sleep(1.3)
        ed.tool(10, 46)
    with take.scene("edge-one"):
        sleep(2)
        ed.point(290.102, 176.421, pause=0.3)
        sleep(1)
        ed.point(358.856, 216.116)
    with take.scene("edge-two"):
        ed.point(296.102, 166.029)
        sleep(1.1)
        ed.point(364.856, 205.723)
        ed.move(712, 452)
    with take.scene("seed-close"):
        ed.move(674, 434)
        sleep(0.8)
        ed.move(729, 465)
        sleep(1.2)
        ed.move(794, 490)
    with take.scene("symbol-tool"):
        sleep(0.6)
        ed.tool(91, 22)
    with take.scene("symbol-box"):
        ed.point(268, 158)
        ed.move(766, 481)
        sleep(0.65)
        ed.point(370, 220)
        sleep(1.7)
        ed.point(265, 155)
    with take.scene("symbol-file"):
        ed.file_name("spoke.ats")

def continuation(ed, take):
    ed.point = ed.precise_point
    with take.scene("rotate-tool"):
        sleep(1.6)
        ed.tool(1268, 126)
    with take.scene("rotate-box"):
        ed.point(265, 155)
        sleep(1.2)
        ed.point(370, 220)
    with take.scene("rotate-sixty"):
        ed.angle(60, hold=1.10)
        ed.move(569, 545)
        ed.screenshot(take.root / "checks/first-turn.png")
    with take.scene("insert"):
        ed.insert(lambda: sleep(0.7))
    for angle in (120, 180, 240, 300):
        with take.scene(f"rotate-{angle}"):
            if angle != 120:
                ed.insert()
            ed.tool(1268, 126)
            ed.rotate_box()
            take.mark(f"angle-{angle}")
            ed.angle(angle, hold=0.57)
    with take.scene("last-spoke"):
        ed.insert()
        sleep(0.6)
        ed.tool(211, 22)
    with take.scene("dim-format"):
        ed.tool(511, 22)
        sleep(1.8)
        ed.field(660, 303, 8)
        sleep(0.9)
        ed.field(660, 319, 5)
        sleep(0.9)
        ed.field(660, 351, 2)
        sleep(0.8)
        ed.click(583, 375)
    with take.scene("dim-points"):
        ed.tool(410, 22)
        ed.tool(10, 146)
        ed.point(140, 155)
        sleep(0.46)
        ed.point(390, 155)
        sleep(0.62)
        ed.point(266, 294)
        ed.tool(211, 22)
    with take.scene("dim-close"):
        ed.move(489, 628)
        sleep(1.65)
        ed.move(566, 652)
    with take.scene("title"):
        ed.tool(250, 22)
        ed.text_format(12, 8)
        ed.label(56, "CART WHEEL")
    with take.scene("subtitle"):
        ed.tool(410, 22)
        ed.text_format(7, 5)
        ed.label(79, "FRONT VIEW")
        ed.tool(250, 22)
    with take.scene("rim-notes"):
        ed.label(114, "250 OUTSIDE")
        ed.label(130, "224 INSIDE")
    with take.scene("hub-notes"):
        ed.label(153, "66 HUB")
        ed.label(169, "20 AXLE BORE")
    with take.scene("spacing"):
        ed.label(192, "6 SPOKES AT 60 DEG")
        ed.label(208, "12 WIDE")
    with take.scene("units"):
        ed.label(239, "ALL SIZES MM")
        ed.tool(290, 22)
        ed.tool(10, 46)
        ed.point(425, 98)
        ed.point(538, 98)
        ed.tool(211, 22)
    with take.scene("frame"):
        ed.tool(190, 22)
        ed.point(110, 22)
        sleep(0.45)
        ed.point(550, 300)
        ed.tool(211, 22)
    with take.scene("save"):
        ed.tool(31, 22)
        take.mark("save-request")
        ed.file_name("cart-wheel.atc")
    with take.scene("reopen"):
        ed.tool(10, 22)
        take.mark("open-request")
        ed.file_name("cart-wheel.atc")
        take.mark("open-result")
        ed.move(105, 195)
    with take.scene("axle-check"):
        ed.move(521, 353)
        sleep(1.2)
        ed.move(568, 390)
    with take.scene("finished"):
        ed.move(804, 640)
        sleep(1.4)
        ed.move(1090, 590)


def capture_clock(record):
    timeline = queue.Queue()
    def read():
        for line in record.stdout:
            if line.startswith("out_time_us="):
                timeline.put((monotonic(), line.strip().split("=")[1]))
    Thread(target=read, daemon=True).start()
    deadline = monotonic() + 15
    while monotonic() < deadline and record.poll() is None:
        try:
            received, timestamp = timeline.get(timeout=0.5)
        except queue.Empty:
            continue
        if timestamp.isdigit() and int(timestamp) > 0:
            return received - int(timestamp) / 1_000_000
    raise RuntimeError("Screen capture delivered no frames")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path, help="private folder containing amiga/ and wavs/")
    parser.add_argument("display", type=int, choices=range(930, 940),
                        metavar="DISPLAY_NUMBER")
    parser.add_argument("take", choices=("opening", "build", "continuation"))
    parser.add_argument("--guest", type=Path, help="private guest directory (default: work/amiga)")
    args = parser.parse_args()
    root = args.work.resolve()
    os.environ["DISPLAY"] = f":{args.display}"
    guest = args.guest.resolve() if args.guest else root / "amiga"
    os.environ["XAUTHORITY"] = str(guest / "xauthority")
    window = xdo("search", "--onlyvisible", "--name", "^FS-UAE")
    info = subprocess.check_output(["xwininfo", "-id", window], text=True)
    x, y, w, h = (int(re.search(rf"{name}:\s+(\d+)", info)[1])
                   for name in ("Absolute upper-left X", "Absolute upper-left Y", "Width", "Height"))
    if (w, h) != (1280, 720):
        raise RuntimeError(f"Need the rehearsed 1280 by 720 window, got {w} by {h}")
    ed = Editor(window)
    if args.take == "opening":
        ed.click(640, 376)
        ed.tool(10, 22)
        ed.file_name("opening-wheel.atc")
    elif args.take == "build":
        ed.click(640, 376)
    sleep(0.55)
    cues = [line.split("|", 1)[0] for line in (SCRIPTS / "script.tsv").read_text().splitlines()
            if line and not line.startswith("#")]
    rotation = cues.index("rotate-tool")
    if args.take == "opening":
        cues = cues[:2]
    elif args.take == "build":
        cues = cues[2:rotation]
    else:
        cues = cues[rotation:]
    (root / "takes").mkdir(exist_ok=True)
    (root / "checks").mkdir(exist_ok=True)
    dest = root / f"takes/{args.take}.mkv"
    with (root / f"takes/{args.take}.err").open("w") as log:
        ffmpeg = ["nice", "-n", "6", "ffmpeg", "-hide_banner", "-loglevel", "warning", "-y",
                  "-stats_period", "0.12", "-progress", "pipe:1", "-f", "x11grab",
                  "-draw_mouse", "0", "-framerate", str(FPS), "-video_size", f"{w}x{h}",
                  "-i", f":{args.display}+{x},{y}", "-c:v", "libx264rgb", "-threads", "2",
                  "-preset", "ultrafast", "-tune", "zerolatency", "-crf", "0", str(dest)]
        record = subprocess.Popen(ffmpeg, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                  stderr=log, text=True)
        try:
            take = Take(root, args.take, capture_clock(record), cues)
            sleep(0.7)
            {"opening": opening, "build": build, "continuation": continuation}[args.take](ed, take)
            take.finish()
            sleep(0.4)
            ed.screenshot(root / f"checks/{args.take}-end.png")
        finally:
            if record.poll() is None:
                record.stdin.write("q\n")
                record.stdin.flush()
                record.wait(timeout=15)
        if record.returncode:
            raise RuntimeError(f"FFmpeg exited with code {record.returncode}")


if __name__ == "__main__":
    main()
