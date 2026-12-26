#!/usr/bin/env python3
"""Export the open vane from mCAD and place its saved strap part for a picture."""
import argparse
import os
from pathlib import Path
import subprocess
import time

from PIL import ImageGrab

from actions import Screen, cues


def screenshot(path):
    subprocess.run(["import", "-window", "root", "-crop", "752x452+136+98", str(path)], check=True)


def wait_for(path):
    for _ in range(50):
        if path.is_file() and path.stat().st_size:
            time.sleep(.25)
            return
        time.sleep(.1)
    raise RuntimeError(f"mCAD did not write {path.name}")


def export(work, page):
    menu = cues(page)
    for command, suffix in (("plot", ".plt"), ("one-pen", ".pltF")):
        print(command, flush=True)
        menu[command]()
        wait_for(work / "output" / ("VANE" + suffix))

    time.sleep(1.0)
    # Back out one zoom step to leave clear margins in the printer raster.
    print("print", flush=True)
    page.menu("Options", 132)
    page.left((507, 318), (507, 318))
    menu["print"]()
    wait_for(work / "output" / "VANE.prn")
    page.menu("Options", 149)
    save_part(work, page)


def pair_selected():
    # Confirm the lower circle is pink. The pen stays at the upper circle.
    frame = ImageGrab.grab(bbox=(192, 300, 222, 326), xdisplay=os.environ["DISPLAY"])
    pink = sum(r > 225 and 90 < g < 185 and b > 185 and b > g + 25
               for r, g, b in frame.convert("RGB").get_flattened_data())
    return pink > 8


def save_part(work, page):
    # Remove the overlapping outline from the in-memory view before Part Save As.
    # The native VANE.cad and device streams have already been written.
    print("isolate the strap group", flush=True)
    page.menu("Edit", 124)
    page.left((626, 228), (626, 228))
    print("save part", flush=True)
    hole = (207, 263)
    page.menu("Part", 141)
    page.left(hole)
    for _ in range(3):
        time.sleep(.3)
        if pair_selected():
            break
        page.button(3)
    else:
        raise RuntimeError("The first pair did not highlight together")
    page.left(hole)
    page.enter_file("strap-holes")
    part = work / "system" / "Part" / "strap-holes"
    wait_for(part)
    if part.read_bytes().count(b"*C 4") != 2 or b"*>" not in part.read_bytes():
        raise RuntimeError("The saved part did not contain a pair of grouped pen-4 strokes")

    # Clear the whole drawing, then insert the part in an empty view.
    print("reopen part", flush=True)
    page.menu("Project", 124)
    time.sleep(.5)
    page.left((192, 160))
    page.menu("Part", 124)
    page.enter_file("strap-holes")
    page.left((468, 255))
    # Fit the two-circle part and leave the pointer below the captured canvas.
    page.menu("Options", 149)
    page.move(855, 288)
    screenshot(work / "strap-holes.png")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    parser.add_argument("--display", type=int, required=True)
    parser.add_argument("--part-only", action="store_true")
    args = parser.parse_args()
    if args.display < 10:
        parser.error("Use an assigned hidden display")
    os.environ["DISPLAY"] = f":{args.display}"
    page = Screen(.43)
    page.check_window()
    work = args.work.resolve()
    if args.part_only:
        save_part(work, page)
    else:
        export(work, page)


if __name__ == "__main__":
    main()
