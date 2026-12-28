#!/usr/bin/env python3
"""Capture short, verified Design 3D scenes on the private display."""
import argparse
import os
from pathlib import Path
import signal
import subprocess
from time import monotonic, sleep

import take as d3d


def duplicate():
    d3d.load_menu()
    d3d.requester("First-ramp")
    d3d.shot("duplicate-loaded")


def duplicate_confirm():
    sleep(2)
    d3d.click(464, 544)
    sleep(1)
    d3d.shot("duplicate-confirmed")


def inspect():
    d3d.click(1124, 563)
    d3d.info(401, 586)
    d3d.shot("duplicate-info")


def place():
    d3d.number(649, "10")
    sleep(1.5)
    d3d.shot("position-entered")
    d3d.click(1054, 755)
    d3d.shot("ramp-space")


def spacing():
    d3d.info(399,787)
    d3d.shot("ramp-checked")
    sleep(3.5)
    d3d.click(1054,755)
    d3d.ui.move(412,724)


def bay():
    d3d.click(157,365)
    d3d.load_menu()
    d3d.requester("Bay")
    d3d.shot("bay")
    d3d.ui.move(251,330)

def bay_view():
    d3d.ui.move(253,302)
    sleep(3.5)
    d3d.ui.move(405,724)
    d3d.shot("bay-gap")


def save():
    d3d.save_menu()
    d3d.requester("Loading-ramps")
    d3d.shot("saved")


def angles():
    d3d.ui.menu(354,249)
    d3d.angle(241,"35")
    sleep(1.3)
    d3d.angle(342,"-14")
    d3d.shot("angles")


def enlarge():
    d3d.click(1015,571)
    sleep(1.3)
    d3d.click(653,870)
    sleep(1.3)
    d3d.click(367,904)
    sleep(.8)
    d3d.click(367,904)
    d3d.shot("wire")


def solid():
    d3d.click(1124,638)
    sleep(2.2)
    d3d.shot("solid")
    d3d.ui.move(373,516)
    sleep(2)
    d3d.ui.move(708,557)


SCENES = {
    "duplicate": (duplicate, 14), "duplicate-confirm": (duplicate_confirm, 8),
    "inspect": (inspect, 12),
    "place": (place, 13), "spacing": (spacing, 11),
    "bay": (bay, 20), "bay-view": (bay_view, 11), "save": (save, 15), "angles": (angles, 13),
    "enlarge": (enlarge, 13), "solid": (solid, 16),
}

def record(name, action, duration, folder):
    name = folder / name
    with name.with_suffix(".log").open("w") as log:
        capture = subprocess.Popen([
            "ffmpeg", "-hide_banner", "-loglevel", "warning", "-nostdin", "-y",
            "-f", "x11grab", "-draw_mouse", "0", "-framerate", "30",
            "-video_size", "1018x814", "-i", os.environ["DISPLAY"] + ".0+131,105",
            "-an", "-c:v", "libx264rgb", "-threads", "2", "-preset", "ultrafast",
            "-crf", "0", str(name.with_suffix(".mkv")),
        ], stdout=log, stderr=log)
        start = monotonic()
        try:
            sleep(1)
            action()
            print(f"{name.stem} action completed at {monotonic()-start:.2f}s", flush=True)
            sleep(max(1, start + duration + 1.4 - monotonic()))
        finally:
            capture.send_signal(signal.SIGINT)
            capture.wait()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("scenes", nargs="+", choices=SCENES)
    args = parser.parse_args()
    args.directory.mkdir(parents=True, exist_ok=True)
    os.environ["D3D_STILLS"] = str(args.directory / "stills")
    for scene in args.scenes:
        action, duration = SCENES[scene]
        record(scene, action, duration, args.directory)
