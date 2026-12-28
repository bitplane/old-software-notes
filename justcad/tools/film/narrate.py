#!/usr/bin/env python3
"""Render the timing script with the workshop narrator."""

import argparse
from pathlib import Path
import subprocess

from timing import beats


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    parser.add_argument("takes", type=Path)
    args = parser.parse_args()
    voice = args.takes / "voice"
    voice.mkdir(parents=True, exist_ok=True)
    for index, beat in enumerate(beats()):
        output = voice / f"{index:02}.wav"
        subprocess.run(
            [args.repo / "shared/voice/speak", output, beat.line, "1.05"],
            check=True,
        )


if __name__ == "__main__":
    main()
