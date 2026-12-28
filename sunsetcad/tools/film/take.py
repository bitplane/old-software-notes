#!/usr/bin/env python3
"""Rehearse or record the drain board by driving its real SunsetCAD controls."""
import argparse
from contextlib import contextmanager
import ctypes
import json
import math
import os
from pathlib import Path
import re
import subprocess
from threading import Thread
import time
import wave

HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("mode", choices=["rehearse", "record", "prepare", "prepare-after-circle", "record-tail", "reopen"])
parser.add_argument("work", type=Path)
parser.add_argument("workshop", type=Path)
parser.add_argument("display")
args = parser.parse_args()
if not re.fullmatch(r":[1-9][0-9]{2,4}", args.display):
    parser.error("Pass the assigned hidden display, including the colon.")

work = args.work.resolve()
workshop = args.workshop.resolve()
env = dict(os.environ, DISPLAY=args.display)
plan = workshop / "programs/sunsetcad/new/film/plan"
guest = work / "box/pfx/drive_c/SUNSET"
shots = work / args.mode
shots.mkdir(exist_ok=True)
recording = args.mode in {"record", "record-tail"}
speed = 1 if recording else 0.21
x11 = ctypes.CDLL("libX11.so.6")
x11.XOpenDisplay.argtypes = [ctypes.c_char_p]
x11.XOpenDisplay.restype = ctypes.c_void_p
x11.XWarpPointer.argtypes = [ctypes.c_void_p, ctypes.c_ulong, ctypes.c_ulong,
                           ctypes.c_int, ctypes.c_int, ctypes.c_uint, ctypes.c_uint,
                           ctypes.c_int, ctypes.c_int]
x11.XDefaultRootWindow.argtypes = [ctypes.c_void_p]
x11.XDefaultRootWindow.restype = ctypes.c_ulong
x11.XFlush.argtypes = [ctypes.c_void_p]
dpy = x11.XOpenDisplay(args.display.encode())
if not dpy:
    parser.error("The hidden display did not answer.")
root = x11.XDefaultRootWindow(dpy)
pointer = tuple(map(int, re.search(
    r"x:(\d+) y:(\d+)", subprocess.check_output(["xdotool", "getmouselocation"],
                                                env=env, text=True)).groups()))
timeline = []
gaps = []
start = time.monotonic()


def xdo(*command):
    return subprocess.run(["xdotool", *command], env=env, check=True, stdout=subprocess.PIPE)


def pause(seconds):
    time.sleep(seconds * speed)


def move(x, y):
    global pointer
    ax, ay = pointer
    steps = max(4, min(34, round(math.hypot(x - ax, y - ay) / 16)))
    for i in range(1, steps + 1):
        p = i / steps
        p = p * p * (3 - 2 * p)
        x11.XWarpPointer(dpy, 0, root, 0, 0, 0, 0,
                         round(ax + p * (x - ax)), round(ay + p * (y - ay)))
        x11.XFlush(dpy)
        time.sleep(0.019 * speed)
    pointer = x, y


def click(x, y, button=1):
    move(x, y)
    subprocess.run(["python3", plan / "restore-pointer.py", args.display], check=True)
    xdo("click", str(button))
    time.sleep(0.29 if recording else 0.23)


def keys(*values):
    xdo("key", "--clearmodifiers", *values)
    time.sleep(0.12)


def type_in(value):
    xdo("type", "--clearmodifiers", "--delay", "47" if recording else "3", "--", value)
    time.sleep(0.11)


def field(x, y, value, hold=0.55):
    click(x, y)
    keys("Home", "shift+End")
    type_in(value)
    pause(hold)


def menu(*points):
    for point in points:
        click(*point)


def snapshot(name):
    subprocess.run(["import", "-display", args.display, "-window", "root", shots / f"{name}.png"],
                   check=True)


@contextmanager
def beat(name, framing="wide", *, minimum=0, lead=0.28):
    print(name, flush=True)
    opened = time.monotonic()
    entry = {"name": name, "framing": framing, "start": opened - start, "lead": lead}
    yield
    if recording:
        with wave.open(str(work / "voice" / f"{name}.wav")) as clip:
            duration = clip.getnframes() / clip.getframerate()
        remaining = max(minimum, lead + duration + 0.9) - (time.monotonic() - opened)
        time.sleep(max(remaining, 0))
    snapshot(name)
    windows = subprocess.check_output(["wmctrl", "-lG"], env=env, text=True)
    if "SunsetCAD" not in windows or "Program Error" in windows:
        raise RuntimeError(f"The editor was unavailable at the end of {name}.")
    entry["end"] = time.monotonic() - start
    timeline.append(entry)
    (work / f"{args.mode}.json").write_text(json.dumps(timeline, indent=2) + "\n")
    if recording:
        suffix = "-tail" if args.mode == "record-tail" else ""
        (work / f"gaps{suffix}.json").write_text(json.dumps(gaps) + "\n")


def fit():
    menu((275, 40), (290, 61), (764, 65), (20, 123))
    time.sleep(0.32)


