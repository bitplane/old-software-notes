#!/usr/bin/env python3
"""Play the Drafix mouse and keyboard cues into a private DOSBox-X display."""
import argparse
import math
import os
from pathlib import Path
import re
import shlex
import subprocess
import time


def xdo(*arguments):
    return subprocess.check_output(["xdotool", *map(str, arguments)], text=True)


class Guest:
    def __init__(self, speed):
        self.speed = speed
        self.window = xdo("getwindowfocus").strip()
        geometry = subprocess.check_output(
            ["xwininfo", "-id", self.window], text=True
        )
        self.left, self.top, width, height = (
            int(re.search(rf"{field}:\s*(-?\d+)", geometry)[1])
            for field in ("Absolute upper-left X", "Absolute upper-left Y", "Width", "Height")
        )
        if (width, height) != (640, 480):
            raise SystemExit(f"Expected a 640×480 guest, found {width}×{height}")
        position = dict(
            item.split("=") for item in xdo("getmouselocation", "--shell").splitlines()
        )
        self.position = int(position["X"]) - self.left, int(position["Y"]) - self.top

    def move(self, to_x, to_y):
        from_x, from_y = self.position
        distance = math.hypot(to_x - from_x, to_y - from_y)
        duration = min(0.62, 0.14 + distance / 850) / self.speed
        steps = max(1, round(duration * 30))
        for step in range(1, steps + 1):
            progress = step / steps
            fraction = progress * progress * (3 - 2 * progress)
            x = round(from_x + (to_x - from_x) * fraction)
            y = round(from_y + (to_y - from_y) * fraction)
            xdo("mousemove", self.left + x, self.top + y)
            time.sleep(duration / steps)
        self.position = to_x, to_y

    def action(self, action, snapshots):
        command, *args = action.split(",")
        if command == "key":
            xdo("key", "--delay", max(45, round(145 / self.speed)), *args)
        elif command == "text":
            xdo("type", "--delay", max(35, round(85 / self.speed)), ",".join(args))
        elif command == "right":
            xdo("click", 3)
        elif command == "wait":
            time.sleep(float(args[0]) / self.speed)
        elif command == "shot":
            if snapshots is not None:
                subprocess.run(
                    ["import", "-silent", "-window", self.window, str(snapshots / f"{args[0]}.png")],
                    check=True,
                )
            return
        else:
            x, y = int(command), int(args[0])
            self.move(x, y)
            time.sleep(max(.09, .17 / self.speed))
            if len(args) == 1:
                xdo("click", 1)
        time.sleep(max(.14, .33 / self.speed))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cues", type=Path)
    parser.add_argument("--speed", type=float, default=1)
    parser.add_argument("--snapshots", type=Path)
    parser.add_argument("--record", type=Path)
    args = parser.parse_args()
    display = os.environ.get("DISPLAY", "")
    if not re.fullmatch(r":122[0-9](?:\.0)?", display):
        parser.error("Set DISPLAY to an assigned hidden display from :1220 to :1229")
    if args.record and args.speed != 1:
        parser.error("Record the final mouse timing at normal speed")
    if args.snapshots:
        args.snapshots.mkdir(parents=True, exist_ok=True)
    guest = Guest(args.speed)
    lines = [
        parts
        for line in args.cues.read_text().splitlines()
        if (parts := shlex.split(line, comments=True))
    ]
    recording = None
    try:
        if args.record:
            # Leave one second of preroll before the action cue clock.
            recording = subprocess.Popen([
                "ffmpeg", "-hide_banner", "-loglevel", "warning", "-nostdin",
                "-f", "x11grab", "-framerate", "30", "-draw_mouse", "1",
                "-video_size", "640x480", "-i", f"{display}+{guest.left},{guest.top}",
                "-an", "-c:v", "ffv1", "-level", "3", "-threads", "2", str(args.record),
            ])
            time.sleep(1)
            if recording.poll() is not None:
                raise RuntimeError("Screen capture failed to start")
        start = time.monotonic()
        for timestamp, *actions in lines:
            due = start + float(timestamp) / args.speed
            time.sleep(max(0.0, due - time.monotonic()))
            print(f"{timestamp:>6}  {(time.monotonic() - start) * args.speed:7.2f}  {' '.join(actions)}", flush=True)
            for action in actions:
                guest.action(action, args.snapshots)
    finally:
        if recording is not None and recording.poll() is None:
            recording.terminate()
            recording.wait()


if __name__ == "__main__":
    main()
