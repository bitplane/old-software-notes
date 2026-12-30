#!/usr/bin/env python3
"""Render the production script with the workshop narrator."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import argparse
import subprocess
import wave

FILM = Path(__file__).resolve().parent.parent
SPEAK = FILM.parents[3] / "shared/voice/speak"


def render(cue, words, folder):
    output = folder / f"{cue}.wav"
    subprocess.run([str(SPEAK), str(output), words, "1.12"],
                   stdout=subprocess.DEVNULL, check=True)
    with wave.open(str(output)) as clip:
        return cue, clip.getnframes() / clip.getframerate()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    audio = args.output / "voice"
    audio.mkdir(parents=True, exist_ok=True)
    cues = [line.split("\t", 1) for line in (FILM / "plan/script.txt").read_text().splitlines()]
    with ThreadPoolExecutor(max_workers=3) as executor:
        lengths = list(executor.map(lambda cue: render(*cue, audio), cues))
    (args.output / "voice-times.tsv").write_text(
        "".join(f"{cue}\t{length:.4f}\n" for cue, length in lengths))
    print(f"{len(lengths)} cues, {sum(length for _, length in lengths):.2f} seconds of speech")


if __name__ == "__main__":
    main()
