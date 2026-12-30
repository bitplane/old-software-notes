#!/usr/bin/env python3
"""Rehearse or capture the drawing on an isolated X display."""
import argparse
from contextlib import contextmanager
import os
from pathlib import Path
import re
import subprocess
from threading import Thread
import time
import wave

FILM = Path(__file__).resolve().parents[1]
WORK = Path.cwd()
PROFILE = (
    (1, 71), (68, 73), (129, 84), (173, 103), (187, 127), (174, 151),
    (133, 167), (64, 180), (39, 209), (33, 354), (21, 378), (1, 381),
)
SOLID = "darning-mushroom.ad3"
SECTION = "darning-mushroom-section.ad3"


def run(*args):
    return subprocess.check_output([str(arg) for arg in args], text=True).strip()


def key(*keys):
    run("xdotool", "key", "--clearmodifiers", "--delay", 90, *keys)


def pointer():
    values = dict(line.split("=", 1) for line in run("xdotool", "getmouselocation", "--shell").splitlines())
    return int(values["X"]), int(values["Y"])


def move(x, y, seconds=.38):
    start_x, start_y = pointer()
    steps = max(1, round(seconds * 38))
    for step in range(1, steps + 1):
        portion = step / steps
        ease = portion * portion * (3 - 2 * portion)
        run("xdotool", "mousemove", round(start_x + (x - start_x) * ease),
            round(start_y + (y - start_y) * ease))
        time.sleep(seconds / steps)


def click(x, y, button=1):
    move(x, y)
    run("xdotool", "mousedown", button)
    time.sleep(.09)
    run("xdotool", "mouseup", button)


def drag(x, y, end_x, end_y, seconds=1.6):
    move(x, y)
    run("xdotool", "mousedown", 1)
    try:
        time.sleep(.15)
        move(end_x, end_y, seconds)
        time.sleep(.15)
    finally:
        run("xdotool", "mouseup", 1)


def window(pattern):
    for _ in range(75):
        result = subprocess.run(["xdotool", "search", "--onlyvisible", "--name", pattern],
                                text=True, capture_output=True)
        if result.returncode == 0:
            return result.stdout.splitlines()[-1]
        time.sleep(.2)
    raise RuntimeError(f"Window never appeared: {pattern}")


def position(identifier, size):
    run("wmctrl", "-ir", hex(int(identifier)), "-e", f"0,1,19,{size[0]},{size[1]}")
    time.sleep(.2)


def activate(identifier):
    run("xdotool", "windowactivate", "--sync", identifier)
    time.sleep(.2)


def shot(name):
    run("import", "-window", "root", "-crop", "616x450+0+0", "+repage", WORK / "shots" / f"{name}.png")


def dialog(name, filename):
    try:
        window(name)
    except RuntimeError:
        print(run("wmctrl", "-lG"), flush=True)
        run("import", "-window", "root", WORK / "shots/dialog-missing.png")
        raise
    key("ctrl+a")
    run("xdotool", "type", "--clearmodifiers", "--delay", 45, f"D:\\{filename}")
    key("Return")
    time.sleep(.55)


def save(mode, filename):
    key(mode)
    dialog("Save", filename)
    if not (WORK / "files" / filename).is_file():
        raise RuntimeError(f"Outline did not save {filename}")


def open_ad3(filename):
    click(301, 246)
    time.sleep(.55)
    key("ctrl+o")
    time.sleep(.45)
    result = subprocess.run(["xdotool", "search", "--onlyvisible", "--name", "[Oo]pen"],
                            capture_output=True)
    if result.returncode:
        click(15, 30)
        key("Home", "Down", "Return")
    dialog("[Oo]pen", filename)


def prepare():
    outline = window("^2D Editor Demo for Active Dimensions 3$")
    editor = window("^Active Dimensions 3 Demo$")
    position(editor, (-1, -1))
    position(outline, (613, 428))
    run("xsetroot", "-solid", "#171a20")
    activate(outline)
    key("alt+f", "n")
    run("xdotool", "mousemove", 218, 24)
    return outline, editor


def shot_reader(editor, filename, label):
    activate(editor)
    open_ad3(filename)
    if filename == SOLID:
        click(58, 260)
        drag(174, 228, 347, 228, 1.0)
        click(38, 260)
        drag(345, 229, 488, 229, 1.0)
        click(17, 252)
        drag(345, 212, 365, 254, 1.0)
        key("ctrl+d")
    move(102, 30)
    shot(label)


def outline_drawing(outline, beat):
    with beat("opening") as at:
        at(7.2, move, 54, 29)
    with beat("axis") as at:
        at(3.8, move, 1, 71)
        at(9.4, click, *PROFILE[0])
    with beat("crown") as at:
        at(1.2, click, *PROFILE[1])
        at(3.5, click, *PROFILE[2])
    with beat("rim") as at:
        at(.9, click, *PROFILE[3])
        at(2.7, click, *PROFILE[4])
        at(4.6, click, *PROFILE[5])
    with beat("underside") as at:
        at(1.0, click, *PROFILE[6])
        at(3.3, click, *PROFILE[7])
        at(5.0, click, *PROFILE[8])
    with beat("handle") as at:
        at(.7, click, *PROFILE[9])
        at(3.3, click, *PROFILE[10])
        at(6.5, click, *PROFILE[11])
    with beat("profile") as at:
        at(.1, move, 48, 29)
        at(.8, key, "alt+e")
        at(2.5, key, "d")
        at(5.0, move, 235, 205)
    shot("profile")
    with beat("section") as at:
        at(1.0, move, 15, 29)
        at(2.1, key, "alt+f")
        at(4.0, save, "p", SECTION)
    with beat("sweep") as at:
        at(.15, activate, outline)
        at(1.0, key, "alt+f")
        at(3.8, save, "s", SOLID)


