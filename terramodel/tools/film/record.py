#!/usr/bin/env python3
"""Record the scripted performance in Terramodel from inside tools/box."""
import json
from pathlib import Path
import subprocess
import sys
import time

from drive import DISPLAY, WORK, action

FILM = Path(__file__).resolve().parent.parent
CUES = FILM / 'plan/cues.json'


def record(beat, output_dir):
    name = beat['name']
    seconds = beat['seconds']
    print(f'{name} ({seconds} s)', flush=True)
    capture = subprocess.Popen([
        'ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-f', 'x11grab',
        '-framerate', '30', '-video_size', '1024x768', '-draw_mouse', '1',
        '-i', DISPLAY, '-t', str(seconds + 1), '-c:v', 'libx264', '-threads', '2',
        '-preset', 'ultrafast', '-crf', '14', '-pix_fmt', 'yuv420p',
        str(output_dir / f'{name}.mp4'),
    ], stdin=subprocess.DEVNULL)
    start = time.monotonic()
    try:
        for at, instruction in beat['actions']:
            time.sleep(max(0, start + at - time.monotonic()))
            action(instruction)
        if time.monotonic() > start + seconds:
            raise RuntimeError(f'{name} overran its recording window')
        if capture.wait() != 0:
            raise RuntimeError(f'Capture failed for {name}')
    finally:
        if capture.poll() is None:
            capture.terminate()
            capture.wait()


if __name__ == '__main__':
    out = WORK / 'takes'
    out.mkdir(exist_ok=True)
    selected = set(sys.argv[1:])
    beats = json.loads(CUES.read_text())
    if selected - {beat['name'] for beat in beats}:
        raise SystemExit('An unknown cue name was supplied')
    for beat in beats:
        if not selected or beat['name'] in selected:
            record(beat, out)
