#!/usr/bin/env python3
"""Capture individual tutorial scenes on the private C64 display."""
import argparse
import os
import signal
import subprocess
import time

from draw import arrow_line, berry, box, fill_berry, select_fill, small_letters, stipple, times_letters
from filing import attach, filer, font, light_pen_input, request_picture, warp
from pen import X, Y, click, focus, key, menu, move, shot, work, xd


class Camera:
    def __init__(self, rehearsal):
        self.rehearsal = rehearsal
        self.directory = work / "takes"
        self.directory.mkdir(exist_ok=True)

    def scene(self, name, seconds, *actions):
        print(name, flush=True)
        if self.rehearsal:
            for _, action in actions:
                action()
            return

        path = self.directory / (name + ".mkv")
        command = [
            "ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "warning", "-y",
            "-f", "x11grab", "-framerate", "30", "-video_size", "648x432",
            "-i", os.environ["DISPLAY"] + ".0+196,153", "-an", "-c:v", "libx264",
            "-threads", "2", "-preset", "ultrafast", "-pix_fmt", "yuv444p",
            "-crf", "13", str(path),
        ]
        with path.with_suffix(".log").open("w") as log:
            recorder = subprocess.Popen(command, stderr=log)
            started = time.monotonic()
            try:
                time.sleep(.65)
                if recorder.poll() is not None:
                    raise RuntimeError(f"Capture failed. See {log.name}")
                for offset, action in actions:
                    time.sleep(max(0, started + offset - time.monotonic()))
                    action()
                time.sleep(max(0, started + seconds + 1.75 - time.monotonic()))
            finally:
                if recorder.poll() is None:
                    recorder.send_signal(signal.SIGINT)
                    try:
                        recorder.wait(timeout=12)
                    except subprocess.TimeoutExpired as error:
                        recorder.kill()
                        recorder.wait()
                        raise RuntimeError(f"Capture stalled. See {log.name}") from error
        if not path.is_file() or not path.stat().st_size:
            raise RuntimeError(f"Capture is empty. See {path.with_suffix('.log')}")


def intro(camera):
    move(185, 620)
    camera.scene("01-intro", 14, (10.0, lambda: key("Return", .6)),
                 (11.8, light_pen_input))
    key("Return", .65)
    warp(10)
    shot("calibration")
    camera.scene("02-pen", 13, (5.9, lambda: click(521, 368, .8, .30)))
    font("/times", 1)
    shot("blank-with-times")


def design(camera):
    camera.scene("03-point", 9.5, (1.0, lambda: menu(3)))
    camera.scene("04-frame", 12, (2.0, lambda: click(251, 201)),
                 (3.6, lambda: key("End")),
                 (7.4, lambda: click(699, 535)), (9.0, lambda: menu(5)))
    camera.scene("05-inner", 10.5, (3.2, lambda: box(24, 24, 247, 175)))
    camera.scene("06-circle", 11.6, (2.1, lambda: berry(0)))
    camera.scene("07-cluster", 11.2, (1.2, lambda: berry(1)), (5.1, lambda: berry(2)))


def finish_design(camera, resume_fill=False):
    if not resume_fill:
        camera.scene("08a-fill", 12.2, (1.6, lambda: select_fill(61, 77)),
                     (4.2, stipple), (8.0, lambda: fill_berry(1)))
    camera.scene("08b-fill", 6.5, (1.0, lambda: fill_berry(2)))
    camera.scene("09-shaft", 14.5, (1.5, lambda: arrow_line(0)),
                 (6.6, lambda: arrow_line(1)))
    camera.scene("10-head", 15.0, *((.7 + 2.5 * n, lambda i=n+2: arrow_line(i)) for n in range(5)))
    camera.scene("11-arrow", 10.5, (1.5, lambda: select_fill(161, 94)),
                 (3.2, lambda: click(758, 400)))


def letter(camera):
    # The dense checker fill can still be drawing when the preceding take stops.
    time.sleep(2)
    camera.scene("12-grid", 14.5, (1.3, lambda: click(775, 239, .5, .30)),
                 (6.2, small_letters))
    camera.scene("13-type-top", 17.3, (5.3, lambda: menu(11)), (8.0, lambda: times_letters(136)))
    camera.scene("14-type-bottom", 13.2, (3.0, lambda: times_letters(144, lower=True)))
    move(185, 620)
    shot("sign")


def save_picture(camera, disk):
    attach(disk)
    camera.scene("15a-save", 12, (3.5, filer), (5.8, lambda: request_picture("1")))
    warp(9)
    shot("save-status")
    camera.scene("15b-status", 3)


