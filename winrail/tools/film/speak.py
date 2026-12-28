#!/usr/bin/env python3
"""Read the cue sheet and time the workshop narrator to the original takes."""

import argparse
import subprocess
import wave
from pathlib import Path

from take import DURATIONS

CUES = Path(__file__).with_name("narration.tsv")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("voice", type=Path, help="shared/voice/speak")
    parser.add_argument("work", type=Path)
    options = parser.parse_args()
    work = options.work.resolve()
    work.mkdir(parents=True, exist_ok=True)

    rate = 22050
    timeline = bytearray(sum(DURATIONS) * rate * 2)
    previous_end = 0
    for index, cue in enumerate(CUES.read_text().splitlines(), 1):
        scene, offset, line = cue.split("\t")
        chapter = int(scene) - 1
        start = round((sum(DURATIONS[:chapter]) + float(offset)) * rate)
        destination = work / f"line-{index:02}.wav"
        if not destination.exists() or destination.stat().st_size <= 44:
            pending = destination.with_suffix(".part.wav")
            result = subprocess.run(
                [options.voice.resolve(), pending, line], check=True,
                capture_output=True, text=True,
            )
            pending.replace(destination)
            print(f"{scene} {offset:>5}  {result.stdout.split('Hz')[0]}Hz  {line}", flush=True)
        with wave.open(str(destination), "rb") as voice:
            assert (voice.getframerate(), voice.getnchannels(), voice.getsampwidth()) == (rate, 1, 2)
            length = voice.getnframes()
            end = start + length
            if previous_end > start or end > sum(DURATIONS[:chapter + 1]) * rate:
                raise ValueError(f"Scene {scene}, cue {index}, duration {length / rate:.2f}s overlaps another cue or scene")
            timeline[start * 2:end * 2] = voice.readframes(length)
            previous_end = end
    with wave.open(str(work / "narration.wav"), "wb") as rendered:
        rendered.setparams((1, 2, rate, 0, "NONE", "not compressed"))
        rendered.writeframes(timeline)


if __name__ == "__main__":
    main()
