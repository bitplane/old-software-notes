#!/usr/bin/env python3
"""Drive the rehearsal on a private X display and mark the film's picture and voice cues."""
import argparse
import json
from io import BytesIO
import os
from pathlib import Path
import re
import signal
import subprocess as sp
import time
import wave
from xml.etree import ElementTree as ET

from PIL import Image


def run(*args):
    return sp.check_output(args, text=True).strip()


def x(*args):
    run("xdotool", *map(str, args))


def pause(seconds):
    time.sleep(seconds)


def title():
    return run("xdotool", "getactivewindow", "getwindowname")


def expect(substring, timeout=4, modeless=False):
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        try:
            current = run("wmctrl", "-l") if modeless else title()
            if substring in current:
                return
        except sp.CalledProcessError:
            pass
        pause(.12)
    raise RuntimeError(f"Expected {substring!r}, found {title()!r}")


def move(px, py, seconds=.55):
    before = run("xdotool", "getmouselocation")
    start_x, start_y = map(int, re.search(r"x:(\d+) y:(\d+)", before).groups())
    steps = max(2, round(seconds * 45))
    commands = []
    for step in range(1, steps + 1):
        t = step / steps
        t = t * t * (3 - 2 * t)
        commands.extend(("mousemove", round(start_x + (px - start_x) * t),
                         round(start_y + (py - start_y) * t), "sleep", seconds / steps))
    x(*commands)


def press():
    x("mousedown", 1, "sleep", .15, "mouseup", 1)


def click(px, py, seconds=.55):
    move(px, py, seconds)
    press()
    pause(.18)


def replace(value):
    x("key", "ctrl+a")
    x("type", "--clearmodifiers", "--delay", 68, value)


def field(px, py, value):
    click(px, py)
    replace(value)


def drag(start, end, modifier=None):
    move(*start)
    if modifier:
        x("keydown", modifier)
    x("mousedown", 1)
    pause(.2)
    move(*end, .9)
    x("mouseup", 1)
    if modifier:
        x("keyup", modifier)
    pause(.2)


def screenshot(x0, y0, width, height):
    data = sp.check_output(["import", "-window", "root", "-crop", f"{width}x{height}+{x0}+{y0}", "png:-"])
    with Image.open(BytesIO(data)) as image:
        return image.convert("RGB")


