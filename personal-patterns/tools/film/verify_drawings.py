#!/usr/bin/env python3
"""Save companion bodice drawings and verify the measurement record on reload."""
import argparse
import os
from pathlib import Path
from time import sleep

from PIL import Image

from record import click, key, snapshot, type_text

def picture(output, name, bounds):
    destination = output / name
    snapshot(destination)
    with Image.open(destination) as screen:
        crop = screen.crop(bounds)
    crop.save(destination)

def startup():
    click(514, 458)
    sleep(.35)
    click(513, 413)

def save_bodices(output):
    for side, radio, node in (
        ("F", (560, 458), (614, 335)),
        ("B", (560, 481), (523, 423)),
    ):
        click(*radio)
        picture(output, f"preview-{side}.png", (251, 164, 771, 609))
        click(664, 427)
        sleep(.25)
        click(464, 440)
        sleep(.25)
        click(306, 293)
        click(*node)
        click(306, 246)
        click(*node)
        click(306, 570)
        sleep(.25)
        click(417, 414)
        sleep(.25)
        type_text(f"BODICE-{side}.ptn")
        click(656, 421)
        sleep(.35)

def close_app():
    click(543, 563)
    sleep(.3)
    click(730, 200)
    sleep(.4)
    click(514, 453)

def reopen(output):
    startup()
    click(391, 400)
    sleep(.4)
    type_text("CLAY.mes")
    key("Return")
    sleep(.4)
    click(611, 431)
    sleep(.3)
    picture(output, "measurements-reopened.png", (280, 188, 743, 585))
    click(602, 448)
    click(350, 278)
    sleep(.35)
    click(514, 406)
    click(421, 351)
    click(560, 503)
    picture(output, "sleeve-regenerated.png", (251, 164, 771, 609))
    close_app()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("bodices", "reopen"))
    parser.add_argument("display")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    os.environ["DISPLAY"] = args.display
    args.output.mkdir(parents=True, exist_ok=True)
    if args.mode == "bodices":
        save_bodices(args.output)
        close_app()
    else:
        reopen(args.output)

if __name__ == "__main__":
    main()
