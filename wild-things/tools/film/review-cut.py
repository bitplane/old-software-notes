#!/usr/bin/env python3
"""Sample the final film at cue-specific moments for the production check."""
import json
import subprocess
from pathlib import Path

from shots import SHOTS

HERE = Path(__file__).resolve().parent
checks = HERE / "film-check"
checks.mkdir(exist_ok=True)
timeline = json.loads((HERE / "timeline.json").read_text())
offsets = {
    "02-intro": 5.0, "05-length": 4.7, "06-width": 7.2,
    "08-height": 4.9, "09-width": 4.6, "10-bellows": 8.4,
    "12-print": 4.2, "13-portrait": 4.7, "14-seams": 9.9,
    "15-landscape": 8.4, "16-one-sheet": 6.1, "17-pocket-confirm": 5.1,
    "19-twelve": 3.1, "20-rotate": 6.2, "21-move-body": 3.0,
    "22-move-strip": 3.1, "23-grid": 6.35, "24-nine": 4.2,
    "25-style-tab": 6.4, "26-style-detail": 7.1, "27-style-print": 3.9,
}
cursor = 0
for name, *_ in SHOTS:
    frames = timeline[name]["frames"]
    offset = offsets.get(name, frames / 60)
    when = cursor / 30 + offset
    subprocess.run([
        "ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y",
        "-ss", f"{when:.5f}", "-i", str(HERE / "wild-things.mp4"), "-frames:v", "1",
        "-vf", "scale=960:540", str(checks / f"{name}.png"),
    ], check=True)
    print(f"{when:6.2f}  {name}")
    cursor += frames
print(f"{cursor / 30:.2f} seconds")
