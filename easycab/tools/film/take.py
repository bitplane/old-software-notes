#!/usr/bin/env python3
"""Drive a live EasyCab session and capture individually timed takes on X11."""
import argparse
import math
import os
from pathlib import Path
import signal
import subprocess
import time

ROOT = Path(__file__).resolve().parent
DISPLAY = os.environ.get('DISPLAY', ':1060')
ENV = dict(os.environ, DISPLAY=DISPLAY)
ENV.setdefault('XAUTHORITY', str(ROOT / 'Xauthority'))


def run(*args):
    subprocess.run(args, check=True, env=ENV, stdout=subprocess.DEVNULL)


def cursor():
    out = subprocess.check_output(['xdotool', 'getmouselocation'], env=ENV).decode()
    return tuple(int(field.split(':')[1]) for field in out.split()[:2])


def move(x, y):
    sx, sy = cursor()
    distance = math.hypot(x - sx, y - sy)
    count = max(2, min(22, round(distance / 16)))
    for i in range(1, count + 1):
        f = i / count
        e = f * f * (3 - 2 * f)
        arc = min(12, distance / 8) * math.sin(math.pi * f)
        run('xdotool', 'mousemove', str(round(sx + (x - sx) * e)),
            str(round(sy + (y - sy) * e + arc)))
        time.sleep(0.018)


def perform(action):
    match action:
        case ['move', x, y]:
            move(x, y)
        case ['click', x, y] | ['double', x, y]:
            move(x, y)
            time.sleep(0.10)
            count = '2' if action[0] == 'double' else '1'
            run('xdotool', 'click', '--repeat', count, '1')
        case ['drag', x, y, end_x, end_y]:
            move(x, y)
            run('xdotool', 'mousedown', '1')
            try:
                move(end_x, end_y)
            finally:
                run('xdotool', 'mouseup', '1')
        case ['key', *keys]:
            run('xdotool', 'key', '--clearmodifiers', *keys)
        case ['type', value]:
            run('xdotool', 'type', '--clearmodifiers', '--delay', '120', '--', value)
        case ['shot', name]:
            run('import', '-window', 'root', str(ROOT / 'frames' / f'{name}.png'))
        case _:
            raise ValueError(f'Unknown action {action!r}')


def record(name, duration, actions, rehearsal=False):
    print(name, flush=True)
    output = ROOT / 'raw' / f'{name}.mkv'
    capture = None
    try:
        if not rehearsal:
            if output.exists():
                raise FileExistsError(output)
            capture = subprocess.Popen([
                'ffmpeg', '-nostdin', '-v', 'warning', '-f', 'x11grab', '-draw_mouse', '1',
                '-framerate', '30', '-video_size', '1440x1000', '-i', f'{DISPLAY}.0',
                '-an', '-c:v', 'libx264', '-threads', '2', '-preset', 'ultrafast',
                '-crf', '14', '-pix_fmt', 'yuv444p', str(output),
            ], env=ENV)
        start = time.monotonic()
        for offset, *action in actions:
            if rehearsal:
                time.sleep(0.25)
            else:
                time.sleep(max(0, start + offset - time.monotonic()))
            perform(action)
        if not rehearsal:
            time.sleep(max(0, start + duration + 0.4 - time.monotonic()))
            if capture.poll() is not None:
                raise RuntimeError(f'Capture stopped early for {name}')
        perform(['shot', name])
    finally:
        if capture is not None and capture.poll() is None:
            capture.send_signal(signal.SIGINT)
            capture.wait(timeout=15)


def main():
    from timeline import SHOTS
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('shots', nargs='+', choices=tuple(SHOTS))
    parser.add_argument('--rehearsal', action='store_true')
    args = parser.parse_args()
    for directory in ('raw', 'frames'):
        (ROOT / directory).mkdir(exist_ok=True)
    for name in args.shots:
        shot = SHOTS[name]
        record(name, shot['seconds'], shot['actions'], args.rehearsal)


if __name__ == '__main__':
    main()
