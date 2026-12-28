#!/usr/bin/env python3
"""Record a fresh Trailblazer drawing and its Transedit reopen on Xvfb."""

import argparse
from contextlib import contextmanager
import io
import json
from pathlib import Path
import re
import os
import signal
import subprocess
import time
import wave

from PIL import Image

from sequence import BEATS
from session import Guest


START = re.compile(r"start: (\d+\.\d+)")
PLAN = Path("programs/cnc-cad-cam-3/new/film/plan")
LAYOUTS = {
    "full": ((640, 480), (160, 0), (203, 170, 0)),
    "list": ((720, 400), (4, 23), (170, 0, 0)),
    "code": ((720, 400), (0, 31), (0, 170, 0)),
}


def wait_for(test, seconds, message):
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        result = test()
        if result:
            return result
        time.sleep(0.12)
    raise RuntimeError(message)


def pixels(guest):
    data = subprocess.check_output(
        ["import", "-silent", "-window", guest.window, "png:-"], env=guest.env
    )
    return Image.open(io.BytesIO(data)).convert("RGB")


def matches(guest, name):
    size, point, color = LAYOUTS[name]
    screen = pixels(guest)
    return screen.size == size and screen.getpixel(point) == color


def layout(guest, name):
    wait_for(lambda: matches(guest, name), 8, f"{name} screen did not appear")
    guest.refresh()


def open_list(guest):
    try:
        wait_for(lambda: matches(guest, "list"), 3.0, "Transedit is still starting")
    except RuntimeError:
        guest.press("Escape")
    layout(guest, "list")


@contextmanager
def launch(workshop, take, display, mode):
    log = take.parent / (take.name + f"-{mode}.log")
    with log.open("w") as handle:
        process = subprocess.Popen(
            [workshop / PLAN / "start.sh", workshop, take, display, mode],
            stdout=handle, stderr=subprocess.STDOUT, start_new_session=True,
        )
        try:
            def ready():
                if process.poll() is not None:
                    raise RuntimeError(log.read_text())
                try:
                    return Guest(display)
                except (RuntimeError, subprocess.CalledProcessError):
                    return None

            guest = wait_for(ready, 15, "DOSBox-X did not open")
            try:
                yield guest
            finally:
                guest.close()
        finally:
            try:
                process.wait(timeout=3)
            except subprocess.TimeoutExpired:
                # This process group belongs to this private launcher and its children.
                os.killpg(process.pid, signal.SIGTERM)
                try:
                    process.wait(timeout=8)
                except subprocess.TimeoutExpired:
                    os.killpg(process.pid, signal.SIGKILL)
                    process.wait()


@contextmanager
def capture(take, display, part):
    capture_log = take / f"capture-{part}.log"
    with capture_log.open("w") as log:
        process = subprocess.Popen(
            ["ffmpeg", "-hide_banner", "-nostats", "-xerror", "-f", "x11grab",
             "-framerate", "30", "-draw_mouse", "0", "-video_size", "800x600",
             "-i", f"{display}.0", "-an", "-c:v", "libx264rgb", "-crf", "0",
             "-threads", "3", "-preset", "ultrafast", "-g", "30", str(take / f"raw-{part}.mkv")],
            stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=log,
        )
        try:
            match = wait_for(lambda: START.search(capture_log.read_text()), 8,
                             "FFmpeg did not start the X11 capture")
            yield float(match[1]) - (time.time() - time.monotonic())
        finally:
            if process.poll() is None:
                process.communicate(b"q\n", timeout=12)
            if process.returncode:
                raise RuntimeError(capture_log.read_text())


def sleep_until(instant):
    time.sleep(max(0, instant - time.monotonic()))


def beat_lengths(voice):
    result = {}
    for beat in BEATS:
        spoken = 0
        if beat.words:
            with wave.open(str(voice / f"{beat.name}.wav")) as wav:
                spoken = wav.getnframes() / wav.getframerate() + 0.78
        last_action = beat.actions[-1][0] if beat.actions else 0
        result[beat.name] = max(beat.minimum, spoken, last_action + 1.6)
    return result


def run_sequence(guest, take, origin, lengths, part, beats):
    actions = {
        "click": guest.click, "move": guest.move, "enter": guest.enter,
        "type": lambda value: guest.xdo("type", "--delay", "135", "--", value),
        "press": guest.press, "refresh": guest.refresh,
        "layout": lambda view: layout(guest, view),
    }
    timeline = []
    for beat in beats:
        start = time.monotonic()
        print(f"{start - origin:6.2f}  {beat.name}", flush=True)
        if beat.view:
            timeline.append({
                "name": beat.name, "view": beat.view,
                "source": start - origin, "seconds": lengths[beat.name],
                "recording": f"raw-{part}.mkv",
                "client": [guest.x, guest.y, guest.width, guest.height],
            })
        for offset, command, *arguments in beat.actions:
            sleep_until(start + offset)
            actions[command](*arguments)
        sleep_until(start + lengths[beat.name])
    (take / f"timeline-{part}.json").write_text(json.dumps(timeline, indent=2) + "\n")


def check_saved(take, workshop):
    for suffix in ("SRC", "CNC", "@01"):
        saved = take / "dos/PADDLE" / f"PADDLE.{suffix}"
        reference = workshop / PLAN / "drawings" / saved.name
        if saved.read_bytes() != reference.read_bytes():
            raise RuntimeError(f"{saved.name} differs from the rehearsed drawing")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workshop", type=Path)
    parser.add_argument("work", type=Path)
    parser.add_argument("display", choices=[f":{n}" for n in range(1710, 1720)])
    parser.add_argument("take", help="name for a fresh take directory within work")
    parser.add_argument("part", choices=("drawing", "editor"))
    args = parser.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9-]+", args.take):
        parser.error("use letters, digits or hyphens for the take name")
    workshop, work = args.workshop.resolve(), args.work.resolve()
    lengths = beat_lengths(work / "voice")
    take = work / args.take
    work.mkdir(parents=True, exist_ok=True)
    split = next(index for index, beat in enumerate(BEATS) if beat.name == "file-list")
    if args.part == "drawing":
        if take.exists():
            parser.error(f"{take} already exists")
        with launch(workshop, take, args.display, "new") as guest:
            time.sleep(1.7)
            guest.returns(9)
            time.sleep(0.45)
            for value in ("-2", "26", "-7", "7"):
                guest.enter(value)
            layout(guest, "full")
            guest.move(245, 157)
            with capture(take, args.display, args.part) as origin:
                time.sleep(0.75)
                run_sequence(guest, take, origin, lengths, args.part, BEATS[:split])
            guest.exit_with("mousemove", "--window", guest.window, "83", "438",
                            "sleep", "0.2", "mousedown", "1", "sleep", "0.13", "mouseup", "1")
        check_saved(take, workshop)
    else:
        check_saved(take, workshop)
        if (take / "raw-editor.mkv").exists():
            parser.error("the editor capture already exists")
        has_params = (take / "dos/PADDLE/PARAM.DAT").exists()
        with launch(workshop, take, args.display, "list") as guest:
            time.sleep(1.6)
            if not has_params:
                guest.returns(6)
            open_list(guest)
            with capture(take, args.display, args.part) as origin:
                time.sleep(0.75)
                run_sequence(guest, take, origin, lengths, args.part, BEATS[split:])
            guest.screenshot(take / "f9-reopened.png")
            guest.press("Escape")
            time.sleep(0.55)
            guest.exit_with("mousemove", "--window", guest.window, "83", "438",
                            "sleep", "0.2", "mousedown", "1", "sleep", "0.13", "mouseup", "1")


if __name__ == "__main__":
    main()
