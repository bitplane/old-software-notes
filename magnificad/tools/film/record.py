#!/usr/bin/env python3
"""Record cue-by-cue live MagnifiCAD interaction on the hidden display."""
import argparse
import json
from pathlib import Path
import signal
import subprocess
import time
import wave

import drive as cad

WORK = cad.WORK
SCRIPT = Path(__file__).with_name("script.tsv")
CUES = dict((cue, framing) for cue, framing, _ in
            (line.split("\t", 2) for line in SCRIPT.read_text().splitlines()))

# Screen points on the 1000 by 780 display. The new project opens at the default view.
PICK = (85, 390)
MOVE = (85, 540)
CIRCLE = (85, 242)
LEFT = (375, 388)
RIGHT = (624, 388)
LOW_LEFT = (280, 496)
LOW_RIGHT = (714, 496)
HIGH_LEFT = (280, 280)
BLANK = (499, 462)
OK_INFO = (270, 489)
LAYERS = (303, 93, 330)
INFO = (300, 113, 360)
VIEW_COLOR = (223, 221, 264)
RIM_ROW = (409, 330)

def park(x, y):
    cad.go(x, y)
    cad.wait(0.6)

def box(x, y, x2, y2):
    cad.drag(x, y, x2, y2)
    cad.wait(0.6)

def choose_copy():
    cad.go(85, 488)
    cad.down()
    cad.wait(0.75)
    cad.go(185, 489)
    cad.wait(0.75)
    cad.up()

def move_between(start, end):
    cad.click(*MOVE)
    cad.wait(0.65)
    cad.click(*start)
    cad.wait(0.75)
    cad.go(*end)
    cad.wait(0.8)
    cad.down()
    cad.up()
    cad.wait(0.75)

def set_layer_visibility():
    cad.wait(0.85)
    cad.click(*RIM_ROW)
    cad.wait(0.5)
    cad.click(585, 443)
    cad.wait(0.65)
    cad.click(401, 313)
    cad.click(314, 495)
    cad.wait(0.8)

def do(cue, menu):
    match cue:
        case "intro-board":
            park(496, 393)
            cad.wait(2.0)
            park(854, 500)
        case "intro-app":
            park(84, 94)
        case "orient":
            park(84, 241)
            cad.wait(1.1)
            park(250, 79)
            cad.wait(0.8)
            park(385, 718)
        case "rectangle":
            cad.click(85, 191)
            cad.wait(0.85)
            cad.click(248, 527)
            cad.wait(1.1)
            cad.go(747, 250)
            cad.wait(1.05)
            cad.down()
            cad.up()
        case "board-size":
            park(500, 536)
            cad.wait(1.0)
            park(780, 269)
        case "cut-center":
            cad.click(*CIRCLE)
            cad.wait(1.4)
            cad.click(*LEFT)
        case "cut-radius":
            cad.go(446, 388)
            cad.wait(2.4)
            cad.down()
            cad.up()
            cad.wait(0.65)
        case "first-pick":
            cad.click(*PICK)
            box(291, 296, 460, 469)
            cad.wait(1.25)
            menu(*INFO)
            cad.wait(1.0)
        case "first-exact":
            park(567, 443)
            cad.wait(1.25)
            cad.field(419, 357, "150")
            cad.wait(0.75)
            cad.field(419, 379, "170")
            park(268, 487)
            cad.wait(1.5)
            cad.click(*OK_INFO)
        case "copy-tool":
            choose_copy()
            cad.wait(1.0)
            park(*MOVE)
            cad.wait(0.7)
            cad.click(*MOVE)
        case "copy-cut":
            cad.click(*LEFT)
            cad.wait(0.8)
            cad.go(*RIGHT)
            cad.wait(1.25)
            cad.down()
            cad.up()
            cad.wait(0.7)
        case "pick-copy":
            cad.click(*PICK)
            cad.click(*BLANK)
            box(532, 307, 712, 478)
            menu(*INFO)
            cad.wait(0.9)
        case "copy-exact":
            cad.field(420, 357, "310")
            cad.wait(1.3)
            cad.field(420, 379, "170")
            park(268, 489)
            cad.wait(1.35)
            cad.click(*OK_INFO)
            cad.wait(0.65)
        case "screw":
            cad.click(*CIRCLE)
            cad.wait(0.75)
            cad.click(*LOW_LEFT)
            cad.wait(0.75)
            cad.go(287, 496)
            cad.wait(1.0)
            cad.down()
            cad.up()
        case "screw-copy":
            cad.click(*PICK)
            cad.click(*BLANK)
            box(256, 477, 308, 514)
            move_between(LOW_LEFT, LOW_RIGHT)
            cad.click(*PICK)
            cad.click(*BLANK)
        case "screw-pair":
            box(256, 475, 735, 514)
            cad.wait(1.5)
            move_between(LOW_LEFT, HIGH_LEFT)
            cad.click(*PICK)
            cad.click(*BLANK)
        case "screw-review":
            park(300, 280)
            cad.wait(1.2)
            park(734, 305)
        case "layers-open":
            menu(*LAYERS)
            cad.wait(0.9)
        case "layer-add":
            cad.click(382, 407)
            cad.wait(0.75)
            cad.field(414, 443, "1")
            cad.wait(0.6)
            cad.field(420, 462, "Rims", enter=True)
            cad.wait(1.3)
            cad.click(314, 495)
        case "layer-select":
            menu(*LAYERS)
            cad.wait(1.0)
            cad.click(*RIM_ROW)
            cad.wait(1.0)
            cad.click(314, 495)
        case "rim-style":
            park(236, 735)
            cad.wait(1.0)
            menu(545, 73, 602)
        case "rim-color":
            menu(*VIEW_COLOR)
            cad.wait(1.05)
            cad.click(811, 632)
            cad.wait(0.65)
            menu(*VIEW_COLOR)
        case "rim-left":
            cad.click(*CIRCLE)
            cad.wait(0.65)
            cad.click(*LEFT)
            cad.wait(0.8)
            cad.go(467, 388)
            cad.wait(1.5)
            cad.down()
            cad.up()
        case "rim-right":
            cad.click(*RIGHT)
            cad.wait(0.8)
            cad.go(716, 388)
            cad.wait(1.2)
            cad.down()
            cad.up()
            cad.wait(0.7)
            cad.click(*PICK)
            park(499, 388)
        case "hide-rims":
            menu(*LAYERS)
            set_layer_visibility()
        case "cut-only":
            park(501, 388)
            cad.wait(1.45)
            park(741, 549)
        case "show-rims":
            menu(*LAYERS)
            set_layer_visibility()
        case "size":
            menu(300, 72, 325)
            cad.wait(0.9)
            cad.click(501, 427)  # Calculate.
            cad.wait(1.05)
            cad.click(320, 427)
        case "zoom":
            menu(221, 85, 262)
            cad.wait(1.3)
            park(509, 385)
        case "save":
            menu(91, 130, 110)
            cad.wait(1.0)
            cad.field(617, 635, "dial-board.cd2")
            cad.wait(1.05)
            cad.click(343, 661)
            cad.wait(0.9)
        case "reopen":
            menu(94, 94, 110)
            cad.wait(1.0)
            cad.click(405, 122)  # First row in the drawings drawer.
            cad.wait(0.9)
            cad.click(343, 661)
            cad.wait(2.0)
        case "end-board":
            park(355, 393)
            cad.wait(1.6)
            park(701, 393)
            cad.wait(1.2)
            park(527, 393)
            cad.wait(1.3)
            park(906, 561)
        case _:
            raise ValueError(cue)

