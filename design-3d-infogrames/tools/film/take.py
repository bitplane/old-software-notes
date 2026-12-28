#!/usr/bin/env python3
"""Drive the real Amiga mouse and keyboard for the ramp tutorial."""
import argparse
import os
from pathlib import Path
from time import monotonic, sleep

# The low-level pointer driver came from the earlier workshop rehearsal.
import ui


def click(x, y):
    ui.move(x, y)
    ui.xdo("mousedown", 1, "sleep", ".17", "mouseup", 1)
    sleep(.22)


def key(name):
    ui.xdo("keydown", name, "sleep", ".10", "keyup", name)
    sleep(.12)


def field(x, y, value, clear=10, numeric=False):
    ui.move(x, y)
    ui.xdo("mousedown", 1)
    try:
        sleep(.22)
        if clear:
            ui.xdo("key", "--delay", "42", *["BackSpace"] * clear)
            if numeric:
                ui.xdo("key", "--delay", "42", "Delete", "Delete", "Delete")
        ui.xdo("type", "--delay", "115", "--", value)
        sleep(.22)
        key("Return")
    finally:
        ui.xdo("mouseup", 1)
    sleep(.20)


def requester(name, drawer=True, clear=15):
    if drawer:
        field(700, 444, "Work:", clear)
    field(650, 489, name, 20)
    click(464, 544)
    sleep(1.2)


def info(x, y):
    click(997, 119)
    click(x, y)
    sleep(.4)


def number(y, value):
    field(991, y, value, 8, numeric=True)


def angle(y, value):
    field(906, y, value, 8, numeric=True)


def load_menu(y=217):
    ui.menu(216, 217, 373, y)


def save_menu(y=185):
    ui.menu(216, 185, 373, y)


def shot(name):
    if os.environ.get("D3D_STILLS"):
        folder = Path(os.environ["D3D_STILLS"])
        folder.mkdir(parents=True, exist_ok=True)
        ui.ImageGrab.grab(xdisplay=os.environ["DISPLAY"]).save(folder / f"{name}.png")


