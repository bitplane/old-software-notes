#!/usr/bin/env python3
"""Reopen the filmed ECW, export the three supported formats and obtain readbacks."""
import argparse
from pathlib import Path
import shutil
import subprocess
import tempfile
import time

from drive import Guest, HERE

SOURCE = HERE / "C/EC450"


def ready(path, trailer=None, timeout=15):
    deadline = time.monotonic() + timeout
    previous = None
    while time.monotonic() < deadline:
        if path.is_file():
            size = path.stat().st_size
            if size and size == previous:
                if trailer is None:
                    return
                with path.open("rb") as file:
                    file.seek(max(0, size - 256))
                    if trailer in file.read():
                        return
            previous = size
        time.sleep(.5)
    raise RuntimeError(f"Waiting for complete output from EasyCAD: {path.name}")


def export(destination):
    destination.mkdir(parents=True, exist_ok=True)
    native = SOURCE / "GASKET.ECW"
    if not native.read_bytes().startswith(b"ECWin 4.50"):
        raise RuntimeError("Expected the filmed EasyCAD 4.50 drawing")
    for extension in ("DXF", "WMF", "PS"):
        if (SOURCE / f"GASKET.{extension}").exists():
            raise RuntimeError("Use a guest folder with no previous gasket exports")

    guest = Guest()
    guest.grab()
    guest.key("alt+space")
    guest.key("x")
    guest.entry("OPEN", "GASKET.ECW")
    time.sleep(.8)
    guest.move(565, 427)
    guest.frame().save(destination / "ecw.png")

    print("DXF export", flush=True)
    guest.entry("DXFOUT")
    time.sleep(.65)
    guest.entry("GASKET.DXF")
    ready(SOURCE / "GASKET.DXF", b"EOF")

    print("Windows Metafile export", flush=True)
    guest.entry("SAVEAS")
    time.sleep(.45)
    guest.click(221, 272)
    guest.click(116, 301)
    guest.key("Return")
    time.sleep(.6)
    guest.key("Return")
    ready(SOURCE / "GASKET.WMF")

    print("Apple LaserWriter print to PostScript", flush=True)
    guest.entry("PRINT")
    time.sleep(.75)
    guest.click(202, 352)
    guest.click(414, 150)
    time.sleep(1)
    guest.entry(r"C:\EC450\GASKET.PS")
    ready(SOURCE / "GASKET.PS", b"%%EOF", timeout=110)
    time.sleep(1)

    print("DXF readback", flush=True)
    shutil.copyfile(SOURCE / "GASKET.DXF", SOURCE / "CHECK.DXF")
    guest.entry("NEW")
    time.sleep(.65)
    dxf_readback(guest, destination)


    for extension in ("ECW", "DXF", "WMF", "PS"):
        name = f"GASKET.{extension}"
        shutil.copyfile(SOURCE / name, destination / name)
    subprocess.run([
        "magick", "-background", "#181818", "-density", "144",
        destination / "GASKET.WMF", "-alpha", "remove", "-depth", "8",
        destination / "wmf.png",
    ], check=True)
    with tempfile.TemporaryDirectory(prefix="easycad-print-") as tmp:
        # Ghostscript's system sandbox can restrict its inputs to /tmp.
        path = Path(tmp)
        shutil.copyfile(destination / "GASKET.PS", path / "gasket.ps")
        subprocess.run([
            "gs", "-q", "-dSAFER", "-dBATCH", "-dNOPAUSE", "-sDEVICE=pnggray",
            "-r110", "-sOutputFile=gasket.png", "gasket.ps",
        ], cwd=path, check=True)
        shutil.copyfile(path / "gasket.png", destination / "ps.png")


def dxf_readback(guest, destination):
    guest.entry("DXFIN")
    time.sleep(.85)
    guest.entry("CHECK.DXF")
    time.sleep(1)
    guest.entry("ZWIN", "-2.25,-2", "10.25,8.3")
    guest.move(567, 427)
    frame = guest.frame()
    cyan = frame.crop((140, 115, 490, 380)).getcolors(1000)
    if not cyan or sum(count for count, rgb in cyan if rgb == (0, 255, 255)) < 500:
        raise RuntimeError("DXF readback did not show the expected cyan boundaries")
    frame.save(destination / "dxf.png")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--dxf-only", action="store_true",
                        help="read back the prepared CHECK.DXF in a fresh guest")
    args = parser.parse_args()
    if args.dxf_only:
        guest = Guest()
        guest.grab()
        guest.key("alt+space")
        guest.key("x")
        dxf_readback(guest, args.destination.resolve())
    else:
        export(args.destination.resolve())
