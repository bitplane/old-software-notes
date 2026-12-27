#!/usr/bin/env python3
"""Export and reopen the filmed drawing in MTcad."""
import argparse
from pathlib import Path
import shutil
import subprocess

import take

DRAWINGS = take.DRIVE / "d"
PLOT = take.DRIVE / "mtcw32/bootwash.plw"

def must_exist(path):
    if not path.is_file() or path.stat().st_size == 0:
        take.screenshot("export-failure")
        raise RuntimeError(f"MTcad did not create {path.name}")

def dxf():
    take.submenu(1, 8, 215, 2)
    table = take.find_dialog("変換表")
    if table and "DXFOUT" not in table[0]:
        take.key("Return")
    take.filename("DXFOUT", r"c:\d\bootwash.dxf")
    must_exist(DRAWINGS / "bootwash.dxf")

def plot():
    take.snap(1)
    take.submenu(1, 6, 215, 1)
    take.at((0, 0))
    take.at((5940, 4200))
    take.screenshot("plot-dialog")
    take.dialog("ﾌﾟﾛｯﾀ")
    take.key("Return")
    must_exist(PLOT)

def part():
    take.snap(1)
    take.submenu(1, 4, 192, 5)
    register_part()

def register_part():
    take.filename("登録", r"c:\d\bootwash.par")
    for point in ((0, 250), (5050, 4250), (525, 625)):
        take.at(point)
    must_exist(DRAWINGS / "bootwash.par")

def snapshot(name):
    take.key("Escape", "Delete", "Home")
    take.move((1024, 98))
    take.screenshot(name)

def reopen_dxf():
    take.new()
    take.submenu(1, 8, 215, 1)
    table = take.find_dialog("変換表")
    if table and "DXFIN" not in table[0]:
        take.key("Return")
    take.filename("DXFIN", r"c:\d\bootwash.dxf")
    snapshot("dxf")

def reopen_part():
    take.new()
    take.snap(1)
    take.submenu(1, 4, 192, 2)
    take.filename("部品", r"c:\d\bootwash.par")
    preview = take.find_dialog("部品")
    if preview:
        take.key("Return")
    take.at((525, 625))
    take.menu(3, 1)
    snapshot("par")

def all_exports(output):
    must_exist(DRAWINGS / "bootwash.dra")
    take.open_native("bootwash.dra")
    snapshot("bootwash")
    dxf()
    plot()
    part()
    reopen_part()
    reopen_dxf()
    collect(output)

def collect(output):
    output.mkdir(parents=True, exist_ok=True)
    for suffix in ("dra", "dxf", "par"):
        shutil.copyfile(DRAWINGS / f"bootwash.{suffix}", output / f"bootwash.{suffix}")
    shutil.copyfile(PLOT, output / PLOT.name)
    for label in ("bootwash", "dxf", "par", "film-trough-clash", "film-trough-moved"):
        shutil.copyfile(take.SHOTS / f"{label}.png", output / f"{label}.png")
    renderer = Path(__file__).with_name("render-plot.py")
    subprocess.run(["python3", str(renderer), str(output / PLOT.name),
                    str(output / "plot-preview.png")], check=True)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    arguments = parser.parse_args()
    all_exports(arguments.output)