# Each cue gives the time in its take, the voice line, and mouse actions.
# The short lead between speech and clicks leaves time to read menu choices.
BUILD = [
    (0, "This is Design Three D, version one, for the Amiga, from nineteen eighty-eight.", lambda: ui.move(337, 121)),
    (6, "I've got a sack truck to get up to the loading bay. There's a drain down the middle. I'll put a ramp under each wheel and leave that drain open.", lambda: ui.move(405, 336)),
    (18, "Hold the right mouse button for Preferences, and pick Parameters. Here are the units and the scale.", lambda: ui.menu(354, 249)),
    (26, "Leave the scale at one. Here, each drawing unit stands for one centimeter.", lambda: (click(378, 249), sleep(1.2), click(1015, 571))),
    (33, "I've got a wedge blank to start from. Under Project, choose Load, then Object.", load_menu),
    (42, "Work is the disk with my drawings. I'll open Ramp Blank from there.", lambda: (requester("Ramp-blank"), shot("01-blank"))),
    (54, "Here's the front view, where you can see the slope. Here is the top view, where you can see the width. We'll use the lower right for perspective.", lambda: (ui.move(412, 325), sleep(3.1), ui.move(410, 628), sleep(3.4), ui.move(855, 697))),
    (70, "Now size that wedge. Click the object tool, pick Info, and touch an edge in the top view.", lambda: (click(1124, 563), sleep(1.5), info(401, 586), shot("02-info"))),
    (80, "Position is at the top. X runs along the ramp. Y goes across the bay. I'll put the high end at zero in Z. The floor is twenty below that.", lambda: (ui.move(968, 616), sleep(2.7), ui.move(970, 649), sleep(2.1), number(682, "0"))),
    (94, "The sizes go in the three boxes below. Eighty centimeters of run in X, twenty across in Y, and twenty of rise in Z.", lambda: (number(714, "80"), sleep(1.2), number(746, "20"), sleep(1.2), number(778, "20"), shot("03-entered"))),
    (108, "Click OK to apply it. Then open Info again to check what took.", lambda: (click(1054, 755), sleep(.8), info(401, 667), shot("04-sized"))),
    (117, "Eighty, twenty, twenty. The high end is at zero. That's the first ramp.", lambda: (ui.move(972, 713), sleep(1.3), ui.move(972, 746), sleep(1.3), ui.move(972, 778))),
    (126, "I've saved the sized wedge as an Object. To get another one, load First Ramp from the Work disk. It lands right over the first one.", lambda: (load_menu(), requester("First-ramp"))),
    (150, "Choose the object tool and Info, then pick the top outline. X is minus forty, so the two heels already line up.", lambda: (click(1124, 563), info(401, 586), shot("07-placement-info"))),
    (162, "I'll put this ramp at Y ten and click OK. The old one ends at minus twenty, so there's thirty centimeters between them.", lambda: (number(649, "10"), shot("08-entered-copy"), sleep(2.0), click(1054, 755), shot("09-spacing"))),
    (178, "I can check that in Info. The center lines are fifty apart. That puts one ramp under each wheel.", lambda: (info(399, 787), shot("10-spacing-info"), sleep(3.8), click(1054, 755), ui.move(411, 724))),
    (190, "Now bring in the bay edge. Click D R S to get back to the usual menus. Under Load Object, open the file called Bay.", lambda: (click(157, 365), sleep(2.7), load_menu())),
    (205, "The blue piece runs across both ramps.", lambda: (requester("Bay"), shot("09-bay"))),
    (216, "From the front, the heels meet the lip at one height. From above, you can see the opening all the way back to the bay.", lambda: (ui.move(251, 328), sleep(4.4), ui.move(405, 724))),
    (229, "I'll save the pieces together. Under Project, choose Save As, then Object. Call it Loading Ramps, so I can come back and change it.", lambda: (save_menu(), requester("Loading-ramps"), shot("10-saved"))),
    (253, "Back in Parameters, give X a turn of thirty-five degrees. Leave Y at zero, and set Z to minus fourteen.", lambda: (ui.menu(354, 249), angle(241, "35"), sleep(1.7), angle(342, "-14"), shot("11-angles"))),
    (269, "Confirm and click the little square in the perspective pane to make it bigger. Two clicks on the right X arrow center the wire view.", lambda: (click(1015, 571), sleep(1.8), click(653, 870), click(367, 904), sleep(1.15), click(367, 904), shot("12-wire"))),
    (290, "Now click the cube for Solid Model. There's the blue bay lip, and a ramp coming down on either side of the drain.", lambda: (click(1124, 638), sleep(2.3), shot("13-solid"), ui.move(373, 516), sleep(2), ui.move(708, 557))),
]

REOPEN = [
    (0, "I'll open the saved Object in a clean editor and check the layout once more.", load_menu),
    (9, "Loading Ramps, from the Work disk.", lambda: (requester("Loading-ramps"), shot("14-reopened"))),
    (20, "Both high ends meet the same edge. There's room down the middle. That's the layout I needed.", lambda: (ui.move(247, 340), sleep(3.3), ui.move(400, 723))),
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("take", choices=["build", "reopen"])
    parser.add_argument("--rehearse", action="store_true")
    parser.add_argument("--start-cue", type=int, default=0)
    parser.add_argument("--stop-before", type=int, default=1000)
    args = parser.parse_args()
    timeline = BUILD if args.take == "build" else REOPEN
    start = monotonic()
    for time, words, action in timeline:
        if time < args.start_cue or time >= args.stop_before:
            continue
        if not args.rehearse:
            sleep(max(0, start + time - args.start_cue - monotonic()))
        print(f"{monotonic()-start:6.2f}  {time:3}  {words}", flush=True)
        action()
        print(f"{monotonic()-start:6.2f}       ready", flush=True)


if __name__ == "__main__":
    main()