def fillet(first, second, initial=False):
    click(*first)
    pause(0.45)
    click(*second)
    if initial:
        field(63, 110, "0.5")
        keys("Tab")
        pause(1.0)
    else:
        pause(0.75)
    click(162, 97)
    pause(0.35)


def clear_debugger(before):
    windows = subprocess.check_output(["wmctrl", "-lG"], env=env, text=True)
    for line in windows.splitlines():
        if "Program Error" in line:
            click(504, 421)
            for _ in range(24):
                time.sleep(0.15)
                after = subprocess.check_output(["wmctrl", "-lG"], env=env, text=True)
                if "Program Error" not in after and "Wine Debugger" not in after and "SunsetCAD" in after:
                    break
            else:
                raise RuntimeError("Wine did not return to the drawing after the debugger closed.")
            if recording:
                gaps.append((before - start, time.monotonic() - start))
            print("Recovered the drawing from the Wine Program Error dialog", flush=True)
            break


def open_drawing():
    menu((17, 40), (36, 77))
    type_in("DRAINBRD.SSD")
    before = time.monotonic()
    keys("Return")
    time.sleep(0.75)
    clear_debugger(before)
    fit()


def layer_display(show):
    click(499, 762)
    click(90, 143)
    click(444, 184)
    if show:
        click(90, 129)
    click(423, 73)
    click(20, 178)


def draw_body():
    if (guest / "DRAINBRD.SSD").exists():
        raise RuntimeError("Move the earlier DRAINBRD.SSD out of the guest folder first.")

    with beat("setup", "setup", minimum=15):
        pause(2.3)
        menu((17, 40), (34, 61))
        pause(3.1)
        click(30, 245)
        move(182, 199)
        pause(4.65)
        click(260, 94)

    with beat("page", minimum=11):
        fit()
        pause(2.0)
        menu((69, 40), (78, 77), (152, 151))

    with beat("box-start", "entry", minimum=9):
        field(57, 99, "1.5", 1.2)
        field(57, 120, "1.75", 1.1)
        keys("Tab")

    with beat("box-size", "entry", minimum=9):
        field(211, 99, "8", 1.4)
        field(211, 120, "5", 1.1)
        keys("Tab")
        move(142, 119)
        pause(2.6)
        click(310, 92)

    with beat("explode", minimum=11):
        pause(2.0)
        click(48, 230)
        pause(1.15)
        click(400, 597)
        pause(2.2)
        click(400, 597, 3)

    with beat("fillet", minimum=10):
        pause(1.65)
        click(48, 177)
        fillet((170, 597), (126, 550), initial=True)

    with beat("radius", "corner", minimum=8):
        move(148, 590)
        pause(2.4)
        move(169, 596)
        pause(1.3)
        move(196, 597)

    with beat("corners", minimum=18):
        for first, second in [
            ((725, 597), (774, 549)), ((774, 239), (725, 191)), ((173, 191), (126, 239))
        ]:
            fillet(first, second)
            pause(2.65)

    with beat("circle", "entry", minimum=12):
        menu((69, 40), (78, 95), (161, 178))
        pause(1.5)
        field(64, 188, "2.5", 1.2)
        field(64, 209, "2.75", 1.2)
        keys("Tab")

    with beat("diameter", "entry", minimum=11):
        field(204, 209, "0.375")
        keys("Tab")
        move(58, 228)
        pause(5.05)
        move(216, 94)
        before = time.monotonic()
        click(216, 94)
        time.sleep(0.75)
        clear_debugger(before)

def array_through_lettering():
    with beat("pick-array", minimum=10):
        pause(1.65)
        click(74, 259)
        pause(1.0)
        click(220, 516)
        pause(1.65)
        click(220, 516, 3)

    with beat("array-counts", "entry", minimum=12):
        field(49, 180, "5")
        field(48, 223, "3")
        field(114, 181, "1.5")
        field(114, 223, "1.5")
        keys("Tab")
        pause(3.2)

    with beat("array-result", minimum=13):
        click(265, 97)
        pause(2.0)
        click(20, 178)
        move(748, 394)
        pause(2.8)
        move(675, 246)

    with beat("layer", minimum=14):
        pause(4.5)
        click(499, 762)
        click(90, 143)
        pause(1.1)
        field(475, 138, "CENTERLINES", 1.6)

    with beat("layer-style", "layer", minimum=11):
        click(514, 243)
        pause(0.9)
        click(480, 275)
        pause(1.15)
        click(514, 281)
        pause(0.9)
        click(476, 313)
        pause(1.65)
        click(423, 73)

    with beat("snap", minimum=12):
        pause(2.0)
        menu((236, 40), (243, 61))
        field(61, 118, "0.25", 2.1)
        click(195, 105)
        pause(1.3)
        click(74, 312)

    with beat("horizontal", minimum=12):
        menu((69, 40), (80, 60), (143, 108))
        move(85, 394)
        pause(2.5)
        click(85, 394)
        move(815, 394)
        pause(2.5)
        click(815, 394)
        pause(1.5)
        click(815, 394, 3)

    with beat("vertical", minimum=11):
        move(450, 618)
        pause(1.8)
        click(450, 618)
        move(450, 172)
        pause(2.45)
        click(450, 172)
        pause(1.35)
        click(450, 172, 3)
        click(20, 178)

    with beat("title-layer", minimum=13):
        click(499, 762)
        click(90, 129)
        click(423, 73)
        pause(2.5)
        menu((69, 40), (80, 181), (163, 315))
        type_in("CIDER PRESS DRAIN BOARD")
        click(30, 219)
        field(61, 110, "5.5")
        field(61, 133, "7.4")

    with beat("title-size", "lettering", minimum=11):
        click(127, 226)
        field(328, 203, "0.42", 1.45)
        field(328, 232, "0.24", 1.25)
        keys("Tab")
        pause(2.3)
        click(422, 97)

    with beat("footer", "lettering", minimum=15):
        menu((69, 40), (80, 181), (163, 315))
        type_in("8 x 5 IN   |   15 HOLES, 3/8 IN DIA   |   1-1/2 IN SPACING")
        field(61, 110, "5.5")
        field(61, 133, "0.95")
        click(127, 226)  # Bold is retained from the title.
        field(328, 203, "0.28")
        field(328, 232, "0.16")
        keys("Tab")
        pause(1.0)
        click(422, 97)
        click(20, 178)

    with beat("footer-read", "footer", minimum=11):
        move(20, 69)

    with beat("hide", minimum=16):
        pause(2.0)
        layer_display(False)
        move(20, 69)
        pause(5.15)
        layer_display(True)
        move(20, 69)

