#!/usr/bin/env python3
"""Draw and record a fresh Quilt-Pro block on an assigned private display."""
import argparse
import csv
import json
import os
from pathlib import Path
import re
import subprocess
import time
import wave

from actions import ACTIONS, CLEAR_SELECTION, PRINT_QUILT

SCRIPTS = Path(__file__).resolve().parent
STARTUP_TIMEOUT = 45
PARTS = {
    "layout": ("14-repeat", "24-print-pattern"),
    "reopen": ("27-reopen", "28-finish"),
}
OPEN_BLOCK = ("click", 106, 27, "click", 127, 63, "click", 135, 252, "click", 408, 320)
OPEN_PROJECT = ("click", 19, 27, "click", 54, 64, "click", 135, 252, "click", 408, 320)


def wait_for(check, timeout, label, launcher):
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if launcher.poll() is not None:
            raise RuntimeError(f"Guest exited while waiting for {label}")
        if check():
            return
        time.sleep(0.25)
    raise RuntimeError(f"Timed out waiting for {label}")


def guest(args, *actions, step=18):
    env = {**os.environ, "QP_DISPLAY": str(args.display), "QP_MOUSE_STEP": str(step)}
    subprocess.run(["./guest", *map(str, actions)], cwd=args.take, env=env, check=True)


def shot(args, label):
    guest(args, "shot", f"shots/{label}.png")


def start_picture(args, log):
    env = {
        **os.environ, "DISPLAY": f":{args.display}",
        "XAUTHORITY": str(args.take / f"xauthority-{args.display}"),
    }
    return subprocess.Popen(
        ["ffmpeg", "-n", "-hide_banner", "-nostats", "-f", "x11grab", "-draw_mouse", "0",
         "-framerate", "30", "-video_size", "640x480", "-i", f":{args.display}",
         "-c:v", "ffv1", "-threads", "2", "-g", "30", "-pix_fmt", "bgr0",
         str(args.output / "capture.mkv")],
        env=env, stdin=subprocess.PIPE, stdout=log, stderr=log,
    )


def prepare_blank(args, launcher):
    env = {
        **os.environ, "DISPLAY": f":{args.display}",
        "XAUTHORITY": str(args.take / f"xauthority-{args.display}"),
    }

    def window_ready():
        result = subprocess.run(["xwininfo", "-root", "-tree"], env=env, capture_output=True, text=True)
        return "640x480+" in result.stdout and "DOSBox-X" in result.stdout

    wait_for(window_ready, STARTUP_TIMEOUT, "the VGA window", launcher)
    time.sleep(7)
    guest(args, "align", "capture", "anchor", "click", 623, 12, "double", 475, 433, step=85)
    shot(args, "blank")


def do_cues(args, launcher, cues):
    marks = []
    for cue in cues:
        cue_id = cue["id"]
        if cue["framing"].startswith("proof"):
            continue
        if cue_id == "27-reopen" and args.part == "full":
            guest(args, *CLEAR_SELECTION, step=85)
        start = time.time()
        clock = time.monotonic()
        print(cue_id, flush=True)
        for offset, actions in ACTIONS[cue_id]:
            if not args.rehearse:
                time.sleep(max(0, clock + offset - time.monotonic()))
            guest(args, *actions, step=60 if args.rehearse else 18)
        if not args.rehearse:
            with wave.open(str(args.output / "voice" / (cue_id + ".wav"))) as voice:
                length = voice.getnframes() / voice.getframerate()
            time.sleep(max(0, clock + max(float(cue["seconds"]), length + 1.0) - time.monotonic()))
        marks.append({"id": cue_id, "start": start, "end": time.time()})
        shot(args, cue_id)
        if launcher.poll() is not None:
            raise RuntimeError(f"Guest exited during {cue_id}")
        (args.output / "marks.json").write_text(json.dumps(marks, indent=2) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("take", type=Path)
    parser.add_argument("display", type=int)
    parser.add_argument("output", type=Path)
    parser.add_argument("--rehearse", action="store_true")
    parser.add_argument("--part", choices=("full", *PARTS), default="full",
                        help="Resume from the saved block or project in a new guest")
    args = parser.parse_args()
    args.take = args.take.resolve()
    args.output = args.output.resolve()
    args.output.mkdir(parents=True, exist_ok=True)
    (args.take / "shots").mkdir(exist_ok=True)
    with (SCRIPTS / "script.tsv").open() as file:
        cues = list(csv.DictReader(file, delimiter="\t"))
    exports = [
        "C/QUILTPRO/BLOCKS/PINWHEEL.BLK", "C/QUILTPRO/PROJECTS/ROCKER.PRJ",
        "C/YARDAGE.PS", "C/TRIANGLE.PS", "C/QUILT.PS",
    ]
    required, fresh = {
        "full": ([], exports),
        "layout": (exports[:1], exports[1:4]),
        "reopen": (exports[:4], exports[4:]),
    }[args.part]
    for name in required:
        if not (args.take / name).is_file():
            parser.error(f"Missing input for the {args.part} pickup: {name}")
    for name in fresh:
        if (args.take / name).exists():
            parser.error(f"Start with a clean take folder. Already exists: {name}")
    if args.part in PARTS:
        first, last = PARTS[args.part]
        cues = [cue for cue in cues if first <= cue["id"] <= last]
    if not args.rehearse and (args.output / "capture.mkv").exists():
        parser.error("Capture already exists. Supply a fresh output folder with the voice clips.")
    launcher = subprocess.Popen(["./run-hidden", str(args.display)], cwd=args.take)
    capture = None
    try:
        with (args.output / "capture.log").open("w") as log:
            prepare_blank(args, launcher)
            if args.part == "layout":
                guest(args, *OPEN_BLOCK, "wait", 0.7, "click", 612, 106, step=85)
                for ident in ("11-layout", "12-block-size", "13-dimensions"):
                    for _, actions in ACTIONS[ident]:
                        guest(args, *actions, step=110)
                shot(args, "pickup-layout")
            elif args.part == "reopen":
                guest(args, *OPEN_PROJECT, "wait", 0.8, "move", 426, 349, step=85)
            if not args.rehearse:
                capture = start_picture(args, log)
                def recording():
                    text = (args.output / "capture.log").read_text()
                    found = re.search(r"start: (\d+\.\d+)", text)
                    return capture.poll() is None and found and "Output #0" in text

                wait_for(recording, 12, "the capture stream", launcher)
            do_cues(args, launcher, cues)
            if capture:
                capture.communicate(b"q\n", timeout=12)
                if capture.returncode != 0:
                    raise RuntimeError("Screen capture failed, see capture.log")
            if args.part != "layout":
                guest(args, *PRINT_QUILT, "wait", 1.3, step=60)
                shot(args, "after-quilt-print")
            for name in fresh:
                if not (args.take / name).is_file():
                    raise RuntimeError(f"Missing guest output: {name}")
    finally:
        if capture and capture.poll() is None:
            capture.terminate()
            capture.wait(timeout=8)
        if launcher.poll() is None:
            launcher.terminate()
            launcher.wait(timeout=10)


if __name__ == "__main__":
    main()
