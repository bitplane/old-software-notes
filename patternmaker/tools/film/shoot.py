#!/usr/bin/env python3
"""Operate the 1280×720 PatternMaker window and record the paced tutorial shots."""

import argparse
import json
import math
import os
from pathlib import Path
import re
import subprocess as sp
import time
from threading import Thread
import wave

HOME = Path(__file__).resolve().parent
WIDE = (4, 30, 1216, 684)
LEAD = 0.5


def run(*args):
    return sp.check_output([str(arg) for arg in args], text=True).strip()


def xdo(*args):
    return run("xdotool", *args)


def window(title):
    return xdo("search", "--onlyvisible", "--name", title).splitlines()[0]


def app():
    return next(
        row.split()[0] for row in run("wmctrl", "-lG").splitlines()
        if int(row.split()[4]) > 900 and row.split(maxsplit=7)[7].startswith("PatternMaker")
    )


def popup():
    for wid in xdo("search", "--onlyvisible", "--class", r"^patver7_5\.exe$").splitlines():
        if not xdo("getwindowname", wid):
            return wid
    raise RuntimeError("Expected a PatternMaker menu")


def move(x, y, seconds=0.55):
    pos = dict(re.findall(r"([XY])=(\d+)", xdo("getmouselocation", "--shell")))
    start_x, start_y = int(pos["X"]), int(pos["Y"])
    steps = max(1, round(seconds * 26))
    start_time = time.monotonic()
    for index in range(1, steps + 1):
        fraction = (1 - math.cos(math.pi * index / steps)) / 2
        xdo("mousemove", round(start_x + (x - start_x) * fraction),
            round(start_y + (y - start_y) * fraction))
        wait_until(start_time + seconds * index / steps)


def wait_until(deadline):
    time.sleep(max(0, deadline - time.monotonic()))


def click(x, y, target=app, button=1, count=1, seconds=0.55):
    move(x, y, seconds)
    time.sleep(0.14)
    xdo("click", "--window", target(), "--repeat", count, button)
    time.sleep(0.30)


def key(*keys):
    xdo("key", *keys)


def type_value(value, delay=260):
    key("ctrl+a")
    xdo("type", "--delay", delay, value)


def route(points, seconds):
    for x, y in points:
        move(x, y, seconds / len(points))


def guide_selection():
    click(820, 161, seconds=0.9)


def selection_menu():
    click(820, 161, button=3, seconds=0.12)
    popup()


def finish_selection(expected):
    click(823, 153, target=popup, seconds=0.4)
    if expected:
        try:
            window(expected)
        except sp.CalledProcessError:
            key("Return")
            time.sleep(0.35)
            window(expected)
    elif sample_pixel(os.environ["DISPLAY"], 820, 161) != "srgb(255,255,255)":
        # This build may dismiss Done Selecting while leaving the selection active.
        key("Return")
        time.sleep(0.45)


def file_menu_position():
    click(18, 40)
    move(62, 142, 1.0)


def sample_pixel(display, x, y):
    return run(
        "import", "-display", display, "-window", "root", "-crop", f"1x1+{x}+{y}",
        "-format", "%[pixel:p{0,0}]", "info:"
    )


def assert_pixel(display, expected, x, y):
    result = sample_pixel(display, x, y)
    if result != expected:
        raise RuntimeError(f"Pixel at ({x}, {y}) was {result}, expected {expected}")


def drawing_saved(patterns, replay):
    click(65, 142, popup, seconds=0.20)
    window(r"^Save File$")
    sp.run([str(replay), "save-file", "Seed pocket.pat"], check=True)
    time.sleep(0.55)
    for suffix in [".pat", ".txt"]:
        if not (patterns / f"Seed pocket{suffix}").is_file():
            raise RuntimeError(f"PatternMaker did not save Seed pocket{suffix}")


