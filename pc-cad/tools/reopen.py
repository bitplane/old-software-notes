#!/usr/bin/env python3
"""Check native opens and stream imports in separate editor sessions."""
import argparse
import os
import re
import signal
from pathlib import Path
import shutil
import subprocess
import sys
import time

from PIL import Image

def commands(lab, *lines):
    subprocess.run([lab / "tools/input", *lines], check=True, timeout=25)

def screen(lab, output):
    subprocess.run([lab / "tools/shot", output], check=True, timeout=6)
    with Image.open(output) as picture:
        return picture.convert("RGB")

def editor_ready(picture):
    left = picture.getpixel((10, 5))
    right = picture.getpixel((450, 5))
    return left == right and left[0] == left[1] == left[2] and 90 < left[0] < 240

def has_geometry(picture):
    canvas = picture.crop((202, 31, 636, 396))
    return sum(count for count, color in canvas.getcolors(maxcolors=1_000_000)
               if max(color) - min(color) >= 32) > 12 or any(
        count > 15 and 15 < color[0] < 170 and color[0] == color[1] == color[2]
        for count, color in canvas.getcolors(maxcolors=1_000_000)
    )

def spare_stem(guest, index):
    for prefix in "WXYZQR":
        stem = f"{prefix}{index:02}"
        if not any(guest.glob(stem + ".*")):
            return stem
    raise ValueError("no spare import names")

def reopen(lab, display, drawing, ordinal, edition):
    guest = lab / "guest"
    output = lab / "reopened" / f"{drawing.stem}-{edition}.png"
    probe = lab / "reopen-probe.png"
    basename = drawing.stem
    steps = ("OPENFILE", basename)
    if edition == "str":
        basename = spare_stem(guest, ordinal)
        shutil.copyfile(drawing, guest / f"{basename}.STR")
        steps = (f"STRIN {basename}",)
    log = lab / "reopened" / "emulator.log"
    with log.open("ab") as messages:
        emulator = subprocess.Popen([lab / "start", display], stdout=messages, stderr=messages)
        try:
            deadline = time.monotonic() + 15
            while time.monotonic() < deadline and emulator.poll() is None:
                try:
                    if editor_ready(screen(lab, probe)):
                        break
                except subprocess.SubprocessError:
                    pass
                time.sleep(0.25)
            else:
                raise ValueError("editor never became ready")
            time.sleep(1.25)
            commands(lab, *steps)
            if edition == "str":
                report = guest / f"{basename}.LIS"
                deadline = time.monotonic() + 8
                while time.monotonic() < deadline and emulator.poll() is None:
                    if report.exists() and b"nomal end" in report.read_bytes():
                        break
                    time.sleep(0.25)
                else:
                    raise ValueError(f"{drawing.stem}: no completed import report")
                time.sleep(0.45)
            show_cell = drawing.stem != "ZERO" and (edition == "cad" or drawing.stem != "BLANK")
            if show_cell:
                first, second = ("-4 -4", "60 53") if drawing.stem == "LAYERS" else ("-7 -8", "49 32")
                cell = "ENTITIES" if drawing.stem == "R12" else "TOP"
                commands(lab, "OCELL", cell, "GOFF", "SETWINDOW", first, second)
            else:
                commands(lab, "GOFF", "REDISPLAY")
            picture = screen(lab, output)
            if not editor_ready(picture) or (
                drawing.stem not in {"BLANK", "ZERO"} and not has_geometry(picture)
            ):
                raise ValueError(f"{drawing.stem}/{edition} produced no drawing")
            commands(lab, "EXIT", "@Return")
            emulator.wait(timeout=5)
        finally:
            if emulator.poll() is None:
                emulator.terminate()
                try:
                    emulator.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    emulator.kill()
                    emulator.wait(timeout=3)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lab", type=Path)
    parser.add_argument("display")
    parser.add_argument("edition", choices=("cad", "str"))
    parser.add_argument("names", nargs="*")
    args = parser.parse_args()
    lab = args.lab.resolve()
    (lab / "reopened").mkdir(exist_ok=True)
    os.environ["PC_CAD_DISPLAY"] = args.display
    os.environ["PC_CAD_FIXTURE_CLOCK"] = "1"
    os.environ["PC_CAD_LINE_DELAY"] = "0.28"
    originals = sorted((lab / "guest").glob("*.CAD"))
    originals = [path for path in originals if not re.fullmatch(r"[WXYZQR][0-9]{2}", path.stem)
                 or path.stem == "R12"]
    for index, native in enumerate(originals):
        if args.names and native.stem not in args.names:
            continue
        drawing = native.with_suffix("." + args.edition.upper())
        for attempt in range(3):
            try:
                reopen(lab, args.display, drawing, index, args.edition)
                print(drawing.stem, args.edition, flush=True)
                break
            except (subprocess.SubprocessError, ValueError) as error:
                if attempt == 2:
                    raise
                print(f"retrying {drawing.stem} ({error})", file=sys.stderr, flush=True)

def stop(_signal, _frame):
    raise SystemExit(143)

if __name__ == "__main__":
    signal.signal(signal.SIGTERM, stop)
    main()
