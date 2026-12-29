#!/usr/bin/env python3
"""Rehearse or record the blouse in the running 1024×768 Wine session."""
import argparse
import collections
import json
import math
import os
from pathlib import Path
import subprocess
import time
import wave

HERE = Path(__file__).resolve().parent
FPS = 30

SHOTS = {
    "main": (266, 172, 492, 424),
    "measurements": (273, 168, 478, 438),
    "blouse": (244, 151, 536, 473),
    "drawing": (244, 129, 532, 525),
    "measure": (267, 154, 487, 321),
    "grain": (267, 148, 487, 345),
    "print": (245, 151, 534, 472),
}

def cues():
    script = collections.defaultdict(list)
    for line in (HERE / "script.txt").read_text().splitlines():
        if line and not line.startswith("#"):
            cue, speech = line.split("|", 1)
            script[cue].append(speech)
    return script

def sound(work, voice, cue, lines):
    nframes = 0
    with wave.open(str(work / "audio" / f"{cue}.wav"), "wb") as out:
        out.setparams((1, 2, 22050, 0, "NONE", "not compressed"))
        rate = out.getframerate()
        out.writeframes(b"\0\0" * int(rate * 0.33))
        nframes += int(rate * 0.33)
        starts = []
        for idx, line in enumerate(lines):
            name = work / "audio" / f"{cue}-{idx + 1}.wav"
            if not name.exists():
                subprocess.run([voice, name, line, "1.10"], check=True, stdout=subprocess.DEVNULL)
            with wave.open(str(name), "rb") as beat:
                assert beat.getparams()[:3] == out.getparams()[:3]
                starts.append(nframes / rate)
                out.writeframes(beat.readframes(beat.getnframes()))
                nframes += beat.getnframes()
            gap = 0.24 if idx < len(lines) - 1 else HOLDS.get(cue, 1.55)
            out.writeframes(b"\0\0" * int(rate * gap))
            nframes += int(rate * gap)
        frames = math.ceil(nframes / rate * FPS)
        out.writeframes(b"\0\0" * (round(frames / FPS * rate) - nframes))
    return starts, frames

def call(*args):
    return subprocess.check_output(["xdotool", *map(str, args)], text=True)

def move(x, y, seconds=None):
    location = call("getmouselocation").split()
    old_x, old_y = [int(item.split(":")[1]) for item in location[:2]]
    distance = math.hypot(x - old_x, y - old_y)
    duration = min(0.57, 0.20 + distance / 750) if seconds is None else seconds
    count = max(1, round(33 * duration))
    start = time.monotonic()
    for step in range(1, count + 1):
        percent = step / count
        eased = percent * percent * (3 - 2 * percent)
        call("mousemove", round(old_x + (x - old_x) * eased),
             round(old_y + (y - old_y) * eased))
        time.sleep(max(0, start + duration * percent - time.monotonic()))

def click(x, y):
    move(x, y)
    call("click", 1)

def key(*args):
    call("key", *args)

def type_text(value):
    call("type", "--delay", 80, value)

def replace(x, y, value):
    click(x, y)
    key("Home", "shift+End")
    type_text(value)

def trace(x1, y1, x2, y2):
    move(x1, y1)
    call("mousedown", 1)
    try:
        move(x2, y2, 0.42)
    finally:
        call("mouseup", 1)

def window(name):
    return call("search", "--onlyvisible", "--name", name).splitlines()[-1]

def print_to_file(filename):
    dialog = window("^Print to File$")
    call("windowactivate", "--sync", dialog)
    type_text(filename)
    key("Return")

def snapshot(path):
    subprocess.run(["import", "-window", "root", str(path)], check=True)

