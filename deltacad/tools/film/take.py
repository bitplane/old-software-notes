#!/usr/bin/env python3
"""Drive DeltaCad's actual controls on a private display during the filmed take."""

import argparse
import os
from pathlib import Path
import re
import subprocess
import time


def xdo(*args):
    subprocess.run(["xdotool", *map(str, args)], check=True)


def unmap_input_cover():
    tree = subprocess.check_output(["xwininfo", "-root", "-tree"], text=True)
    for window in re.findall(r"^\s*(0x[\da-f]+).*1120x630\+0\+0", tree, re.M):
        details = subprocess.check_output(["xwininfo", "-id", window], text=True)
        if "Class: InputOnly" in details and "Map State: IsViewable" in details:
            xdo("windowunmap", window)


def move(x, y):
    here = subprocess.check_output(["xdotool", "getmouselocation", "--shell"], text=True)
    x0, y0 = [int(line.split("=")[1]) for line in here.splitlines()[:2]]
    commands = []
    for step in range(1, 11):
        fraction = step / 10
        fraction = fraction * fraction * (3 - 2 * fraction)
        commands.extend(["mousemove", round(x0 + (x - x0) * fraction),
                         round(y0 + (y - y0) * fraction), "sleep", ".023"])
    xdo(*commands)


def click(x, y):
    move(x, y)
    unmap_input_cover()
    xdo("click", 1)
    time.sleep(.16)


def key(*keys):
    xdo("key", "--clearmodifiers", *keys)
    time.sleep(.14)


def type_text(value):
    xdo("type", "--clearmodifiers", "--delay", 68, "--", value)


def enter(value=""):
    if value:
        type_text(value)
        time.sleep(.28)
    key("Return")


def menu(x, item_x, item_y):
    click(x, 32)
    time.sleep(.48)
    click(item_x, item_y)


