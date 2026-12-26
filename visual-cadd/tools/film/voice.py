"""Render and time the narration beats with the workshop's voice."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import sys
import subprocess
import wave

WORK = Path(__file__).resolve().parent

def beats():
    for line in (WORK / 'script.tsv').read_text().splitlines():
        if line and not line.startswith('#'):
            shot, name, hold, words = line.split('\t')
            yield shot, name, float(hold), words

def wav_path(shot, name):
    return WORK / 'audio' / f'{shot}-{name}.wav'

def length(path):
    with wave.open(str(path)) as source:
        return source.getnframes() / source.getframerate()

def render(speak, beat):
    shot, name, hold, words = beat
    path = wav_path(shot, name)
    if not path.exists():
        result = subprocess.run([str(speak), str(path), words, '1.08'],
                                check=True, capture_output=True, text=True)
        (path.with_suffix('.log')).write_text(result.stdout)
    return shot, name, length(path), hold

if __name__ == '__main__':
    speak = Path(sys.argv[1]).resolve()
    (WORK / 'audio').mkdir(exist_ok=True)
    total = 0
    with ThreadPoolExecutor(max_workers=4) as pool:
        for shot, name, duration, hold in pool.map(lambda beat: render(speak, beat), beats()):
            print(f'{shot} {name:12} {total:6.2f} {duration:5.2f} + {hold:g}', flush=True)
            total += duration + hold
    print(f'Total {total:.2f} seconds')
