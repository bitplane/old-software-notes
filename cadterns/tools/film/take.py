#!/usr/bin/env python3
"""Capture the live CADTERNS session and time the edit against the narration."""

import argparse
import json
import math
import os
from pathlib import Path
import re
import signal
import subprocess
import time
import wave


# Crop rectangles use the coordinates of the 1024 x 768 hidden display.
CROPS = {
    "window": (0, 0, 1024, 744),
    "start": (152, 222, 720, 405),
    "definition": (112, 109, 704, 396),
    "measurements": (70, 104, 736, 414),
    "length": (72, 216, 512, 288),
    "zoom": (0, 0, 544, 306),
    "options": (124, 151, 816, 459),
    "ease": (70, 110, 736, 414),
    "overlay": (161, 152, 560, 315),
    "allowance": (222, 325, 464, 261),
}

# Each row schedules a mouse action or an edit cue in seconds from its line.
# The last value of each beat reserves reading time after the spoken line.
TAKE = [
    ("01a", 1.0, [(0, "crop", "start")]),
    ("01b", 2.6, [(4.9, "click", 539, 529), (5.5, "crop", "window"),
                   (6.6, "click", 11, 59)]),
    ("02a", 1.1, [(0.1, "crop", "definition"), (1.2, "click", 287, 165),
                   (3.0, "click", 280, 221), (4.1, "click", 280, 341),
                   (5.5, "click", 280, 405)]),
    ("02b", 2.4, [(0.6, "field", 647, 214, "165"),
                   (3.1, "field", 647, 262, "92"),
                   (4.5, "field", 647, 310, "72"),
                   (6.0, "field", 647, 358, "98"), (8.9, "move", 720, 433)]),
    ("03a", 1.5, [(0.0, "crop", "window"), (0.4, "click", 182, 89),
                   (1.4, "crop", "measurements"), (4.7, "move", 180, 357),
                   (5.8, "move", 474, 358)]),
    ("03b", 1.3, [(0.0, "crop", "window"), (0.3, "click", 307, 89),
                   (3.5, "crop", "zoom"), (3.9, "click", 198, 60),
                   (4.6, "keys", *(["Up"] * 8), "Return"),
                   (6.6, "crop", "window")]),
    ("03c", 1.4, [(0.1, "move", 245, 227), (2.7, "move", 559, 218),
                   (4.8, "move", 748, 429), (7.6, "move", 640, 330)]),
    ("04a", 2.7, [(4.0, "click", 182, 89), (5.1, "crop", "length"),
                   (5.7, "field", 450, 360, "54"), (8.0, "move", 478, 358)]),
    ("04b", 1.8, [(0.0, "crop", "window"), (0.4, "click", 307, 89),
                   (2.2, "move", 318, 171), (5.3, "move", 368, 698),
                   (7.5, "move", 319, 174)]),
    ("05a", 1.2, [(1.6, "click", 182, 89), (2.9, "click", 145, 37),
                   (3.7, "click", 169, 57), (4.5, "crop", "options")]),
    ("05b", 2.0, [(0.0, "move", 272, 448), (2.4, "click", 649, 574),
                   (3.2, "crop", "window"), (3.4, "click", 450, 190),
                   (4.6, "click", 145, 37), (5.3, "click", 169, 57),
                   (6.0, "crop", "options"), (7.1, "click", 266, 451),
                   (9.1, "click", 730, 574)]),
    ("05c", 1.8, [(0.0, "crop", "ease"), (0.2, "move", 478, 189),
                   (3.0, "move", 750, 188), (6.8, "field", 730, 190, "12"),
                   (11.2, "move", 755, 169)]),
    ("06a", 2.8, [(0.0, "crop", "window"), (0.25, "click", 307, 89),
                   (1.7, "crop", "overlay"), (1.8, "move", 412, 300),
                   (3.7, "move", 427, 368), (5.75, "move", 445, 357),
                   (8.7, "crop", "window")]),
    ("06b", 1.5, [(0.1, "click", 182, 89), (1.65, "click", 145, 37),
                   (2.3, "click", 169, 57), (2.95, "crop", "options"),
                   (3.25, "click", 266, 451), (5.4, "click", 730, 574)]),
    ("06c", 1.8, [(0.0, "crop", "window"), (0.4, "click", 307, 89),
                   (1.6, "crop", "zoom"), (2.3, "click", 198, 60),
                   (3.2, "keys", "Down", "Return"), (4.6, "crop", "window"),
                   (5.0, "click", 834, 480)]),
    ("07a", 1.3, [(0.0, "crop", "allowance"), (0.0, "move", 398, 479),
                   (2.15, "move", 422, 503), (4.6, "move", 407, 519),
                   (8.0, "crop", "window"), (8.1, "move", 933, 711)]),
    ("07b", 3.3, []),
]


