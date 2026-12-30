#!/usr/bin/env python3
"""Record a timed take in the running ARKEY demo on the workshop's hidden X server."""
import argparse
import csv
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import time

FILM = Path(__file__).resolve().parents[1]
WORK = Path(os.environ.get("W", Path.home() / "tmp/oc-film-arkey-atari"))
DISPLAY_NUMBER = os.environ.get("ARKDISP", "1550")
RUN = WORK / "run2"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--from-scene", help="start at this scene in an already prepared drawing")
parser.add_argument("--stem", default="take", help="base name for the raw recording and timeline")
args = parser.parse_args()
RAW = RUN / (args.stem + ".mkv")
PROGRESS = RUN / (args.stem + "-progress.txt")

if not DISPLAY_NUMBER.isdigit() or not 1550 <= int(DISPLAY_NUMBER) <= 1559:
    raise SystemExit("Use the assigned hidden display range :1550 to :1559.")

os.environ.update(ARKDISP=DISPLAY_NUMBER, RUN=str(RUN), SPEED="1.2")

# Import the workshop driver after setting its display and cursor position file.
sys.dont_write_bytecode = True
sys.path.insert(0, str(FILM.parent / "notes/tools"))
import drive

drive.do("home")
with (FILM / "plan/script.tsv").open() as script:
    scenes = list(csv.DictReader(script, delimiter="\t"))
if args.from_scene:
    scenes = scenes[[scene["scene"] for scene in scenes].index(args.from_scene):]

PROGRESS.write_text("")
with (RUN / (args.stem + ".log")).open("w") as log:
    camera = subprocess.Popen(
        [
            "ffmpeg", "-nostdin", "-y", "-loglevel", "warning", "-stats_period", "0.1",
            "-progress", str(PROGRESS), "-f", "x11grab", "-draw_mouse", "0",
            "-framerate", "30", "-video_size", "640x400", "-probesize", "32",
            "-analyzeduration", "0", "-i", f":{DISPLAY_NUMBER}.0+0,0",
            "-an", "-c:v", "libx264", "-preset", "ultrafast", "-qp", "0",
            "-pix_fmt", "yuv444p", "-threads", "2", str(RAW),
        ],
        stderr=log,
    )
    timeline = []
    try:
        deadline = time.monotonic() + 15
        while time.monotonic() < deadline and camera.poll() is None:
            points = [
                line.partition("=")[2] for line in PROGRESS.read_text().splitlines()
                if line.startswith("out_time_us=") and line.partition("=")[2].isdigit()
            ]
            if points and int(points[-1]) > 0:
                origin = time.monotonic() - int(points[-1]) / 1_000_000
                break
            time.sleep(0.04)
        else:
            raise RuntimeError("X11 capture did not start. See capture.log.")

        for scene in scenes:
            if camera.poll() is not None:
                raise RuntimeError("X11 capture stopped. See capture.log.")
            start = time.monotonic()
            print(f"{start - origin:6.2f}s {scene['scene']}", flush=True)
            for command in filter(None, scene["actions"].split("|")):
                drive.do(command)
            time.sleep(max(0, start + float(scene["seconds"]) - time.monotonic()))
            timeline.append({
                "scene": scene["scene"],
                "frame": scene["frame"],
                "source": RAW.name,
                "start": start - origin,
                "end": time.monotonic() - origin,
            })
        time.sleep(0.4)
    finally:
        if camera.poll() is None:
            camera.send_signal(signal.SIGINT)
            camera.wait(timeout=15)
    timing = RUN / (args.stem + "-timing.json")
    temporary_timing = timing.with_suffix(".json.tmp")
    temporary_timing.write_text(json.dumps(timeline, indent=2) + "\n")
    temporary_timing.replace(timing)
