#!/usr/bin/env python3
"""Synthesize the timed script using the workshop narrator."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import sys
import wave

speaker = Path(sys.argv[1]).resolve()
output = Path("narration")
output.mkdir(exist_ok=True)
script = [line.split("\t", 1) for line in Path("script.tsv").read_text().splitlines()]


def speak(cue):
    index, (start, line) = cue
    path = output / f"{index:02d}.wav"
    subprocess.run([str(speaker), str(path), line], check=True, stdout=subprocess.DEVNULL)
    with wave.open(str(path)) as wav:
        length = wav.getnframes() / wav.getframerate()
    return float(start), length, line


with ThreadPoolExecutor(max_workers=3) as pool:
    for start, length, line in pool.map(speak, enumerate(script)):
        print(f"{start:6.2f} {start + length:6.2f}  {line}")
