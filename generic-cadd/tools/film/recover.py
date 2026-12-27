#!/usr/bin/env python3
"""Recover the cue marks from a completed drawing whose capture stopped at the hold."""
import argparse
import json
from pathlib import Path
import re
import wave

from take import beats, wav


def recover(offset):
    durations = {}
    for line in Path("take.log").read_text().splitlines():
        match = re.fullmatch(r"(\d+)\s+\S+\s+(\d+\.\d+)s", line)
        if match:
            durations[int(match[1])] = float(match[2])
    position = offset
    script = list(beats())
    for beat in script:
        with wave.open(str(wav(beat))) as speech:
            beat["audio"] = speech.getnframes() / speech.getframerate()
        tail = 3 if beat["id"] == len(script) else 1.10
        beat["duration"] = durations.get(beat["id"], beat["audio"] + .24 + tail)
        if beat["cue"] != "opening" and beat["id"] < len(script):
            beat["start"] = position
            position += beat["duration"]
            beat["end"] = position
    Path("take.json").write_text(json.dumps(script, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("first_cue_offset", type=float, help="start of the first live cue in take.mkv")
    args = parser.parse_args()
    recover(args.first_cue_offset)
