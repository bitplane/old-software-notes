#!/usr/bin/env python3
"""Reopen the WinRail film exports to make their review pictures."""

import argparse
import os
import subprocess as sp
from struct import unpack_from
from io import StringIO
from pathlib import Path

from PIL import Image, ImageChops


def convert_metafile(source, scratch, destination):
    output = scratch / source.suffix[1:].lower()
    output.mkdir(parents=True, exist_ok=True)
    environment = os.environ.copy()
    for variable in ("DISPLAY", "WAYLAND_DISPLAY", "WAYLAND_SOCKET"):
        environment.pop(variable, None)
    sp.run([
        "libreoffice", f"-env:UserInstallation={(scratch / 'office').as_uri()}",
        "--headless", "--convert-to", "png:draw_png_Export", "--outdir", output, source,
    ], env=environment, check=True)
    with Image.open(output / (source.stem + ".png")) as imported:
        picture = imported.convert("RGB")
        white = Image.new("RGB", picture.size, "white")
        left, top, right, bottom = ImageChops.difference(picture, white).getbbox()
        picture.crop((max(0, left - 14), max(0, top - 14),
                      min(picture.width, right + 14), min(picture.height, bottom + 14))
                     ).save(destination)


def winrail_pcx_picture(source, destination):
    """Read the one-plane packed 24-bit PCX variant written by WinRail."""
    encoded = source.read_bytes()
    if len(encoded) < 128 or encoded[:4] != b"\x0a\x05\x01\x18" or encoded[65] != 1:
        raise ValueError("Expected WinRail's packed 24-bit PCX")
    left, top, right, bottom = unpack_from("<4H", encoded, 4)
    width, height = right - left + 1, bottom - top + 1
    stride, = unpack_from("<H", encoded, 66)
    if width < 1 or height < 1 or stride < width * 3:
        raise ValueError("Invalid packed PCX dimensions")
    data = bytearray()
    stream = iter(encoded[128:])
    for value in stream:
        if value >= 0xC0:
            count = value & 0x3F
            sample = next(stream, None)
            if not count or sample is None:
                raise ValueError("Invalid PCX run")
            data.extend(bytes([sample]) * count)
        else:
            data.append(value)
    if len(data) != stride * height:
        raise ValueError("Decoded PCX length differs from the header")
    Image.frombytes("RGB", (width, height), bytes(data), "raw", "BGR", stride).save(destination)


def dxf_picture(source, destination):
    import ezdxf
    import matplotlib
    matplotlib.use("Agg")
    from matplotlib import pyplot as plt
    from ezdxf.addons.drawing import Frontend, RenderContext
    from ezdxf.addons.drawing.config import BackgroundPolicy, ColorPolicy, Configuration
    from ezdxf.addons.drawing.matplotlib import MatplotlibBackend

    # WinRail wrote two physical lines into a DXF group 1 value. Load a
    # one-line value in memory and give the continuation its own TEXT entity.
    # Leave the WinRail-written fixture byte for byte as saved.
    raw = source.read_text(encoding="cp1252")
    broken = "46 mm CLEAR\n42 mm TRUCK\n"
    if raw.count(broken) != 1:
        raise ValueError("Expected the WinRail multiline TEXT export")
    document = ezdxf.read(StringIO(raw.replace(broken, "46 mm CLEAR\n")))
    for block in document.blocks:
        for label in block.query("TEXT"):
            if label.dxf.text == "46 mm CLEAR":
                attributes = label.dxfattribs(drop={"handle", "owner", "text"})
                attributes["insert"] -= (0, label.dxf.height * 1.2, 0)
                block.add_text("42 mm TRUCK", dxfattribs=attributes)

    fig = plt.figure(figsize=(12, 4))
    axes = fig.add_axes((0, 0, 1, 1))
    axes.set_axis_off()
    configuration = Configuration(
        background_policy=BackgroundPolicy.WHITE, color_policy=ColorPolicy.BLACK,
    )
    Frontend(RenderContext(document), MatplotlibBackend(axes), config=configuration
             ).draw_layout(document.modelspace(), finalize=True)
    fig.savefig(destination, dpi=135, bbox_inches="tight", pad_inches=0.12)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("drawing", type=Path, help="directory with the OVERPASS exports")
    parser.add_argument("pictures", type=Path)
    parser.add_argument("scratch", type=Path)
    options = parser.parse_args()
    options.pictures.mkdir(parents=True, exist_ok=True)
    scratch = options.scratch.resolve()
    scratch.mkdir(parents=True, exist_ok=True)
    for kind in ("BMP", "PCX", "JPG", "PNG", "WMF", "EMF", "DXF"):
        source = options.drawing.resolve() / f"OVERPASS.{kind}"
        destination = options.pictures / f"OVERPASS-{kind}.png"
        if kind in ("BMP", "JPG", "PNG"):
            with Image.open(source) as picture:
                picture.convert("RGB").save(destination)
        elif kind == "PCX":
            winrail_pcx_picture(source, destination)
        elif kind in ("WMF", "EMF"):
            convert_metafile(source, scratch, destination)
        else:
            dxf_picture(source, destination)


if __name__ == "__main__":
    main()
