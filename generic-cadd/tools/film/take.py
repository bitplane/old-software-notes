#!/usr/bin/env python3
"""Generate speech and record the narrated drawing cues on a private X display."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import re
import signal
import subprocess
import sys
from threading import Thread
import time
import wave

SCRIPTS = Path(__file__).resolve().parent
AUDIO = Path("audio")
SHOTS = Path("shots")
FPS = 30
WIDE = "wide"


def beats():
    screenplay = (SCRIPTS / "script.txt").read_text().strip()
    parts = re.split(r"^\[([^\n]+)\]\n", screenplay, flags=re.M)[1:]
    for i, (heading, line) in enumerate(zip(parts[::2], parts[1::2]), 1):
        select, _, framing = heading.partition(" | ")
        yield {"id": i, "cue": select, "framing": framing or WIDE, "line": line.strip()}


def wav(beat):
    return AUDIO / f"{beat['id']:02}.wav"


def generate_voice(speak):
    AUDIO.mkdir(exist_ok=True)

    def speak_one(beat):
        result = subprocess.run([speak, wav(beat), beat["line"], "1.12"],
                                capture_output=True, text=True, check=True)
        return f"{beat['id']:02}  {result.stdout.split()[0]}"

    with ThreadPoolExecutor(max_workers=3) as pool:
        for result in pool.map(speak_one, beats()):
            print(result, flush=True)


def screenshot(display, dest):
    subprocess.run(["import", "-display", f":{display}", "-window", "root",
                    "-crop", "1280x960+0+0", "+repage", str(dest)], check=True)


def replay(display, cue, spread=0, key_delay=74):
    subprocess.run([sys.executable, SCRIPTS / "drive.py", str(display), cue,
                    "--key-delay", str(key_delay), "--pause", "0.23",
                    "--spread", f"{spread:.3f}"], check=True)


def actions():
    names = {}
    for line in (SCRIPTS / "commands.txt").read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("["):
            name = line[1:-1]
            names[name] = []
        else:
            names[name].append(line.split(maxsplit=1))
    return names


def action_budget(cue, duration, catalog):
    name, _, bounds = cue.partition(":")
    steps = catalog[name]
    if bounds:
        start, end = map(int, bounds.split("-"))
        if not 1 <= start <= end <= len(steps):
            raise ValueError(cue)
        steps = steps[start - 1:end]
    estimates = {"value": .49, "type": .28, "key": .30,
                 "menu": .82, "pick": .82, "move": .69}
    seconds = 0.14
    for action, value in steps:
        if action == "wait":
            seconds += float(value)
        else:
            seconds += estimates[action] + (len(value) * .074 if action in {"type", "value"} else 0)
    # Keep prompts in view as the corresponding phrase is spoken.
    distributed = max(0, min(.82, (duration * .82 - seconds) / len(steps)))
    return seconds, distributed


def start_capture(display, log):
    env = dict(os.environ, DISPLAY=f":{display}")
    command = [
        "ffmpeg", "-y", "-nostdin", "-hide_banner", "-loglevel", "warning",
        "-stats_period", "0.2", "-progress", "pipe:1",
        "-f", "x11grab", "-draw_mouse", "0", "-framerate", str(FPS),
        "-video_size", "1280x960", "-i", f":{display}.0+0,0",
        "-c:v", "libx264rgb", "-preset", "ultrafast", "-threads", "3",
        "-crf", "0", "-g", str(FPS), "-fps_mode", "cfr", "take.mkv",
    ]
    process = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=log, env=env, text=True)
    return process


def capture_clock(process):
    for line in process.stdout:
        if line.startswith("out_time_us="):
            value = line.partition("=")[2].strip()
            if value.isdigit() and int(value) > 0:
                return time.monotonic() - int(value) / 1_000_000 - 1 / FPS
    raise RuntimeError("Capture exited before reporting its start time. See capture.log.")


def record(display):
    catalog = actions()
    script = list(beats())
    for beat in script:
        with wave.open(str(wav(beat)), "rb") as speech:
            beat["audio"] = speech.getnframes() / speech.getframerate()
        if beat["cue"] not in {"opening", "-"}:
            action_budget(beat["cue"], beat["audio"], catalog)

    SHOTS.mkdir(exist_ok=True)
    replay(display, "prep", key_delay=50)
    screenshot(display, SHOTS / "blank.png")
    with Path("capture.log").open("w") as log:
        capture = start_capture(display, log)
        try:
            zero = capture_clock(capture)
            drain = Thread(target=capture.stdout.read, daemon=True)
            drain.start()
            time.sleep(.6)
            for beat in script:
                now = time.monotonic()
                cue = beat["cue"]
                lead = .24
                trail = 1.10
                if beat["id"] == len(script):
                    trail = 3.0
                target = lead + beat["audio"] + trail
                if cue in {"opening", "-"}:
                    if cue == "-":
                        beat["start"] = now - zero
                        time.sleep(target)
                else:
                    beat["start"] = now - zero
                    _, spread = action_budget(cue, beat["audio"], catalog)
                    time.sleep(lead + .13)
                    replay(display, cue, spread)
                    time.sleep(max(.65, now + target - time.monotonic()))
                beat["duration"] = (time.monotonic() - now if cue != "opening" else target)
                print(f"{beat['id']:02}  {cue:23} {beat['duration']:.2f}s", flush=True)
                if "start" in beat:
                    beat["end"] = time.monotonic() - zero
            screenshot(display, SHOTS / "native-reopened.png")
            time.sleep(.55)
        finally:
            capture.send_signal(signal.SIGINT)
            capture.wait(timeout=15)
            if "drain" in locals():
                drain.join(timeout=2)
    Path("take.json").write_text(json.dumps(script, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--speak", help="path to the workshop voice program")
    group.add_argument("--record", type=int, metavar="DISPLAY")
    args = parser.parse_args()
    if args.speak:
        generate_voice(args.speak)
    else:
        record(args.record)
