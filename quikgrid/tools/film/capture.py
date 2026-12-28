#!/usr/bin/env python3
"""Record the QuikGrid takes on the assigned 1024 × 768 Xvfb display."""
import contextlib
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import time
import wave

PLAN = Path(os.environ["QUIKGRID_PLAN"])
WORK = Path.cwd()
DISPLAY = os.environ["DISPLAY"]
if DISPLAY not in {f":{n}" for n in range(1370, 1380)} or not os.environ.get("XAUTHORITY"):
    raise SystemExit("Use the assigned hidden display and its authority file.")

SHOTS = WORK / "shots"
SHOTS.mkdir(exist_ok=True)
VOICE_LEAD = 0.60
TAKE = sys.argv[1]
REHEARSE = "--rehearse" in sys.argv[2:]
clock = time.monotonic
begin = 0.0
speed = 0.14 if REHEARSE else 1.0


def xdo(*args):
    subprocess.run(["xdotool", *map(str, args)], check=True)


def at(second):
    time.sleep(max(0, begin + second * speed - clock()))


def mouse(x, y, seconds=0.40):
    position = subprocess.check_output(["xdotool", "getmouselocation", "--shell"], text=True)
    old_x, old_y = [int(line.split("=")[1]) for line in position.splitlines()[:2]]
    steps = max(3, round(seconds * 38))
    path = []
    for step in range(1, steps + 1):
        fraction = step / steps
        eased = fraction * fraction * (3 - 2 * fraction)
        path += ["mousemove", round(old_x + (x - old_x) * eased),
                 round(old_y + (y - old_y) * eased), "sleep", seconds * speed / steps]
    xdo(*path)


def click(x, y, button=1, seconds=0.35):
    mouse(x, y, seconds)
    xdo("click", button)


def key(*keys):
    xdo("key", *keys)


def type_text(value):
    xdo("type", "--clearmodifiers", "--delay", 110 if not REHEARSE else 5, value)


def free_pointer():
    time.sleep(0.30)
    subprocess.run([sys.executable, PLAN / "restore-pointer.py"], check=True)


def edit_value(x, y, value):
    click(x, y)
    key("Home", "shift+End")
    type_text(value)


def menu(x, y, item_x=100):
    click(x, 40)
    time.sleep(0.20)
    mouse(x, y, 0.22)
    click(item_x, y, seconds=0.25)
    free_pointer()


def submenu(y, item_y, x=276):
    click(22, 40)
    mouse(22, y, 0.22)
    mouse(171, y)
    time.sleep(0.45)
    click(x, item_y)
    free_pointer()


def expect(title):
    windows = subprocess.check_output(["wmctrl", "-l"], text=True)
    if title not in windows:
        picture("unexpected-window")
        raise RuntimeError(f"Expected {title!r}. Open windows:\n{windows}")


def filename(value, submit=True):
    type_text(value)
    if submit:
        key("Return")
        free_pointer()


def picture(name):
    folder = WORK / "exports" / "images"
    folder.mkdir(parents=True, exist_ok=True)
    time.sleep(0.25)
    subprocess.run(["magick", "import", "-window", "root", folder / f"{name}.png"], check=True)


def maximize():
    subprocess.run(["wmctrl", "-r", "QuikGrid", "-b", "add,maximized_vert,maximized_horz"], check=True)
    free_pointer()


