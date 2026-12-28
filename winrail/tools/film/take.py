#!/usr/bin/env python3
"""Drive the WinRail 5.0 film on an assigned 1280x800 Xvfb display."""

import argparse
import os
import re
import subprocess as sp
import time
from pathlib import Path

DURATIONS = (15, 40, 23, 16, 25, 25, 31, 18, 32, 37, 24, 23, 25)
clock = time.monotonic
pause = time.sleep
started = 0.0


def run(*args):
    return sp.check_output([str(arg) for arg in args], text=True).strip()


def x(*args):
    return run("xdotool", *args)


def active_window():
    query = sp.run(
        ["xdotool", "getactivewindow", "getwindowname"],
        capture_output=True, text=True,
    )
    return query.stdout.strip() if query.returncode == 0 else ""


def wait_for(*titles, timeout=3):
    limit = clock() + timeout
    while clock() < limit:
        active = active_window()
        if any(title in active for title in titles):
            return active
        pause(0.1)
    raise RuntimeError(f"Expected one of {titles!r}, found {active!r}")


def pass_through_helper():
    # Wine Explorer occasionally maps a screen-sized, unnamed InputOnly window.
    pointer = x("getmouselocation")
    window = pointer.split("window:")[-1]
    query = sp.run(["xwininfo", "-id", window], capture_output=True, text=True)
    if all(value in query.stdout for value in ('(has no name)', 'Class: InputOnly',
                                        'Width: 1280', 'Height: 800')):
        x("windowunmap", window)


def move(px, py, seconds=0.48):
    position = x("getmouselocation")
    first_x, first_y = map(int, re.search(r"x:(\d+) y:(\d+)", position).groups())
    steps = max(1, round(38 * seconds))
    start = clock()
    for step in range(1, steps + 1):
        progress = step / steps
        ease = progress * progress * (3 - 2 * progress)
        x("mousemove", round(first_x + ease * (px - first_x)),
          round(first_y + ease * (py - first_y)))
        pause(max(0, start + seconds * progress - clock()))


def click(px, py, seconds=0.42, ctrl=False):
    move(px, py, seconds)
    pass_through_helper()
    if ctrl:
        x("keydown", "Control_L", "click", 1, "keyup", "Control_L")
    else:
        x("click", 1)
    pause(0.14)


def drag(px, py, end_x, end_y, seconds=0.9):
    move(px, py)
    pass_through_helper()
    x("mousedown", 1)
    pause(0.15)
    move(end_x, end_y, seconds)
    pause(0.12)
    x("mouseup", 1)
    pause(0.18)


def key(*keys):
    x("key", *keys)
    pause(0.13)


def type_text(value):
    x("type", "--delay", 75, "--", value)
    pause(0.12)


def replace(value):
    key("Home", "shift+End")
    type_text(value)


def field(px, py, value):
    click(px, py, 0.21)
    replace(value)


def menu(px, py, item_y, duration=0.48):
    click(px, 37, duration)
    click(py, item_y, duration)


def at(seconds):
    remaining = started + seconds - clock()
    if remaining < -0.65:
        print(f"Action at {seconds:.1f} s ran {-remaining:.1f} s late", flush=True)
    pause(max(0, remaining))


def place(x_value, y_value, target_x, target_y):
    click(130, 64)
    click(target_x, target_y, 0.7, ctrl=True)
    wait_for("Element plazieren")
    type_text(x_value)
    field(283, 310, y_value)
    pause(0.65)
    click(264, 384)


def annotation(line, size, anchor_x, anchor_y, *, bold=False, second_line=""):
    click(anchor_x, anchor_y, 0.53, ctrl=True)
    wait_for("Eigenschaften")
    field(412, 387, line)
    if second_line:
        key("Return")
        type_text(second_line)
    click(467, 501, 0.25)
    wait_for("Font")
    type_text("Liberation Sans")
    click(558, 429 if bold else 401, 0.22)
    field(671, 384, str(size))
    click(749, 375, 0.23)
    click(400, 275, 0.24)
    click(474, 463, 0.28)
    click(512, 607, 0.31)


