#!/usr/bin/env python3
"""Drive the live program on the job's hidden X11 display and capture it."""
import argparse
from dataclasses import dataclass, field
import math
import os
from pathlib import Path
import select
import signal
import subprocess as sp
import sys
import time


@dataclass
class Scene:
    name: str
    length: float
    crop: str
    events: list = field(default_factory=list)


def read_timeline(path):
    scenes = []
    for line in path.read_text().splitlines():
        if not line or line.startswith('#'):
            continue
        if line.startswith('@ '):
            name, length, crop = line[2:].split()
            scenes.append(Scene(name, float(length), crop))
            continue
        seconds, action = line.split(maxsplit=1)
        scenes[-1].events.append((float(seconds), action))
    for scene in scenes:
        times = [seconds for seconds, _ in scene.events]
        if times != sorted(times) or any(t < 0 or t >= scene.length for t in times):
            raise ValueError(f'Invalid event time in {scene.name}')
    return scenes


def xdo(*args):
    return sp.check_output(['xdotool', *map(str, args)], text=True)


def glide(x, y):
    location = xdo('getmouselocation').split()
    start_x, start_y = [int(part.split(':')[1]) for part in location[:2]]
    dx, dy = x - start_x, y - start_y
    steps = max(3, min(23, round(math.hypot(dx, dy) / 24)))
    for step in range(1, steps + 1):
        t = step / steps
        t = t * t * (3 - 2 * t)
        xdo('mousemove', round(start_x + dx * t), round(start_y + dy * t))
        time.sleep(0.024)


def execute(action, stills):
    op, _, data = action.partition(' ')
    args = data.split()
    if op in ('m', 'c', 'md'):
        glide(*map(int, args))
        if op == 'c':
            xdo('click', 1)
        elif op == 'md':
            xdo('mousedown', 1)
    elif op == 'jc':
        xdo('mousemove', *args, 'click', 1)
    elif op == 'rep':
        x, y, count = map(int, args)
        glide(x, y)
        xdo('click', '--repeat', count, '--delay', 120, 1)
    elif op == 'mu':
        xdo('mouseup', 1)
    elif op == 'k':
        xdo('key', '--clearmodifiers', '--delay', 125, *args)
    elif op == 't':
        xdo('type', '--clearmodifiers', '--delay', 115, '--', data)
    elif op == 'still':
        if stills:
            stills.mkdir(exist_ok=True, parents=True)
            sp.run(['import', '-window', 'root', stills / f'{data}.png'], check=True)
    elif op != 'say':
        raise ValueError(f'Unknown action {op}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('timeline', type=Path)
    parser.add_argument('--scenes', nargs='+')
    parser.add_argument('--through', help='Stop after this scene')
    parser.add_argument('--rate', type=float, default=1)
    parser.add_argument('--capture', type=Path)
    parser.add_argument('--stills', type=Path)
    args = parser.parse_args()
    display = os.environ.get('DISPLAY', '')
    if not display.startswith(':') or not display[1:].isdigit() or not 1540 <= int(display[1:]) <= 1549:
        parser.error('Use a job display from :1540 to :1549.')
    if args.capture and args.rate != 1:
        parser.error('Capture requires real-time replay.')
    scenes = read_timeline(args.timeline)
    if args.scenes:
        scenes = [scene for scene in scenes if scene.name in args.scenes]
    if args.through:
        names = [scene.name for scene in scenes]
        if args.through not in names:
            parser.error('The final scene is missing from the selected timeline')
        scenes = scenes[:names.index(args.through) + 1]
    if not scenes:
        parser.error('No scenes selected.')
    recorder = None
    start = time.monotonic()
    if args.capture:
        recorder = sp.Popen([
            sys.executable, str(Path(__file__).with_name('capture.py')), str(args.capture),
        ], stdout=sp.PIPE, text=True, start_new_session=True)
        ready, _, _ = select.select([recorder.stdout], [], [], 20)
        first_frame = recorder.stdout.readline().strip() if ready else ''
        if not first_frame:
            if recorder.poll() is None:
                recorder.terminate()
                recorder.wait(timeout=20)
            raise RuntimeError('Capture failed to start')
        start = time.monotonic() + 0.8
        args.capture.with_suffix('.lead').write_text(f'{start - float(first_frame):.3f}\n')
    offset = 0.0
    try:
        for scene in scenes:
            print(scene.name, flush=True)
            for seconds, action in scene.events:
                if action.startswith('say '):
                    continue
                target = start + (offset + seconds) / args.rate
                time.sleep(max(0, target - time.monotonic()))
                if args.rate == 1 and time.monotonic() - target > 0.5:
                    print(f'Late event in {scene.name} at {seconds}: {action}', flush=True)
                execute(action, args.stills)
            offset += scene.length
        time.sleep(max(0, start + offset / args.rate - time.monotonic()))
    finally:
        if recorder and recorder.poll() is None:
            time.sleep(0.5)
            recorder.send_signal(signal.SIGINT)
            recorder.wait(timeout=20)


if __name__ == '__main__':
    main()
