#!/usr/bin/env python3
"""Make the two Caprice32 key scripts and, for the final take, the voice clips."""
import argparse
import json
from pathlib import Path
import subprocess
import wave

from cues import BOOT, DRAW, REOPEN

TOOLS = Path(__file__).resolve().parent
SHOP = TOOLS.parents[4]


def make_take(folder, cues, narrator):
    folder.mkdir(parents=True, exist_ok=True)
    steps = list(BOOT)
    durations = {}
    for cue in cues:
        seconds = 0.0
        if narrator:
            audio = folder / 'voice' / f'{cue.name}.wav'
            audio.parent.mkdir(exist_ok=True)
            spoken_text = audio.with_suffix('.txt')
            if (not audio.exists() or not spoken_text.exists()
                    or spoken_text.read_text() != cue.words):
                subprocess.run([narrator, str(audio), cue.words], check=True)
                spoken_text.write_text(cue.words)
            with wave.open(str(audio)) as wav:
                seconds = wav.getnframes() / wav.getframerate()
        steps.extend([f'M {cue.name}', *cue.keys, f'A {seconds + .1:.3f}',
                      f'W {cue.rest}', f'S cue-{cue.name}'])
        durations[cue.name] = seconds
    if folder.name == 'draw':
        steps.append('W 7')
        steps.append('M after-save')
    (folder / 'steps.txt').write_text('\n'.join(steps) + '\n')
    (folder / 'durations.json').write_text(json.dumps(durations, indent=2) + '\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('work', type=Path)
    parser.add_argument('--rehearse', action='store_true')
    args = parser.parse_args()
    narrator = None if args.rehearse else SHOP / 'shared' / 'voice' / 'speak'
    for name, cues in [('draw', DRAW), ('reopen', REOPEN)]:
        make_take(args.work / name, cues, narrator)
    transcript = '\n\n'.join(cue.words for cue in DRAW + REOPEN)
    (args.work / 'script.txt').write_text(transcript + '\n')


if __name__ == '__main__':
    main()
