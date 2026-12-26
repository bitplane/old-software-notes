#!/usr/bin/env python3
"""Film a single drawing run on an already launched private PD CADD display."""
import argparse
import csv
from dataclasses import dataclass
import os
from pathlib import Path
import re
import subprocess
import time
import wave

from choreography import HOLDS, TAKE

# Heading position, interior of the popup, zero-based row, number of rows.
MENUS = {
    "di": (23, 9, 7, 18), "bs": (23, 9, 11, 18),
    "ds": (23, 9, 1, 18), "dl": (23, 9, 0, 18),
    "wc": (301, 280, 2, 11), "fl": (84, 57, 5, 9),
    "zw": (374, 345, 1, 7), "dx": (215, 192, 0, 17),
}


class Cad:
    def __init__(self, display):
        if not re.fullmatch(r":9(?:1[0-9])", display):
            raise ValueError("Use an assigned display from :910 through :919")
        self.env = dict(os.environ, DISPLAY=display)
        result = self.x("search", "--onlyvisible", "--name", "^PD CADD - DOSBox-X",
                        capture_output=True, text=True)
        self.window = result.stdout.strip().splitlines()[-1]
        self.x("windowmove", self.window, 0, 0)
        geometry = self.x("getwindowgeometry", "--shell", self.window,
                          capture_output=True, text=True).stdout
        if not {"X=0", "Y=0", "WIDTH=640", "HEIGHT=480"} <= set(geometry.splitlines()):
            raise RuntimeError(f"Unexpected PD CADD window geometry\n{geometry}")
        self.x("windowfocus", self.window)
        self.go(310, 195)
        time.sleep(0.15)
        self.go(320, 205)
        time.sleep(0.15)

    def x(self, *args, **kwargs):
        return subprocess.run(["xdotool", *map(str, args)], env=self.env, check=True, **kwargs)

    def go(self, x, y):
        self.x("mousemove", x, y)
        self.position = (x, y)

    def move(self, x, y):
        start_x, start_y = self.position
        steps = max(3, min(16, round(((x - start_x)**2 + (y - start_y)**2)**0.5 / 18)))
        for n in range(1, steps + 1):
            ratio = n / steps
            eased = ratio * ratio * (3 - 2 * ratio)
            self.go(round(start_x + (x - start_x) * eased),
                    round(start_y + (y - start_y) * eased))
            time.sleep(0.015)

    def click(self, button=1):
        self.x("mousedown", button)
        time.sleep(0.13)
        self.x("mouseup", button)
        time.sleep(0.10)

    def pick(self, x, y, button=1):
        self.move(x, y)
        time.sleep(0.11)
        self.click(button)

    def key(self, keys):
        if len(keys) == 2 and keys.islower():
            self.x("key", "--delay", 85, *keys)
        else:
            self.x("key", keys)

    def type(self, entry):
        self.x("type", "--delay", 105, entry)

    def shot(self, file):
        subprocess.run(["import", "-window", self.window, str(file)], env=self.env, check=True)

    def highlighted_row(self, left, rows):
        width = 48
        pixels = subprocess.check_output(
            ["import", "-window", self.window, "-crop", f"{width}x{rows * 10}+{left}+15",
             "-depth", "8", "rgb:-"], env=self.env)
        if len(pixels) != width * rows * 10 * 3:
            return None
        gray = bytes((170, 170, 170))
        stride = width * 10 * 3
        scores = [pixels[row * stride:(row + 1) * stride].count(gray) for row in range(rows)]
        row = max(range(rows), key=scores.__getitem__)
        return row if scores[row] > width * 4 else None

    def menu(self, command):
        heading, left, expected, rows = MENUS[command]
        self.pick(heading, 8)
        low, high = 35, 472
        y = 48 + 24 * expected
        for _ in range(7):
            self.go(heading, y)
            time.sleep(0.12)
            row = self.highlighted_row(left, rows)
            if row is None:
                break
            if row == expected:
                time.sleep(0.48)
                self.click()
                return
            if row < expected:
                low = y + 1
            else:
                high = y - 1
            if low > high:
                break
            y = (low + high) // 2
        self.key("Escape")
        self.go(310, 200)
        time.sleep(0.12)
        self.go(320, 210)
        time.sleep(0.12)
        self.key(command)
        print(f"Used shortcut {command.upper()} after showing its menu", flush=True)

    def actions(self, start, events):
        for offset, action, *args in events:
            time.sleep(max(0.0, start + offset - time.monotonic()))
            getattr(self, action)(*args)

    def toggle_rims(self):
        self.key("lh")
        time.sleep(0.20)
        self.type("3")
        self.key("Return")
        time.sleep(0.24)
        self.key("rg")
        time.sleep(0.24)

    def export_coordinates(self):
        self.actions(time.monotonic(), [
            (0.0, "key", "do"), (0.6, "type", "BOARDPTS"), (1.75, "key", "Return"),
            (2.15, "pick", 127, 461, 3), (3.05, "pick", 512, 461, 3),
            (3.95, "pick", 512, 35, 3), (4.85, "pick", 127, 35, 3),
            (5.6, "key", "Escape"), (6.0, "key", "rg"),
        ])