# Each cue supplies its narration ID, tail in seconds, and actions timed from
# the start of that sentence. All movement and drawing are real X11 events.
SCENES = [
    ("01-apron", WIDE, [
        ("01", 1.05, [(0.5, move, (675, 194, 1.4))]),
        ("02", 1.6, [(0.1, route, ([(452, 196), (453, 513), (468, 561),
                                   (532, 594)], 2.85)),
                     (3.8, move, (535, 161, 1.5))]),
        ("03", 1.0, []),
        ("04", 1.2, [(0.35, move, (707, 100, 1.3))]),
    ]),
    ("02-macro-button", WIDE, [
        ("05", 1.9, [(2.3, move, (16, 108, 1.05)),
                    (5.3, click, (16, 109))]),
    ]),
    ("03-collection", (4, 8, 864, 486), [
        ("06", 2.7, [(0.45, route, ([(285, 41), (365, 73)], 1.3)),
                    (3.25, click, (302, 118, lambda: window(r"^Select a garment to open$"), 1, 2))]),
    ]),
    ("04-measurements", (4, 8, 384, 216), [
        ("07", 2.4, [(0.45, move, (60, 67, 0.55)),
                    (1.1, type_value, ("8",)),
                    (2.7, click, (177, 67, lambda: window(r"^Pocket size \(inches\)$"))),
                    (4.1, type_value, ("6.5",))]),
        ("08", 1.4, [(0.2, click, (64, 100, lambda: window(r"^Pocket size \(inches\)$")))]),
    ]),
    ("05-guide", WIDE, [
        ("09", 1.45, [(0.35, move, (708, 100, 0.85)),
                     (2.75, move, (377, 391, 0.95))]),
        ("10", 1.65, [(0.2, route, ([(455, 495), (462, 550), (491, 580),
                                    (532, 595), (871, 595), (928, 575), (951, 524)], 4.45))]),
        ("11", 1.2, [(0.35, move, (805, 163, 1.2)),
                     (2.4, move, (576, 164, 1.05))]),
    ]),
    ("06-offset-menu", (4, 30, 800, 450), [
        ("12", 2.25, [(1.0, click, (193, 60)), (3.8, click, (160, 90, popup))]),
        ("13", 2.1, [(0.2, click, (53, 40)), (1.5, click, (86, 64, popup))]),
    ]),
    ("07-guide-selection", WIDE, [
        ("14", 2.1, [(0.6, guide_selection, ())]),
        ("15", 2.6, [(0.05, selection_menu, ()),
                     (1.45, finish_selection, (r"^Offset$",))]),
    ]),
    ("08-offset-distance", (4, 8, 384, 216), [
        ("16", 2.25, [(0.35, move, (68, 67, 0.65)), (1.15, type_value, ("0.5",))]),
        ("17", 1.2, [(0.15, click, (65, 100, lambda: window(r"^Offset$")))]),
    ]),
    ("09-corner", (260, 260, 768, 432), [
        ("18", 2.2, [(0.3, route, ([(437, 487), (441, 541), (462, 574),
                                  (493, 594), (528, 610), (608, 610)], 4.6))]),
    ]),
    ("10-top-allowance", (316, 70, 800, 450), [
        ("19", 2.0, [(0.3, move, (695, 130, 0.90)),
                     (1.55, move, (695, 189, 0.75)),
                     (3.05, move, (789, 162, 0.8))]),
    ]),
    ("11-erase", WIDE, [
        ("20", 2.35, [(0.3, move, (819, 162, 0.6)), (2.15, click, (88, 40, app, 1, 1, 0.85)),
                     (3.75, click, (122, 179, popup))]),
        ("21", 2.15, [(0.0, guide_selection, ()),
                     (1.62, selection_menu, ()),
                     (2.85, finish_selection, (None,))]),
    ]),
    ("12-layers", (4, 8, 768, 432), [
        ("22", 2.0, [(0.15, click, (166, 40)),
                     (1.55, click, (195, 64, popup)),
                     (2.85, move, (272, 95, 0.6))]),
        ("23", 2.25, [(0.3, click, (400, 95, lambda: window(r"^Set/Edit Layers$"))),
                     (2.1, click, (498, 206, lambda: window(r"^Set/Edit Layers$")))]),
    ]),
    ("13-double-fold", (380, 74, 672, 378), [
        ("24", 2.1, [(0.2, move, (633, 130, 0.45)),
                     (1.85, route, ([(633, 161), (804, 160)], 1.3))]),
        ("25", 2.05, [(0.25, route, ([(804, 192), (613, 192)], 1.5))]),
    ]),
    ("14-cut-and-sew", WIDE, [
        ("26", 1.25, [(0.15, route, ([(453, 475), (458, 530), (474, 564),
                                    (500, 585), (537, 596), (625, 597)], 3.55))]),
        ("27", 1.25, [(0.14, move, (553, 291, 1.0)),
                      (1.5, route, ([(703, 521), (704, 334)], 1.8))]),
        ("28", 2.0, [(0.1, route, ([(456, 297), (456, 518), (476, 567),
                                   (531, 595), (883, 595), (934, 568),
                                   (952, 522), (952, 195)], 4.15))]),
    ]),
    ("15-save-menu", WIDE, [
        ("29", 2.85, [(0.2, file_menu_position, ())]),
    ]),
    ("16-reopened", WIDE, [
        ("30", 1.7, [(0.2, move, (982, 247, 1.2)),
                     (2.25, route, ([(982, 516), (966, 578), (919, 615), (875, 626)], 2.1))]),
        ("31", 3.8, [(0.45, move, (456, 192, 1.35)), (2.45, move, (952, 192, 1.45)),
                     (5.0, move, (701, 100, 1.05)), (7.25, move, (1071, 599, 1.6))]),
    ]),
]


