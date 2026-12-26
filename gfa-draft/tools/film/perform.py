#!/usr/bin/env python3
"""Replay and record actual GFA-DRAFT input, with time reserved for narration."""

import argparse
import json
from pathlib import Path
import subprocess
import time

from atari import DISPLAY, SAVE_QUERY, align, click, key, menu, move, picked, shot, type_text, wait_for

PARTS = (19.0, 90.0, 161.5, 235.0, 322.0)
PACE = 0.31


def choose_macro(row):
    click(254, row)


def load_macro():
    key("ctrl+l")
    picked()


def character_dialog():
    menu(96, 124, 139)
    time.sleep(0.4)


def size(x):
    click(x, 129)
    click(100, 336)
    time.sleep(0.5)


def command(text):
    type_text(text, command=True)


def label(text, x, y):
    move(x, y)
    time.sleep(0.38)
    type_text(text, delay=164)


def park():
    move(410, 28)


def editor():
    # GEM restores the canvas in bands. Wait until the selector border is gone.
    wait_for([(157, 362, False), (157, 283, False), (70, 367, True)])
    time.sleep(0.4)


def finished_editor():
    editor()
    wait_for([(557, 298, True), (557, 307, True)], seconds=12)


def utility():
    wait_for([(17, 33, True), (305, 111, True), (565, 351, True)], seconds=15)
    time.sleep(0.3)


def open_file(item_y):
    editor()
    park()
    menu(472, 520, item_y)


def save_no():
    wait_for(SAVE_QUERY)
    click(351, 232)


def reopen():
    # Some reads prompt to save, others open the picker immediately.
    from atari import SELECTOR, screen
    end = time.monotonic() + 9
    while time.monotonic() < end:
        picture = screen()
        if all(picture.getpixel((x, y))[0] < 64 for x, y, _ in SELECTOR):
            return
        if all(picture.getpixel((x, y))[0] < 64 for x, y, _ in SAVE_QUERY):
            click(351, 232)
            picked()
            time.sleep(1.3)
            return
        time.sleep(0.15)
    raise RuntimeError("Read Image opened neither the file selector nor the save question")


def plot_ready(output):
    path = output / "FRONT.PLT"
    for _ in range(210):
        if path.is_file() and path.read_bytes().rstrip().endswith(b"PU;SP;"):
            utility()
            return
        time.sleep(0.12)
    raise RuntimeError("Plot output did not reach its trailer")


