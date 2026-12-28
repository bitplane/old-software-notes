#!/usr/bin/env python3
"""Record the supplied house narration, one cue per WAV."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import sys

script = Path(__file__).with_name("narration.txt")
speaker = Path(sys.argv[1]).resolve() / "shared/voice/speak"
output = Path(sys.argv[2]).resolve()
output.mkdir(parents=True, exist_ok=True)


def synthesize(line):
    _, cue, sentence = (field.strip() for field in line.split("|", 2))
    subprocess.run([speaker, output / f"{cue}.wav", sentence, "1.17"], check=True)


with ThreadPoolExecutor(max_workers=2) as pool:
    list(pool.map(synthesize, (line for line in script.read_text().splitlines()
                               if line and not line.startswith("#"))))
