#!/usr/bin/env python3
"""Generate narration and capture timed CYCAS takes on a hidden display."""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import time
import wave

import draw
from exports import request

HERE = Path(__file__).resolve().parent


def script():
    for paragraph in (HERE / "narration.txt").read_text().strip().split("\n\n"):
        name, words = paragraph.split("\n", 1)
        yield name, words


def synthesize(speak, directory):
    directory.mkdir(parents=True, exist_ok=True)
    for name, words in script():
        subprocess.run([speak, directory / f"{name}.wav", words, "1.10"], check=True)


def duration(path):
    with wave.open(str(path)) as wav:
        return wav.getnframes() / wav.getframerate()


class Take:
    def __init__(self, directory, name):
        self.directory = directory
        self.name = name
        self.events = {}
        self.next_cue = 0
        self.process = None

    def __enter__(self):
        self.directory.mkdir(parents=True, exist_ok=True)
        self.t0 = time.monotonic()
        self.process = subprocess.Popen([
            "ffmpeg", "-hide_banner", "-loglevel", "warning", "-y",
            "-f", "x11grab", "-draw_mouse", "0", "-framerate", "30",
            "-video_size", "1090x796", "-i", f"{draw.DISPLAY}+126,56",
            "-an", "-c:v", "libx264rgb", "-preset", "ultrafast", "-qp", "0",
            "-threads", "3", str(self.directory / f"{self.name}.mkv"),
        ], stdin=subprocess.PIPE)
        time.sleep(1.0)
        if self.process.poll() is not None:
            raise RuntimeError("X11 recording failed to start")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        if self.process.poll() is None:
            self.process.communicate(b"q", timeout=15)
        (self.directory / f"{self.name}.json").write_text(json.dumps(self.events, indent=2) + "\n")
        if self.process.returncode and exc_type is None:
            raise RuntimeError(f"FFmpeg exited with status {self.process.returncode}")

    def mark(self, event):
        self.events[event] = round(time.monotonic() - self.t0, 3)
        print(f"{self.name:8} {self.events[event]:7.2f} {event}", flush=True)

    def finish_cue(self):
        time.sleep(max(0, self.next_cue - time.monotonic()))

    def cue(self, name):
        self.finish_cue()
        self.mark(name)
        seconds = duration(self.directory / "voice" / f"{name}.wav")
        self.next_cue = time.monotonic() + seconds + 1.75
        time.sleep(0.60)


def build(directory):
    shots = directory / "shots"
    shots.mkdir(exist_ok=True, parents=True)
    with Take(directory, "build") as take:
        draw.cue = take.cue
        for name in ("front", "walls", "door", "window", "tank", "dimension", "elevation", "isometry"):
            try:
                draw.ACTIONS[name]()
            finally:
                draw.screenshot(shots / f"{name}.png")
        save_native(take, shots)


def save_native(take, shots):
    take.cue("save-native")
    draw.layer(282)
    draw.click(1051, 106)
    draw.move(1051, 390)
    take.finish_cue()
    take.mark("save-dialog")
    draw.click(1051, 390)
    request("Pump-Shed.CYC")
    draw.wait(1.0)
    draw.click(703, 815)
    draw.wait(1.2)
    draw.move(1049, 107)
    take.mark("saved")
    draw.wait(3.1)
    take.mark("end")
    draw.screenshot(shots / "saved.png")


def finish(directory):
    with Take(directory, "finish") as take:
        draw.cue = take.cue
        draw.store_isometry()
        draw.screenshot(directory / "shots" / "isometry.png")
        save_native(take, directory / "shots")


def intro(directory):
    with Take(directory, "intro") as take:
        take.cue("intro")
        draw.move(575, 440)
        draw.wait(2.9)
        draw.move(575, 672)
        draw.wait(2.2)
        draw.move(720, 766)
        take.finish_cue()
        take.mark("end")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("voice", "build", "finish", "intro"))
    parser.add_argument("directory", type=Path)
    parser.add_argument("--speak", type=Path)
    args = parser.parse_args()
    directory = args.directory.resolve()
    if args.mode == "voice":
        if not args.speak:
            parser.error("--speak is required for voice mode")
        synthesize(args.speak.resolve(), directory / "voice")
        return
    if not re.fullmatch(r":98[0-9]", os.environ.get("DISPLAY", "")):
        parser.error("set DISPLAY to an assigned hidden display :980–:989")
    if args.mode == "build":
        build(directory)
    elif args.mode == "finish":
        finish(directory)
    else:
        intro(directory)


if __name__ == "__main__":
    main()
