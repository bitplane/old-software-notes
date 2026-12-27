#!/usr/bin/env python3
"""Save the film drawing through UltraDesign and the companion Amiga utilities."""
import argparse
from pathlib import Path
import subprocess
import time

from draw import Amiga

STEM = "metering-slide"


def stable_file(path, timeout=55):
    stop = time.monotonic() + timeout
    while time.monotonic() < stop:
        if path.is_file():
            stat = path.stat()
            time.sleep(0.5)
            if stat.st_size and path.stat().st_mtime_ns == stat.st_mtime_ns:
                print(f"{path.name}: {stat.st_size} bytes", flush=True)
                return
        time.sleep(0.3)
    raise RuntimeError(f"No completed file {path.name}")


def pixel(guest, point):
    x, y = point
    crop = f"1x1+{guest.x0+x}+{guest.y0+y}"
    return subprocess.check_output(["import", "-window", "root", "-crop", crop,
                                    "-depth", "8", "rgb:-"])


def wait_color(guest, point, expected, present=True):
    stop = time.monotonic() + 8
    while time.monotonic() < stop:
        if (pixel(guest, point) == bytes(expected)) == present:
            return
        time.sleep(0.22)
    raise RuntimeError(f"Unexpected screen near {point}")


def entry(guest, point, text, count=0):
    guest.click(*point)
    if count:
        guest.x("key", "--repeat", count, "--delay", 55, "BackSpace")
    guest.type(text, delay=90)
    guest.key("Return")


def open_standard(guest, row=301):
    guest.wait_requester()
    time.sleep(0.85)
    guest.click(290, row)
    guest.click(332, 479)
    guest.wait_requester(False)
    time.sleep(4)


def save_standard(guest, name):
    guest.wait_requester()
    time.sleep(0.85)
    entry(guest, (640, 458), name, count=22)
    guest.click(332, 479)
    guest.wait_requester(False)


def library_menu(guest, option):
    guest.move(665, 25)
    guest.x("mousedown", 3)
    time.sleep(0.3)
    guest.move(664, 91, 0.45)
    time.sleep(0.55)
    guest.move(709, 91, 0.35)
    guest.move(709, option, 0.25)
    time.sleep(1.0)
    guest.x("mouseup", 3)
    time.sleep(0.5)


def make_assembly(guest):
    guest.move(160, 232)
    guest.key("g")
    time.sleep(1.0)
    guest.click(313, 356)  # Add a child group under the drawing root.
    guest.wait_requester()
    entry(guest, (400, 458), "Metering_Slide")
    guest.click(331, 479)
    guest.wait_requester(False)
    guest.click(554, 388)  # Assembly flag.
    guest.click(362, 435)
    guest.move(141, 219)
    guest.key("b")
    guest.click(138, 215)
    guest.click(838, 454)
    guest.key("ctrl+g")  # Clip Buffer -> Set Attrib -> Clip=Cur Group.
    time.sleep(1.0)
    guest.key("ctrl+e")


def native(guest, folder, pictures):
    guest.move(260, 360)
    guest.key("f")
    guest.menu(99, 87, 38)
    open_standard(guest)
    guest.move(76, 84)
    time.sleep(3.0)
    guest.screenshot(pictures / f"{STEM}.uvw.png")

    make_assembly(guest)
    library_menu(guest, 103)
    save_standard(guest, STEM)
    stable_file(folder / f"{STEM}.ulb")
    library_menu(guest, 91)
    open_standard(guest)
    guest.move(76, 84)
    time.sleep(7.0)
    guest.screenshot(pictures / f"{STEM}.ulb.png")


def converter(guest, folder, pictures):
    guest.menu(88, 195, 38)
    open_standard(guest)
    guest.menu(203, 295, 52)
    save_standard(guest, STEM)
    stable_file(folder / f"{STEM}.dxf")
    guest.menu(203, 295, 66)
    save_standard(guest, STEM)
    stable_file(folder / f"{STEM}.pic", timeout=90)
    guest.menu(88, 195, 52)
    open_standard(guest)
    guest.move(62, 25)
    guest.screenshot(pictures / f"{STEM}.dxf.png")


DRIVERS = {"eps": 273, "ps": 353, "hpgl": 300, "dmpl": 246, "dxy": 380}


def paste_requester(guest, present=True):
    wait_color(guest, (800, 78), (204, 204, 204), present)
    time.sleep(0.7)


def paste_driver(guest, ext):
    guest.menu(90, 126, 140)
    paste_requester(guest)
    guest.click(280, DRIVERS[ext])
    guest.click(332, 469)
    paste_requester(guest, False)


def paste_view(guest):
    guest.click(590, 485)
    paste_requester(guest)
    guest.click(280, 220)
    guest.click(332, 469)
    paste_requester(guest, False)


def plot_file(guest, folder, ext):
    entry(guest, (501, 462), f"Test:{STEM}.{ext}", count=27)
    time.sleep(1.4)
    guest.menu(350, 364, 87)
    return folder / f"{STEM}.{ext}"


def finish_pen_plot(guest, path):
    stop = time.monotonic() + 70
    while time.monotonic() < stop:
        if pixel(guest, (467, 54)) == b"\xff\xff\xff":
            guest.click(118, 159)
            time.sleep(1.1)
        elif path.is_file() and path.stat().st_size > 1000:
            data = path.read_bytes().rstrip()
            terminator = b"PU0,0;" if path.suffix == ".hpgl" else b"H"
            if data.endswith(terminator):
                print(f"{path.name}: {len(data)} bytes plus line ending", flush=True)
                return
        time.sleep(.35)
    raise RuntimeError(f"Pen plot did not finish for {path.name}")


def pasteup(guest, folder, formats, keep_view=False):
    for index, ext in enumerate(formats):
        paste_driver(guest, ext)
        if not index and not keep_view:
            paste_view(guest)
        path = plot_file(guest, folder, ext)
        if ext in {"hpgl", "dmpl", "dxy"}:
            finish_pen_plot(guest, path)
        else:
            stable_file(path)
        time.sleep(2.0)

    if formats != ["eps"]:
        return

    guest.menu(214, 240, 87)
    paste_requester(guest)
    entry(guest, (620, 429), STEM, count=27)
    guest.click(332, 469)
    paste_requester(guest, False)
    stable_file(folder / f"{STEM}.upu")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("program", choices=("native", "convert", "pasteup"))
    p.add_argument("display")
    p.add_argument("drawer", type=Path)
    p.add_argument("pictures", type=Path)
    p.add_argument("--plots", nargs="+", default=["eps"], choices=DRIVERS)
    p.add_argument("--keep-view", action="store_true")
    args = p.parse_args()
    args.pictures.mkdir(parents=True, exist_ok=True)
    guest = Amiga(args.display)
    if args.program == "native":
        native(guest, args.drawer, args.pictures)
    elif args.program == "convert":
        converter(guest, args.drawer, args.pictures)
    else:
        pasteup(guest, args.drawer, args.plots, args.keep_view)


if __name__ == "__main__":
    main()
