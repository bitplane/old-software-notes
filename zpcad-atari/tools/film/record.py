#!/usr/bin/env python3
"""Record the Atari screen and cue the scripted operator in real time."""
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import time

work = Path(sys.argv[1]).resolve()
scenes = json.loads((work / "scenes.json").read_text())
markers = {}
os.environ.update({
    "ZPCAD_WORK": str(work),
    "ZPCAD_DISPLAY": "1550",
    "DISPLAY": ":1550",
})
sys.dont_write_bytecode = True
import go

os.chdir(work)

def play(action):
    steps = ["t:" + action[1:], "k:Return"] if action.startswith("=") else [action]
    go.run_steps(steps)

def wait_until(when):
    time.sleep(max(0, when - time.monotonic()))

if len(sys.argv) > 2 and sys.argv[2] == "rehearse":
    selected = set(sys.argv[3:])
    for scene in scenes:
        if selected and scene["id"] not in selected:
            continue
        print(scene["id"], flush=True)
        for _, action in scene["actions"]:
            play(action)
            if scene["id"] in {"zoom", "save", "reopen"}:
                time.sleep(0.55)
        play("s:rehearse-" + scene["id"])
    sys.exit()

with (work / "capture.log").open("w") as log:
    capture = subprocess.Popen(
        ["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "warning", "-y",
         "-f", "x11grab", "-framerate", "30", "-video_size", "640x400",
         "-draw_mouse", "0", "-i", ":1550.0+100,100", "-an", "-c:v", "ffv1",
         "-threads", "2", "-pix_fmt", "bgr0", work / "live.mkv"],
        stderr=log,
    )
    start = time.monotonic()
    try:
        wait_until(start + 1.25)
        for scene in scenes:
            if capture.poll() is not None:
                raise RuntimeError("Capture ended early. Read capture.log.")
            cue = time.monotonic()
            markers[scene["id"]] = round(cue - start, 3)
            (work / "markers.json").write_text(json.dumps(markers, indent=2) + "\n")
            print(f"{markers[scene['id']]:6.2f}  {scene['id']}", flush=True)
            for offset, action in scene["actions"]:
                wait_until(cue + offset)
                play(action)
            wait_until(cue + scene["duration"] + 2.1)
            go.grab().save(work / "shots" / ("take-" + scene["id"] + ".png"))
        time.sleep(2.5)
    finally:
        capture.send_signal(signal.SIGINT)
        capture.wait(timeout=15)
