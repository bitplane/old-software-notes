#!/usr/bin/env python3
"""Render each spoken cue with the workshop narrator and measure it."""
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import subprocess
import sys
import wave

FILM = Path(__file__).resolve().parents[1]
SHOP = FILM.parents[3]
WORK = Path(sys.argv[1]).resolve()
VOICE = WORK / "voice"


def render(row):
    name, words = row.split("\t")
    wav = VOICE / f"{name}.wav"
    subprocess.run(
        [str(SHOP / "shared/voice/speak"), str(wav), words, "1.04"],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True,
    )
    with wave.open(str(wav)) as sound:
        return name, sound.getnframes() / sound.getframerate()


VOICE.mkdir(parents=True, exist_ok=True)
with ThreadPoolExecutor(max_workers=4) as pool:
    durations = dict(pool.map(render, (FILM / "plan/script.tsv").read_text().splitlines()))
(WORK / "durations.json").write_text(json.dumps(durations, indent=2) + "\n")