@contextlib.contextmanager
def cue(number, *, tail=1.0, zoom=()):
    global begin
    print("Cue", number, flush=True)
    if REHEARSE:
        begin = clock()
        yield
        return
    with wave.open(str(WORK / "voice" / f"{number}.wav")) as narration:
        voice_seconds = narration.getnframes() / narration.getframerate()
    frames = round(30 * (VOICE_LEAD + voice_seconds + tail))
    duration = frames / 30
    video = SHOTS / f"{number}.mkv"
    with (SHOTS / f"{number}.log").open("w") as log:
        recorder = subprocess.Popen([
            "ffmpeg", "-hide_banner", "-nostdin", "-loglevel", "warning", "-y",
            "-f", "x11grab", "-framerate", "30", "-video_size", "1024x768",
            "-draw_mouse", "1", "-i", f"{DISPLAY}.0", "-an",
            "-c:v", "libx264", "-threads", "3", "-preset", "ultrafast", "-crf", "17",
            "-pix_fmt", "yuv420p", "-frames:v", str(frames), str(video),
        ], stderr=log)
        begin = clock() + 0.12
        try:
            yield
            recorder.wait(timeout=duration + 8)
            if recorder.returncode:
                raise RuntimeError(f"Recording failed for {number}. See {log.name}.")
        except BaseException:
            if recorder.poll() is None:
                recorder.send_signal(signal.SIGINT)
                recorder.wait(timeout=8)
            raise
    timing = {"frames": frames, "voice_lead": VOICE_LEAD, "zoom": zoom}
    (SHOTS / f"timing-{number}.json").write_text(json.dumps(timing, indent=2) + "\n")


def opening():
    maximize()
    mouse(825, 618)
    with cue("01", tail=0.8):
        at(2.1)
        mouse(340, 482, 1.0)
        at(3.7)
        mouse(674, 495, 1.1)
        at(8.4)
        mouse(496, 467, 1.1)
    with cue("02", tail=1.4):
        at(1.2)
        mouse(525, 23, 1.2)
        at(6.7)
        mouse(343, 481, 1.2)
        at(9.0)
        mouse(500, 473, 0.8)


def wait_for_blank():
    for _ in range(60):
        result = subprocess.check_output(["wmctrl", "-l"], text=True)
        if any(line.endswith(" QuikGrid") for line in result.splitlines()):
            maximize()
            return
        time.sleep(0.3)
    raise RuntimeError("QuikGrid did not open a fresh window.")


def import_take():
    maximize()
    mouse(370, 196)
    with cue("03", zoom=((6.0, 768, 0, 0),)):
        at(6.5)
        click(22, 40)
        at(8.25)
        mouse(22, 87, 0.28)
        mouse(171, 87, 0.40)
        time.sleep(0.45)
        at(10.3)
        mouse(265, 87, 0.55)
        at(12.7)
        click(265, 87)
        free_pointer()
        expect("Open metric XYZ data file")
    with cue("04", zoom=((0, 768, 0, 0), (4.2, 1024, 0, 0))):
        at(1.2)
        filename("pit.xyz", submit=False)
        at(3.05)
        mouse(382, 239)
        key("Return")
        free_pointer()
        expect("QuikGrid - pit.xyz")
        at(7.25)
        mouse(419, 421, 0.75)
        at(10.25)
        mouse(707, 397, 0.85)
        if REHEARSE:
            picture("rehearse-import")
    with cue("05", zoom=((3.1, 588, 0, 28),)):
        at(0.9)
        menu(108, 163, 166)
        expect("Grid Line Coordinates")
        at(3.8)
        edit_value(171, 263, "0")
        edit_value(171, 287, "5")
        edit_value(171, 311, "160")
        at(7.1)
        edit_value(275, 263, "0")
        edit_value(275, 287, "5")
        edit_value(275, 311, "100")
    with cue("06", zoom=((0, 588, 0, 28), (9.3, 1024, 0, 0))):
        at(0.9)
        click(189, 235)
        at(3.3)
        mouse(208, 179)
        at(4.85)
        mouse(312, 179)
        if REHEARSE:
            picture("rehearse-coordinates")
        at(8.5)
        click(76, 429)
        free_pointer()


def survey_take():
    with cue("07", zoom=((2.4, 860, 0, 0), (10.2, 1024, 0, 0))):
        at(0.65)
        menu(67, 61, 123)
        if REHEARSE:
            picture("rehearse-options")
        at(3.35)
        click(34, 204)
        click(34, 251)
        at(5.5)
        click(34, 397)
        at(8.0)
        edit_value(493, 186, "175")
        at(9.7)
        click(110, 592)
        free_pointer()


def saddle_take():
    with cue("08", tail=1.5):
        at(0.02)
        menu(108, 61, 128)
        type_text("Clay pit - elevations in feet")
        key("Return")
        free_pointer()
        at(4.85)
        mouse(319, 342, 0.9)
        at(7.4)
        mouse(655, 407, 0.9)
        at(11.2)
        mouse(516, 413, 1.0)
        picture("pit-survey")