def editor_drawing(editor, beat):
    with beat("open") as at:
        at(.1, activate, editor)
        at(2.5, open_ad3, SOLID)
    shot("front")
    with beat("translate") as at:
        at(2.0, click, 58, 260)
        at(5.7, drag, 174, 228, 347, 228)
    shot("translated")
    with beat("scale") as at:
        at(1.65, click, 38, 260)
        at(4.1, drag, 345, 229, 488, 229)
    shot("scaled")
    with beat("rotate") as at:
        at(.95, click, 17, 252)
        at(3.7, drag, 345, 212, 365, 254)
    shot("rotated")
    with beat("wire") as at:
        at(.75, click, 162, 30)
        at(2.65, key, "Home", "Return")
    shot("wire")
    with beat("underside_view") as at:
        at(1.0, drag, 345, 224, 359, 159)
    shot("underside")
    with beat("shade") as at:
        at(.3, click, 162, 30)
        at(1.5, key, "Home", "Down", "Down", "Down", "Return")
        at(4.7, click, 48, 30)
        at(6.1, key, "h")
    shot("shaded")
    with beat("color") as at:
        at(2.35, click, 37, 323)
        at(3.9, click, 347, 225, 3)
        at(6.0, key, "Home", "Return")
    shot("colored")
    with beat("light") as at:
        at(.5, click, 102, 30)
        at(2.0, key, "End", "Return")
        at(4.8, drag, 328, 207, 270, 150)
    shot("lit")
    with beat("finish") as at:
        at(.7, click, 17, 252)
        at(2.0, drag, 345, 224, 326, 268)
        at(5.0, move, 112, 419)
    shot("finished")


class Timeline:
    def __init__(self, narration, speed, clock):
        self.clock = clock
        self.speed = speed
        self.narration = narration
        self.schedule = []

    def __call__(self, name):
        @contextmanager
        def aligned():
            started = time.monotonic()
            with wave.open(str(self.narration / f"{name}.wav")) as wav:
                duration = wav.getnframes() / wav.getframerate()
            offset = started - self.clock
            self.schedule.append((name, offset, duration))
            print(f"{name}\t{offset:.3f}\t{duration:.3f}", flush=True)

            def at(seconds, action, *args):
                self.hold(started + seconds * self.speed)
                action(*args)

            yield at
            self.hold(started + (duration + .65) * self.speed)

        return aligned()

    @staticmethod
    def hold(deadline):
        time.sleep(max(0, deadline - time.monotonic()))


def record(narration, outline, editor):
    with (WORK / "record.log").open("w") as log:
        command = [
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "warning", "-stats_period", "0.12",
            "-progress", "pipe:1", "-f", "x11grab", "-framerate", "30",
            "-video_size", "616x450", "-i", f"{os.environ['DISPLAY']}+0,0",
            "-an", "-c:v", "libx264", "-threads", "2", "-preset", "ultrafast",
            "-crf", "12", "-pix_fmt", "yuv444p", str(WORK / "drawing.mkv"),
        ]
        capture = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                   stderr=log, text=True, bufsize=1)
        try:
            for line in capture.stdout:
                if re.fullmatch(r"out_time_us=\d+\n", line):
                    clock = time.monotonic() - int(line.split("=")[1]) / 1_000_000
                    break
            else:
                raise RuntimeError("Capture produced no frames")
            # Drain status reports while the drawing progresses.
            Thread(target=capture.stdout.read, daemon=True).start()
            time.sleep(.8)
            timeline = Timeline(narration, 1, clock)
            outline_drawing(outline, timeline)
            editor_drawing(editor, timeline)
            time.sleep(1.6)
        finally:
            if capture.poll() is None:
                capture.stdin.write("q\n")
                capture.stdin.flush()
                capture.wait(timeout=20)
        if capture.returncode:
            raise RuntimeError("FFmpeg capture failed")
    with (WORK / "timeline.tsv").open("w") as result:
        for name, offset, duration in timeline.schedule:
            print(f"{name}\t{offset:.3f}\t{duration:.3f}", file=result)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("inspect", "rehearse", "rehearse-editor", "record", "reopen"))
    parser.add_argument("narration", type=Path, nargs="?", default=Path("narration"))
    args = parser.parse_args()
    outline, editor = prepare()
    print(f"Outline={outline} 3D={editor}", flush=True)
    if args.mode == "inspect":
        shot("outline-empty")
        activate(editor)
        shot("editor-empty")
    elif args.mode == "reopen":
        shot_reader(editor, SECTION, "section-reopened")
        shot_reader(editor, SOLID, "solid-reopened")
    elif args.mode == "record":
        record(args.narration, outline, editor)
    else:
        timeline = Timeline(args.narration, .22, time.monotonic())
        if args.mode == "rehearse":
            outline_drawing(outline, timeline)
        editor_drawing(editor, timeline)


if __name__ == "__main__":
    main()