def record(cue, dry=False):
    takes = WORK / "takes"
    takes.mkdir(exist_ok=True)
    menus = []
    start = time.monotonic()

    def menu(heading, row, item):
        cad.go(heading, 45)
        pressed = time.monotonic() - start
        cad.down(3)
        cad.wait(0.48)
        cad.go(item, row)
        cad.wait(0.83)
        released = time.monotonic() - start
        cad.up(3)
        menus.append((pressed, released))

    if dry:
        do(cue, menu)
        cad.shot(f"dry-{cue}")
        return

    with wave.open(str(WORK / "voice" / f"{cue}.wav")) as voice:
        spoken_seconds = voice.getnframes() / voice.getframerate()

    clip = takes / f"{cue}.mkv"
    command = [
        "ffmpeg", "-hide_banner", "-loglevel", "warning", "-nostdin", "-y",
        "-f", "x11grab", "-framerate", "30", "-draw_mouse", "0",
        "-video_size", "1000x780", "-i", cad.DISPLAY,
        "-an", "-c:v", "libx264rgb", "-crf", "0", "-preset", "ultrafast",
        "-threads", "2", str(clip),
    ]
    print(f"Recording {cue}", flush=True)
    with (takes / f"{cue}.log").open("w") as log:
        start = time.monotonic()
        recorder = subprocess.Popen(command, stderr=log)
        try:
            cad.wait(1.0)
            do(cue, menu)
            duration = time.monotonic() - start
            cad.wait(max(1.55, spoken_seconds + 2.65 - duration))
        finally:
            if recorder.poll() is None:
                recorder.send_signal(signal.SIGINT)
            recorder.wait(timeout=12)
    if not clip.exists() or clip.stat().st_size < 1000:
        raise RuntimeError(f"Capture failed for {cue}")
    (takes / f"{cue}.json").write_text(json.dumps({"menus": menus}) + "\n")
    cad.shot(f"takes/{cue}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("first")
    parser.add_argument("last", nargs="?")
    parser.add_argument("--dry", action="store_true")
    args = parser.parse_args()
    cues = list(CUES)
    first = cues.index(args.first)
    last = cues.index(args.last or args.first)
    for cue in cues[first:last + 1]:
        record(cue, args.dry)
