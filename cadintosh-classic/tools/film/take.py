"""Rehearse or record the CADintosh scorekeeper in one live session."""
import argparse
import json
from pathlib import Path
import signal
import subprocess
import time

from controls import DISPLAY, ENV, LEFT, PACE, TOP
from controls import click, double, enter, key, menu, move, pan, pause, snap, type_text, xdo

TABLE = Path(__file__).with_name("narration.tsv")
CUES = [(cue, float(duration)) for cue, duration, _ in
        (line.split("\t") for line in TABLE.read_text().splitlines())]
origin = 0.0


def at(seconds):
    pause(max(0, origin + seconds * PACE - time.monotonic()))


def options(y):
    menu(297, y)


def set_field(x, y, value):
    click(x, y)
    key("Super+a")
    type_text(value)


def intro():
    at(8.2)
    move(183, 149)
    at(10.5)
    move(53, 10, 0.8)


def name():
    at(1.6)
    menu(53, 27, 1.25)
    at(5.4)
    click(601, 397)
    at(8.0)
    move(354, 227)


def units():
    at(0.65)
    options(27)
    at(3.2)
    move(225, 246)
    at(5.7)
    click(478, 247)
    at(7.5)
    click(439, 230)
    at(10.2)
    click(600, 397)
    move(543, 245)


def outline():
    move(515, 220)
    xdo("keydown", "Control", "click", 1, "keyup", "Control")
    at(3.5)
    move(630, 425)
    pause(0.45)
    move(530, 425)
    move(420, 474)
    at(5.2)
    click(420, 474)
    at(7.0)
    enter("0,0")
    at(9.6)
    enter("300,90")
    at(12.1)
    enter(8)
    move(320, 285)


def fit():
    at(0.8)
    click(789, 62)
    at(3.0)
    move(267, 415, 0.85)
    move(515, 450, 0.85)


def holes(row, values, times):
    for x, offset in zip(values, times):
        at(offset)
        enter(f"{x},{row}", 3)


def circle():
    at(0.7)
    click(762, 90)
    at(4.0)
    move(100, 480)
    at(7.0)
    enter("24,25")
    at(10.7)
    enter(3)
    move(116, 477)


def five():
    holes(25, [36, 48, 60, 72], [2.5, 5.0, 7.5, 10.0])
    move(227, 470)


def select():
    at(0.7)
    menu(237, 134, 1.5)
    at(5.6)
    enter("arc")
    at(9.0)
    move(127, 465)
    at(11.5)
    key("Return")


def reference():
    at(1.0)
    move(100, 480)
    enter("24,25")
    at(7.6)
    enter("pitch5")


def insert():
    at(0.6)
    menu(237, 65, 0.9)
    at(3.0)
    enter("pitch5")
    for x, offset in [(84, 7.0), (144, 9.4), (204, 11.8)]:
        at(offset)
        move(round(43 + 2.36*x), 475)
        enter(f"{x},25")


def upper():
    for x, offset in [(24, 1.4), (84, 3.6), (144, 5.8), (204, 8.0)]:
        at(offset)
        move(round(43 + 2.36*x), 382)
        enter(f"{x},65")
    at(10.3)
    click(789, 76)
    move(497, 420)


def ends():
    key("Escape")
    at(1.0)
    click(762, 90)
    holes(25, [264, 276], [3.0, 5.2])
    holes(65, [264, 276], [7.4, 9.6])
    at(11.0)
    move(690, 423)


def count():
    key("Escape")
    menu(237, 180, 1.0)
    at(5.6)
    click(527, 336)


def text_settings(height):
    options(75)
    pause(0.65)
    set_field(309, 102, height)
    click(592, 532)


def textoptions():
    at(1.4)
    options(75)
    at(3.9)
    set_field(309, 102, 5)
    at(6)
    click(512, 128)
    at(9.1)
    click(592, 532)


def label_at(x, y, label):
    enter(f"{x},{y}", label)


def labels():
    at(0.5)
    click(764, 120)
    for x, label, offset in [(24, 0, 3), (84, 5, 5), (144, 10, 7),
                             (204, 15, 9), (264, 20, 11), (276, 21, 13)]:
        at(offset)
        move(round(43 + 2.36*x), 429)
        label_at(x, 45, label)