def reading_take():
    with cue("09", tail=1.7, zoom=((1.7, 580, 0, 32), (9.6, 1024, 0, 0))):
        at(0.9)
        click(516, 413, 3)
        free_pointer()
        expect("Information for")
        at(2.6)
        mouse(148, 125)
        at(3.75)
        mouse(148, 143)
        at(4.9)
        mouse(162, 167)
        picture("pit-saddle")
        at(9.15)
        click(141, 359)
        free_pointer()


def surface_take():
    with cue("10", zoom=((3.0, 860, 0, 0), (11.2, 1024, 0, 0))):
        at(2.0)
        menu(67, 61, 123)
        at(4.0)
        click(218, 87)
        at(5.5)
        click(34, 325)
        at(7.4)
        click(34, 144)
        click(34, 397)
        at(9.55)
        mouse(49, 349)
        at(10.75)
        click(110, 592)
        free_pointer()
    with cue("11", zoom=((2.0, 608, 0, 0), (9.4, 1024, 0, 0))):
        at(0.75)
        menu(108, 129, 127)
        if REHEARSE:
            picture("rehearse-angle")
        at(3.0)
        edit_value(241, 108, "48")
        at(5.0)
        edit_value(241, 138, "8")
        at(6.8)
        edit_value(241, 166, "0")
        at(8.6)
        key("Return")
        free_pointer()
    with cue("12", tail=1.45, zoom=((2.0, 588, 0, 0), (5.6, 1024, 0, 0))):
        at(0.6)
        menu(108, 248, 174)
        if REHEARSE:
            picture("rehearse-scale")
        at(3.7)
        edit_value(224, 185, "32")
        at(5.15)
        key("Return")
        free_pointer()
        at(7.4)
        mouse(342, 478, 0.9)
        at(9.0)
        mouse(686, 493, 0.9)
        at(11.0)
        mouse(923, 474, 0.9)
        picture("pit-terrain")


def levels_take():
    with cue("13", zoom=((3.5, 676, 0, 0), (11.4, 1024, 0, 0))):
        at(3.5)
        menu(22, 61, 97)
        expect("Open command file")
        at(7.9)
        filename("levels.qcf", submit=False)
        at(10.4)
        mouse(378, 239)
        key("Return")
        free_pointer()
        picture("pit-levels")


def compare_take():
    with cue("14", tail=1.2, zoom=((0.45, 880, 44, 52),)):
        at(1.0)
        for x, y in [(450, 377), (451, 435), (432, 494), (400, 529), (356, 530),
                     (319, 566), (289, 579), (263, 550), (249, 494), (249, 422),
                     (261, 357), (289, 317), (329, 326), (376, 339), (417, 346)]:
            mouse(x, y, 0.22)
        at(4.7)
        for x, y in [(604, 300), (625, 288), (670, 269), (690, 239), (741, 228),
                     (771, 245), (790, 278), (801, 343), (809, 385), (803, 444),
                     (780, 493), (739, 546), (714, 545), (681, 516), (633, 497),
                     (582, 453), (577, 396), (584, 350), (598, 311)]:
            mouse(x, y, 0.18)
        at(9.0)
        mouse(515, 417, 0.75)


def save_take():
    with cue("15", tail=1.9, zoom=((0, 880, 44, 52), (11.8, 1024, 0, 0))):
        at(0.9)
        for x, y in [(431, 289), (487, 335), (542, 326), (599, 250), (684, 216),
                     (684, 183), (742, 185), (775, 207), (809, 269), (830, 334),
                     (852, 409), (828, 449), (778, 543), (738, 587), (686, 554),
                     (602, 532), (551, 502), (503, 500), (457, 526), (417, 573),
                     (349, 585), (313, 616), (269, 604), (241, 550), (228, 471),
                     (235, 365), (260, 303), (294, 276), (351, 281)]:
            mouse(x, y, 0.155)
        at(6.4)
        mouse(515, 416, 0.82)
    with cue("16", tail=1.5, zoom=((2.3, 728, 0, 0), (12.6, 1024, 0, 0))):
        at(0.7)
        click(22, 40)
        at(2.1)
        mouse(22, 225, 0.5)
        mouse(172, 225, 0.5)
        time.sleep(0.45)
        at(4.4)
        click(310, 225)
        free_pointer()
        expect("Save")
        at(6.4)
        filename("pit.qg", submit=False)
        at(9.1)
        mouse(380, 239)
        key("Return")
        free_pointer()
        if REHEARSE:
            picture("rehearse-save")


