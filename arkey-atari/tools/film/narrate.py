#!/usr/bin/env python3
"""Generate a separate WAV for each timed passage using the workshop voice."""
import argparse
import csv
from pathlib import Path
import subprocess
import wave

FILM = Path(__file__).resolve().parents[1]
SHOP = FILM.parents[3]

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("destination", type=Path)
args = parser.parse_args()
args.destination.mkdir(parents=True, exist_ok=True)

with (FILM / "plan/script.tsv").open() as script:
    for row in csv.DictReader(script, delimiter="\t"):
        output = args.destination / (row["scene"] + ".wav")
        subprocess.run([SHOP / "shared/voice/speak", output, row["narration"]], check=True)
        with wave.open(str(output)) as audio:
            length = audio.getnframes() / audio.getframerate()
        if length + 0.75 > float(row["seconds"]):
            print(f"{row['scene']}: needs {length + 0.75:.2f}s, planned {row['seconds']}s", flush=True)
