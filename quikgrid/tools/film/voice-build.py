#!/usr/bin/env python3
"""Read the time-free narration script and synthesize each cue."""
import csv
from pathlib import Path
import subprocess
import sys

script, voice_dir, speak = map(Path, sys.argv[1:])
voice_dir.mkdir(parents=True, exist_ok=True)
with script.open() as source:
    for number, _, words in csv.reader(source, delimiter="\t"):
        subprocess.run([speak, voice_dir / f"{number}.wav", words, "1.07"], check=True)
