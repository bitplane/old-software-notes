#!/usr/bin/env python3
"""Read each cue with the workshop narrator and print its duration."""
import argparse
from pathlib import Path
import subprocess
import wave

SCRIPTS = Path(__file__).resolve().parent


def script():
    for row in (SCRIPTS / "script.txt").read_text().splitlines():
        if row and not row.startswith("#"):
            chapter, cue, words, hold = row.split("|")
            yield chapter, cue, words, float(hold)


def duration(path):
    with wave.open(str(path)) as clip:
        return clip.getnframes() / clip.getframerate()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    parser.add_argument("--speak", type=Path, required=True)
    args = parser.parse_args()
    audio = args.work / "audio"
    audio.mkdir(parents=True, exist_ok=True)
    for _, cue, words, _ in script():
        path = audio / f"{cue}.wav"
        # Spoken brand spelling is part of the script.
        subprocess.run([str(args.speak.resolve()), str(path), words, "1.34"],
                       check=True, stdout=subprocess.DEVNULL)
        print(cue, f"{duration(path):.2f}", flush=True)


if __name__ == "__main__":
    main()