def reopen_take():
    wait_for_blank()
    mouse(370, 196)
    with cue("17", tail=1.8, zoom=((3.7, 744, 0, 0), (9.85, 1024, 0, 0))):
        at(3.2)
        click(22, 40)
        at(4.2)
        mouse(22, 129, 0.25)
        mouse(171, 129, 0.40)
        time.sleep(0.45)
        at(5.7)
        click(294, 129)
        free_pointer()
        expect("Open QuikGrid")
        at(7.05)
        filename("pit.qg", submit=False)
        at(8.7)
        mouse(380, 239)
        key("Return")
        free_pointer()
        picture("pit-qg-reopened")
    with cue("18", tail=3.15, zoom=((1.9, 688, 0, 0), (5.55, 1024, 0, 0), (7.6, 880, 44, 52))):
        at(2.0)
        menu(22, 61, 97)
        expect("Open command file")
        at(3.4)
        filename("levels.qcf", submit=False)
        at(5.05)
        mouse(380, 239)
        key("Return")
        free_pointer()
        picture("pit-levels-restored")
        at(7.3)
        mouse(437, 363, 0.8)
        mouse(607, 301, 0.8)
        at(10.1)
        mouse(515, 418, 1.0)
        at(12.0)
        mouse(900, 618, 0.7)


def export_take():
    # This runs after the on-camera save, while the survey remains loaded.
    expect("QuikGrid - levels.qcf")
    for name, select, title in [
        ("pit-points.xyz", lambda: menu(22, 199, 104), "Save data"),
        ("levels.dxf", lambda: menu(22, 250, 95), "DXF"),
        ("pit.ers", lambda: submenu(225, 242), "ER Mapper"),
        ("pit.grd", lambda: submenu(225, 259), "GRD"),
        ("pit-nodes.xyz", lambda: submenu(225, 276), "XYZ"),
    ]:
        select()
        expect(title)
        filename(name)
        if not (WORK / "files" / name).is_file():
            picture("unexpected-export")
            raise RuntimeError(f"QuikGrid did not write {name}.")
    mesh_file = WORK / "files" / "mesh-exports.qcf"
    mesh_file.write_bytes((PLAN / "inputs" / mesh_file.name).read_bytes())
    menu(22, 61, 97)
    expect("Open command file")
    filename(mesh_file.name)
    for name in ("pit.3df", "pit.wrl"):
        if not (WORK / "files" / name).is_file():
            raise RuntimeError(f"QuikGrid did not write {name}.")
    for name in ("pit-points.xyz", "levels.dxf", "pit.ers", "pit", "pit.grd",
                 "pit-nodes.xyz", "pit.3df", "pit.wrl"):
        (WORK / "files" / name).replace(WORK / "exports" / name)
    for name in ("pit.xyz", "pit.qg", "levels.qcf"):
        (WORK / "exports" / name).write_bytes((WORK / "files" / name).read_bytes())
    mesh_file.replace(WORK / mesh_file.name)


def er_picture():
    for name in ("pit.ers", "pit"):
        (WORK / "files" / name).write_bytes((WORK / "exports" / name).read_bytes())
    submenu(129, 163)
    expect("Open ER Mapper")
    filename("pit.ers")
    picture("pit-ers-reopened")


STAGES = {
    "opening": opening,
    "import": import_take,
    "survey": survey_take,
    "saddle": saddle_take,
    "reading": reading_take,
    "surface": surface_take,
    "levels": levels_take,
    "compare": compare_take,
    "save": save_take,
    "exports": export_take,
    "reopen": reopen_take,
    "er-picture": er_picture,
}
STAGES[TAKE]()
