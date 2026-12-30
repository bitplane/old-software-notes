#!/usr/bin/env python3
"""Drive TigerCad on the job's Xvfb display and mark the live capture."""
import argparse
import json
import os
from pathlib import Path
import select
import subprocess
import sys
import time


FILM = Path(__file__).resolve().parents[1]
os.environ["DISPLAY"] = ":" + os.environ.get("TIGER_DISPLAY", "1540")
WORK = Path(os.environ.get("TIGER_WORK", Path.home() / "tmp/oc-film-tigercad"))
STILLS = WORK / "stills"
FPS = 30
RECORD = False

TOOL = {
    "previous": (18, 57), "fit": (64, 57), "out": (41, 57), "line": (179, 57), "circle": (201, 57),
    "semicircle": (248, 57), "text": (317, 57), "xy": (363, 57), "origin": (547, 57),
}

# Coordinates used by the driver are measured from the intended lower-left
# corner. The application itself receives distances from its current origin.
origin = (120, 55)


def xdo(*args):
    return subprocess.check_output(["xdotool", *map(str, args)], text=True).strip()


def key(*names):
    xdo("key", "--delay", "120", *names)
    time.sleep(.12)


def text(value):
    xdo("type", "--delay", "56", "--", str(value))


def move(x, y):
    old = xdo("getmouselocation", "--shell").splitlines()
    x0, y0 = (int(line.split("=")[1]) for line in old[:2])
    moves = []
    for i in range(1, 11):
        f = (i / 10) ** 2 * (3 - 2 * i / 10)
        moves.extend(("mousemove", round(x0 + (x - x0) * f), round(y0 + (y - y0) * f), "sleep", ".024"))
    xdo(*moves)


def click(x, y):
    move(x, y)
    time.sleep(.12)
    xdo("click", "1")
    time.sleep(.22)


def button(name):
    click(*TOOL[name])


def entry(value, replace=False, hold=.45):
    if replace:
        key("End", "shift+Home")
    text(value)
    time.sleep(hold)
    key("Return")


def relative(point):
    return tuple(b - a for a, b in zip(origin, point))


def xy(x, y, toolbar=False):
    button("xy") if toolbar else key("x")
    time.sleep(.23)
    frame([223, 118, 512, 288])
    dx, dy = relative((x, y))
    entry(f"{dx} {dy}", hold=1.4 if toolbar else .45)
    frame()


def org(x, y, toolbar=False):
    global origin
    xy(x, y, toolbar)
    button("origin") if toolbar else key("o")
    origin = (x, y)


def line(x, y, toolbar=False):
    global origin
    xy(x, y, toolbar)
    button("line") if toolbar else key("l")
    origin = (x, y)


def grab(name):
    subprocess.run(["import", "-window", "root", str(STILLS / f"{name}.png")], check=True)


def focus():
    return xdo("getwindowfocus", "getwindowname")


def drag(x1, y1, x2, y2):
    move(x1, y1)
    xdo("mousedown", 1)
    move(x2, y2)
    xdo("mouseup", 1)
    time.sleep(.35)


def fresh():
    key("Escape", "Escape", "ctrl+n")
    time.sleep(.45)
    if "TigerCad - [drawing" not in focus():
        raise RuntimeError(f"Expected blank drawing, got {focus()}")
    drag(375, 238, 586, 338)
    drawing_settings()


def early_cues():
    def origin_demo():
        move(482, 295)
        at(3.0, xy, 0, 0, True)
        at(9.2, button, "origin")
        global origin
        origin = (0, 0)

    def bottom():
        at(1.35, xy, 240, 0, True)
        at(5.7, button, "line")
        global origin
        origin = (240, 0)
        at(8, move, 708, 435)

    def right():
        at(.8, line, 240, 140)
        at(4.5, line, 160, 140)

    def throat_right():
        at(1.0, line, 160, 85)
        at(5.2, org, 0, 0)

    def left():
        at(.8, line, 0, 140)
        at(4.5, line, 80, 140)
        at(8.5, move, 470, 257)

    def throat_left():
        at(.6, line, 80, 85)
        at(4.3, button, "fit")
        at(5.15, button, "out")

    def arc_first():
        at(4.5, xy, 120, 45)

    def arc_last():
        at(.8, xy, 160, 85)
        at(3.7, button, "semicircle")
        at(7.0, move, 560, 255)
        at(9.0, move, 534, 325)
        at(11.0, move, 480, 345)

    def hole():
        at(.7, org, 40, 100)
        at(5.1, button, "circle")
        frame([224, 117, 512, 288])
        at(9.7, diameter_box)
        frame()

    return {
        "intro": lambda: at(7, move, 490, 291),
        "origin": origin_demo,
        "bottom": bottom,
        "right": right,
        "throat_right": throat_right,
        "left": left,
        "throat_left": throat_left,
        "arc_first": arc_first,
        "arc_last": arc_last,
        "hole": hole,
    }


