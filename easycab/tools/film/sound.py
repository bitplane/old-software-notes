#!/usr/bin/env python3
"""Synthesize the timed narration with the workshop voice."""
import argparse
from pathlib import Path
import subprocess
import wave

from timeline import SHOTS


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('speak', type=Path, help='path to the workshop speak executable')
    args = parser.parse_args()
    directory = Path('voice')
    directory.mkdir(exist_ok=True)
    paragraphs = []
    for name, shot in SHOTS.items():
        for index, (offset, script) in enumerate(shot['lines']):
            wav = directory / f'{name}-{index}.wav'
            if not wav.exists():
                subprocess.run([args.speak.resolve(), wav, script], check=True)
            paragraphs.append((wav, offset))
        with wave.open(str(paragraphs[0][0])) as first:
            sample_rate = first.getframerate()
            samples = bytearray(round(shot['seconds'] * sample_rate) * 2)
        previous_end = 0
        for wav, offset in paragraphs:
            with wave.open(str(wav)) as source:
                assert (source.getnchannels(), source.getsampwidth(), source.getframerate()) == (1, 2, sample_rate)
                narration = source.readframes(source.getnframes())
                start = round(offset * sample_rate) * 2
                end = start + len(narration)
                if start < previous_end or end > len(samples):
                    raise ValueError(f'{wav} ends at {end / (2 * sample_rate):.2f}s and overlaps another cue or the cut')
                samples[start:end] = narration
                previous_end = end
        with wave.open(str(directory / f'{name}.wav'), 'wb') as output:
            output.setparams((1, 2, sample_rate, 0, 'NONE', 'not compressed'))
            output.writeframes(samples)
        paragraphs.clear()


if __name__ == '__main__':
    main()