def record(scene, take, display, narration):
    name, crop, cues = scene
    source = take / "source"
    source.mkdir(exist_ok=True)
    lead_frames = round(LEAD * 30)
    cursor = 0.8
    timed_actions = []
    speech = []
    for cue, tail, actions in cues:
        with wave.open(str(take / "voice" / f"{cue}.wav")) as voice:
            length = voice.getnframes() / voice.getframerate()
        speech.append({"cue": cue, "start": cursor, "duration": length, "text": narration[cue]})
        timed_actions.extend((cursor + when, function, args) for when, function, args in actions)
        cursor += length + tail
    frames = math.ceil(cursor * 30)
    print(f"{name}: {frames / 30:.1f}s", flush=True)
    with (source / f"{name}.log").open("w") as log:
        ff = sp.Popen([
            "ffmpeg", "-hide_banner", "-loglevel", "warning", "-nostats", "-y",
            "-stats_period", "0.05", "-progress", "pipe:1", "-f", "x11grab",
            "-framerate", "30", "-video_size", "1280x720", "-draw_mouse", "1",
            "-i", f"{display}+0,0", "-an", "-c:v", "libx264rgb", "-preset", "ultrafast",
            "-crf", "0", "-threads", "2", "-frames:v", str(frames + lead_frames + 14),
            str(source / f"{name}.mkv"),
        ], stdout=sp.PIPE, stderr=log, text=True)
        try:
            for line in ff.stdout:
                if line.startswith("frame=") and int(line.split("=")[1]) > 0:
                    break
            else:
                raise RuntimeError("No recording frames arrived")
            def drain_progress():
                for _ in ff.stdout:
                    pass

            thread = Thread(target=drain_progress, daemon=True)
            thread.start()
            epoch = time.monotonic() + LEAD
            for offset, function, args in timed_actions:
                wait_until(epoch + offset)
                lateness = time.monotonic() - (epoch + offset)
                if lateness > 0.30:
                    print(f"{name}: {function.__name__} started {lateness:.2f}s late", flush=True)
                function(*args)
            ff.wait(timeout=max(20, epoch + frames / 30 + 15 - time.monotonic()))
            thread.join()
            if ff.returncode:
                raise RuntimeError(f"Capture failed, see {name}.log")
        finally:
            if ff.poll() is None:
                ff.terminate()
                ff.wait(timeout=15)
    (source / f"{name}.json").write_text(json.dumps({
        "name": name, "crop": crop, "lead_frames": lead_frames,
        "frames": frames, "speech": speech,
    }, indent=2) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("part", choices=("build", "reopened"))
    parser.add_argument("--take", type=Path, required=True)
    parser.add_argument("--patterns", type=Path, required=True)
    parser.add_argument("--display", default=":1772", choices=[f":{n}" for n in range(1770, 1780)])
    parser.add_argument("--from-shot", type=int, default=1, choices=range(1, 16),
                        help="Resume the build with PatternMaker at the matching shot's starting state.")
    options = parser.parse_args()
    os.environ["DISPLAY"] = options.display
    narration = dict(line.split(" | ", 1) for line in (HOME / "script.txt").read_text().splitlines())
    if options.part == "reopened":
        assert_pixel(options.display, "srgb(0,0,192)", 820, 130)
        move(1070, 240)
        record(SCENES[-1], options.take, options.display, narration)
        return

    replay = (HOME / "replay.sh").resolve()
    if not replay.exists():
        replay = HOME.parent / "plan" / "replay.sh"
    os.environ["PM_DISPLAY"] = options.display[1:]
    if (options.patterns / "Seed pocket.pat").exists():
        parser.error("Use a clean take with no existing Seed pocket.pat")
    if options.from_shot == 1:
        move(1062, 240)
    for scene in SCENES[options.from_shot - 1:-1]:
        record(scene, options.take, options.display, narration)
        if scene[0] == "01-apron":
            key("ctrl+n")
            time.sleep(0.45)
            key("alt+n")
            time.sleep(0.65)
        elif scene[0] == "11-erase":
            assert_pixel(options.display, "srgb(255,255,255)", 820, 161)
    drawing_saved(options.patterns, replay)


if __name__ == "__main__":
    main()
