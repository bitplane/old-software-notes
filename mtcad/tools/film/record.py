#!/usr/bin/env python3
"""Record MTcad on its assigned X display and mark the starts of the camera shots."""
import json
import os
from pathlib import Path
import queue
import subprocess
import sys
import threading
import time

sys.argv.append("--paced")
import take

WORK = take.WORK
CAPTURES = WORK / "captures"
CAPTURES.mkdir(exist_ok=True)
DISPLAY = os.environ["DISPLAY"]
if DISPLAY not in {f":100{i}" for i in range(10)}:
    raise SystemExit("Use the assigned hidden X display.")
CUES = {c[0]: c for c in json.loads(take.PLAN.read_text())}
FULL = (0, 25, 1100, 774)
LEFT = (8, 280, 495, 494)
WALL_DOOR = (66, 278, 365, 341)
CORNER = (58, 523, 458, 249)
ROOM_CLASH = (66, 295, 421, 406)
INNER = (219, 143, 500, 305)
BOTTOM = (44, 604, 1025, 170)

def beat(seconds):
    time.sleep(max(0, cue_clock + seconds - time.monotonic()))

def mark(rect=FULL):
    elapsed = round((time.monotonic() - cue_clock) * 30)
    shots.append([elapsed, rect])

def close_dialog(name, width=540, height=360):
    _, x, y, w, h = take.dialog(name)
    left = max(0, min(1100 - width, x + (w - width) // 2))
    top = max(25, min(799 - height, y + (h - height) // 2))
    mark((left, top, width, height))

def units():
    take.unit_open()
    close_dialog("単位等設定", 445, 310)
    beat(5.7)
    take.unit_set()

def sheet():
    take.sheet_open()
    close_dialog("図面枠", 475, 330)
    take.sheet_set()
    mark()
    take.move((500, 785))

def wall_tool():
    take.walls_open()
    close_dialog("二重線")
    beat(5.0)
    take.walls_set()

def shell():
    take.move(take.FREE)
    take.key("asterisk")
    close_dialog("座標", 455, 290)
    take.field("600,700")
    beat(4.7)
    take.key("Return")
    mark()
    for when, point in ((6, (4800, 700)), (9.7, (4800, 3700)),
                        (13.3, (600, 3700)), (16.8, (600, 700))):
        beat(when)
        take.at(point, hold=.7)
        if point == (4800, 3700):
            take.key("Home")
    beat(20.3)
    take.right()
    take.key("Home")
    take.move((129, 731))

def corner_tool():
    take.corner_open()
    close_dialog("包絡")
    beat(4.4)
    take.corner_set()

def corner():
    take.at((800, 900), cursor=(240, 640))
    beat(3.3)
    take.at((490, 590), cursor=(240, 640))
    take.move((125, 737))
    take.screenshot("film-corner")

def partition_tool():
    take.walls_open()
    close_dialog("二重線")
    beat(3.5)
    take.checked("二重線", (20, 165), True)
    take.pause(.90)
    take.control("二重線", (202, 160))

def partition():
    take.snap(2)
    take.click((468, 737))
    beat(3.3)
    take.snap(7)
    take.click((468, 152))
    take.move((488, 430))
    take.screenshot("film-partition")

def door_tool():
    take.door_open()
    close_dialog("ドア")
    beat(4.5)
    take.door_set(900)

def yard_door():
    take.at((600, 2100), cursor=(275, 400))
    take.snap(2)
    mark(WALL_DOOR)
    beat(3.6)
    take.click((135, 466))
    beat(6.1)
    take.click((104, 466))
    take.move((255, 425))

def inner_door():
    take.snap(1)
    take.right()
    close_dialog("ドア")
    take.edit("ドア", (62, 144), 800)
    beat(4.1)
    take.control("ドア", (155, 195))
    mark()
    take.at((2300, 2800), cursor=(370, 265))
    take.snap(2)
    mark(INNER)
    take.click((484, 322))
    beat(10.0)
    take.click((453, 322))
    take.key("Escape")
    take.move((615, 305))

def trough():
    take.snap(1)
    take.color(3)
    take.menu(4, 3)
    mark(ROOM_CLASH)
    for when, point in ((2.2, (900, 1700)), (5.0, (1800, 2200)),
                        (8.5, (950, 1750)), (11.5, (1750, 2150))):
        beat(when)
        take.at(point, cursor=(334, 575))
    take.move((335, 490))

def clash():
    take.move((273, 410))
    beat(2.3)
    take.move((279, 436))
    take.screenshot("film-trough-clash")

def move_tool():
    take.move_open()
    close_dialog("範囲移動", 480, 420)
    beat(4.1)
    take.move_set()

def move_trough():
    for when, point in ((0.3, (850, 1675)), (2.7, (1850, 2230)),
                        (5.5, (900, 1700)), (8.5, (900, 1050))):
        beat(when)
        take.at(point, cursor=(346, 645))
    take.key("Escape")
    take.move((340, 611))
    take.screenshot("film-trough-moved")

def dim_tool():
    take.dim_open()
    close_dialog("寸法線", 570, 410)
    beat(3.2)
    take.dim_set()

def dimension(cue):
    p1, p2, placement, cursor = take.DIMS[cue]
    for when, point in ((.15, p1), (2.6, p2), (5.3, placement)):
        beat(when)
        take.at(point, hold=.6, cursor=cursor)
    if cue == "dim_width":
        take.key("Home")
        mark(BOTTOM)
    if cue == "dim_setback":
        take.move((443, 552))
        take.screenshot("film-dim-setback")

def labels():
    for index in range(4):
        take.label(index)
    take.key("Escape", "Delete", "Home")
    take.move((1000, 105))

def save():
    take.key("Home")
    take.submenu(1, 1, 215, 7)
    close_dialog("保存", 760, 520)
    beat(4.0)
    take.filename("保存", "bootwash.dra")
    mark()
    if not (take.DRIVE / "d" / "bootwash.dra").exists():
        raise RuntimeError("The filmed drawing did not save in C:\\d.")
    take.key("Escape", "Delete", "Home")
    take.move((1000, 105))
    take.screenshot("film-final")

def outro():
    take.move((151, 513))
    beat(2.2)
    take.move((232, 617))
    beat(5.2)
    take.move((580, 357))
    beat(7.9)
    take.move((1010, 105))

def intro():
    take.move((92, 470))
    beat(3.2)
    take.move((165, 510))
    beat(5.1)
    take.move((241, 652))
    beat(7.3)
    take.move((534, 340))
    beat(10.8)
    take.move((1010, 105))

# The opening view is filmed after the drawing and placed first in the cut.
SCENES = [
    ("units", units, FULL), ("sheet", sheet, FULL), ("wall_tool", wall_tool, FULL),
    ("shell", shell, FULL), ("corner_tool", corner_tool, FULL), ("corner", corner, CORNER),
    ("partition_tool", partition_tool, FULL), ("partition", partition, FULL),
    ("door_tool", door_tool, FULL), ("yard_door", yard_door, FULL), ("inner_door", inner_door, FULL),
    ("trough", trough, FULL), ("clash", clash, ROOM_CLASH), ("move_tool", move_tool, FULL),
    ("move", move_trough, LEFT), ("dim_tool", dim_tool, FULL),
    ("dim_entry", lambda: dimension("dim_entry"), LEFT),
    ("dim_inner", lambda: dimension("dim_inner"), INNER),
    ("dim_setback", lambda: dimension("dim_setback"), LEFT),
    ("dim_width", lambda: dimension("dim_width"), FULL), ("text_labels", labels, FULL),
    ("save", save, FULL), ("outro", outro, FULL), ("intro", intro, FULL),
]

def progress_lines(source, output):
    for line in source:
        output.put((time.monotonic(), line.rstrip()))

def main():
    global shots, cue_clock
    if take.find_dialog("ご利用"):
        take.control("ご利用", (213, 170))
    resumed = "--finish" in sys.argv
    if not resumed:
        take.new()
        take.move((770, 95))
    raw = CAPTURES / ("finish.mkv" if resumed else "take.mkv")
    if raw.exists():
        raise FileExistsError(raw)
    error_log = (CAPTURES / "capture.log").open("w")
    timing = CAPTURES / "take.json"
    records = json.loads(timing.read_text()) if resumed else {}
    scenes = SCENES[-4:] if resumed else SCENES
    command = [
        "ffmpeg", "-hide_banner", "-loglevel", "warning", "-stats_period", "0.20", "-progress", "pipe:1",
        "-f", "x11grab", "-framerate", "30", "-draw_mouse", "1", "-video_size", "1100x774",
        "-i", f"{DISPLAY}+0,25", "-an", "-c:v", "libx264", "-threads", "3",
        "-preset", "ultrafast", "-tune", "zerolatency", "-crf", "9", "-pix_fmt", "yuv444p", str(raw),
    ]
    capture = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                               stderr=error_log, text=True)
    output = queue.Queue()
    threading.Thread(target=progress_lines, args=(capture.stdout, output), daemon=True).start()
    try:
        deadline = time.monotonic() + 10
        while time.monotonic() < deadline and capture.poll() is None:
            try:
                stamp, line = output.get(timeout=.5)
            except queue.Empty:
                continue
            if line.startswith("out_time_us=") and line.split("=")[1].isdigit():
                zero = stamp - int(line.split("=")[1]) / 1e6
                break
        else:
            raise RuntimeError("The recording did not get frames from the hidden display.")
        time.sleep(.55)
        for name, action, initial in scenes:
            cue_clock = time.monotonic()
            shots = [[0, initial]]
            print(f"{name} at {cue_clock - zero:.2f}s", flush=True)
            action()
            spent = time.monotonic() - cue_clock
            span = max(CUES[name][1], spent + .50)
            beat(span)
            if capture.poll() is not None:
                raise RuntimeError("Screen capture stopped during the take.")
            records[name] = dict(start=round((cue_clock - zero) * 30), frames=round(span * 30),
                                 shots=shots, action_seconds=round(spent, 2), source=raw.name)
            timing.write_text(json.dumps(records, indent=2) + "\n")
    finally:
        if capture.poll() is None:
            capture.stdin.write("q\n")
            capture.stdin.flush()
            capture.wait(timeout=15)
        error_log.close()

if __name__ == "__main__":
    main()
