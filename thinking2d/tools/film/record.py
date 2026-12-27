#!/usr/bin/env python3
"""Record the hidden session and align the action marks to its first frame."""
import argparse
import os
from pathlib import Path
import queue
import subprocess
import threading
import time

from actions import Take


def follow_progress(pipe, frames):
    aligned = False
    for line in pipe:
        if not aligned and line.startswith("out_time_us="):
            value = line.strip().split("=", 1)[1]
            if value.isdigit():
                frames.put(time.monotonic() - int(value) / 1_000_000)
                aligned = True


def record(take, display, work):
    take.prepare()
    out = work / "take.mkv"
    if out.exists():
        raise RuntimeError(f"Capture already exists at {out}")
    command = [
        "ffmpeg", "-hide_banner", "-loglevel", "warning", "-stats_period", "0.1",
        "-progress", "pipe:1", "-f", "x11grab", "-framerate", "30",
        "-probesize", "262144", "-video_size", "1120x840", "-draw_mouse", "1",
        "-i", f"{display}.0", "-an", "-vf", "fps=30", "-c:v", "libx264",
        "-threads", "2", "-preset", "ultrafast", "-tune", "zerolatency",
        "-crf", "13", "-pix_fmt", "yuv444p", str(out),
    ]
    with (work / "capture.log").open("w") as errors:
        capture = subprocess.Popen(command, text=True, stdin=subprocess.PIPE,
                                   stdout=subprocess.PIPE, stderr=errors)
        frames = queue.Queue()
        worker = threading.Thread(target=follow_progress, args=(capture.stdout, frames),
                                  daemon=True)
        worker.start()
        try:
            start = frames.get(timeout=15)
            (work / "capture-start.txt").write_text(f"{start:.6f}\n")
            take.wait(.55)
            take.construct()
            take.history()
            take.write_events()
        finally:
            if capture.poll() is None:
                capture.stdin.write("q\n")
                capture.stdin.flush()
                capture.wait(timeout=12)
        if capture.returncode:
            raise RuntimeError(f"Capture failed. See {work / 'capture.log'}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("display")
    parser.add_argument("session", type=Path)
    parser.add_argument("work", type=Path)
    parser.add_argument("plan", type=Path)
    args = parser.parse_args()
    args.work.mkdir(parents=True, exist_ok=True)
    os.environ["DISPLAY"] = args.display
    os.environ["XAUTHORITY"] = str(args.session / "xauth")
    record(Take(args.session, args.work, args.plan, False), args.display, args.work)


if __name__ == "__main__":
    main()
