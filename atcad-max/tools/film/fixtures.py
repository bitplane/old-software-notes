#!/usr/bin/env python3
"""Drive ATcad Max's own export utilities and capture the reopened fixtures."""
import argparse
import os
from pathlib import Path
from time import sleep

from record import Editor, xdo

EXPORT = """CD Work:ATcadMAX
Echo "cart-wheel.atc" >RAM:dxfout
DXF_Out
Echo "cart-wheel.atc" >RAM:plot
Plotter
Echo "cart-wheel.atc" >RAM:Druck
Printer
"""
IMPORT = """CD Work:ATcadMAX
Assign ATcad: Work:ATcadMAX
DXF_in
HPGL_In
Execute CAD-Start
"""


def menu(ed, x, y, item_x, item_y, select=True):
    ed.move(x, y)
    xdo("mousedown", 3)
    sleep(0.3)
    ed.move(item_x, item_y)
    sleep(0.25)
    if select:
        xdo("mouseup", 3)
        sleep(0.45)


def dxf(ed):
    ed.type("cart-wheel.dxf")
    ed.key("Return")
    sleep(1.4)
    ed.key("Return", "Return")


def plotter(ed, shots):
    menu(ed, 24, 5, 77, 25)
    ed.click(584, 367)
    sleep(0.45)
    ed.file_name("cart-wheel.plt")
    sleep(0.6)
    ed.screenshot(shots / "plotter.png")
    menu(ed, 24, 5, 58, 35)
    ed.click(584, 367)


def printer(ed):
    menu(ed, 165, 51, 195, 100)
    ed.click(643, 392)


def imports(ed):
    for source, dest in (("cart-wheel.dxf", "view-dxf.atc"),
                         ("cart-wheel.plt", "view-hpgl.atc")):
        ed.type(source)
        ed.key("Return")
        sleep(0.30)
        ed.type(dest)
        ed.key("Return")
        sleep(1.4)
        ed.key("Return", "Return")
        sleep(1.4)


def open_drawing(ed, filename, auto_zoom=False):
    ed.tool(10, 22)
    sleep(0.26)
    ed.file_name(filename)
    if auto_zoom:
        ed.tool(150, 22)
    ed.move(1120, 664)
    sleep(0.35)


def verify_drawings(ed, shots):
    ed.click(640, 376)
    ed.tool(1268, 326)
    ed.tool(70, 22)
    ed.point(265, 155)
    sleep(0.26)
    ed.file_name("spoke.ats")
    ed.tool(211, 22)
    ed.move(775, 501)
    ed.screenshot(shots / "spoke.png")
    for file, photo in (("view-dxf.atc", "cart-wheel-dxf.png"),
                        ("view-hpgl.atc", "cart-wheel-hpgl.png")):
        open_drawing(ed, file, auto_zoom=True)
        ed.screenshot(shots / photo)
    open_drawing(ed, "cart-wheel.atc")
    ed.screenshot(shots / "cart-wheel.png")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("guest", type=Path, help="prepared directory containing the private Work volume")
    parser.add_argument("display", type=int, choices=range(930, 940), metavar="DISPLAY_NUMBER")
    parser.add_argument("stage", choices=("export-boot", "import-boot", "dxf", "plotter",
                                         "printer", "import", "verify", "screenshot", "quit"))
    args = parser.parse_args()
    guest = args.guest.resolve()
    if args.stage in ("export-boot", "import-boot"):
        (guest / "work/command").write_text(EXPORT if args.stage == "export-boot" else IMPORT)
        return
    os.environ["DISPLAY"] = f":{args.display}"
    os.environ["XAUTHORITY"] = str(guest / "xauthority")
    ed = Editor(xdo("search", "--onlyvisible", "--name", "^FS-UAE"))
    shots = guest / "shots"
    match args.stage:
        case "dxf": dxf(ed)
        case "plotter": plotter(ed, shots)
        case "printer": printer(ed)
        case "import": imports(ed)
        case "verify": verify_drawings(ed, shots)
        case "screenshot": ed.screenshot(shots / "current.png")
        case "quit": ed.key("F11")


if __name__ == "__main__":
    main()
