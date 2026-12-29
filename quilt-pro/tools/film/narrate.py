#!/usr/bin/env python3
"""Render the cue sheet using the workshop narrator."""
import csv
import os
from pathlib import Path
import subprocess
import sys

scripts = Path(__file__).resolve().parent
destination = Path(sys.argv[2])
destination.mkdir(parents=True, exist_ok=True)
speak = Path(sys.argv[1]) / "shared/voice/speak"
with (scripts / "script.tsv").open() as cues:
    for cue in csv.DictReader(cues, delimiter="\t"):
        output = destination / (cue["id"] + ".wav")
        if output.exists() and output.stat().st_size > 44:
            continue
        pending = output.with_suffix(".pending.wav")
        print(cue["id"], flush=True)
        subprocess.run([speak, pending, cue["narration"], "1.08"], check=True)
        os.replace(pending, output)
