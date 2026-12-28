#!/usr/bin/env python3
"""Synthesize the captions/voice cues in the workshop narrator's voice."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import os
import subprocess
import sys

root = Path(sys.argv[1])
script = Path(__file__).with_name("script.tsv")
destination = Path(sys.argv[2])
destination.mkdir(parents=True, exist_ok=True)
cores = ",".join(str(cpu) for cpu in sorted(os.sched_getaffinity(0))[:3])
environment = {**os.environ, "OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1"}

def speak(row):
    cue, _, words = row.split("\t", 2)
    words = words.replace("MagnifiCAD", "Magnify Cad")
    subprocess.run(
        ["taskset", "-c", cores, root / "shared/voice/speak",
         destination / f"{cue}.wav", words, "1.06"],
        check=True, env=environment, stdout=subprocess.DEVNULL,
    )

with ThreadPoolExecutor(max_workers=3) as workers:
    list(workers.map(speak, script.read_text().splitlines()))
