#!/usr/bin/env python3
"""Drive Terramodel on the job's hidden X display from inside tools/box."""
import os
from pathlib import Path
import shlex
import subprocess
import sys
import time

WORK = Path.home() / 'tmp/oc-film-terramodel'
DISPLAY = ':1535'
os.environ['DISPLAY'] = DISPLAY


def xdo(*args):
    return subprocess.check_output(['xdotool', *map(str, args)], text=True)


def move(x, y):
    start = xdo('getmouselocation', '--shell').splitlines()
    x0, y0 = (int(item.split('=')[1]) for item in start[:2])
    distance = ((x - x0) ** 2 + (y - y0) ** 2) ** .5
    step_count = max(2, min(20, round(distance / 25)))
    steps = []
    for step in range(1, step_count + 1):
        ratio = step / step_count
        eased = ratio * ratio * (3 - 2 * ratio)
        steps.extend(('mousemove', round(x0 + (x - x0) * eased),
                      round(y0 + (y - y0) * eased), 'sleep', '.028'))
    xdo(*steps)


def action(cue):
    op, _, value = cue.partition(' ')
    args = shlex.split(value)
    if op in {'move', 'click', 'double', 'right'}:
        move(*map(int, args))
        if op != 'move':
            time.sleep(.15)
            if op == 'double':
                xdo('click', '--repeat', 2, '--delay', 90, 1)
            else:
                xdo('click', 3 if op == 'right' else 1)
    elif op == 'key':
        xdo('key', '--delay', 130, *args)
    elif op == 'type':
        xdo('type', '--delay', 75, '--', value)
    elif op == 'command':
        xdo('key', 'Escape')
        move(299, 734)
        xdo('click', 1)
        action('type ' + value)
        xdo('key', 'Return')
    elif op == 'wait':
        time.sleep(float(value))
    elif op == 'shot':
        subprocess.run(['import', '-window', 'root', str(WORK / (value + '.png'))], check=True)
    else:
        raise ValueError(f'Unknown cue {cue!r}')
    time.sleep(.3)


if __name__ == '__main__':
    for instruction in sys.argv[1:]:
        action(instruction)