def perform(action, view, still, guest):
    view(19, "full")
    action(22.6, move, 151, 354)
    still(24, "blank")
    view(30, "status")
    view(36.2, "full")
    action(37.7, move, 243, 354)
    action(40.0, move, 151, 354)

    action(44.5, click, 53, 312)
    action(45.1, move, 180, 337)
    still(46, "mode")
    view(47, "status")
    view(51.8, "full")
    action(52.1, load_macro)
    action(54, choose_macro, 182)
    still(55, "macro01")
    action(57.2, key, "Return")
    still(60, "blank-sides")
    action(60.2, move, 151, 354)
    action(62.0, move, 381, 354)

    action(68, move, 381, 134)
    action(71.9, load_macro)
    action(73.5, choose_macro, 198)
    action(76.6, key, "Return")
    view(79.4, "roof")
    action(80.0, move, 266, 64)
    action(82.6, move, 151, 134)
    still(83, "peak")
    view(84.8, "sheet")
    action(85.2, move, 151, 354)
    action(88.3, park)

    view(90, "full")
    action(92.0, move, 266, 176)
    view(94, "command")
    action(94.6, command, "MA 97.5,111")
    action(108.5, type_text, ";")
    action(112.0, type_text, "CI")
    action(118.0, type_text, " 16")
    still(120, "command")
    action(123.0, key, "Return")
    view(124.0, "roof")
    still(127, "entrance")
    action(130.5, move, 297, 173)
    action(132.1, park)

    view(135, "holes")
    action(136.5, move, 171, 334)
    action(139.2, move, 361, 334)
    action(142.4, move, 361, 156)
    action(145.5, move, 171, 156)
    view(147.5, "full")
    action(148, load_macro)
    action(150, choose_macro, 230)
    action(154.3, key, "Return")
    still(157, "holes")
    view(157.2, "upper")
    action(158.5, move, 361, 156)
    action(160.2, park)

    view(161.5, "full")
    action(163.5, move, 250, 350)
    action(164.5, load_macro)
    action(166, choose_macro, 246)
    action(168.0, key, "Return")
    action(169.5, park)
    view(170.6, "width")
    still(172, "arrows")
    view(175.0, "height")
    view(181.5, "full")

    action(182.9, character_dialog)
    still(184.2, "font")
    action(185.4, size, 344)
    action(188.8, click, 52, 42)
    action(189.6, move, 421, 90)
    action(190.3, key, "Home")
    view(191.5, "notes")
    action(193.0, label, "NEST BOX FRONT", 421, 90)
    still(197.2, "title")
    view(199.0, "full")
    action(199.3, character_dialog)
    action(201.6, size, 280)

    view(205, "width")
    action(206.0, label, "115", 252, 370)
    still(208, "width")
    view(210.0, "height")
    action(210.2, label, "145", 86, 217)
    still(212.5, "height")
    view(214.0, "notes")
    action(214.2, label, "ALL SIZES MM", 421, 128)
    action(216.8, label, "ENTRANCE  32 DIA", 421, 172)
    action(220.0, label, "CENTRE  57.5,89", 421, 192)
    action(223.0, label, "4 SCREWS  4 DIA", 421, 240)
    action(226.0, label, "X  10 / 105", 421, 260)
    action(228.4, label, "Y  10 / 99", 421, 280)
    action(230.8, label, "FROM LOWER LEFT", 421, 308)
    action(233.6, park)
    still(234.5, "lettered")

    view(235, "full")
    action(235.4, open_file, 43)
    action(237, picked)
    still(238.2, "save-as")
    action(240.4, key, "Return")
    action(242.6, editor)
    still(244.0, "saved")
    action(245.6, open_file, 59)
    action(246.2, reopen)
    action(249.0, click, 253, 182)
    still(250, "read-image")
    action(251.0, key, "Return")
    action(253.5, finished_editor)
    action(254.3, park)
    still(255.8, "reopened")

    action(257.8, open_file, 170)
    action(258.7, save_no)
    action(261.5, utility)
    still(262, "plotter")
    action(264.5, click, 499, 89)
    action(268.0, click, 76, 360)
    action(268.5, plot_ready, guest)
    still(275, "plot-written")
    action(275.4, click, 565, 360)
    action(277.1, finished_editor)
    action(278.1, park)

    view(279.0, "sheet")
    action(281.7, move, 151, 354)
    view(283.2, "corner")
    action(287.3, move, 171, 334)
    view(289.4, "roof")
    action(291.0, move, 266, 176)
    action(293.8, move, 266, 64)
    view(295.5, "sheet")
    action(297.2, park)
    still(299, "final")
    view(302, "sheet")
    action(307.0, move, 155, 310)
    action(309.5, park)
    view(311.5, "roof")
    action(313.4, move, 266, 176)
    action(316.2, park)
    view(318.0, "sheet")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("take", type=Path)
    parser.add_argument("--part", type=int, choices=range(1, len(PARTS)),
                        help="record this part of a continuous session; omit for rehearsal")
    args = parser.parse_args()
    take = args.take.resolve()
    guest = take / "gfa-film/atari/GFADRAFT/FILM"
    if not (guest / "START.000").is_file():
        parser.error("start the Atari with plan/start.sh first")

    stills = take / "stills"
    stills.mkdir(exist_ok=True)
    if args.part in (None, 1):
        if (guest / "FRONT.000").exists():
            parser.error("use a fresh Atari work folder for a rehearsal or a new take")
        picked()
        key("Return")
        editor()
        align()
        shot(stills / "start.png")

    recorder = None
    record_error = None
    marks = []
    frame_view = "full"

    if args.part:
        first, last = PARTS[args.part - 1:args.part + 1]
        movie = f"part-{args.part}.mkv"
        record_error = (take / f"capture-{args.part}.log").open("w")
        origin = time.monotonic()
        recorder = subprocess.Popen([
            "ffmpeg", "-y", "-loglevel", "warning", "-probesize", "1048576",
            "-f", "x11grab", "-framerate", "30", "-video_size", "640x400",
            "-draw_mouse", "0", "-i", DISPLAY, "-an", "-c:v", "libx264",
            "-threads", "2", "-preset", "ultrafast", "-tune", "zerolatency",
            "-crf", "10", "-pix_fmt", "yuv444p", "-flush_packets", "1", take / movie,
        ], stdin=subprocess.PIPE, stderr=record_error, text=True)
        time.sleep(0.75)
        if recorder.poll() is not None:
            raise RuntimeError("FFmpeg failed to start")
        clock = time.monotonic()
    else:
        first, last = PARTS[0], PARTS[-1]

    def wait(at):
        if args.part:
            time.sleep(max(0.085, clock + (at - first) * PACE - time.monotonic()))
        else:
            time.sleep(0.34)

    def mark(at):
        if args.part:
            marks.append([at, round(time.monotonic() - origin, 4), frame_view])

    def action(at, operation, *values):
        if first <= at < last:
            wait(at)
            mark(at)
            print(f"{at:6.1f}  {operation.__name__} {values}", flush=True)
            operation(*values)

    def view(at, name):
        nonlocal frame_view
        frame_view = name
        if first <= at < last:
            wait(at)
            mark(at)

    def still(at, name):
        if first <= at < last:
            wait(at)
            shot(stills / f"{name}.png")

    try:
        perform(action, view, still, guest)
        if args.part:
            wait(last)
            mark(last)
            (take / f"part-{args.part}.json").write_text(json.dumps(marks, indent=2) + "\n")
    except Exception:
        shot(stills / "error.png")
        raise
    finally:
        if recorder is not None:
            if recorder.poll() is None:
                recorder.stdin.write("q\n")
                recorder.stdin.flush()
                recorder.wait(timeout=12)
            record_error.close()

    if args.part in (None, len(PARTS) - 1):
        if not all((guest / f"FRONT.{suffix}").stat().st_size > 0 for suffix in ("000", "INF", "PLT")):
            raise RuntimeError("Drawing, sidecar or plot file missing")


if __name__ == "__main__":
    main()
