#!/usr/bin/env python3
"""Capture a live drawing take and write frame times for each narration cue."""
from pathlib import Path
import argparse
import json
import queue
import subprocess
import sys
import threading
import time

from drive import DISPLAY, WORK, Guest

PLAN = Path(__file__).resolve().parent.parent / "plan"


def play(guest, cues, duration, clock, capture, name, journal=None):
    marks = []
    for cue in cues:
        ident = cue["cue"]
        started = time.monotonic()
        offset = started - clock
        print(f"{offset:7.2f}  {ident}", flush=True)
        marks.append((ident, offset))
        if journal is not None:
            print(f"{ident}\t{offset:.6f}", file=journal, flush=True)
        for at, line in cue.get("actions", []):
            time.sleep(max(0, started + float(at) - time.monotonic()))
            guest.execute(line)
        guest.shot(f"{name}-{ident}")
        if capture is not None and capture.poll() is not None:
            raise RuntimeError("The screen capture stopped during the take")
        time.sleep(max(0, started + duration[ident] + .75 - time.monotonic()))
    return marks, time.monotonic() - clock


def startup(process):
    frames = queue.Queue()

    def read():
        for line in process.stdout:
            if line.startswith("out_time_us="):
                elapsed = line.strip().split("=", 1)[1]
                if elapsed.isdecimal() and int(elapsed):
                    frames.put(time.monotonic() - int(elapsed) / 1_000_000)

    threading.Thread(target=read, daemon=True).start()
    try:
        return frames.get(timeout=20)
    except queue.Empty as exc:
        raise RuntimeError("No frames arrived from the hidden display") from exc


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name")
    parser.add_argument("--rehearse", action="store_true")
    parser.add_argument("--from-cue")
    parser.add_argument("--to-cue")
    args = parser.parse_args()
    cues = json.loads((PLAN / "actions.json").read_text())
    names = [cue["cue"] for cue in cues]
    if args.from_cue:
        cues = cues[names.index(args.from_cue):]
    if args.to_cue:
        endpoint = next(i for i, cue in enumerate(cues) if cue["cue"] == args.to_cue)
        cues = cues[:endpoint + 1]
    guest = Guest()
    if args.rehearse:
        fast = [{**cue, "actions": [(0, line) for _, line in cue.get("actions", [])]} for cue in cues]
        play(guest, fast, dict.fromkeys(names, 0), time.monotonic(), None, args.name)
        return

    lengths = {ident: float(value) for ident, value in (line.split() for line in sys.stdin)}
    if set(lengths) != set(names):
        raise ValueError("Pass the complete voice-times.tsv on standard input")
    raw = WORK / "raw"
    raw.mkdir(exist_ok=True)
    command = [
        "ffmpeg", "-n", "-hide_banner", "-loglevel", "warning",
        "-progress", "pipe:1", "-stats_period", "0.20", "-thread_queue_size", "128",
        "-f", "x11grab", "-framerate", "30", "-video_size", "640x480", "-draw_mouse", "0",
        "-i", f":{DISPLAY}+0,0", "-an", "-vf", "fps=30", "-c:v", "libx264", "-threads", "2",
        "-preset", "ultrafast", "-tune", "zerolatency", "-crf", "12", "-pix_fmt", "yuv444p",
        str(raw / f"{args.name}.mkv"),
    ]
    with (raw / f"{args.name}.log").open("w") as errors, (raw / f"{args.name}.tsv").open("x") as journal:
        process = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                   stderr=errors, text=True)
        try:
            clock = startup(process)
            time.sleep(.5)
            marks, end = play(guest, cues, lengths, clock, process, args.name, journal)
            (raw / f"{args.name}.json").write_text(json.dumps({"marks": marks, "end": end}, indent=2))
            time.sleep(.3)
        finally:
            if process.poll() is None:
                process.stdin.write("q\n")
                process.stdin.flush()
                process.wait(timeout=15)
    if process.returncode:
        raise RuntimeError(f"Screen capture exited with code {process.returncode}")


if __name__ == "__main__":
    main()
