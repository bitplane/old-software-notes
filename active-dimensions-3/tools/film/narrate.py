#!/usr/bin/env python3
"""Synthesize the film script in the workshop voice."""
import re
import subprocess
import sys
from pathlib import Path

film = Path(__file__).resolve().parents[1]
shop = film.parents[3]
out = Path(sys.argv[1]).resolve()
out.mkdir(parents=True, exist_ok=True)
script = (film / "plan/script.txt").read_text()
for cue, words in re.findall(r"^\[(\w+)\]\n([^\n]+)", script, re.M):
    subprocess.run(
        [shop / "shared/voice/speak", out / f"{cue}.wav", words, "1.07"],
        check=True,
    )
