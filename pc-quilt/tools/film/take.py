#!/usr/bin/env python3
"""Capture the live editor, timing guest input from the synthesized cue sheet."""

import json
import os
import signal
import subprocess
import sys
import time
from itertools import groupby
from pathlib import Path

from actions import ACTIONS

FPS = 30
LEAD_IN = 1.0
STILLS = {
    "grid": (5.5, "take-grid"),
    "right_close": (6.9, "take-apple"),
    "flip": (7.5, "take-flipped"),
    "alternate": (5.2, "take-alternating"),
    "size": (3.7, "take-layout"),
    "green": (6.6, "take-finished"),
    "preview": (5.0, "take-draft"),
    "end": (5.0, "take-ending"),
}


def wait_until(when):
    remaining = when - time.monotonic()
    if remaining > 0:
        time.sleep(remaining)


def capture_start(progress, recorder):
    deadline = time.monotonic() + 8
    while recorder.poll() is None and time.monotonic() < deadline:
        for line in progress.read_text().splitlines():
            if line.startswith("out_time_us="):
                first_time = float(line.split("=")[1]) / 1_000_000
                return time.monotonic() - first_time
        time.sleep(0.01)
    raise RuntimeError("FFmpeg did not start capturing the hidden display")


def run_action(ui, position, commands):
    if commands[0] == "shot":
        subprocess.run([ui, *commands], check=True)
        return

    # Send each pointer path through one X11 connection. The short sleeps let
    # the DOSBox guest see each relative movement while it owns the cursor.
    chain = ["xdotool"]
    for separator, part in groupby(commands, key=lambda arg: arg == ":"):
        if separator:
            continue
        op, *args = part
        if op in ("to", "tc"):
            x, y = args
            dx, dy = x - position[0], y - position[1]
            while dx or dy:
                sx = max(-12, min(dx, 12))
                sy = max(-12, min(dy, 12))
                chain.extend(["mousemove_relative", "--", sx, sy, "sleep", ".016"])
                dx -= sx
                dy -= sy
            position[:] = x, y
            chain.extend(["sleep", ".22"])
        if op in ("tc", "dbl", "rhere"):
            button = 3 if op == "rhere" else 1
            press = ["mousedown", button, "sleep", ".08", "mouseup", button, "sleep", ".08"]
            chain.extend(press * (2 if op == "dbl" else 1))
        if op == "key":
            for key in args:
                chain.extend(["key", "--delay", 60, key, "sleep", ".15"])
    subprocess.run(list(map(str, chain)), check=True)


def record(ui, work):
    timing = json.loads((work / "timing.json").read_text())
    position = list(map(int, (Path(os.environ["W"]) / "mouse.pos").read_text().split()))
    progress = work / "record-progress.txt"
    progress.write_text("")
    recorder = subprocess.Popen([
        "ffmpeg", "-n", "-nostdin", "-loglevel", "error", "-stats_period", "0.1",
        "-progress", str(progress), "-f", "x11grab", "-draw_mouse", "0",
        "-framerate", str(FPS), "-video_size", "640x480", "-i", os.environ["DISPLAY"],
        "-fps_mode", "cfr", "-c:v", "ffv1", "-threads", "2", str(work / "capture.mkv"),
    ])
    try:
        epoch = capture_start(progress, recorder) + LEAD_IN
        for cue, segment in timing["cues"].items():
            wait_until(epoch + segment["start"])
            print(f"{segment['start']:6.2f}  {cue}", flush=True)
            events = list(ACTIONS.get(cue, []))
            if cue in STILLS:
                offset, name = STILLS[cue]
                events.append((offset, "shot", name))
            for offset, *commands in sorted(events):
                target = epoch + segment["start"] + offset
                wait_until(target)
                if recorder.poll() is not None:
                    raise RuntimeError("FFmpeg stopped during the take")
                late = time.monotonic() - target
                if late > 0.25:
                    print(f"  {late:.2f}s behind for {commands}", flush=True)
                run_action(ui, position, commands)
        wait_until(epoch + timing["duration"] + 0.8)
    finally:
        if recorder.poll() is None:
            recorder.send_signal(signal.SIGINT)
            recorder.wait(timeout=10)


if __name__ == "__main__":
    record(sys.argv[1], Path(sys.argv[2]).resolve())
