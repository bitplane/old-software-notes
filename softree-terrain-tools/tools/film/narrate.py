#!/usr/bin/env python3
"""Render the cue sheet with the workshop narrator."""
import argparse
import json
import os
from pathlib import Path
import sys
import wave

from record import NARRATION


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("voice", type=Path, help="workshop shared/voice directory")
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    os.environ.setdefault("OMP_NUM_THREADS", "2")
    sys.path.insert(0, str(args.voice / "voicelib" / f"python{sys.version_info.major}.{sys.version_info.minor}" / "site-packages"))
    from piper import PiperVoice, SynthesisConfig

    voice = PiperVoice.load(str(args.voice / "engine" / "narrator.onnx"))
    args.out.mkdir(parents=True, exist_ok=True)
    durations = {}
    for cue, (text, allowance) in NARRATION.items():
        file = args.out / f"{cue}.wav"
        with wave.open(str(file), "wb") as output:
            voice.synthesize_wav(
                text, output, syn_config=SynthesisConfig(length_scale=1.08, noise_scale=0.5)
            )
        with wave.open(str(file)) as output:
            duration = output.getnframes() / output.getframerate()
        durations[cue] = duration
        print(f"{cue:16} {duration:4.2f} s / {allowance:4.2f} s", flush=True)
    (args.out / "durations.json").write_text(json.dumps(durations, indent=2) + "\n")


if __name__ == "__main__":
    main()