def layers(enabled):
    click(512, 64)
    wait_for("Sichtbare Layer")
    # The caller knows the saved visibility in this take.
    click(522, 314)
    click(737, 321)
    print(f"Layer 001 {'shown' if enabled else 'hidden'}", flush=True)


def rotate(px, degrees, delay=19):
    click(px, 74)
    key("Home")
    x("key", "--repeat", degrees, "--delay", delay, "Right")
    pause(0.25)


def bridge_pan():
    drag(471, 588, 596, 588)
    drag(946, 334, 946, 317, 0.66)


def scene01():
    at(1.2)
    move(449, 304, 1.5)
    at(5.0)
    move(313, 294, 1.7)
    at(10)
    move(461, 379, 1.4)
    at(13)
    move(555, 450, 1.1)


def scene02():
    at(2)
    move(382, 122, 0.8)
    at(7)
    move(34, 121, 1.2)
    pause(1.0)
    at(10)
    menu(133, 167, 297)
    wait_for("Ansicht")
    click(507, 298, 0.3)
    at(12)
    field(570, 454, "2400")
    field(720, 454, "1000")
    click(646, 340)
    click(646, 362)
    at(17)
    click(718, 298)
    click(490, 351)
    click(649, 403)
    click(629, 539)
    at(21)
    field(54, 89, "8")
    key("Return")
    at(24)
    click(34, 121, 0.8)
    at(28)
    place("300", "500", 180, 407)
    at(36)
    move(175, 401, 0.95)


def scene03():
    at(2.0)
    move(227, 407, 0.8)
    at(5)
    click(228, 407, 0.14)
    at(8)
    move(234, 390, 0.72)
    at(11)
    click(323, 407, 1.0)
    at(15)
    click(417, 407, 1.05)
    at(19)
    click(512, 407, 1.08)


def scene04():
    for when, endpoint in ((1.0, 606), (4.0, 700), (7.0, 795)):
        at(when)
        click(endpoint, 407, 0.86)
    at(10)
    click(461, 64, 0.64)
    at(13)
    move(889, 404, 0.95)


def scene05():
    at(1.5)
    click(228, 64, 0.53)
    at(4.1)
    click(889, 407, 1.0)
    wait_for("Höhe festlegen")
    at(8)
    type_text("56")
    at(12)
    click(510, 385, 0.63)
    at(16)
    move(510, 450, 0.77)
    at(19.5)
    click(609, 486, 0.55)
    at(22)
    move(884, 409, 0.95)


def scene06():
    at(1.4)
    click(462, 88, 0.76)
    at(4.6)
    move(230, 426, 0.92)
    at(7.2)
    move(325, 426, 0.82)
    at(10.0)
    move(887, 425, 1.38)
    at(13.4)
    click(106, 65, 0.62)
    click(466, 407, 0.57)
    menu(359, 393, 176, 0.4)
    wait_for("Information")
    at(23)
    click(640, 437)


def scene07():
    at(2)
    menu(359, 396, 219)
    wait_for("Rampe erzeugen")
    at(6)
    type_text("8")
    at(8)
    move(632, 318, 0.52)
    at(10)
    field(632, 351, "-2")
    at(14)
    for row, color_x in ((424, 594), (464, 594), (502, 568)):
        click(681, row, 0.36)
        wait_for("Color")
        click(color_x, 331, 0.46)
        click(570, 466, 0.45)
    at(23)
    move(775, 284, 0.69)
    at(25)
    click(781, 284, 0.22)
    at(28)
    move(885, 383, 1.05)


def scene08():
    at(1)
    click(154, 64, 0.65)
    at(4)
    click(888, 407, 1.15)
    at(10)
    click(982, 407, 0.8)
    at(14)
    move(1078, 429, 0.65)


