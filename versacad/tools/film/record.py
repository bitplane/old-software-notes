#!/usr/bin/env python3
"""Record timed VersaCAD key presses and pointer movements on a private X display."""
import argparse
from contextlib import contextmanager
import csv
import os
from pathlib import Path
import signal
import subprocess
import time


SCRIPTS = Path(__file__).resolve().parent
REPO = Path(os.environ.get("VC_REPO", "oldcad-data"))
PROGRAM = REPO / "programs/versacad/new"
TOOLS = PROGRAM / "notes/tools"
PLAN = PROGRAM / "film/plan"


class Take:
    def __init__(self, work, display):
        if display < 100:
            raise ValueError("Use a private X display")
        self.work = work
        self.display = str(display)
        self.env = dict(os.environ, DISPLAY=f":{display}", VCW=str(work))
        with (SCRIPTS / "script.tsv").open() as script:
            self.lengths = {r["cue"]: int(r["seconds"]) for r in csv.DictReader(script, delimiter="\t")}

    def vk(self, *args):
        subprocess.run([TOOLS / "vk.py", "-d", self.display, *map(str, args)],
                       env=self.env, check=True)

    def replay(self, *stages):
        subprocess.run([PLAN / "rehearse.sh", self.work, self.display, *stages],
                       env=self.env, check=True)

    def shot(self, name):
        subprocess.run([TOOLS / "shot.sh", name, self.display], env=self.env, check=True)

    def glide(self, dx, dy, steps=8):
        """Send the tested displacement in smaller increments without re-homing."""
        x = y = 0
        for i in range(1, steps + 1):
            nx, ny = round(dx * i / steps), round(dy * i / steps)
            subprocess.run(["xdotool", "mousemove_relative", "--", str(nx - x), str(ny - y)],
                           env=self.env, check=True)
            x, y = nx, ny
            time.sleep(.085)
        time.sleep(.15)

    @contextmanager
    def roll(self, name, width, height):
        ids = subprocess.check_output(
            ["xdotool", "search", "--onlyvisible", "--class", "dosbox"], env=self.env, text=True)
        wid = ids.split()[-1]
        geometry = subprocess.check_output(
            ["xdotool", "getwindowgeometry", "--shell", wid], env=self.env, text=True)
        settings = dict(line.split("=") for line in geometry.splitlines())
        if (int(settings["WIDTH"]), int(settings["HEIGHT"])) != (width, height):
            raise ValueError(f"{name}: unexpected capture window size {geometry}")
        self.source = name
        with (self.work / f"{name}.log").open("w") as log:
            self.roll_start = time.monotonic()
            ff = subprocess.Popen(
                ["ffmpeg", "-hide_banner", "-loglevel", "warning", "-nostdin", "-y",
                 "-f", "x11grab", "-framerate", "30", "-draw_mouse", "0", "-window_id", wid,
                 "-i", self.env["DISPLAY"], "-an", "-c:v", "libx264rgb", "-crf", "0",
                 "-preset", "ultrafast", "-threads", "2", str(self.work / f"{name}.mkv")],
                stderr=log, env=self.env,
            )
            try:
                time.sleep(.65)
                if ff.poll() is not None:
                    raise RuntimeError(f"Capture failed. See {name}.log")
                yield
            finally:
                if ff.poll() is None:
                    time.sleep(.25)
                    ff.send_signal(signal.SIGINT)
                    ff.wait(timeout=10)

    @contextmanager
    def cue(self, ident):
        self.cue_start = time.monotonic()
        start = self.cue_start - self.roll_start
        duration = self.lengths[ident]
        print(f"{self.source} {start:7.2f}  {ident}", flush=True)
        yield
        elapsed = time.monotonic() - self.cue_start
        if elapsed > duration:
            raise RuntimeError(f"{ident} overran by {elapsed - duration:.2f} seconds")
        self.at(duration)
        with (self.work / f"{self.source}.tsv").open("a") as offsets:
            print(ident, self.source, f"{start:.4f}", sep="\t", file=offsets)

    def at(self, seconds, *args):
        time.sleep(max(0, self.cue_start + seconds - time.monotonic()))
        if args:
            self.vk(*args)

    def note(self, text, y):
        self.vk("line", text, "key", "F1", "type", "a", "line", 10.75, "line", y,
                "key", "F1", "type", "m")

    def first_take(self):
        with self.roll("launcher", 720, 400), self.cue("02-launcher"):
            pass
        self.replay("start")
        with self.roll("drafting", 800, 600):
            self.draw()

    def draw(self):
        with self.cue("03-base"):
            self.at(2, "type", "u")
            self.at(3.2, "type", "b")
            self.at(5.3, "line", -2)
            self.at(7.2, "line", 16)
            self.at(9.3, "line", -1.5)
            self.at(12.6, "type", "q", "key", "F2", "type", "n")
        with self.cue("04-line"):
            self.at(.9, "type", "a")
            self.at(1.6, "type", "l")
            self.at(3.1, "key", "F1")
            self.at(5, "type", "a")
        with self.cue("05-left"):
            self.at(2.7, "line", 1, "line", 7)
            self.at(5.3, "line", 1, "line", 1)
        with self.cue("06-right"):
            self.at(3.7, "line", 9, "line", 1)
            self.at(7.4, "line", 9, "line", 7)
        with self.cue("07-keep"):
            self.at(2.1, "key", "F1")
            self.at(3.6, "type", "m")
            self.at(6.2, "type", "q")
        with self.cue("08-arch"):
            self.at(.85, "type", "a")
            self.at(2.8, "key", "F1", "type", "a")
            self.at(5.3, "line", 9, "line", 7)
            self.at(7.8, "line", 1, "line", 7)
        with self.cue("09-crown"):
            self.at(5.7, "line", 5, "line", 11)
            self.at(9.4, "key", "F1", "type", "m")
        with self.cue("10-dial"):
            self.at(1.1, "type", "c")
            self.at(2.3, "type", "d")
            self.at(4.1, "key", "F1", "type", "a")
            self.at(6.8, "line", 2.5, "line", 6.5)
        with self.cue("11-opening"):
            self.at(2.1, "line", 7.5, "line", 6.5)
            self.at(8.3, "key", "F1", "type", "m")
    def seed(self):
        with self.cue("12-seed"):
            self.at(.8, "type", "c")
            self.at(2.2, "key", "F2")
            self.at(3.1, "type", "i")
            self.at(5.3, "goto", 240, 392)
            self.at(9.4, "click")
        with self.cue("13-radius"):
            self.at(1.25, "type", "r")
            self.at(4.1, "line", ".1875")
            self.at(7.8, "move", 12, 0)
            self.at(8.6, "click", "move", 12, -10)
    def copy_and_dimension(self):
        with self.cue("14-repeat"):
            self.at(1, "type", "qm")
            self.at(4.2, "type", "c")
            self.at(5.15, "type", "r")
            self.at(6.35, "type", "t")
            self.at(7.85, "line", 2)
            self.at(9.3, "line", 2)
        with self.cue("15-steps"):
            self.at(.3, "goto", 480, 392)
            self.at(3.9, "click")
            self.at(5.1)
            self.glide(-166, -139, 12)
            self.at(8.3, "click")
            self.at(9.2, "move", 22, -10)
            self.at(11.7, "type", "qq")
        with self.cue("16-style"):
            self.at(1.7, "type", "p")
            self.at(3.3, "type", "c", "line", 3)
            self.at(5.5, "type", "t", "line", ".35", "line", ".35")
            self.at(8.2, "key", "Return", "Return", "Return", "type", "q")
        with self.cue("17-width"):
            self.at(.9, "type", "d")
            self.at(1.8, "type", "l")
            self.at(2.55, "type", "s")
            self.at(3.4, "type", "o", "sleep", ".25", "goto", 208, 432)
            self.at(6.2, "click")
            self.at(7.2)
            self.glide(211, 0, 12)
            self.at(9.3, "click")
        with self.cue("18-width-place"):
            self.at(1.1, "type", "x")
            self.at(3.15)
            self.glide(-105, 28)
            self.at(5.45, "click")
            self.at(6.85, "type", "i")
            self.at(9.3, "move", 0, 4, "click")
        with self.cue("19-width-detail"):
            pass
        with self.cue("20-height"):
            self.at(1.7, "type", "t", "key", "F1", "type", "a")
            self.at(4.75, "line", 9, "line", 1)
            self.at(7.25, "line", 5, "line", 11)
        with self.cue("21-height-place"):
            self.at(1.2, "key", "F1", "type", "m")
            self.at(2.75, "type", "y")
            self.at(5.15, "goto", 560, 231)
            self.at(7.65, "click")
            self.at(8.3, "type", "i", "move", 6, 0, "click")
            self.at(9.85, "type", "qqq")
    def letter(self):
        with self.cue("22-height-detail"):
            pass
        with self.cue("23-title"):
            self.at(2.1, "type", "pc", "line", 1, "type", "t", "line", ".21",
                    "line", ".34", "key", "Return", "Return", "Return", "type", "q")
            self.at(6, "type", "at")
            self.at(7.4)
            self.note("CLOCK FACE BOARD", 10.4)
        with self.cue("24-notes"):
            self.at(.25, "key", "Return", "type", "qpt", "line", ".185", "line", ".29",
                    "key", "Return", "Return", "Return", "type", "qat")
            self.at(4.3)
            self.note("3/4 IN PINE", 9.7)
            self.at(9.1)
            self.note("ARCH RADIUS 4 IN", 8.85)

    def remaining_notes(self):
        for text, y in [
            ("DIAL OPENING", 7.85), ("5 IN DIAMETER", 7.35), ("CENTER 4 IN FROM", 6.85),
            ("LEFT, 5 1/2 UP", 6.35), ("4 SCREW HOLES", 5.35), ("3/8 IN DIAMETER", 4.85),
            ("6 X 5 IN CENTERS", 4.35), ("LOWER LEFT HOLE", 3.6), ("1 IN FROM LEFT", 3.1),
            ("AND BOTTOM", 2.6),
        ]:
            self.note(text, y)
            print(f"Placed {text}", flush=True)
        self.vk("key", "Return", "type", "qk", "sleep", ".45")

    def finish(self):
        with self.cue("25-pattern"):
            pass
        with self.cue("26-save"):
            self.at(1, "type", "f")
            self.at(1.7, "type", "s")
            self.at(2.55, "type", "a")
            self.at(4, "type", "FACE")
            self.at(6.3, "key", "ctrl+End", "Return")
            self.at(8.65, "type", "qq")
        self.shot("saved")
        if not (self.work / "c/VCAD53/V2D/DRAW/FACE.2D").stat().st_size:
            raise RuntimeError("FACE.2D is empty")

    def reopen(self):
        self.replay("start")
        with self.roll("reopen", 800, 600):
            with self.cue("27-get"):
                self.at(2.5, "type", "fn")
                self.at(4.05, "type", "y")
                self.at(5.65, "type", "g")
                self.at(6.6, "type", "FACE", "key", "ctrl+End", "Return")
                self.at(9.5, "type", "q")
            with self.cue("28-finish"):
                self.shot("reopened")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["take", "seed", "dimensions", "lettering", "notes", "save", "reopen"])
    parser.add_argument("work", type=Path)
    parser.add_argument("display", type=int)
    args = parser.parse_args()
    take = Take(args.work.resolve(), args.display)
    tracks = ("launcher", "drafting") if args.mode == "take" else (args.mode,)
    for track in tracks:
        (take.work / f"{track}.tsv").write_text("")
    if args.mode == "take":
        take.first_take()
    elif args.mode == "reopen":
        take.reopen()
    elif args.mode == "notes":
        take.remaining_notes()
    else:
        stages = {"seed": take.seed, "dimensions": take.copy_and_dimension,
                  "lettering": take.letter, "save": take.finish}
        with take.roll(args.mode, 800, 600):
            stages[args.mode]()


if __name__ == "__main__":
    main()
