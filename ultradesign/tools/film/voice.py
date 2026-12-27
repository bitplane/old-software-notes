#!/usr/bin/env python3
"""Generate and assemble the workshop narrator's dry takes locally."""
from pathlib import Path
import argparse
import subprocess
import wave

COLD_LENGTH = 16
MAIN_LENGTH = 321
VOICE_CUES = Path(__file__).with_name("narration.tsv")


def cues():
    for line in VOICE_CUES.read_text().splitlines():
        if line and not line.startswith("#"):
            part, at, narration = line.split("\t", 2)
            yield (float(at) + (COLD_LENGTH if part == "T" else 0), narration)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("speak", type=Path)
    p.add_argument("work", type=Path)
    args = p.parse_args()
    args.work.mkdir(parents=True, exist_ok=True)
    rate = 22050
    reel = bytearray((COLD_LENGTH + MAIN_LENGTH) * rate * 2)
    previous_end = 0
    for index, (at, narration) in enumerate(cues(), 1):
        path = args.work / f"line-{index:02d}.wav"
        subprocess.run([str(args.speak.resolve()), str(path), narration],
                       check=True, capture_output=True, text=True)
        with wave.open(str(path), "rb") as f:
            if (f.getframerate(), f.getnchannels(), f.getsampwidth()) != (rate, 1, 2):
                raise ValueError(f"Unexpected PCM format in {path}")
            samples = f.readframes(f.getnframes())
        start = round(at * rate) * 2
        if start < previous_end:
            raise ValueError(f"Voice overlap at {at:.2f} for {narration!r}, "
                             f"preceding cue ends at {previous_end / (rate * 2):.2f}")
        previous_end = start + len(samples)
        if previous_end > len(reel):
            raise ValueError(f"Voice extends beyond film at {at:.2f}")
        reel[start:previous_end] = samples
        print(f"{at:6.2f}  {len(samples) / (rate * 2):4.2f}  {narration}", flush=True)
    with wave.open(str(args.work / "narration.wav"), "wb") as f:
        f.setparams((1, 2, rate, 0, "NONE", "not compressed"))
        f.writeframes(reel)


if __name__ == "__main__":
    main()
