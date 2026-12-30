#!/usr/bin/env python3
"""Render the timed narration with the workshop narrator and assemble a WAV."""
import csv
import subprocess
import sys
import wave
from pathlib import Path

film = Path(__file__).resolve().parents[1]
shop = film.parents[3]
work = Path(sys.argv[1]).resolve()
work.mkdir(parents=True, exist_ok=True)

with (film / "plan/script.tsv").open() as script:
    cues = [(float(start), words) for start, words in csv.reader(script, delimiter="\t")]

with wave.open(str(work / "narration.wav"), "wb") as out:
    out.setparams((1, 2, 22050, 0, "NONE", "not compressed"))
    for index, (start, words) in enumerate(cues):
        clip = work / f"line-{index:02d}.wav"
        subprocess.run([shop / "shared/voice/speak", clip, words], check=True)
        with wave.open(str(clip), "rb") as line:
            assert (line.getnchannels(), line.getsampwidth(), line.getframerate()) == (1, 2, 22050)
            pause = round(start * line.getframerate()) - out.tell()
            if pause < 0:
                raise ValueError(f"Line at {start} seconds overlaps the preceding line")
            out.writeframes(b"\0\0" * pause)
            out.writeframes(line.readframes(line.getnframes()))
