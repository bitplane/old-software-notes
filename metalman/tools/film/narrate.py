#!/usr/bin/env python3
"""Read the spoken lines with the workshop voice, one file per beat."""
import os
from pathlib import Path
import subprocess
import wave

from record import load_script

repo = Path(os.environ.get('MM_REPO', Path.cwd().parent / 'oldcad-data'))
audio = Path('audio')
audio.mkdir(exist_ok=True)
for beat, length, _, line in load_script():
    output = audio / f'{beat}.wav'
    subprocess.run([str(repo / 'shared/voice/speak'), str(output), line, '1.04'], check=True,
                   stdout=subprocess.DEVNULL)
    with wave.open(str(output)) as wav:
        seconds = wav.getnframes() / wav.getframerate()
    print(f'{beat}\t{seconds:.2f}\t{length:.2f}', flush=True)
