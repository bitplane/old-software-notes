#!/usr/bin/env python3
"""Record the program raster and log narration and framing cues."""
import argparse
import json
from pathlib import Path
from threading import Thread
import subprocess
from time import monotonic, sleep
import wave

from PIL import Image, ImageChops, ImageGrab

from mouse import Controls
from sequence import build, opening

MATCH_EXTENSIONS = ("drw", "dbm")
RASTER = (85, 55, 939, 595)


class Take:
    def __init__(self, args):
        self.args = args
        self.name = args.scene
        self.controls = Controls(args.work, args.display)
        self.events = []
        self.voice_end = 0.
        self.folder = args.destination
        self.folder.mkdir(parents=True, exist_ok=True)
        self.zero = monotonic()

    def now(self):
        return monotonic() - self.zero

    def screen(self):
        return ImageGrab.grab(xdisplay=self.controls.display)

    def ready(self):
        reference = self.args.reference.parent / "rehearsal/reopened.png"
        box = (93, 57, 265, 69)
        expected = Image.open(reference).convert("L").crop(box)
        timeout = monotonic() + 45
        while monotonic() < timeout:
            actual = self.screen().convert("L").crop(box)
            if sum(ImageChops.difference(actual, expected).histogram()[16:]) < 50:
                # Allow the final startup overlays and busy pointer to fade.
                sleep(1.5)
                return
            sleep(.45)
        raise RuntimeError("DynamicCAD did not reach the drafting prompt.")

    def still(self, name):
        self.screen().crop(RASTER).save(self.folder / f"{name}.png")

    def file_row(self):
        screen = self.screen().convert("L")
        # The letterbox row is the only seeded name extending to this column.
        matches = [96 + 12 * i for i in range(8)
                   if sum(screen.crop((213, 90 + 12 * i, 227, 99 + 12 * i))
                          .histogram()[:74]) > 5]
        if len(matches) != 1:
            raise RuntimeError(f"Couldn't locate the letterbox file row: {matches}")
        return matches[0]

    def check_pair(self):
        for extension in MATCH_EXTENSIONS:
            name = f"letterbox.{extension}"
            if (self.args.work / "out" / name).read_bytes() != (
                    self.args.reference / name).read_bytes():
                raise RuntimeError(f"{name} differs from the checked plate.")

    def wait(self, seconds):
        sleep(seconds * (.13 if self.args.rehearse else 1))

    def event(self, kind, value):
        time = self.now()
        self.events.append({"time": round(time, 4), "kind": kind, "value": value})
        print(f"{self.name} {time:6.2f} {kind} {value}", flush=True)
        return time

    def cue(self, name):
        if not self.args.rehearse:
            sleep(max(0., self.voice_end - self.now()))
        timestamp = self.event("cue", name)
        self.voice_end = timestamp
        if not self.args.rehearse:
            with wave.open(str(self.args.voice / f"{name}.wav")) as audio:
                self.voice_end += audio.getnframes() / audio.getframerate() + .38

    def frame(self, style):
        self.event("frame", style)

    def finish(self, hold):
        if not self.args.rehearse:
            sleep(max(0., self.voice_end + hold - self.now()))
        self.event("end", "")

    def action(self):
        {"opening": opening, "build": build}[self.name](self, self.controls)

    def run(self):
        self.ready()
        self.controls.home()
        if self.name == "opening":
            self.controls.point(850, 597)
        if self.args.rehearse:
            self.action()
            return

        raw = self.folder / f"{self.name}.mkv"
        cmd = ["ffmpeg", "-nostats", "-loglevel", "warning", "-n",
               "-progress", "pipe:1", "-stats_period", "0.1",
               "-f", "x11grab", "-draw_mouse", "0", "-framerate", "30",
               "-video_size", "854x540", "-i", self.args.display + ".0+85,55",
               "-r", "30", "-fps_mode", "cfr", "-c:v", "libx264rgb", "-preset", "ultrafast", "-tune", "zerolatency",
               "-threads", "2", "-crf", "0", "-g", "30", raw]
        with (self.folder / f"{self.name}.ffmpeg.log").open("w") as log:
            with subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                  stderr=log, text=True) as recorder:
                first_output = recorder.stdout.readline()
                if not first_output.startswith("frame="):
                    raise RuntimeError(f"Couldn't start {raw}. Read {log.name}.")
                self.zero = monotonic()

                def read_progress():
                    for _ in recorder.stdout:
                        pass

                progress = Thread(target=read_progress, daemon=True)
                progress.start()
                self.frame("whole")
                sleep(1.)
                try:
                    self.action()
                finally:
                    recorder.stdin.write("q\n")
                    recorder.stdin.flush()
                    recorder.wait(timeout=12)
                    progress.join(timeout=2)
        if recorder.returncode:
            raise RuntimeError(f"Capture failed. Read {log.name}.")
        (self.folder / f"{self.name}.json").write_text(
            json.dumps(self.events, indent=2) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scene", choices=["opening", "build"])
    parser.add_argument("work", type=Path)
    parser.add_argument("display")
    parser.add_argument("destination", type=Path)
    parser.add_argument("reference", type=Path)
    parser.add_argument("voice", type=Path)
    parser.add_argument("--rehearse", action="store_true")
    args = parser.parse_args()
    Take(args).run()


if __name__ == "__main__":
    main()
