#!/usr/bin/env python3
"""Rehearse or record one fresh DOSBox-X session in an assigned hidden display."""

import argparse
from collections import deque
import json
import os
from pathlib import Path
import re
import signal
import subprocess
from threading import Thread
import time

from cues import CUES, REOPEN


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("display")
    parser.add_argument("take", type=Path, help="A directory that does not yet exist")
    parser.add_argument("--rehearse", action="store_true")
    parser.add_argument("--pace", type=float, default=0.28,
                        help="Recording seconds per screen second in the finished film")
    args = parser.parse_args()
    if not 0.25 <= args.pace <= 1:
        parser.error("--pace must be between 0.25 and 1")
    take = args.take.resolve()
    env = dict(os.environ, DISPLAY=args.display)

    def x(*command):
        return subprocess.check_output(command, env=env, text=True)

    guest = subprocess.Popen([args.plan.resolve() / "run-dizzy.sh", args.display, take],
                             start_new_session=True)
    capture = None
    try:
        for _ in range(80):
            if guest.poll() is not None:
                raise RuntimeError(f"DOSBox-X launcher exited with code {guest.returncode}")
            try:
                window = subprocess.check_output(
                    ["xdotool", "search", "--onlyvisible", "--class", "dosbox-x"],
                    env=env, text=True, stderr=subprocess.DEVNULL,
                ).split()[0]
                x("xdotool", "windowfocus", window)
                bounds = x("xwininfo", "-id", window)
                values = [int(re.search(pattern + r":\s+(\d+)", bounds)[1])
                          for pattern in ("upper-left X", "upper-left Y", "Width", "Height")]
                left, top, width, height = values
                if (width, height) == (720, 400):
                    break
            except (subprocess.CalledProcessError, IndexError, TypeError):
                pass
            time.sleep(0.1)
        else:
            raise RuntimeError("Could not find the 720×400 DOS text window")

        def screenshot(name):
            x("import", "-silent", "-window", window, str(take / f"{name}.png"))

        def action(operation):
            if operation.startswith("!"):
                x("xdotool", "type", "--clearmodifiers", "--delay",
                  str(20 if args.rehearse else round(72 * args.pace)), "--", operation[1:])
                x("xdotool", "key", "Return")
            elif operation.startswith("@"):
                screenshot(operation[1:])
            else:
                x("xdotool", "key", operation)

        if not args.rehearse:
            capture = subprocess.Popen([
                "ffmpeg", "-hide_banner", "-loglevel", "warning", "-nostats", "-stats_period", "0.25", "-progress", "pipe:1",
                "-f", "x11grab", "-framerate", "60", "-draw_mouse", "0",
                "-video_size", f"{width}x{height}", "-i", f"{args.display}+{left},{top}",
                "-c:v", "libx264rgb", "-threads", "2", "-preset", "ultrafast", "-crf", "0",
                "-bf", "0", str(take / "dos.mkv"),
            ], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
            progress_time = 0
            for status in capture.stdout:
                if status.startswith("out_time_us=") and "N/A" not in status:
                    progress_time = int(status.split("=")[1]) / 1_000_000
                if status.strip() == "progress=continue":
                    break
            else:
                raise RuntimeError("Screen capture did not start")
            origin = time.monotonic() - progress_time
            progress_reader = Thread(target=deque, args=(capture.stdout,),
                                     kwargs={"maxlen": 0}, daemon=True)
            progress_reader.start()

        schedule = []
        for cue in CUES:
            start = time.monotonic()
            print(cue.name, flush=True)
            if args.rehearse:
                for _, operation in cue.actions:
                    action(operation)
                    time.sleep(0.42 if operation != "n" else 1)
                if cue.view not in ("map", "section", "fullplot"):
                    screenshot(cue.name)
            else:
                schedule.append({"name": cue.name, "start": round(start - origin, 3)})
                for second, operation in cue.actions:
                    time.sleep(max(0, start + second * args.pace - time.monotonic()))
                    action(operation)
                time.sleep(max(0, start + cue.seconds * args.pace - time.monotonic()))

        if capture:
            capture.stdin.write("q\n")
            capture.stdin.flush()
            capture.wait(timeout=10)
            progress_reader.join(timeout=2)
            if capture.returncode:
                raise RuntimeError("Screen capture failed")
            (take / "schedule.json").write_text(json.dumps({"pace": args.pace, "shots": schedule}, indent=2) + "\n")

        # Reopen the actual saved take and leave through Dizzy before stopping DOSBox-X.
        for operation in REOPEN:
            action(operation)
            time.sleep(0.45)
        guest.wait(timeout=10)
        if guest.returncode:
            raise RuntimeError(f"DOSBox-X launcher exited with code {guest.returncode}")

    finally:
        if capture and capture.poll() is None:
            capture.terminate()
            capture.wait(timeout=10)
        if guest.poll() is None:
            # The launcher and its children are the only members of this group.
            os.killpg(guest.pid, signal.SIGTERM)
            guest.wait(timeout=10)


if __name__ == "__main__":
    main()