def require_window(title):
    windows = subprocess.check_output(["wmctrl", "-l"], text=True)
    if title not in windows:
        raise RuntimeError(f"DeltaCad did not open {title!r}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    parser.add_argument("display", type=int)
    args = parser.parse_args()
    work = args.work.resolve()
    if args.display < 2:
        parser.error("use a private hidden display")
    os.environ.update(DISPLAY=f":{args.display}", XAUTHORITY=str(work / "Xauthority"))
    unmap_input_cover()
    move(36, 93)
    capture = subprocess.Popen([
        "ffmpeg", "-hide_banner", "-loglevel", "warning", "-nostdin", "-n",
        "-f", "x11grab", "-draw_mouse", "1", "-framerate", "30",
        "-video_size", "1120x630", "-i", f":{args.display}.0",
        "-an", "-c:v", "libx264", "-threads", "4", "-preset", "veryfast",
        "-crf", "12", "-pix_fmt", "yuv444p", str(work / "take.mkv"),
    ])
    start = time.monotonic() - 18.0
    def at(second, action, *action_args):
        time.sleep(max(0, start + second - time.monotonic()))
        if capture.poll() is not None:
            raise RuntimeError("screen capture stopped")
        print(f"{time.monotonic() - start:6.2f}  {action.__name__} {action_args}", flush=True)
        action(*action_args)

    try:
        # New sheet, then the wide working view.
        at(20.3, click, 33, 32)
        at(21.5, click, 54, 53)
        at(22.1, require_window, "Create New File from template")
        at(25.2, click, 419, 78)
        at(26.0, require_window, "DeltaCad - [Sheet2]")
        at(29.1, menu, 136, 146, 121)
        at(34.2, enter, "-1.15,-3.25")
        at(41.5, enter, "15.3,7")

        # Use Continued for the upper and lower chains.
        at(48.4, click, 212, 75)
        at(50.0, click, 467, 53)
        at(51.0, click, 428, 106)
        at(53.0, click, 83, 53)
        at(62.0, enter, "3/16,1/4")
        at(69.0, enter, "2.8125,0.75")
        at(72.8, enter, "6,0")
        at(77.5, enter, "2.8125,-0.75")
        at(81.0, enter)
        at(86.0, enter, "3/16,-1/4")
        at(91.2, enter, "2.8125,-0.75")
        at(96.2, enter, "6,0")
        at(99.0, enter, "2.8125,0.75")
        at(101.5, enter)

        # Round both tips with three typed points apiece.
        at(104.7, click, 258, 75)
        at(106.1, click, 504, 53)
        at(107.0, click, 465, 105)
        at(108.5, click, 202, 53)
        at(114.8, enter, "3/16,-1/4")
        at(118.4, enter, "-3/16,1/4")
        at(121.2, enter, "3/16,1/4")
        at(125.8, enter, "11.8125,0.25")
        at(129.0, enter, "3/16,-1/4")
        at(131.4, enter, "-3/16,-1/4")
        at(133.5, move, 962, 345)

        # Lay out the opening, inspect the wood left and change Y.
        at(136.1, click, 229, 53)
        at(140.2, enter, "6,0")
        at(144.1, enter)
        at(148.7, enter, "2.5")
        at(153.2, enter, "3/4")
        at(159.7, move, 516, 340)
        at(164.0, menu, 136, 146, 121)
        at(168.8, enter, "2.9,-1.35")
        at(172.3, enter, "6.2,2.7")
        at(176.7, move, 545, 217)
        at(179.7, move, 545, 447)
        at(185.9, click, 82, 75)
        at(187.1, click, 54, 53)
        at(189.4, move, 550, 232)
        at(194.0, click, 550, 232)
        at(194.8, require_window, "Edit Circle")
        at(197.7, click, 286, 289)
        at(201.0, key, "Home", "shift+End")
        at(201.6, type_text, "0.625")
        at(206.0, click, 320, 104)
        at(208.8, move, 549, 223)
        at(212.1, move, 549, 440)

        # Use the close view for the width, then draw the three full-view dimensions.
        at(215.9, click, 424, 75)
        at(217.0, click, 347, 53)
        at(218.0, click, 328, 264)
        at(218.8, click, 551, 53)
        at(219.6, require_window, "Dimension Text")
        at(220.0, click, 284, 185)
        at(220.8, click, 167, 216)
        at(221.7, click, 202, 226)
        at(222.5, click, 163, 296)
        at(224.1, click, 344, 143)
        at(227.2, click, 129, 53)
        at(231.1, enter, "6,-0.625")
        at(234.3, enter, "0,1.25")
        at(237.7, enter, "0.85,-0.625")
        at(240.8, move, 780, 355)
        at(250.1, menu, 136, 158, 155)
        at(255.0, click, 101, 53)
        at(256.5, enter, "3.5,0")
        at(259.1, enter, "5,0")
        at(262.3, enter, "-2.5,1.85")
        at(265.1, enter, "0,0")
        at(267.5, enter, "12,0")
        at(271.0, enter, "-6,-1.85")
        at(275.3, click, 129, 53)
        at(276.7, enter, "9,-1")
        at(278.9, enter, "0,2")
        at(281.4, enter, "4.15,-1")
        at(283.3, move, 1062, 352)

        # Title and shop note.
        at(284.7, click, 364, 75)
        at(285.4, click, 289, 53)
        at(286.1, click, 243, 89)
        at(286.9, click, 354, 53)
        at(287.5, move, 367, 200)
        at(287.9, xdo, "click", "--repeat", 5, "--delay", 100, 1)
        at(288.6, click, 324, 184)
        at(289.3, enter, "0,3")
        at(290.2, enter, "BOAT SHUTTLE")
        at(291.6, click, 289, 53)
        at(292.3, click, 244, 72)
        at(293.0, click, 354, 53)
        at(293.7, click, 322, 74)
        at(294.4, enter, "0,2.6")
        at(295.4, enter, "TOP VIEW - INCHES")
        at(298.2, enter, "0,-2.6")
        at(299.4, enter, "3/8 IN. OF WOOD EACH SIDE AT CENTER")

        # The native drawing retains its initial view when reopened.
        at(305.0, menu, 180, 240, 69)
        at(309.0, click, 287, 255)
        at(312.0, click, 387, 127)
        at(315.0, menu, 33, 54, 146)
        at(319.0, type_text, "SHUTTLE.DC")
        at(322.0, click, 412, 102)
        at(326.8, menu, 33, 50, 104)
        at(329.1, menu, 16, 46, 70)
        at(331.0, type_text, "SHUTTLE.DC")
        at(333.0, click, 412, 102)
        at(334.0, require_window, "DeltaCad - [SHUTTLE.DC]")
        at(334.2, move, 1057, 509)

        # Record the opening insert from the drawing just reopened.
        at(349.0, move, 1067, 538)
        at(351.0, move, 70, 355)
        at(354.0, move, 960, 355)
        at(357.0, move, 610, 344)
        at(361.1, move, 1057, 509)
        at(368.0, time.sleep, .4)
    finally:
        if capture.poll() is None:
            capture.send_signal(2)
        capture.wait(timeout=20)


if __name__ == "__main__":
    main()