def save_and_finish():
    with beat("save", minimum=9):
        pause(0.6)
        move(34, 40)
        xdo("click", "1")
        pause(0.6)
        move(64, 112)
        xdo("click", "1")
        time.sleep(0.8)
        windows = subprocess.check_output(["wmctrl", "-lG"], env=env, text=True)
        if "Save As" not in windows:
            raise RuntimeError("SunsetCAD's Save As dialog did not appear.")
        type_in("DRAINBRD.SSD")
        pause(2.65)
        keys("Return")
        time.sleep(0.5)
        if not (guest / "DRAINBRD.SSD").is_file():
            raise RuntimeError("SunsetCAD did not write the SSD. The drawing remains open.")

    with beat("reopen", minimum=11):
        click(1020, 39)
        pause(1.2)
        open_drawing()

    with beat("closing", minimum=12):
        move(20, 40)
        pause(1.9)
        move(137, 18)

    with beat("opening", minimum=21, lead=1.1):
        move(336, 18)
        pause(4.5)
        move(202, 18)
        pause(3)
        move(137, 39)
        pause(3.3)
        move(18, 39)
        pause(3)
        move(18, 97)


def drain_progress(stream):
    for _ in stream:
        pass


def main():
    global start
    if args.mode == "reopen":
        if not (guest / "DRAINBRD.SSD").is_file():
            raise RuntimeError("The filmed SSD is missing from the guest.")
        open_drawing()
        windows = subprocess.check_output(["wmctrl", "-lG"], env=env, text=True)
        if "[DRAINBRD.SSD]" not in windows:
            raise RuntimeError("The editor did not reopen the filmed SSD.")
        move(20, 40)
        snapshot("DRAINBRD")
        return
    ffmpeg = None
    suffix = "-tail" if args.mode == "record-tail" else ""
    if recording:
        ffmpeg = subprocess.Popen([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "warning", "-stats_period", "0.1",
            "-progress", "pipe:1", "-f", "x11grab", "-probesize", "262144", "-framerate", "30",
            "-video_size", "1024x768", "-i", args.display, "-an", "-c:v", "libx264rgb",
            "-preset", "ultrafast", "-threads", "2", "-qp", "0", "-pix_fmt", "bgr0", str(work / f"capture{suffix}.mkv")],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    try:
        if ffmpeg:
            for line in ffmpeg.stdout:
                if line.startswith("out_time_us=") and line.split("=")[1].strip().isdecimal():
                    start = time.monotonic() - int(line.split("=")[1]) / 1_000_000
                    break
            else:
                raise RuntimeError("Screen capture did not start")
            Thread(target=drain_progress, args=(ffmpeg.stdout,), daemon=True).start()
        if args.mode in {"rehearse", "record", "prepare"}:
            draw_body()
        if args.mode != "record-tail":
            array_through_lettering()
        if args.mode not in {"prepare", "prepare-after-circle"}:
            save_and_finish()
    finally:
        if ffmpeg and ffmpeg.poll() is None:
            ffmpeg.stdin.write("q\n")
            ffmpeg.stdin.flush()
            try:
                ffmpeg.wait(timeout=20)
            except subprocess.TimeoutExpired:
                ffmpeg.terminate()
                ffmpeg.wait(timeout=5)
                raise
        (work / f"{args.mode}.json").write_text(json.dumps(timeline, indent=2) + "\n")
        if recording:
            (work / f"gaps{suffix}.json").write_text(json.dumps(gaps) + "\n")
    if ffmpeg and ffmpeg.returncode:
        raise RuntimeError(f"Screen capture exited with code {ffmpeg.returncode}")


if __name__ == "__main__":
    main()