def diameter_box():
    entry(12, replace=True)


def frame(crop=None):
    if RECORD:
        VIEWS.append([time.monotonic() - CUE_START, crop])


def at(seconds, action, *args):
    if RECORD:
        time.sleep(max(0, CUE_START + seconds - time.monotonic()))
    action(*args)


def menu(x, y, sub=None):
    click(x, 37)
    if sub is None:
        click(*y)
        return
    move(*y)
    time.sleep(.42)
    move(sub[0], y[1])
    click(*sub)


def drawing_settings():
    menu(333, (443, 107), (493, 125))
    if "Parameters" not in focus():
        key("Return")
    expect("Parameters", "parameters")
    click(504, 246)
    entry(8, replace=True)
    menu(333, (375, 91))
    if "Text Height" not in focus():
        key("Return")
    expect("Text Height", "text-height")
    entry(11, replace=True)


def expect(word, name):
    for _ in range(8):
        active = focus()
        if word in active or "Error" in active:
            break
        try:
            window = xdo("search", "--onlyvisible", "--name", "^" + word)
        except subprocess.CalledProcessError:
            time.sleep(.12)
        else:
            xdo("windowfocus", window.splitlines()[-1])
            active = word
            break
    if not RECORD or word not in active:
        grab(name)
    if word not in active:
        raise RuntimeError(f"Expected {word}, got {active} (see {name}.png)")


def row():
    menu(145, (288, 107), (327, 107))
    expect("Row", "row-dialog")
    frame([224, 117, 512, 288])
    entry(2, replace=True)
    frame()


def circle_pick():
    drag(266, 194, 368, 274)
    # At the higher magnification this falls on the curve, clear of
    # the center and the four compass snap points.
    click(527, 248)
    button("previous")


def dimension(kind, added="", keyboard=False):
    if keyboard:
        key("alt+d", "Home", *["Down"] * 6, "Right", "Home", "Return")
    else:
        menu(97, (193, 159), (232, 159 if kind == "linear" else 176))
        if "Dimension" not in focus():
            key("Return")
    expect("Dimension", f"dialog-{kind}")
    frame([224, 117, 512, 288])
    if kind == "diameter":
        click(463, 293)
        click(504, 232)
    if added:
        text(added)
        time.sleep(.32)
    key("Return")
    frame()


def paste(x, y):
    xy(x, y)
    key("ctrl+v", "Escape", "Escape")


def later_cues():
    def grip():
        at(2.65, circle_pick)
        at(6.85, xy, 40, 100)
        at(9.1, key, "ctrl+x")

    def row_top():
        at(3.9, xy, 200, 100)
        at(7.1, row)

    def row_bottom():
        at(.4, org, 40, 40)
        at(3.5, xy, 200, 40)
        at(6.4, row)
        at(9.15, key, "Escape", "Escape")

    def width_set():
        at(2.1, org, 0, 0)
        at(5.8, click, 324, 439)
        at(8.2, xy, 240, 0)

    def width_place():
        at(.6, dimension, "linear")
        at(5.4, paste, 120, -24)
        at(8.8, move, 479, 487)

    def height():
        at(.65, org, 240, 0)
        at(3.3, click, 724, 360)
        at(4.6, xy, 240, 140)
        at(7.0, dimension, "linear")
        at(9.5, paste, 264, 70)

    def opening():
        at(.3, org, 80, 140)
        at(2.9, click, 318, 152)
        at(3.9, xy, 160, 140)
        at(6.1, dimension, "linear")
        at(9.1, paste, 120, 161)

    def radius():
        at(.9, click, 422, 322)
        at(2.5, dimension, "radius")
        at(6.2, paste, 140, 69)

    def diameter():
        at(.2, circle_pick)
        at(4.9, dimension, "diameter", "FOUR HOLES")
        at(8.15, paste, -74, 100)

    def pitch():
        at(1.0, org, 40, 40)
        at(3.6, click, 342, 439)
        at(4.6, xy, 200, 40)
        at(6.2, dimension, "linear", "", True)
        at(9.0, paste, 120, 15)

    def label():
        at(.4, button, "out")
        at(2.15, button, "text")
        expect("Text", "text-dialog")
        click(445, 263)
        entry("FUNNEL SHELF  (MM)", replace=True)
        at(6.1, paste, 0, 187)
        at(9.25, button, "fit")
        at(10.0, move, 553, 58)

    return {
        "grip": grip, "row_top": row_top, "row_bottom": row_bottom,
        "width_set": width_set, "width_place": width_place, "height": height,
        "opening": opening, "radius": radius, "diameter": diameter,
        "pitch": pitch, "label": label,
    }