def scene09():
    at(2)
    menu(184, 224, 57)
    wait_for("Bibliothek öffnen")
    at(5)
    replace(r"C:\DRAW\LANE.BLB")
    key("Return")
    if "Umrechnung" in wait_for("Umrechnung", "WinRail -"):
        key("Return")
        wait_for("WinRail -")
    at(10)
    click(35, 121, 0.65)
    at(13)
    place("2100", "651", 939, 390)
    at(22)
    click(106, 64)
    click(936, 310, 0.8)
    menu(184, 239, 244)
    click(805, 529, 0.66)
    click(462, 88, 0.65)
    at(30)
    move(942, 439, 0.72)


def scene10():
    at(1)
    click(253, 64)
    annotation("FARM LANE OVERBRIDGE", 20, 133, 224, bold=True)
    at(10)
    annotation("APPROACH  /  3.5 PERCENT", 14, 315, 303)
    at(20)
    annotation("46 mm CLEAR", 14, 973, 461, second_line="42 mm TRUCK")
    click(106, 64)
    click(791, 528, 0.4)
    at(32)
    move(940, 395, 0.62)
    at(35)
    move(1046, 501, 0.71)


def scene11():
    at(0.85)
    menu(133, 156, 100)
    wait_for("WinRail 3D", timeout=5)
    at(4.1)
    click(21, 43)
    click(117, 43)
    at(7.5)
    rotate(160, 65, 30)
    at(12)
    move(110, 324, 0.9)
    at(15.3)
    move(705, 311, 2.7)
    at(20.5)
    move(840, 308, 1.15)


def scene12():
    at(1)
    click(247, 43, 0.75)
    click(329, 44)
    key("Home", "Right")
    at(4)
    rotate(181, 78)
    rotate(479, 18)
    at(8.5)
    bridge_pan()
    at(13)
    move(465, 369, 1.05)
    at(16)
    move(446, 290, 0.9)
    at(20.5)
    move(679, 406, 0.95)


def scene13():
    at(1.2)
    click(945, 18, 0.61)
    wait_for("WinRail -")
    at(4)
    menu(17, 63, 107)
    wait_for("speichern unter")
    at(7)
    replace("OVERPASS.RAL")
    click(805, 396)
    wait_for("WinRail - OVERPASS")
    at(12)
    menu(17, 55, 73)
    wait_for("Datei öffnen")
    at(15)
    replace("OVERPASS.RAL")
    click(804, 395)
    wait_for("WinRail - OVERPASS")
    at(18.5)
    layers(True)
    at(22)
    move(1134, 535, 0.92)


def record(number, footage):
    global started
    duration = DURATIONS[number - 1]
    path = footage / f"{number:02}.mkv"
    if path.exists():
        raise FileExistsError(path)
    print(f"Recording {number:02} for {duration} s", flush=True)
    command = [
        "ffmpeg", "-nostdin", "-n", "-v", "warning", "-f", "x11grab",
        "-framerate", "30", "-video_size", "1280x800", "-i", os.environ["DISPLAY"],
        "-t", str(duration), "-c:v", "libx264", "-preset", "ultrafast",
        "-crf", "12", "-pix_fmt", "yuv444p", "-threads", "2", str(path),
    ]
    with sp.Popen(command) as recorder:
        started = clock()
        try:
            globals()[f"scene{number:02}"]()
        except BaseException:
            recorder.terminate()
            raise
        if recorder.wait():
            raise RuntimeError(f"Capture failed for scene {number:02}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("display", help="assigned hidden Xvfb display number")
    parser.add_argument("footage", type=Path)
    parser.add_argument("scenes", type=int, nargs="+", choices=range(1, 14))
    options = parser.parse_args()
    if not re.fullmatch(r"\d{3,5}", options.display):
        parser.error("supply an assigned hidden X display number")
    os.environ["DISPLAY"] = ":" + options.display
    depth = run("xdpyinfo")
    if "dimensions:    1280x800 pixels" not in depth:
        parser.error("the film requires the launcher's 1280x800 display")
    options.footage.mkdir(parents=True, exist_ok=True)
    for number in options.scenes:
        record(number, options.footage)


if __name__ == "__main__":
    main()
