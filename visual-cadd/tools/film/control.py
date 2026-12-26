"""Drive only this job's hidden X display, with visible mouse travel."""
import math
import os
from pathlib import Path
import subprocess
import time

WORK = Path(__file__).resolve().parent
DISPLAY = os.environ.get('FILM_DISPLAY', ':941')
if DISPLAY not in {f':{n}' for n in range(940, 950)}:
    raise SystemExit('Use the assigned hidden display :940–:949.')
ENV = dict(os.environ, DISPLAY=DISPLAY)
PACE = float(os.environ.get('FILM_PACE', '1'))

def pause(seconds):
    time.sleep(seconds * PACE)

def run(*args, **kwargs):
    return subprocess.run(args, env=ENV, check=True, **kwargs)

def x(*args, **kwargs):
    return run('xdotool', *map(str, args), **kwargs)

def move(to_x, to_y):
    values = dict(line.split('=', 1) for line in
                  x('getmouselocation', '--shell', capture_output=True, text=True).stdout.splitlines())
    start_x, start_y = int(values['X']), int(values['Y'])
    distance = math.hypot(to_x - start_x, to_y - start_y)
    steps = max(5, min(24, int(distance / 25)))
    for step in range(1, steps + 1):
        p = step / steps
        weight = p * p * (3 - 2 * p)
        x('mousemove', round(start_x + (to_x - start_x) * weight),
          round(start_y + (to_y - start_y) * weight))
        pause(.021)

def release_wine_input():
    location = x('getmouselocation', '--shell', capture_output=True, text=True).stdout
    window = location.strip().split('WINDOW=')[-1]
    info = run('xwininfo', '-id', window, capture_output=True, text=True).stdout
    markers = ('Class: InputOnly', 'Override Redirect State: yes',
               'Width: 1280', 'Height: 900')
    if all(marker in info for marker in markers):
        x('windowunmap', window)

def click(px, py):
    move(px, py)
    release_wine_input()
    pause(.15)
    x('click', 1)
    pause(.24)

def key(*keys):
    x('key', '--clearmodifiers', *keys)
    pause(.20)

def write(value):
    x('type', '--clearmodifiers', '--delay', int(100 * PACE), '--', str(value))
    pause(.17)

def enter(value):
    write(value)
    key('Return')

def field(px, py, value):
    click(px, py)
    key('Home', 'shift+End')
    write(value)

def screenshot(path):
    run('import', '-window', 'root', str(path))

def command(value):
    write(value.lower())

def zoom(low, high):
    command('ZW')
    enter(low)
    enter(high)

def setting(cmd, value):
    command(cmd)
    enter(value)

def textline(anchor, label):
    command('TL')
    enter(anchor)
    enter(label)
    key('Return', 'Escape')

if __name__ == '__main__':
    import sys
    for arg in sys.argv[1:]:
        if arg.startswith('@'):
            click(*map(int, arg[1:].split(',')))
        elif arg.startswith('~'):
            move(*map(int, arg[1:].split(',')))
        elif arg.startswith('+'):
            key(*arg[1:].split(','))
        elif arg.startswith('='):
            enter(arg[1:])
        elif arg.startswith('#'):
            screenshot(arg[1:])
        else:
            write(arg)
