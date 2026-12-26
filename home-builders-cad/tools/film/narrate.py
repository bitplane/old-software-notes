#!/usr/bin/env python3
"""Render the film's narration with the workshop narrator."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import subprocess

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("repository", type=Path)
parser.add_argument("output", type=Path)
parser.add_argument("--script", type=Path, default=Path(__file__).resolve().parents[1] / "narration.txt")
args = parser.parse_args()
args.output.mkdir(parents=True, exist_ok=True)


def render(row):
    _, cue, words, _ = row.split("|")
    subprocess.run(
        [args.repository / "shared/voice/speak", args.output / f"{cue}.wav", words, "1.08"],
        check=True,
        env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
    )


with ThreadPoolExecutor(2) as pool:
    list(pool.map(render, args.script.read_text().splitlines()[1:]))