# Offsets are seconds from the start of each spoken beat, with beat indices from zero.
# Each move reaches its target just before the relevant word or phrase.
TIMELINE = {
    "01a": ("main", [
        (1, 0.15, click, 508, 223), (1, 1.00, click, 567, 260),
    ]),
    "01b": ("main", [
        (0, 0.00, click, 514, 427), (0, 1.45, move, 484, 533),
        (1, 4.90, move, 611, 431),
    ]),
    "02a": ("measurements", [
        (0, 0.15, click, 611, 431), (0, 2.05, click, 523, 363),
        (2, 0.00, move, 518, 363),
    ]),
    "02b": ("measurements", [
        (0, 0.00, click, 602, 448), (0, 1.18, click, 611, 497),
        (0, 4.75, click, 506, 219), (1, 0.28, move, 458, 301),
        (1, 2.68, replace, 459, 301, "15.000"),
        (2, 0.15, click, 594, 498), (2, 1.70, move, 639, 324),
    ]),
    "02c": ("main", [
        (1, 0.05, click, 676, 498), (1, 1.22, click, 391, 497),
        (2, 0.45, type_text, "CLAY.mes"), (2, 2.50, click, 656, 421),
        (2, 4.15, move, 480, 533),
    ]),
    "03a": ("blouse", [
        (0, 0.03, click, 350, 278), (0, 0.94, click, 514, 406),
        (0, 2.10, move, 272, 219), (1, 0.50, click, 271, 405),
        (1, 3.27, click, 271, 386), (2, 0.08, move, 647, 359),
        (2, 1.27, move, 647, 326), (3, 0.75, move, 702, 239),
    ]),
    "03b": ("blouse", [
        (0, 0.32, click, 560, 503), (1, 1.05, click, 421, 351),
        (2, 1.71, move, 647, 299), (2, 3.04, move, 643, 248),
    ]),
    "03c": ("blouse", [
        (0, 0.00, click, 560, 481), (0, 1.53, click, 560, 458),
        (0, 5.08, move, 651, 210), (1, 0.35, move, 721, 490),
        (2, 1.40, click, 560, 503),
    ]),
    "04a": ("drawing", [
        (0, 0.00, click, 664, 427), (0, 1.52, click, 464, 440),
        (0, 3.06, move, 706, 209), (1, 0.08, click, 307, 360),
        (1, 1.24, click, 354, 383),
        (2, 0.90, click, 574, 217), (2, 3.20, click, 574, 412),
    ]),
    "04b": ("measure", [
        (0, 0.07, move, 326, 381), (0, 3.38, move, 577, 315),
        (0, 4.32, move, 582, 410), (1, 2.40, move, 702, 416),
    ]),
    "04c": ("grain", [
        (0, 0.40, move, 578, 357), (0, 1.37, move, 578, 277),
        (1, 1.13, move, 565, 240), (2, 0.17, click, 306, 224),
        (2, 1.58, trace, 565, 241, 574, 232),
        (2, 2.45, trace, 574, 232, 583, 241),
        (2, 4.01, move, 611, 251),
    ]),
    "04d": ("drawing", [
        (0, 0.00, click, 306, 570), (1, 0.01, click, 417, 414),
        (1, 0.89, type_text, "SLEEVE.ptn"), (1, 2.69, click, 656, 421),
        (2, 2.68, click, 577, 425), (2, 3.40, click, 577, 425),
        (2, 5.02, move, 662, 263),
    ]),
    "05a": ("print", [
        (0, 0.04, click, 560, 458), (0, 1.67, click, 604, 563),
        (0, 5.34, click, 479, 414), (1, 0.32, click, 339, 395),
        (1, 2.89, move, 665, 510), (2, 2.12, replace, 556, 563, "35"),
        (2, 4.65, click, 680, 564),
    ]),
    "05b-proof": ("proof", []),
    "05b": ("print", [
        (0, 0.00, click, 421, 351), (0, 2.75, click, 604, 563),
        (0, 3.72, click, 479, 414), (0, 4.68, click, 339, 395),
        (0, 6.02, move, 557, 563), (1, 1.40, move, 669, 509),
        (1, 3.58, click, 680, 564),
    ]),
    "05c": ("tiles", []),
    "06": ("blouse", [
        (0, 0.25, click, 421, 351),
        (1, 1.90, move, 648, 341), (1, 5.56, move, 723, 493),
    ]),
}
HOLDS = {"01a": 2.2, "04c": 2.2, "05a": 1.9, "05b": 2.6, "05c": 2.7, "06": 3.4}
AFTER = {"02c", "04c", "06"}