def save(filename, export=False):
    if export:
        key("alt+f", "Home", "Down", "Down", "Down", "Down", "Down", "Return")
    else:
        key("ctrl+s")
    expect("Save", "save-dialog")
    click(471, 352)
    entry(filename, replace=True)
    time.sleep(.8)
    path = WORK / "prefix/drive_c/draw" / filename
    if not path.is_file():
        raise RuntimeError(f"TigerCad did not save {filename}")
    key("Escape", "Escape")


def file_menu(y, end):
    frame([0, 0, 320, 180])
    key("alt+f")
    move(89, y)
    at(end, key, "Escape")
    frame()


def finish():
    at(.55, move, 480, 392)
    at(3.4, move, 668, 311)
    at(5.7, move, 483, 157)
    at(8.0, move, 558, 57)
    xy(*origin)
    key("Escape", "Escape")


def capture(suffix):
    process = subprocess.Popen(
        [sys.executable, str(Path(__file__).with_name("capture.py")), str(WORK / f"screen{suffix}.mkv")],
        stdout=subprocess.PIPE, text=True,
    )
    readable, _, _ = select.select([process.stdout], [], [], 8)
    if readable:
        epoch = process.stdout.readline().strip()
        if epoch:
            return process, float(epoch)
    process.terminate()
    process.wait(timeout=20)
    raise RuntimeError("Screen capture failed to start")


def run_cues(cues, args):
    global CUE_START, VIEWS
    windows = list(cues)
    selected = windows[windows.index(args.from_cue):]
    if RECORD:
        durations = json.loads((WORK / "durations.json").read_text())
        recorder, epoch = capture(args.suffix)
        time.sleep(.4)
    marks = {}
    try:
        for cue in selected:
            CUE_START = time.monotonic()
            VIEWS = []
            cues[cue]()
            if RECORD:
                end = CUE_START + durations[cue] + .72
                if time.monotonic() > end + .35:
                    raise RuntimeError(f"{cue} ran {time.monotonic() - end:.2f}s past narration")
                time.sleep(max(0, end - time.monotonic()))
                marks[cue] = [CUE_START - epoch, time.monotonic() - epoch, VIEWS]
            grab(cue)
            print(f"{cue}: {focus()}", flush=True)
            if cue in ("native", "export"):
                time.sleep(.4)
                key("Escape", "Escape")
                export = cue == "export"
                suffix = ".dxf" if export else ".tgc"
                save(args.basename + suffix, export)
                time.sleep(.4)
            if cue == args.until:
                break
    finally:
        if RECORD:
            recorder.terminate()
            if recorder.wait(timeout=20) != 0:
                raise RuntimeError(f"Screen recorder exited {recorder.returncode}")
            (WORK / f"take{args.suffix}.json").write_text(json.dumps(marks, indent=2) + "\n")


def main():
    global RECORD, origin
    parser = argparse.ArgumentParser()
    parser.add_argument("--from-cue", default="intro")
    parser.add_argument("--until", default="finish")
    parser.add_argument("--basename", default="funnel-shelf")
    parser.add_argument("--record", action="store_true")
    parser.add_argument("--suffix", default="")
    args = parser.parse_args()
    STILLS.mkdir(exist_ok=True)
    if args.from_cue == "intro":
        fresh()
    elif args.from_cue == "grip":
        origin = (40, 100)
    elif args.from_cue == "diameter":
        origin = (80, 140)
    elif args.from_cue == "pitch":
        origin = (40, 40)
        key("Escape", "Escape", "Escape", "Escape")
        org(80, 140)
    elif args.from_cue == "label":
        origin = (40, 40)
        key("Escape", "Escape")
        button("previous")
    cues = early_cues() | later_cues() | {
        "native": lambda: at(1.75, file_menu, 125, 4.65),
        "export": lambda: at(.7, file_menu, 142, 4.3),
        "finish": finish,
    }
    RECORD = args.record
    run_cues(cues, args)


if __name__ == "__main__":
    main()