def open_colour(camera, disk, reopened=False):
    # Start from the fresh System Menu at normal speed.
    if reopened:
        key("Down")
    else:
        move(185, 620)
        camera.scene("16a-menu", 3.5, (1.0, lambda: key("Down")))
    key("Return", .9)
    light_pen_input()
    key("Return", .75)
    warp(9)
    shot("colour-calibration")
    for x, y in ((512, 369), (521, 337), (529, 337), (512, 369)):
        click(x, y, 1.2, .16)
        if not screen_white(512, 352):
            break
    warp(8)
    if not screen_white(738, 272):
        key("space", .7)
    shot("palette-filer")
    load_colour(camera, disk, reopened)


def screen_white(x, y):
    pixel = subprocess.check_output(
        ["import", "-window", "root", "-crop", f"1x1+{x}+{y}", "+repage", "-depth", "8", "rgb:-"])
    return min(pixel) >= 170


def load_colour(camera, disk, reopened=False):
    if not screen_white(738, 272):
        raise RuntimeError("Pen Palette's filer is not ready")
    attach(disk)
    if reopened:
        request_picture("1")
    else:
        camera.scene("16b-load", 6, (1.8, lambda: request_picture("1")))
    warp(11)
    shot("palette-reopened" if reopened else "palette-open")
    if not reopened:
        camera.scene("16c-grey", 3.6)

def pot(row):
    click(766, 208 + 16 * row, .35, .27)


def swatch(row):
    click(842, 321 + 16 * row, .48)


def colour(camera):
    camera.scene("17-pot", 13, (2.2, lambda: swatch(4)), (5.4, lambda: swatch(0)))
    # The paint coordinates are measured from the upper-left cell of the bitmap.
    camera.scene("18-paint", 18.5, (1.1, lambda: pot(1)), (2.2, lambda: swatch(6)),
                 (3.2, lambda: swatch(0)), (5.5, paint_berries))
    shot("palette-coloured")


def touch_up(camera):
    def edge_strokes():
        for row in range(8, 14):
            y = 177 + row * 16
            x = 299 if row <= 11 else 319
            move(x, y, .25)
            xd("mousedown", 1)
            time.sleep(.52)
            move(x + 58, y, .48)
            time.sleep(.13)
            xd("mouseup", 1)

    camera.scene("18b-edges", 10.3, (1.0, edge_strokes))
    shot("palette-final")


def save_colour(camera):
    camera.scene("19a-gp", 9, (1.6, filer), (4.0, lambda: key("3", .65)),
                 (5.7, lambda: key("y")), (6.2, lambda: key("Return")))
    warp(8)
    shot("colour-status")
    camera.scene("19b-status", 5.2)


def paint_berries():
    for row, first, last in [(8, 5, 13), (9, 5, 13), (10, 5, 13),
                             (11, 7, 11), (12, 7, 11), (13, 7, 11), (14, 7, 11)]:
        y = Y + 95 + 2 * (row * 8 + 4)
        start = X + 24 + round(60 + 1.875 * (first * 8 + 4.5))
        stop = X + 24 + round(60 + 1.875 * (last * 8 + 4.5))
        move(start, y, .24)
        xd("mousedown", 1)
        time.sleep(.42)
        move(stop, y, .70)
        time.sleep(.17)
        xd("mouseup", 1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("intro", "outline", "design", "detail", "resume-fill", "letter", "save", "palette", "palette-load", "colour", "touch-up", "save-colour", "outro"))
    parser.add_argument("--rehearse", action="store_true")
    parser.add_argument("--disk", default="berries.d64")
    args = parser.parse_args()
    focus()
    camera = Camera(args.rehearse)
    if args.stage == "intro":
        intro(camera)
    elif args.stage in ("outline", "design"):
        design(camera)
        if args.stage == "design":
            finish_design(camera)
            letter(camera)
    elif args.stage in ("detail", "resume-fill"):
        finish_design(camera, resume_fill=args.stage == "resume-fill")
        letter(camera)
    elif args.stage == "letter":
        letter(camera)
    elif args.stage == "save":
        save_picture(camera, args.disk)
    elif args.stage == "palette":
        open_colour(camera, args.disk)
    elif args.stage == "palette-load":
        load_colour(camera, args.disk)
    elif args.stage == "colour":
        colour(camera)
    elif args.stage == "touch-up":
        touch_up(camera)
    elif args.stage == "save-colour":
        save_colour(camera)
    else:
        open_colour(camera, args.disk, reopened=True)
        move(185, 620)
        camera.scene("20-return", 12.5)


if __name__ == "__main__":
    main()