def locate_base_point():
    """The only red pixels in the empty drafting canvas belong to point A."""
    with screenshot(133, 99, 980, 535) as rgb:
        red = [i for i, (r, g, b) in enumerate(rgb.get_flattened_data()) if r > 175 and g < 130 and b < 130]
        if not 4 <= len(red) <= 120:
            raise RuntimeError(f"Can't locate point A from {len(red)} red pixels")
        top = min(i // rgb.width for i in red)
        ring = [i for i in red if i // rgb.width <= top + 6]
        return (133 + round(sum(i % rgb.width for i in ring) / len(ring)),
                99 + round(sum(i // rgb.width for i in ring) / len(ring)))


def drafting_points():
    """Measure the top edge in the capture so picks follow the live canvas scale."""
    with screenshot(245, 210, 660, 40) as row:
        widths = [[px for px in range(row.width) if min(row.getpixel((px, py))) < 170]
                  for py in range(row.height)]
        pixels = max(widths, key=len)
        if len(pixels) < 300:
            raise RuntimeError("Cannot locate the first straight edge in Draw")
        y = 210 + widths.index(pixels)
        left, right = 245 + min(pixels) + 1, 245 + max(pixels) - 1
        half = (right - left) * 8 / 28
        return ((left, y), (right, y), (right, round(y + half)),
                (right, round(y + 2 * half)), (left, round(y + 2 * half)),
                (round(right + half), round(y + half)))


class Tape:
    def __init__(self, take):
        self.take = take
        self.spans = []
        self.cues = []
        self.voice_end = 0
        self.current = None
        self.anchor = None

    def start(self):
        self.log = (self.take / "capture.log").open("w")
        self.proc = sp.Popen(
            ["ffmpeg", "-hide_banner", "-nostats", "-f", "x11grab", "-draw_mouse", "1",
             "-framerate", "30", "-video_size", "1280x720", "-i", os.environ["DISPLAY"],
             "-c:v", "libx264", "-threads", "3", "-preset", "ultrafast", "-crf", "12",
             "-g", "30", "-pix_fmt", "yuv420p", str(self.take / "capture.mkv")],
            stdin=sp.DEVNULL, stderr=self.log,
        )

    def ready(self):
        deadline = time.monotonic() + 8
        while time.monotonic() < deadline:
            log = (self.take / "capture.log").read_text()
            match = re.search(r"start: (\d+\.\d+)", log)
            if match:
                self.anchor = float(match[1])
                pause(.3)
                return
            if self.proc.poll() is not None:
                break
            pause(.12)
        raise RuntimeError("Unable to start X11 capture. See capture.log.")

    def stop(self):
        self.proc.send_signal(signal.SIGINT)
        self.proc.wait(timeout=10)
        self.log.close()

    def now(self):
        return time.time() - self.anchor

    def view(self, label, crop=None):
        now = self.now()
        if self.current is not None:
            self.current["end"] = now
        self.current = {"label": label, "start": now, "crop": crop}
        self.spans.append(self.current)
        print(f"{now:6.1f} {label}", flush=True)

    def hide(self):
        if self.current is not None:
            self.current["end"] = self.now()
            self.current = None

    def say(self, cue):
        self.wait_voice(.22)
        if self.current is None:
            raise RuntimeError(f"No picture for narration cue {cue}")
        now = self.now()
        self.cues.append({"cue": cue, "start": now})
        with wave.open(str(self.take / "voice" / f"{cue}.wav"), "rb") as audio:
            self.voice_end = now + audio.getnframes() / audio.getframerate()

    def wait_voice(self, tail=.4):
        pause(max(0, self.voice_end + tail - self.now()))

    def finish(self):
        self.hide()
        opening = [span for span in self.spans if span["label"] == "Opening"]
        other = [span for span in self.spans if span["label"] != "Opening"]
        data = {"picture": opening + other, "voice": self.cues}
        (self.take / "cut.json").write_text(json.dumps(data, indent=2) + "\n")


def new_draft(tape, drafts):
    tape.view("New pattern piece")
    pause(.45)
    tape.say("02a")
    click(260, 62)
    expect("Measurements")
    tape.say("02b")
    move(750, 310, 1.1)
    tape.wait_voice(.05)
    press()
    expect("under development")
    tape.say("02c")
    move(747, 369, 1.1)
    tape.wait_voice(.08)
    press()
    expect("Individual measurements")
    tape.view("Individual measurements", [384, 202, 512, 288])
    tape.say("02d")
    field(664, 257, "Sleeve Board")
    pause(1)
    move(731, 441, .65)
    pause(.85)
    move(809, 475, .7)
    tape.wait_voice(.12)
    tape.hide()
    press()
    expect("Where save measurements?")
    x("key", "ctrl+a")
    x("type", str(drafts / "SleeveBoard.vit"))
    click(897, 513, .24)
    expect("Individual measurements")
    click(699, 506, .23)
    expect("untitled.val")
    move(214, 167, .35)
    tape.view("First point")
    tape.say("02e")
    move(162, 135, .95)
    tape.wait_voice()
    if not (drafts / "SleeveBoard.vit").is_file():
        raise RuntimeError("The individual measurements file was not saved")


def table_cell(px, py, value):
    move(px, py)
    x("click", "--repeat", 2, "--delay", 105, 1)
    pause(.16)
    replace(value)
    x("key", "Return")
    pause(1.05)


def increments(tape):
    tape.say("03a")
    click(512, 62, .85)
    expect("Tables of Variables", modeless=True)
    click(304, 69, .8)
    tape.wait_voice()
    tape.say("03b")
    click(174, 583, .95)
    move(201, 126, .95)
    tape.view("Width increment", [132, 18, 544, 306])
    table_cell(201, 125, "Cover_W")
    tape.say("03c")
    table_cell(291, 125, "16")
    move(316, 127, .55)
    tape.wait_voice()
    tape.view("Add length increment")
    tape.say("03d")
    click(174, 583, .95)
    move(200, 149, .95)
    tape.view("Length increment", [132, 18, 544, 306])
    table_cell(200, 149, "Cover_L")
    table_cell(291, 149, "36")
    move(318, 149)
    tape.wait_voice(1.1)
    tape.view("Position the draft")
    click(1109, 32, .8)
    expect("untitled.val")
    click(662, 62)
    move(628, 62, .4)
    x("click", "--repeat", 5, "--delay", 200, 1)
    pause(.6)
    ax, ay = locate_base_point()
    drag((ax, ay), (276, 235), "ctrl")
    pause(.65)
    return locate_base_point()


def point(base, approx):
    click(42, 154, .65)
    click(*base, .65)
    click(*approx, .85)
    expect("Point at distance and angle")


def dotted():
    click(603, 263)
    pause(.3)
    click(553, 240, .45)


def commit_point():
    click(615, 592, .75)
    expect("untitled.val")


def straight_edges(tape, base):
    point_crop = [388, 16, 544, 306]
    lower_tool_crop = [295, 16, 768, 432]
    tape.say("04a")
    point(base, (base[0] + 408, base[1]))
    tape.wait_voice(.15)
    tape.view("First shoulder formula", lower_tool_crop)
    tape.say("04b")
    click(439, 411)
    field(516, 105, "Cover_L-Cover_W/2")
    pause(1.1)
    tape.view("First shoulder result", point_crop)
    tape.say("04c")
    field(509, 171, "0")
    move(767, 71, .8)
    tape.wait_voice(.15)
    tape.view("First shoulder in Draw")
    commit_point()
    a, a1, a2, a3, a4, tip = drafting_points()
    print(f"       Draw points: {a}, {a1}, {a2}, {a3}, {a4}, tip {tip}", flush=True)
    move(a1[0] + 14, a1[1] + 21, .65)
    pause(.6)

    tape.say("05a")
    point(a1, a2)
    tape.view("Center point formula", point_crop)
    field(514, 105, "Cover_W/2")
    tape.say("05b")
    field(508, 171, "270")
    dotted()
    move(748, 72, .7)
    tape.wait_voice(.35)
    tape.view("Center point in Draw")
    commit_point()
    pause(.6)
    tape.say("05c")
    point(a2, a3)
    tape.view("Lower shoulder formula", point_crop)
    field(507, 105, "Cover_W/2")
    field(508, 171, "270")
    dotted()
    pause(.65)
    tape.view("Lower shoulder in Draw")
    commit_point()
    tape.say("05d")
    move(a3[0] + 10, a3[1] + 24, .75)
    move(a2[0] + 15, a2[1] + 22, 1)
    tape.wait_voice()

    tape.say("06a")
    point(a3, a4)
    tape.view("Lower edge formula", lower_tool_crop)
    field(519, 171, "180")
    tape.say("06b")
    click(439, 443)
    field(514, 105, "Line_A_A1")
    move(754, 72, .8)
    tape.wait_voice(.4)
    tape.view("Back edge in Draw")
    commit_point()
    tape.say("06c")
    click(28, 555, .65)
    click(42, 186, .7)
    click(*a4, .7)
    click(*a, .7)
    move(a[0] - 36, a[1] + 60, .5)
    tape.wait_voice()
    return a, a1, a2, a3, a4, tip


def nose(tape, points):
    _, a1, a2, a3, _, tip = points
    tape.say("07a")
    click(25, 619, .65)
    click(42, 248)
    click(*a2, .9)
    expect("Arc")
    tape.view("Arc formula", [374, 16, 576, 324])
    tape.say("07b")
    field(516, 102, "Cover_W/2")
    pause(1.1)
    field(514, 168, "270")
    pause(.7)
    field(513, 235, "90")
    pause(1.1)
    move(748, 201)
    tape.wait_voice(.5)
    tape.view("Nose in Draw")
    click(620, 595)
    expect("untitled.val")
    tape.say("07c")
    move(*a1, .85)
    pause(.65)
    move((tip[0] + a1[0]) // 2, a1[1] + 18, .8)
    move(*tip, 1)
    move((tip[0] + a3[0]) // 2, a3[1] - 18, 1)
    move(*a3, .8)
    tape.wait_voice(.65)


def make_detail(tape, points):
    a, a1, _, a3, a4, tip = points
    tape.say("08a")
    click(27, 649)
    click(42, 279)
    click(*a, .72)
    click(550, 147)
    expect("Seam allowance tool")
    pause(.4)
    drag((550, 147), (1100, 147))
    tape.say("08b")
    click(a1[0] + 16, a1[1] + 23, .85)
    click(*tip, 1)
    click(a3[0] + 16, a3[1] + 23, 1.1)
    click(*a4, 1.1)
    click(1100, 147, .85)
    pause(.5)
    drag((1100, 147), (550, 147))
    tape.view("Seam allowance", [298, 130, 672, 378])
    tape.say("08c")
    move(677, 227, .85)
    field(523, 314, "CoverTop")
    tape.say("08d")
    move(401, 405, .85)
    pause(1)
    move(505, 375, .85)
    tape.wait_voice(.4)
    click(777, 477)
    expect("untitled.val")
    tape.view("Sewing and cutting outlines")
    tape.say("08e")
    click(177, 62, .85)
    x("key", "ctrl+equal")
    pause(.45)
    click(628, 62, .45)
    move(484, 190, .9)
    pause(1.1)
    move(484, 168, .65)
    tape.wait_voice(.35)


def save_pattern(tape, drafts, wide=False):
    if wide:
        tape.hide()
        x("key", "ctrl+shift+s")
    else:
        tape.say("08f")
        move(95, 62, .8)
        tape.wait_voice(.05)
        tape.hide()
        press()
    expect("Save as")
    path = drafts / ("SleeveBoardWide.val" if wide else "SleeveBoard.val")
    x("key", "ctrl+a")
    x("type", str(path))
    click(889, 483, .3)
    expect(path.name + " — Valentina")
    deadline = time.monotonic() + 4
    while "Save as — Valentina" in run("wmctrl", "-l"):
        if time.monotonic() >= deadline:
            raise RuntimeError("The save picker is still visible")
        pause(.1)
    pause(.15)
    pattern = ET.parse(path).getroot()
    assert pattern.find("./increments/increment[@name='Cover_W']").attrib["base"] == ("18" if wide else "16")
    assert pattern.find("./draw/details/detail").attrib["width"] == "1"


def resize(tape, points):
    a, a1, a2, a3, _, tip = points
    px_per_cm = (a1[0] - a[0]) / 28
    tape.view("Before changing the width")
    tape.say("09a")
    click(143, 62, .8)
    move(*tip, .85)
    pause(.8)
    click(512, 62, .75)
    expect("Tables of Variables", modeless=True)
    click(304, 69)
    tape.view("Width change at fixed length", [132, 18, 544, 306])
    tape.say("09b")
    table_cell(291, 125, "18")
    move(298, 149, .75)
    tape.wait_voice(.8)
    tape.view("After changing the width")
    click(1109, 32, .8)
    expect("SleeveBoard.val")
    tape.say("09c")
    move(round(a1[0] - px_per_cm), a1[1], 1)
    pause(.85)
    move(round(a3[0] - px_per_cm), round(a3[1] + 2 * px_per_cm), 1.15)
    tape.say("09d")
    move(tip[0], round(tip[1] + px_per_cm), .95)
    pause(1)
    move(a[0], round(a2[1] + px_per_cm), 1.15)
    tape.wait_voice(.35)


def layout(tape):
    tape.view("Wider pattern in Details")
    tape.say("09e")
    click(177, 62, .75)
    x("key", "ctrl+equal")
    pause(.45)
    click(628, 62)
    move(570, 165, .7)
    tape.wait_voice(.6)
    tape.say("10a")
    click(210, 62, .9)
    expect("Create a layout")
    run("wmctrl", "-r", "Create a layout", "-b", "add,maximized_vert,maximized_horz")
    pause(.4)
    click(160, 40, .8)
    expect("Creation a layout")
    tape.view("A3 landscape settings", [280, 125, 704, 396])
    tape.say("10b")
    click(605, 235)
    pause(.4)
    click(465, 312)
    pause(.6)
    click(438, 332)
    move(437, 268, .75)
    pause(1)
    move(436, 298, .65)
    tape.say("10c")
    field(775, 235, "1.00")
    click(319, 377)
    tape.wait_voice(.35)
    click(828, 456)
    expect("Create a layout")
    pause(.5)
    tape.view("Wide panel on A3")
    tape.say("10d")
    move(392, 299, 1.1)
    pause(1)
    move(644, 113, 1.15)
    tape.wait_voice(.5)


def output_layout(tape, exports, extension, format_index):
    if extension == "pdf":
        move(28, 40, .95)
        tape.hide()
        press()
    else:
        click(28, 40, .22)
    expect("Save Layout")
    field(602, 276, str(exports))
    if extension == "pdf":
        move(502, 309, .5)
        tape.view("PDF format", [282, 295, 704, 396])
        tape.say("11a")
    click(502, 308, .35)
    x("key", "Home")
    for _ in range(format_index):
        x("key", "Down")
        pause(.18)
    x("key", "Return")
    if extension == "pdf":
        tape.wait_voice(.72)
    move(841, 383)
    x("click", 1)
    pause(.5)
    filename = exports / f"SleeveBoardWide_1.{extension}"
    deadline = time.monotonic() + 10
    while time.monotonic() < deadline:
        windows = run("wmctrl", "-l")
        if filename.is_file() and filename.stat().st_size and len(windows.splitlines()) == 1:
            break
        if "Save Layout" in windows:
            x("click", 1)
        elif extension == "obj" and len(windows.splitlines()) > 1:
            x("key", "Return")
        pause(.35)
    else:
        raise RuntimeError(f"Missing or unfinished export {filename.name}: {windows}")
    expect("Create a layout")


def closing(tape):
    tape.view("Finished A3 sheet")
    tape.say("11b")
    move(99, 163, 1)
    pause(1.8)
    move(749, 112, 1.2)
    tape.say("11c")
    move(750, 481, 1.65)
    pause(.95)
    move(749, 502, .7)
    move(995, 502, 1.2)
    tape.wait_voice(1.35)
    tape.hide()


def opening(tape):
    click(1269, 10, .3)
    expect("SleeveBoardWide.val")
    introduction(tape)


def introduction(tape):
    x("key", "ctrl+equal")
    pause(.45)
    for _ in range(3):
        click(628, 62)
        with screenshot(450, 94, 100, 220) as crop:
            rows = [y + 94 for y in range(crop.height)
                    if sum(min(crop.getpixel((x, y))) < 210 for x in range(crop.width)) > 90]
        if rows and rows[0] > 111 and rows[-1] - rows[0] >= 12:
            break
    else:
        raise RuntimeError("The two outlines should be visible in Details")
    outside, inside = rows[0], rows[-1]
    move(1079, 350, .75)
    tape.view("Opening")
    pause(.65)
    tape.say("01a")
    move(1051, 355, 1.3)
    pause(1.1)
    move(943, inside + 26, 1.3)
    tape.say("01b")
    move(750, inside + 23, 1.1)
    tape.wait_voice(.3)
    tape.say("01c")
    move(500, inside, 1.1)
    pause(1.45)
    move(500, outside, .8)
    pause(1.25)
    move(483, outside, .7)
    tape.wait_voice(1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("take", type=Path)
    parser.add_argument("--repair", action="store_true", help="Keep the application and recorder open at an error")
    args = parser.parse_args()
    take = args.take.resolve()
    assert re.fullmatch(r":139[0-9]", os.environ["DISPLAY"]), "Use the assigned hidden display"
    drafts = take / "drafts"
    exports = take / "exports"
    drafts.mkdir()
    exports.mkdir()
    expect("untitled.val")
    run("wmctrl", "-r", "Valentina", "-b", "add,maximized_vert,maximized_horz")
    pause(.5)
    tape = Tape(take)
    tape.start()
    try:
        tape.ready()
        new_draft(tape, drafts)
        base = increments(tape)
        points = straight_edges(tape, base)
        nose(tape, points)
        make_detail(tape, points)
        save_pattern(tape, drafts)
        resize(tape, points)
        save_pattern(tape, drafts, wide=True)
        layout(tape)
        output_layout(tape, exports, "pdf", 2)
        closing(tape)
        for index, extension in ((0, "eps"), (1, "png"), (3, "ps"), (4, "svg"), (5, "obj")):
            output_layout(tape, exports, extension, index)
        opening(tape)
        tape.finish()
    except Exception:
        run("import", "-window", "root", str(take / "error.png"))
        tape.finish()
        if not args.repair:
            raise
        import code
        import traceback
        traceback.print_exc()
        code.interact("Repair the take, then call tape.finish() before exiting.", local={**globals(), **locals()})
    finally:
        tape.stop()


if __name__ == "__main__":
    main()
