#!/usr/bin/env python3
"""Render the workshop narrator and place lines on the take timeline."""
import argparse
from pathlib import Path
import sys
import wave

import numpy as np

from take import BUILD, REOPEN

BUILD_LENGTH = 306
REOPEN_LENGTH = 34


def synthesize(root, output):
    voice_dir = root / "shared" / "voice"
    sys.path.insert(0, str(voice_dir / "voicelib/python3.14/site-packages"))
    from piper import PiperVoice, SynthesisConfig

    voice = PiperVoice.load(str(voice_dir / "engine" / "narrator.onnx"))
    rate = voice.config.sample_rate
    samples = np.zeros((BUILD_LENGTH + REOPEN_LENGTH) * rate, dtype=np.int16)
    captions = []
    for offset, cues in [(0, BUILD), (BUILD_LENGTH, REOPEN)]:
        for time, text, _ in cues:
            chunks = voice.synthesize(text, syn_config=SynthesisConfig(length_scale=1.10))
            line = np.concatenate([chunk.audio_int16_array for chunk in chunks])
            start = offset + time + .45
            begin = round(start * rate)
            end = begin + len(line)
            if end > len(samples) or np.any(samples[begin:end]):
                raise RuntimeError(f"Conflicting voice placement at {start:.2f}s")
            samples[begin:end] = line
            captions.append((start, end / rate, text))
            print(f"{start:6.2f}–{end / rate:6.2f}  {text}", flush=True)
    with wave.open(str(output), "wb") as wav:
        wav.setparams((1, 2, rate, len(samples), "NONE", "not compressed"))
        wav.writeframes(samples.astype("<i2").tobytes())
    return captions


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workshop", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    synthesize(args.workshop, args.output)