def dimoptions():
    key("Escape")
    options(91)
    at(2.1)
    click(205, 104)
    at(3.5)
    set_field(328, 152, "4.5")
    at(5.2)
    set_field(328, 180, 0)
    click(598, 417)
    at(8.4)
    pan(420, 278, 420, 143)
    click(789, 76)


def dimension_tool(x):
    move(731, 150)
    xdo("mousedown", 1)
    pause(0.78)
    move(x, 146)
    xdo("mouseup", 1)


def width():
    at(0.6)
    dimension_tool(609)
    at(2.2)
    enter("0,0")
    at(4.1)
    enter("300,0")
    at(6.3)
    enter("150,-28")
    at(8.5)
    move(395, 479)


def pitch():
    at(1.1)
    enter("0,25", "24,25", "12,-12")
    at(5.3)
    enter("24,25", "36,25", "30,-12")
    at(9.5)
    move(79, 430)


def height():
    at(0.45)
    dimension_tool(644)
    at(4.0)
    enter("0,0", "0,90", "-28,45")
    click(789, 62)
    move(77, 385)


def rows():
    at(1.0)
    enter("0,0", "24,25", "-12,12")
    at(5.3)
    enter("24,25", "24,65", "-12,45")
    at(10.7)
    move(53, 394)


def title():
    key("Escape")
    text_settings(8)
    click(764, 120)
    at(4.0)
    label_at(150, 115, "Horseshoe scorekeeper")


def drill():
    key("Escape")
    text_settings(5.5)
    click(764, 120)
    at(4.2)
    label_at(150, 101, "44 holes dia 6    /    4 corners r8    /    mm")
    key("Escape")
    click(789, 62)
    at(9.4)
    click(789, 76)


def save():
    at(0.4)
    menu(53, 129, 0.85)
    pause(0.8)
    key("Super+d")
    pause(0.5)
    double(269, 279)
    double(260, 237)
    pause(0.55)
    set_field(364, 353, "scorekeeper.cad")
    at(8.0)
    click(558, 469)
    at(10.1)
    key("Super+k")
    click(789, 76)
    move(707, 546)


def finish():
    at(0.6)
    move(165, 359)
    at(3.0)
    move(151, 330)
    at(5.7)
    move(662, 329, 1.4)
    at(9.0)
    move(736, 517)
    key("Escape")


def record(cues):
    log = Path("capture.log").open("w")
    progress = Path("capture-progress.txt")
    progress.write_text("")
    video = subprocess.Popen(
        ["ffmpeg", "-y", "-hide_banner", "-nostdin", "-nostats", "-loglevel", "warning",
         "-stats_period", "0.1", "-progress", str(progress), "-f", "x11grab", "-framerate", "30", "-draw_mouse", "0",
         "-video_size", "800x600", "-i", f"{DISPLAY}.0+{LEFT},{TOP}", "-an",
         "-c:v", "libx264", "-threads", "3", "-preset", "ultrafast", "-crf", "15",
         "-pix_fmt", "yuv420p", "take.mkv"],
        stderr=log, env=ENV, start_new_session=True,
    )
    try:
        deadline = time.monotonic() + 10
        while "progress=continue" not in progress.read_text():
            if video.poll() is not None or time.monotonic() >= deadline:
                raise RuntimeError("Live capture failed. See capture.log.")
            pause(0.025)
        perform(cues, time.monotonic() + 0.5, False)
        pause(0.7)
    finally:
        if video.poll() is None:
            video.send_signal(signal.SIGINT)
            video.wait(timeout=10)
        log.close()


def perform(cues, start, stills):
    global origin
    timing = []
    origin = start
    video_start = start - 0.5
    for name, seconds in cues:
        at(0)
        print(name, time.monotonic() - video_start, flush=True)
        timing.append([name, round(origin - video_start, 3), seconds])
        globals()[name]()
        at(seconds)
        if stills:
            snap(f"rehearsal-{name}.png")
            origin = time.monotonic()
        else:
            origin += seconds * PACE
    if not stills:
        Path("timing.json").write_text(json.dumps(timing, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record", action="store_true")
    parser.add_argument("first", nargs="?", default=CUES[0][0])
    parser.add_argument("last", nargs="?", default=CUES[-1][0])
    args = parser.parse_args()
    names = [name for name, _ in CUES]
    subset = CUES[names.index(args.first):names.index(args.last) + 1]
    if args.record:
        if PACE != 1:
            parser.error("Record with CAD_PACE=1")
        record(subset)
    else:
        perform(subset, time.monotonic(), True)
