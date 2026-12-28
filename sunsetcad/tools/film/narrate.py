#!/usr/bin/env python3
"""Render the timed script in the workshop voice, one file per cue."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import sys

work, workshop = map(Path, sys.argv[1:])
voice = work / "voice"
voice.mkdir(exist_ok=True)
source = Path(__file__).with_name("script.tsv")
cues = [line.split("\t", 1) for line in source.read_text().splitlines()]


def speak(cue):
    name, words = cue
    result = subprocess.run([workshop / "shared/voice/speak", voice / f"{name}.wav", words, "1.06"],
                            check=True, text=True, capture_output=True)
    return f"{name}\t{result.stdout.split('s ', 1)[0]}"


with ThreadPoolExecutor(max_workers=4) as workers:
    for result in workers.map(speak, cues):
        print(result)
