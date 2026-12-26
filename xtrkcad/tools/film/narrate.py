#!/usr/bin/env python3
"""Synthesize each spoken cue with the workshop narrator."""
import argparse
from pathlib import Path
import subprocess


def cues():
    for line in Path(__file__).with_name('script.txt').read_text().splitlines():
        if line and not line.startswith('#'):
            name, framing, hold, words = line.split('|', 3)
            yield name, framing, float(hold), words


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('speak', type=Path)
    parser.add_argument('audio', type=Path)
    args = parser.parse_args()
    args.audio.mkdir(parents=True, exist_ok=True)
    for name, _, _, words in cues():
        print(name, flush=True)
        subprocess.run([str(args.speak.resolve()), str(args.audio / f'{name}.wav'),
                        words, '1.12'], check=True, timeout=30)


if __name__ == '__main__':
    main()
