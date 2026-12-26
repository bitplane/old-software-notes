#!/usr/bin/env python3
"""Move the hidden X pointer along a short, eased path."""
import math
import subprocess
import sys

x, y = map(int, sys.argv[1:3])
duration = float(sys.argv[3]) if len(sys.argv) == 4 else 0.32
start_x, start_y, *_ = map(
    int, subprocess.check_output(["xdotool", "getmouselocation", "--shell"], text=True)
    .replace("=", " ").split()[1::2]
)
steps = max(1, round(duration * 40))
events = ["xdotool"]
for step in range(1, steps + 1):
    position = (1 - math.cos(math.pi * step / steps)) / 2
    events += ["mousemove", str(round(start_x + (x - start_x) * position)),
               str(round(start_y + (y - start_y) * position)), "sleep", str(duration / steps)]
subprocess.run(events, check=True)
