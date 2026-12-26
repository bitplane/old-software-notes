#!/usr/bin/env python3
"""Record the mCAD canvas and mark the narrated actions for the cut."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import time

from actions import FILENAME, NOTES, OUTLINE, Screen, cues
from narrate import duration, script

CANVAS = "752x452"
ORIGIN = "136,98"
FPS = 50


class Take:
    def __init__(self, work, page, origin):
        self.work = work
        self.page = page
        self.origin = origin
        self.actions = cues(page)
        self.scenes = []

    def wait(self, fraction):
        target = self.start + 0.24 + self.spoken * fraction
        time.sleep(max(0, target - time.monotonic()))

    def at(self, fraction, action, *args):
        self.wait(fraction)
        return action(*args)

    def shot(self, camera, caption=""):
        self.scene["shots"].append(
            [time.monotonic() - self.origin, camera, caption]
        )

    def still(self, name):
        subprocess.run(
            ["import", "-window", "root", "-crop", f"{CANVAS}+136+98",
             str(self.work / f"{name}.png")],
            check=True,
        )

    def scene_for(self, cue, chapter, hold, perform, *, speech_time=None):
        self.start = time.monotonic()
        self.spoken = (duration(self.work / "audio" / f"{cue}.wav")
                       if speech_time is None else speech_time)
        self.scene = {
            "cue": cue, "chapter": chapter, "start": self.start - self.origin,
            "shots": [],
        }
        self.scenes.append(self.scene)
        print(cue, flush=True)
        perform()
        target = self.start + 0.24 + self.spoken + hold
        time.sleep(max(0.21, target - time.monotonic()))
        self.scene["end"] = time.monotonic() - self.origin
        (self.work / "take.json").write_text(json.dumps(self.scenes, indent=2) + "\n")

    def perform(self, cue):
        m = self.page
        at, shot = self.at, self.shot
        match cue:
            case "01a":
                shot("wide", "intro")
                at(.38, m.move, 166, 286)
                at(.54, m.move, 207, 265)
                at(.62, m.move, 299, 315)
                at(.76, m.move, 618, 269)
                at(.90, m.move, 762, 299)
            case "01b":
                shot("wide")
                at(.49, m.move, 406, 249)
                at(.81, m.move, 207, 265)
            case "02":
                shot("wide")
                at(.14, m.menu, "Options", 184)
                at(.40, shot, "wide", "grid")
                at(.43, m.move, 259, 285)
                at(.65, m.move, 674, 285)
            case "03a":
                shot("wide")
                at(0, m.menu, "Draw", 124)
                shot("outline")
                at(.17, m.left, OUTLINE[0])
                at(.31, m.move, *OUTLINE[1])
                at(.38, shot, "outline", "neck")
                at(.47, m.left, OUTLINE[1])
                at(.57, m.move, *OUTLINE[2])
                at(.67, m.left, OUTLINE[2])
                at(.81, shot, "outline", "wide-end")
            case "03b":
                shot("outline", "wide-end")
                at(.02, m.left, OUTLINE[3])
                at(.16, m.left, OUTLINE[4])
                at(.25, shot, "outline", "neck-width")
                at(.33, m.left, OUTLINE[5])
                at(.52, m.left, OUTLINE[6])
                at(.76, m.left, OUTLINE[7])
                at(.90, m.move, 728, 437)
            case "04":
                shot("wide")
                at(.24, m.menu, "Options", 132)
                at(.43, m.left, (228, 263))
                at(.54, m.move, 438, 374)
                at(.69, m.left, (438, 374))
            case "05":
                shot("neck", "first")
                at(.04, m.move, 257, 275)
                at(.19, m.move, 394, 275)
                at(.34, shot, "wide")
                at(.34, m.menu, "Draw", 141)
                at(.44, shot, "circle")
                at(.47, m.left, (394, 275))
                at(.55, m.move, 417, 275)
                at(.58, shot, "circle", "diameter")
                at(.70, m.left, (417, 275))
            case "06a":
                shot("wide")
                at(.16, m.menu, "Draw", 166)
                shot("circle")
                at(.28, m.left, (394, 275))
                at(.55, m.button, 3)
                at(.81, m.left, (394, 275))
            case "06b":
                shot("neck")
                at(.27, m.move, 394, 423)
                at(.54, shot, "neck", "across")
                at(.82, m.left, (394, 423))
                at(.90, m.move, 484, 448)
            case "07":
                shot("wide")
                at(.20, m.menu, "Part", 150)
                shot("neck")
                at(.39, m.left, (354, 243))
                at(.50, m.move, 437, 454)
                at(.83, m.left, (437, 454))
            case "08a":
                shot("wide")
                at(0, m.menu, "Draw", 166)
                shot("neck")
                at(.22, m.left, (394, 275))
                at(.39, m.button, 3)
                at(.79, m.left, (394, 275))
            case "08b":
                shot("neck", "pitch")
                at(.25, m.move, 670, 275)
                at(.65, m.left, (670, 275))
                at(.79, m.move, 756, 445)
            case "09":
                shot("wide")
                at(0, m.menu, "Options", 149)
                at(.36, m.menu, "Options", 132)
                at(.56, m.left, (507, 318), (507, 318))
                at(.83, m.move, 760, 485)
            case "10":
                shot("wide")
                at(0, m.menu, "Colors", 151, 563)
                at(.15, m.menu, "LineType", 144)
                at(.27, m.menu, "Draw", 124)
                shot("small-outline")
                at(.40, m.left, (334, 320), (680, 320), (680, 320))
                at(.80, m.move, 735, 401)
            case "11a":
                shot("wide")
                at(0, m.menu, "LineType", 127)
                at(.18, m.menu, "Draw", 175)
                at(.29, m.left, (234, 432), (249, 409))
                at(.49, m.menu, "Draw", 184)
                at(.64, m.left, (334, 208))
                at(.74, m.xdo, "type", "--delay", 42, "WINDMILL TAIL VANE")
            case "11b":
                shot("wide")
                at(0, m.size, (234, 450), (246, 433))
                for row, (y, label) in enumerate(NOTES):
                    if row:
                        shot("wide")
                    m.menu("Draw", 184)
                    m.move(334, y)
                    shot("notes")
                    m.button(1)
                    m.xdo("type", "--delay", 32, label)
                    self.wait((.36, .56, .74, .91)[row])
            case "12":
                shot("wide")
                at(0, m.menu, "Options", 167)
                at(.11, m.menu, "Options", 124)
                at(.23, m.menu, "Project", 151)
                m.enter_file()
                if not (self.work / "output" / "VANE.cad").is_file():
                    raise RuntimeError(f"{FILENAME} did not save")
                at(.61, m.menu, "Project", 133)
                at(.68, self.actions["12-erase"])
                at(.74, self.actions["12-load"])
            case "12-open":
                shot("wide")
                m.menu("Project", 133)
                # The picker is in Results: via the volume-qualified file name.
                m.enter_file()
                m.move(789, 282)
            case "13":
                shot("wide")
                at(.05, m.move, 166, 288)
                at(.19, m.move, 207, 265)
                at(.33, m.move, 299, 265)
                at(.66, m.move, 753, 301)
                at(.87, m.move, 852, 292)
                time.sleep(.65)
            case _:
                raise ValueError(f"Unknown cue {cue}")


def capture(work, display, pickup):
    command = [
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "warning", "-stats_period", "0.1",
        "-progress", "pipe:1", "-f", "x11grab", "-draw_mouse", "0", "-framerate", str(FPS),
        "-probesize", "64", "-video_size", CANVAS, "-i", f":{display}+{ORIGIN}",
        "-c:v", "libx264rgb", "-crf", "0", "-preset", "ultrafast", "-threads", "2",
        "-g", str(FPS), "-an", str(work / "capture.mkv"),
    ]
    entries = list(script())
    page = Screen(.46)
    page.check_window()
    if pickup:
        page.menu("Options", 167)
        page.menu("Options", 124)
    with (work / "capture.log").open("w") as errors:
        with subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                              stderr=errors, text=True) as recorder:
            try:
                for line in recorder.stdout:
                    if line.startswith("out_time_us=") and line.rstrip().split("=")[1].isdigit():
                        origin = time.monotonic() - int(line.split("=")[1]) / 1_000_000
                        break
                else:
                    raise RuntimeError("FFmpeg produced no screen capture")
                # FFmpeg progress continues on stdout throughout the take.
                from threading import Thread
                Thread(target=lambda: recorder.stdout.read(), daemon=True).start()
                take = Take(work, page, origin)
                ordered = entries[2:] + entries[:2]
                if pickup:
                    take.scene_for("12-open", "Keep the pattern", .4,
                                   lambda: take.perform("12-open"), speech_time=5.5)
                    ordered = entries[-1:] + entries[:2]
                # Film the opening on the file made for this film.
                for chapter, cue, _, hold in ordered:
                    take.scene_for(cue, chapter, hold, lambda: take.perform(cue))
                    if cue == "13":
                        take.still("VANE")
            finally:
                if recorder.poll() is None:
                    recorder.stdin.write("q\n")
                    recorder.stdin.flush()
                    recorder.wait(timeout=12)
            if recorder.returncode:
                raise RuntimeError(f"Capture ended with code {recorder.returncode}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path, help="private launcher directory containing audio/")
    parser.add_argument("--display", type=int, required=True)
    parser.add_argument("--pickup", action="store_true", help="film the reopen and finished pattern")
    args = parser.parse_args()
    if args.display < 10:
        parser.error("Use an assigned hidden display")
    os.environ["DISPLAY"] = f":{args.display}"
    capture(args.work.resolve(), args.display, args.pickup)


if __name__ == "__main__":
    main()
