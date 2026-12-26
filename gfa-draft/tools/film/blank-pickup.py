#!/usr/bin/env python3
"""Record the cursor checking the datum on a fresh blank image."""

from pathlib import Path
import subprocess
import sys
import time

from atari import DISPLAY, align, click, key, move, picked, shot
from perform import editor, open_file, park, reopen

take = Path(sys.argv[1])
# Open START.000 from the same numbered-image selector used in the film.
if "--startup" in sys.argv:
    picked()
else:
    open_file(59)
    reopen()
    click(252, 198)
key("Return")
editor()
align()
park()
time.sleep(1.0)

with (take / "blank-capture.log").open("w") as errors:
    capture = subprocess.Popen([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "warning", "-probesize", "1048576",
        "-f", "x11grab", "-framerate", "30", "-video_size", "640x400", "-draw_mouse", "0",
        "-i", DISPLAY, "-an", "-c:v", "libx264", "-preset", "ultrafast", "-threads", "2",
        "-crf", "10", "-pix_fmt", "yuv444p", "-flush_packets", "1", take / "blank.mkv",
    ], stdin=subprocess.PIPE, stderr=errors, text=True)
    origin = time.monotonic()
    try:
        for when, xy in ((3.6, (151, 354)), (18.7, (243, 354)), (21.0, (151, 354))):
            time.sleep(max(0, origin + when - time.monotonic()))
            move(*xy)
            shot(take / "stills" / f"blank-pickup-{when:g}.png")
        time.sleep(max(0, origin + 26.0 - time.monotonic()))
    finally:
        capture.communicate("q\n", timeout=10)
    if capture.returncode:
        raise RuntimeError(f"Screen capture exited with code {capture.returncode}")
