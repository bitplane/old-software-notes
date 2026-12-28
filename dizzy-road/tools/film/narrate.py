#!/usr/bin/env python3
"""Render the cue sheet with the workshop narrator and assemble a timed WAV."""

import argparse
from pathlib import Path
import subprocess
import wave

from cues import CUES


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workshop", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    rate = 22050
    lead = 0.75
    cursor = 0
    script = []
    with wave.open(str(args.out / "narration.wav"), "wb") as narration:
        narration.setparams((1, 2, rate, 0, "NONE", "not compressed"))
        for cue in CUES:
            script.append(f"{cursor // 60:02}:{cursor % 60:02}  {cue.name.replace('-', ' ').title()}")
            cursor += cue.seconds
            duration = cue.seconds * rate
            speech = b""
            if cue.words:
                script.append(cue.words)
                wav = args.out / (cue.name + ".wav")
                result = subprocess.run(
                    [args.workshop.resolve() / "shared/voice/speak", wav, cue.words, "1.03"],
                    check=True, capture_output=True, text=True,
                )
                print(f"{cue.name}: {result.stdout.strip()}", flush=True)
                with wave.open(str(wav), "rb") as source:
                    if (source.getnchannels(), source.getsampwidth(), source.getframerate()) != (1, 2, rate):
                        raise ValueError(f"Unexpected narration WAV format in {wav}")
                    speech = b"\x00\x00" * round(lead * rate) + source.readframes(source.getnframes())
            padding = duration - len(speech) // 2
            if padding < rate * 0.12:
                raise ValueError(f"Narration in {cue.name} overruns the cut")
            narration.writeframes(speech + b"\x00\x00" * padding)
            script.append("")
    (args.out / "script.txt").write_text("\n".join(script), encoding="utf-8")


if __name__ == "__main__":
    main()
