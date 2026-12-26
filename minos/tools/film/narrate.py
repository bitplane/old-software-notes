#!/usr/bin/env python3
"""Render the film script, one line per WAV."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('script', type=Path)
parser.add_argument('speak', type=Path)
parser.add_argument('voice', type=Path)
args = parser.parse_args()
args.voice.mkdir(parents=True, exist_ok=True)
rows = [line.split('|') for line in args.script.read_text().splitlines() if line and not line.startswith('#')]


def synthesize(row):
    _, name, narration, _ = row
    narration = narration.replace('IGES', 'eye-jess')
    subprocess.run([str(args.speak), str(args.voice / f'{name}.wav'), narration, '1.27'], check=True)


with ThreadPoolExecutor(max_workers=3) as pool:
    list(pool.map(synthesize, rows))
