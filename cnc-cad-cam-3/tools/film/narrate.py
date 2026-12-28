#!/usr/bin/env python3
"""Render the workshop voice and export the delivered transcript."""

import argparse
from pathlib import Path
import subprocess

from sequence import BEATS, FILM_ORDER


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("workshop", type=Path)
parser.add_argument("work", type=Path)
args = parser.parse_args()
voice = args.work / "voice"
voice.mkdir(parents=True, exist_ok=True)

by_name = {beat.name: beat for beat in BEATS}
with (voice / "speak.log").open("w") as log:
    for name in FILM_ORDER:
        words = by_name[name].words
        subprocess.run(
            [args.workshop / "shared/voice/speak", voice / f"{name}.wav", words, "1.06"],
            stdout=log, stderr=subprocess.STDOUT, check=True,
        )
(args.work / "script.txt").write_text(
    "\n\n".join(by_name[name].words for name in FILM_ORDER) + "\n",
    encoding="utf-8",
)