@dataclass
class Capture:
    process: subprocess.Popen
    log: Path
    origin: float

    @classmethod
    def start(cls, display, directory):
        log = directory / "capture.log"
        with log.open("w") as errors:
            process = subprocess.Popen([
                "ffmpeg", "-hide_banner", "-nostats", "-loglevel", "info", "-y",
                "-f", "x11grab", "-framerate", "30", "-video_size", "640x480",
                "-draw_mouse", "0", "-i", f"{display}+0,0",
                "-an", "-vf", "fps=30", "-c:v", "libx264rgb", "-crf", "0",
                "-preset", "ultrafast", "-threads", "2", str(directory / "take.mkv"),
            ], stdin=subprocess.PIPE, stderr=errors)
        deadline = time.monotonic() + 8
        while process.poll() is None and time.monotonic() < deadline:
            match = re.search(r"Duration: N/A, start: (\d+\.\d+)", log.read_text())
            if match:
                origin = time.monotonic() + (float(match[1]) - time.time())
                return cls(process, log, origin)
            time.sleep(0.07)
        cls(process, log, 0).stop()
        raise RuntimeError(f"Capture failed to start. See {log}")

    def stop(self):
        if self.process.poll() is None:
            try:
                self.process.communicate(b"q\n", timeout=7)
            except subprocess.TimeoutExpired:
                self.process.terminate()
                try:
                    self.process.wait(timeout=3)
                except subprocess.TimeoutExpired:
                    self.process.kill()
                    self.process.wait()
        if self.process.returncode:
            raise RuntimeError(f"Capture failed. See {self.log}")


def record(args):
    args.directory.mkdir(exist_ok=True)
    cad = Cad(args.display)
    pdc = args.directory / "dosbox/dos/PDC"
    for name in ["POTBOARD.DWG", "HANDHOLD.BLK", "SCRIPT/BOARDPTS.DO"]:
        if (pdc / name).exists():
            raise RuntimeError("A recorded output already exists. Copy a fresh private setup.")
    with Path(__file__).with_name("script.tsv").open(newline="") as source:
        beats = list(csv.DictReader(source, delimiter="\t"))
    beats = beats[2:] + beats[:2]
    capture = Capture.start(args.display, args.directory)
    try:
        with (args.directory / "timing.tsv").open("w", newline="") as timing:
            fields = ["id", "start", "end", "voice_start", "voice_end"]
            writer = csv.DictWriter(timing, fieldnames=fields, delimiter="\t")
            writer.writeheader()
            time.sleep(0.75)
            for beat in beats:
                cue = beat["id"]
                with wave.open(str(args.voice / f"{cue}.wav")) as sound:
                    duration = sound.getnframes() / sound.getframerate()
                if cue == "07a":
                    cad.export_coordinates()
                    time.sleep(0.65)
                if cue == "01a":
                    cad.toggle_rims()
                    cad.move(606, 465)
                    time.sleep(0.65)
                start = time.monotonic()
                lead_in = 1.25 if cue in {"01a", "02a"} else 0.0
                voice_start = start + lead_in
                voice_end = voice_start + duration
                end = voice_end + HOLDS[cue]
                print(f"{start - capture.origin:7.2f}  {cue}  {beat['chapter']}", flush=True)
                cad.actions(voice_start, TAKE[cue])
                if cue in {"02b", "03a", "04a", "05b", "06c", "07a", "08c",
                           "09b", "10a", "10c", "01b"}:
                    time.sleep(max(0.0, end - 0.45 - time.monotonic()))
                    cad.shot(args.directory / f"{cue}.png")
                time.sleep(max(0.0, end - time.monotonic()))
                row = [cue, *[f"{t - capture.origin:.6f}"
                              for t in (start, end, voice_start, voice_end)]]
                writer.writerow(dict(zip(fields, row)))
                timing.flush()
                if capture.process.poll() is not None:
                    raise RuntimeError(f"Capture stopped during {cue}. See {capture.log}")
        for name in ["POTBOARD.DWG", "HANDHOLD.BLK", "SCRIPT/BOARDPTS.DO"]:
            if not (pdc / name).is_file():
                raise RuntimeError(f"PD CADD did not produce {name}")
    finally:
        capture.stop()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("display")
    parser.add_argument("directory", type=Path)
    parser.add_argument("voice", type=Path)
    args = parser.parse_args()
    record(args)
