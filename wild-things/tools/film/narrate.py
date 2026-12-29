#!/usr/bin/env python3
"""Read the shot script and synthesize each cue using the workshop voice."""
import sys
import wave
from pathlib import Path

from piper import PiperVoice, SynthesisConfig

script, model, destination = map(Path, sys.argv[1:])
destination.mkdir(parents=True, exist_ok=True)
voice = PiperVoice.load(str(model))
for paragraph in script.read_text().strip().split("\n\n"):
    name, text = paragraph.split("\n", 1)
    with wave.open(str(destination / f"{name}.wav"), "wb") as output:
        voice.synthesize_wav(" ".join(text.split()), output,
                             syn_config=SynthesisConfig(length_scale=1.05))
    with wave.open(str(destination / f"{name}.wav"), "rb") as output:
        print(name, round(output.getnframes() / output.getframerate(), 2), flush=True)