def captures(work, display, cue, starts, frames, actions, rehearse):
    fps = FPS
    duration = frames / fps
    if rehearse:
        start = time.monotonic()
        proc = None
    else:
        proc = subprocess.Popen(
            ["ffmpeg", "-y", "-nostdin", "-hide_banner", "-v", "error",
             "-filter_threads", "1", "-stats_period", "0.03", "-progress", "pipe:1",
             "-f", "x11grab", "-framerate", str(fps), "-video_size", "1024x768",
             "-draw_mouse", "1", "-i", display, "-frames:v", str(frames),
             "-c:v", "libx264rgb", "-crf", "10", "-preset", "ultrafast", "-threads", "3",
             str(work / "capture" / f"{cue}.mkv")],
            stdout=subprocess.PIPE, text=True,
        )
        for line in proc.stdout:
            if line.startswith("frame=") and int(line.split("=")[1]):
                break
        else:
            raise RuntimeError(f"Capture failed to start for {cue}")
        start = time.monotonic()
    try:
        for beat, offset, action, *params in actions:
            if rehearse:
                time.sleep(0.30)
            else:
                time.sleep(max(0, start + starts[beat] + offset - time.monotonic()))
            action(*params)
        if proc is not None:
            proc.stdout.read()
            if proc.wait(timeout=5):
                raise RuntimeError(f"Capture failed for {cue}")
            if time.monotonic() - start > duration + 1.5:
                raise RuntimeError(f"Capture and action timing diverged at {cue}")
    finally:
        if proc is not None and proc.poll() is None:
            proc.terminate()
            proc.wait(timeout=5)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    parser.add_argument("display")
    parser.add_argument("--voice", type=Path, required=True)
    parser.add_argument("--rehearse", action="store_true")
    parser.add_argument("--audio-only", action="store_true")
    parser.add_argument("--cue", choices=TIMELINE, help="record a single pickup from its starting state")
    args = parser.parse_args()
    work = args.work.resolve()
    os.environ["DISPLAY"] = args.display
    for folder in ("audio", "capture", "qc"):
        (work / folder).mkdir(parents=True, exist_ok=True)
    script = cues()
    assert list(script) == list(TIMELINE)
    audio = {cue: sound(work, args.voice, cue, speech) for cue, speech in script.items()}
    manifest = [
        {"cue": cue, "frames": audio[cue][1], "beats": audio[cue][0], "crop": SHOTS.get(shot), "shot": shot}
        for cue, (shot, _) in TIMELINE.items()
    ]
    (work / "timeline.json").write_text(json.dumps(manifest, indent=2) + "\n")
    if args.audio_only:
        for entry in manifest:
            cue = entry["cue"]
            print(cue, audio[cue][0], entry["frames"] / FPS)
        return
    subprocess.run(["xsetroot", "-solid", "#171c22"], check=True)
    if args.cue is None:
        call("mousemove", 735, 548)
    for cue, (shot, actions) in TIMELINE.items():
        if args.cue and cue != args.cue:
            continue
        print(f"{cue} {shot}", flush=True)
        if shot not in SHOTS:
            continue
        captures(work, args.display, cue, *audio[cue], actions, args.rehearse)
        if args.rehearse or cue in AFTER:
            snapshot(work / "qc" / f"{cue}.png")
        if cue in ("05a", "05b"):
            filename = "PROOF.ps" if cue == "05a" else "FRONT.ps"
            print_to_file(filename)
            time.sleep(0.8)

if __name__ == "__main__":
    main()