def run(*command, **kwargs):
    return subprocess.run(command, check=True, **kwargs)


def duration(path):
    with wave.open(str(path), "rb") as audio:
        return audio.getnframes() / audio.getframerate()


def narration(work, speak):
    voice = work / "voice"
    voice.mkdir(exist_ok=True)
    script = Path(__file__).with_name("script.txt").read_text()
    lines = dict(tuple(part.strip() for part in line.split("|", 1))
                 for line in script.splitlines() if line.strip())
    for cue, _, _ in TAKE:
        # Title case makes the voice pronounce CADTERNS as a word.
        run(speak, voice / f"{cue}.wav", lines[cue].replace("CADTERNS", "Cadterns"), "1.05")


class Mouse:
    def __init__(self):
        self.pos = (30, 113)
        run("xdotool", "mousemove", *map(str, self.pos))

    def move(self, x, y):
        start_x, start_y = self.pos
        distance = math.hypot(x - start_x, y - start_y)
        if distance < 1:
            return
        travel = min(0.5, 0.09 + distance / 1250)
        steps = math.ceil(travel * 35)
        start = time.monotonic()
        for step in range(1, steps + 1):
            u = step / steps
            ease = u * u * (3 - 2 * u)
            point = (round(start_x + ease * (x - start_x)), round(start_y + ease * (y - start_y)))
            time.sleep(max(0, start + u * travel - time.monotonic()))
            run("xdotool", "mousemove", *map(str, point))
        self.pos = (x, y)

    def click(self, x, y):
        self.move(x, y)
        time.sleep(0.11)
        run("xdotool", "click", "1")

    def keys(self, *keys):
        run("xdotool", "key", "--clearmodifiers", "--delay", "120", *keys)

    def field(self, x, y, value):
        self.click(x, y)
        self.keys("Home", "shift+End")
        run("xdotool", "type", "--clearmodifiers", "--delay", "135", "--", value)
        self.keys("Tab")


def record(work, display):
    os.environ["DISPLAY"] = f":{display}"
    mouse = Mouse()
    source = work / "live.mkv"
    if source.exists():
        raise FileExistsError(f"Move the previous take first: {source}")
    log = work / "capture.log"
    with log.open("w") as capture_log:
        capture = subprocess.Popen([
            "ffmpeg", "-nostdin", "-hide_banner", "-n", "-f", "x11grab",
            "-framerate", "30", "-video_size", "1024x768", "-draw_mouse", "1",
            "-i", f":{display}.0", "-an", "-c:v", "ffv1", "-threads", "4",
            "-level", "3", "-g", "30", str(source),
        ], stderr=capture_log)
        try:
            for _ in range(100):
                match = re.search(r"start: (\d+\.\d+)", log.read_text())
                if match:
                    break
                if capture.poll() is not None:
                    raise RuntimeError(log.read_text())
                time.sleep(0.1)
            else:
                raise RuntimeError("No first-frame timestamp in capture log")
            start = time.monotonic() + 1.2
            pre_roll = time.time() + 1.2 - float(match[1])
            offset = 0.7
            cuts = [(0.0, "start")]
            speech = []
            for cue, hold, events in TAKE:
                clip = work / "voice" / f"{cue}.wav"
                speech.append((offset, str(clip)))
                print(f"{offset:6.2f}s  {cue}", flush=True)
                for when, action, *args in events:
                    time.sleep(max(0, start + offset + when - time.monotonic()))
                    if action == "crop":
                        if cuts[-1][1] != args[0]:
                            cuts.append((time.monotonic() - start, args[0]))
                    else:
                        getattr(mouse, action)(*args)
                offset += max(duration(clip) + hold, max((e[0] + 1 for e in events), default=0))
            time.sleep(max(0, start + offset - time.monotonic()))
            run("import", "-window", "root", str(work / "final-preview.png"))
            (work / "timing.json").write_text(json.dumps({
                "pre_roll": pre_roll, "length": offset, "cuts": cuts, "speech": speech,
            }, indent=2) + "\n")
        finally:
            if capture.poll() is None:
                capture.send_signal(signal.SIGINT)
                capture.wait(timeout=15)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--work", type=Path, required=True)
    stages = parser.add_subparsers(dest="stage", required=True)
    voice = stages.add_parser("narrate")
    voice.add_argument("speak", type=Path)
    filming = stages.add_parser("record")
    filming.add_argument("display", type=int, choices=range(1490, 1500))
    args = parser.parse_args()
    work = args.work.resolve()
    if args.stage == "narrate":
        narration(work, args.speak)
    else:
        record(work, args.display)


if __name__ == "__main__":
    main()
