#!/usr/bin/env python3
"""Render each spoken beat with the workshop voice."""
import argparse
import csv
import os
from pathlib import Path
import subprocess
import wave

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("workshop", type=Path)
parser.add_argument("output", type=Path)
parser.add_argument("--length-scale", default="1.10")
args = parser.parse_args()
args.output.mkdir(parents=True, exist_ok=True)
script = Path(__file__).with_name("script.tsv")
env = dict(os.environ, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1")
with script.open(newline="") as file:
    for beat in csv.DictReader(file, delimiter="\t"):
        path = args.output / (beat["id"] + ".wav")
        line = beat["narration"].replace("P D CADD", "Pee dee cad")
        line = line.replace("HANDHOLD", "handhold").replace("POTBOARD", "pot board")
        subprocess.run([args.workshop / "shared/voice/speak", path, line, args.length_scale],
                       env=env, check=True, stdout=subprocess.DEVNULL)
        with wave.open(str(path)) as sound:
            print(beat["id"], round(sound.getnframes() / sound.getframerate(), 2), flush=True)
