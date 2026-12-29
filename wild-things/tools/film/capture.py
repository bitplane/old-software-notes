#!/usr/bin/env python3
"""Capture the take on the private X display, including the on-screen pointer."""
import json
import math
import os
import re
import shutil
import signal
import subprocess
import time
import wave
from pathlib import Path

from shots import RECORD_ORDER

FPS = 30
VOICE_LEAD = 0.36
PRODUCTION = Path(__file__).resolve().parent
WORK = Path(os.environ["WORK"])
DISPLAY = os.environ["DISPLAY"]
if DISPLAY not in {f":{display}" for display in range(1450, 1460)}:
    raise SystemExit("select an assigned hidden display before capturing")

PREFIX = WORK / "work/apron-wp/drive_c/WGWildThings"
SPOOL = Path((WORK / "work/cups-dir").read_text().strip()) / "spool"
TAKE = PRODUCTION / "take"
TAKE.mkdir(exist_ok=True)
spooled = set(SPOOL.glob("d*-001"))


def xdotool(*args):
    return subprocess.check_output(["xdotool", *map(str, args)], text=True)


def move(to_x, to_y):
    coordinates = dict(pair.split("=") for pair in xdotool(
        "getmouselocation", "--shell"
    ).splitlines())
    from_x, from_y = int(coordinates["X"]), int(coordinates["Y"])
    steps = min(21, max(5, math.ceil(math.dist((from_x, from_y), (to_x, to_y)) / 22)))
    for step in range(1, steps + 1):
        ratio = step / steps
        ratio = ratio * ratio * (3 - 2 * ratio)
        xdotool("mousemove", round(from_x + (to_x - from_x) * ratio),
                round(from_y + (to_y - from_y) * ratio))
        time.sleep(0.019)


def click(x, y):
    xdotool("mousemove", x, y, "mousedown", 1)
    time.sleep(0.09)
    xdotool("mouseup", 1)


def drag(x, start, end, step):
    xdotool("mousemove", x, start, "mousedown", 1)
    try:
        time.sleep(0.18)
        for y in range(start - step, end - 1, -step):
            xdotool("mousemove", x, y)
            time.sleep(0.105)
    finally:
        xdotool("mouseup", 1)


def collect_native():
    for source, target in (("Patterns.las", "APRON.LAS"), ("pocket.las", "POCKET.LAS"),
                           ("StyleSheet.dxf", "STYLE.DXF")):
        shutil.copyfile(PREFIX / source, TAKE / target)


def collect_print(name, page_count):
    deadline = time.monotonic() + 4
    while time.monotonic() < deadline:
        new_jobs = set(SPOOL.glob("d*-001")) - spooled
        if new_jobs:
            if len(new_jobs) != 1:
                raise RuntimeError(f"{name}: more than one new print job")
            job = new_jobs.pop()
            postscript = job.read_bytes()
            if re.search(rb"^%%EOF\s*$", postscript, re.M):
                pages = re.findall(rb"^%%Pages:\s*(\d+)", postscript, re.M)
                if not pages or int(pages[-1]) != page_count:
                    raise RuntimeError(f"{name}: expected {page_count} pages, got {pages}")
                (TAKE / f"{name}.PS").write_bytes(postscript)
                spooled.add(job)
                return
        time.sleep(0.2)
    raise RuntimeError(f"{name}: no complete print job")


def save_screen(name):
    subprocess.run(["import", "-window", "root", str(TAKE / name)], check=True)


actions = {
    "move": move, "click": click, "drag": drag,
    "keys": lambda *args: xdotool("key", "--delay", 145, *args),
    "collect_native": collect_native, "collect_print": collect_print, "save_screen": save_screen,
}


def wait_until(target):
    time.sleep(max(0, target - time.monotonic()))


def main():
    xdotool("getdisplaygeometry")
    take_path = PRODUCTION / "screen.mkv"
    with (PRODUCTION / "capture.log").open("w") as log:
        started = time.monotonic()
        recorder = subprocess.Popen([
            "ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "warning", "-y",
            "-thread_queue_size", "64", "-f", "x11grab", "-framerate", str(FPS),
            "-draw_mouse", "1", "-video_size", "1024x768", "-i", f"{DISPLAY}+0,0",
            "-an", "-c:v", "libx264rgb", "-crf", "0", "-preset", "ultrafast",
            "-g", "60", "-threads", "3", str(take_path),
        ], stdout=log, stderr=log)
        timecode = 1.5
        timeline = {}
        try:
            for name, _, events in RECORD_ORDER:
                if recorder.poll() is not None:
                    raise RuntimeError("screen recorder stopped")
                with wave.open(str(PRODUCTION / "voice" / f"{name}.wav"), "rb") as wav:
                    voice_length = wav.getnframes() / wav.getframerate()
                duration_frames = math.ceil(FPS * max(
                    VOICE_LEAD + voice_length + 0.8, events[-1][0] + 1.2
                ))
                if name == "28-finish":
                    duration_frames += 34
                timeline[name] = {
                    "start": round(timecode * FPS), "frames": duration_frames,
                    "voice_lead": VOICE_LEAD,
                }
                print(f"{timecode:6.2f}  {name}", flush=True)
                for offset, action, *params in events:
                    wait_until(started + timecode + offset)
                    actions[action](*params)
                timecode += duration_frames / FPS
            wait_until(started + timecode + 1)
        finally:
            if recorder.poll() is None:
                recorder.send_signal(signal.SIGINT)
                recorder.wait(timeout=15)
    (PRODUCTION / "timeline.json").write_text(json.dumps(timeline, indent=2) + "\n")


if __name__ == "__main__":
    main()
