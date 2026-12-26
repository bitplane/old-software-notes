#!/usr/bin/env python3
"""Check the recorded drawing data and take pictures after a fresh launch."""
import argparse
from collections import Counter
from math import isclose
from pathlib import Path
import runpy
import time

from PIL import Image

from record import Cad


def check_data(reader_path, pdc):
    reader = runpy.run_path(str(reader_path))
    board = reader["read_dwg"]((pdc / "POTBOARD.DWG").read_bytes())
    block = reader["read_blk"]((pdc / "HANDHOLD.BLK").read_bytes())
    out = (pdc / "SCRIPT/BOARDPTS.DO").read_text().splitlines()
    assert board.unit == "mm"
    assert set(board.circles) == {(x, -y, 38, 1) for x in (68, 192) for y in (62, 198)}
    assert Counter(line[-1] for line in board.lines) == {1: 52, 2: 8, -3: 199}
    assert Counter(line[-1] for line in board.strokes) == {2: 417, -3: 17}
    hatch = [line for line in board.lines if line[-1] == -3 and reader["style"](line[0])[1]]
    assert len(hatch) == 192
    assert len(block.lines) == 44
    x = [part for line in block.lines for part in (line[1], line[3])]
    y = [part for line in block.lines for part in (line[2], line[4])]
    assert all(isclose(value, expected, abs_tol=0.001) for value, expected in
               zip([min(x), max(x), min(y), max(y)], [-8, 88, -28, 0]))
    assert out[0].startswith("OR ")
    origin = list(map(float, out[0][3:].replace("/", " ").split()))
    assert len(origin) == 2 and abs(origin[0]) < 0.001 and abs(origin[1] + 8) < 0.001
    assert [tuple(map(float, row.split())) for row in out[1:]] == [(260, 0), (260, 244), (0, 244)]
    print("DWG, BLK and DO geometry verified")


def reopen(display, pictures):
    pictures.mkdir(exist_ok=True, parents=True)
    cad = Cad(display)
    cad.move(305, 230)
    time.sleep(0.3)

    def enter(command, value, pause=0.3):
        cad.key(command)
        time.sleep(0.33)
        cad.type(value)
        cad.key("Return")
        time.sleep(pause)

    def canvas_colors(name):
        with Image.open(pictures / name) as picture:
            canvas = picture.convert("RGB").crop((1, 16, 639, 408))
            return {color: count for count, color in canvas.getcolors(1000)}

    # Verify the stand-alone block in the blank drawing before loading the DWG.
    cad.key("Escape")
    cad.go(290, 209)
    time.sleep(0.25)
    cad.go(305, 230)
    time.sleep(0.25)
    enter("bl", "HANDHOLD")
    enter("bp", "HANDHOLD")
    cad.pick(320, 245)
    cad.key("Escape")
    time.sleep(0.25)
    cad.key("za")
    time.sleep(0.35)
    cad.move(605, 465)
    cad.shot(pictures / "HANDHOLD.png")
    assert canvas_colors("HANDHOLD.png").get((255, 255, 255), 0) > 500, "Block outline missing"

    # Load the recorded DWG with its saved layer state, then restore the guides.
    for _ in range(3):
        cad.key("Escape")
        cad.go(290, 209)
        time.sleep(0.25)
        cad.go(305, 230)
        time.sleep(0.25)
        enter("dl", "POTBOARD", 0.6)
        cad.key("za")
        time.sleep(0.3)
        cad.key("rg")
        cad.move(607, 468)
        cad.shot(pictures / "POTBOARD.png")
        colors = canvas_colors("POTBOARD.png")
        if colors.get((85, 255, 85), 0) > 20:
            break
    else:
        raise RuntimeError("The reopened drawing does not show its four centre marks")
    assert colors.get((85, 255, 255), 0) == 0, "The saved rim layer should be hidden"
    cad.toggle_rims()
    cad.shot(pictures / "POTRIMS.png")
    assert canvas_colors("POTRIMS.png").get((85, 255, 255), 0) > 20, "Rim guides missing"

    # Read the coordinate list in DOS after the restart.
    cad.key("sh")
    time.sleep(0.7)
    cad.type(r"TYPE SCRIPT\BOARDPTS.DO")
    cad.key("Return")
    time.sleep(0.55)
    cad.shot(pictures / "BOARDPTS.png")
    cad.type("EXIT")
    cad.key("Return")
    time.sleep(0.7)
    cad.go(310, 215)
    cad.go(320, 225)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("display")
    parser.add_argument("reader", type=Path)
    parser.add_argument("pdc", type=Path)
    parser.add_argument("pictures", type=Path)
    args = parser.parse_args()
    check_data(args.reader, args.pdc)
    reopen(args.display, args.pictures)
