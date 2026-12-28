#!/usr/bin/env python3
"""Generate one narration file per cue with the workshop voice."""
import argparse
from pathlib import Path
import subprocess
import wave

HERE = Path(__file__).resolve().parent

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("speaker", type=Path, help="workshop shared/voice/speak")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    for line in (HERE / "script.txt").read_text().splitlines():
        cue, words = line.split("|", 1)
        path = args.output / f"{cue}.wav"
        subprocess.run([str(args.speaker.resolve()), str(path), words],
                       check=True, stdout=subprocess.DEVNULL)
        with wave.open(str(path)) as part:
            print(f"{cue}\t{part.getnframes() / part.getframerate():.3f}", flush=True)
