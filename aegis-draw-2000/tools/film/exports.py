#!/usr/bin/env python3
"""Export the recorded drawing through DRAW 2000's own Save As commands."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import time

from record import Draw


PLOTTERS = {
    "HPGL": "HP 7475A",
    "apple": "Apple Plotter size A",
    "epson": "Epson HI80",
    "dmp": "HI DMP 52 MP",
    "sp1200": "Enter Computer SP1200",
    "pixy": "Mannesmann PIXY 3",
    "cam3": "Roland CAM3",
    "dxy": r"Roland DXY 800\101",
}


def ui_shot(name):
    subprocess.run(["tools/ui", "shot", name], check=True)


def wait_file(path):
    for _ in range(30):
        if path.is_file() and path.stat().st_size:
            time.sleep(0.35)
            return
        time.sleep(0.35)
    ui_shot("export-error")
    raise RuntimeError(f"DRAW 2000 did not write {path}")


def save_as(ui, item):
    ui.menu(94, 78, child=(220, item))
    time.sleep(0.3)


def enter_file(ui, name):
    ui.field(500, 177, name)
    ui.click(322, 234)


def plot(ui, profile, suffix):
    ui.menu(94, 119)
    if "\\" in profile:
        head, tail = profile.split("\\")
        ui.click(500, 177)
        ui.keys("ctrl+x", "@" + head, "backslash", "@" + tail)
    else:
        ui.field(500, 177, profile)
    ui.click(322, 234)
    time.sleep(0.75)
    save_as(ui, 132)
    ui.click(341, 120)
    time.sleep(0.65)
    filename = f"SAPLID.{suffix}"
    enter_file(ui, filename)
    wait_file(Path("guest") / filename)


def session_outputs(ui, suffixes):
    for suffix in suffixes:
        print(f"Plot: {PLOTTERS[suffix]}", flush=True)
        plot(ui, PLOTTERS[suffix], suffix)
    if suffixes != ["HPGL"]:
        ui.menu(94, 119)
        enter_file(ui, "HP 7475A")
        time.sleep(0.65)
    for item, name, output in [(105, "SAPLID", "SAPLID.hpic"),
                               (118, "SAPPALETTE", "SAPPALETTE.hcol"),
                               (158, "SAPVIEW.settings", "SAPVIEW.settings")]:
        save_as(ui, item)
        enter_file(ui, name)
        wait_file(Path("guest") / output)


def part_outputs(ui):
    ui.layer(294)
    ui.menu(350, 131, 357)
    ui.click(327, 86)
    ui.click(326, 200)
    time.sleep(1.2)
    ui.menu(181, 119)
    ui.click(113, 50)
    ui.move(542, 455, 0.85)
    ui.keys("542,455,1,1")
    ui.click(200, 98)
    ui.text("LID")
    ui.keys("Return")
    time.sleep(0.85)
    save_as(ui, 91)
    ui.click(296, 91)
    ui.click(324, 199)
    time.sleep(0.65)
    ui.field(635, 89, "Data:Parts")
    ui.keys("Return")
    time.sleep(0.8)
    enter_file(ui, "LID.part")
    wait_file(Path("guest/Parts/LID.part"))
    save_as(ui, 145)
    enter_file(ui, "LID.LST")
    wait_file(Path("guest/LID.LST"))


def collect(output, suffixes):
    output.mkdir(parents=True, exist_ok=True)
    for relative in ["Drawings/SAPLID", "Parts/LID.part", "LID.LST", "SAPLID.hpic",
                     "SAPPALETTE.hcol", "SAPVIEW.settings", *[f"SAPLID.{suffix}" for suffix in suffixes]]:
        source = Path("guest") / relative
        destination = output / source.name
        if destination.exists():
            raise ValueError(f"Output already exists: {destination}")
        shutil.copyfile(source, destination)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("clean", "part", "collect"))
    parser.add_argument("output", type=Path, help="Destination for the collect stage")
    parser.add_argument("--hpgl-only", action="store_true", help="Use just the film plan's plotter profile")
    args = parser.parse_args()
    suffixes = ["HPGL"] if args.hpgl_only else list(PLOTTERS)
    if args.stage == "collect":
        collect(args.output, suffixes)
        return
    if not os.environ.get("DRAW_DISPLAY"):
        parser.error("Set DRAW_DISPLAY, DISPLAY and XAUTHORITY for the private emulator")
    ui = Draw()
    if args.stage == "clean":
        session_outputs(ui, suffixes)
    else:
        part_outputs(ui)


if __name__ == "__main__":
    main()
