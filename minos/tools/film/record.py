#!/usr/bin/env python3
"""Record MINOS 2.2 on a private 1152×864 X display and log actions for the edit."""
import argparse
import json
import math
import os
from pathlib import Path
import subprocess
import time

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('display', choices=[f':{n}' for n in range(870, 880)])
parser.add_argument('take', type=Path)
parser.add_argument('work', type=Path, help='Host path mapped to C:\\WORK in the private prefix')
parser.add_argument('part', nargs='?', choices=['build', 'finish', 'exports'], default='build')
args = parser.parse_args()
os.environ['DISPLAY'] = args.display
if subprocess.check_output(['xdotool', 'getdisplaygeometry'], text=True).strip() != '1152 864':
    raise SystemExit('Expected a 1152 × 864 hidden screen')
if not subprocess.check_output(['xdotool', 'getactivewindow', 'getwindowname'], text=True).startswith('MINOS'):
    raise SystemExit('Focus MINOS before recording')
args.take.mkdir(parents=True, exist_ok=True)
marks_file = args.take / f'{args.part}.json'
marks = {}
shot_id = ''


def xd(*words):
    subprocess.run(['xdotool', *map(str, words)], check=True, timeout=10)


def now():
    return round(time.monotonic() - start, 3)


def hold(seconds=.35):
    time.sleep(seconds)


def key(*keys):
    xd('key', '--delay', 25, *keys)
    hold(.16)


def typed(value, delay=55, enter=True):
    marks[shot_id]['keys'].append([now(), value, delay / 1000])
    xd('type', '--clearmodifiers', '--delay', delay, '--', value)
    hold(.28)
    if enter:
        key('Return')


def glide(x, y, duration=.65):
    here = subprocess.check_output(['xdotool', 'getmouselocation', '--shell'], text=True).splitlines()
    x0, y0 = (int(line.split('=')[1]) for line in here[:2])
    steps = max(3, math.ceil(duration * 28))
    for n in range(1, steps + 1):
        t = n / steps
        t = t * t * (3 - 2 * t)
        xd('mousemove', round(x0 + (x - x0) * t), round(y0 + (y - y0) * t))
        hold(duration / steps)


def click(x, y, duration=.72):
    glide(x, y, duration)
    hold(.18)
    xd('click', 1)
    marks[shot_id]['clicks'].append([now(), x, y])
    hold(.44)


def tool(menu_x, menu_y, tool_x, tool_y, tip=0):
    key('Escape', 'Escape')
    click(58, 48, .4)
    click(menu_x, menu_y)
    glide(tool_x, tool_y)
    hold(tip)
    click(tool_x, tool_y, .13)


def command(code, delay=70):
    key('Escape', 'Escape')
    typed('-' + code, delay)
    hold(.4)


def close():
    key('Return', 'Escape')
    click(58, 48, .30)
    key('Escape')


def points(*coords, delay=57):
    key('n')
    for coord in coords:
        typed(coord, delay)


def bar(z, delay=53):
    command('CCYL', delay)
    points(f'X50,Y-30,Z{z}', f'X50,Y130,Z{z}', delay=delay)
    typed('6', delay)
    key('Return')


def cut(x, y):
    tool(32, 118, 32, 294, .34)
    click(x, y)
    click(614, 421)
    click(614, 484)
    hold(.55)
    cue('confirm')
    key('Return')
    cue('result')
    hold(1.1)


def begin(name):
    global shot_id
    shot_id = name
    marks[name] = {'start': now(), 'keys': [], 'clicks': [], 'cues': {}}
    print(name, flush=True)
    hold(.32)


def cue(name):
    marks[shot_id]['cues'][name] = now()


def end(seconds=.55):
    hold(seconds)
    marks[shot_id]['end'] = now()
    marks_file.write_text(json.dumps(marks, indent=2) + '\n')


def file_dialog(filename, title='Save As'):
    subprocess.run(['xdotool', 'search', '--sync', '--onlyvisible', '--name', f'^{title}$'],
                   check=True, timeout=6, stdout=subprocess.DEVNULL)
    cue('dialog')
    hold(.4)
    glide(180, 219, .42)
    key('ctrl+a')
    typed('C:\\WORK\\' + filename, 55, enter=False)
    click(376, 219)
    for _ in range(30):
        if (args.work / filename).is_file():
            cue('saved')
            break
        hold(.13)
    else:
        raise RuntimeError(f'{filename} was not written in {args.work}')
    hold(.5)


def save(filename):
    tool(32, 86, 32, 120)
    click(160, 53)
    cue('all')
    hold(.95)
    key('Return')
    file_dialog(filename)


def build():
    begin('b1')
    glide(561, 211, .55)
    command('FRON')
    cue('front')
    tool(83, 86, 82, 120, 1.3)
    cue('shape')
    end(1.3)

    begin('b2')
    key('n')
    typed('X0,Y0,Z-450', 145)
    typed('X0,Y100,Z-450', 115)
    end(.4)

    begin('b3')
    for point in ('X0,Y100,Z50', 'X0,Y50,Z30', 'X0,Y50,Z-130', 'X0,Y0,Z-150'):
        typed(point, 58)
    end(.38)

    begin('b4')
    key('Return')
    hold(.75)
    key('Return')
    cue('profile')
    glide(674, 529, .88)
    end(.9)

    begin('b5')
    points('X0,Y0,Z-150', 'X0,Y50,Z-130', 'X0,Y50,Z30',
           'X0,Y100,Z50', 'X0,Y100,Z450', 'X0,Y0,Z450', delay=41)
    key('Return', 'Return')
    cue('profile')
    key('Escape')
    glide(670, 453, .78)
    end(.85)

    begin('c1')
    tool(32, 118, 82, 120, 1.2)
    click(705, 655)
    points('X0,Y0,Z0', 'X100,Y0,Z0', delay=93)
    key('Return')
    end(.85)

    begin('c2')
    click(630, 181)
    points('X0,Y0,Z0', 'X100,Y0,Z0', delay=49)
    key('Return')
    close()
    command('AXO')
    cue('corner')
    glide(645, 420)
    end(1.7)

    begin('d1')
    command('FRON')
    cue('front')
    tool(32, 118, 82, 155, .8)
    points('X50,Y-30,Z-10', 'X50,Y130,Z-10', delay=109)
    typed('6', 100)
    cue('radius')
    hold(1)
    key('Return')
    cue('bar')
    end(.7)

    begin('d2')
    bar(-90, 49)
    close()
    glide(712, 489)
    end(1.15)

    begin('d3')
    cut(705, 655)
    end(.8)

    begin('d4')
    hold(.85)
    cue('repeat')
    close()
    bar(-10, 29)
    bar(-90, 29)
    close()
    end(.65)

    begin('d5')
    cut(630, 181)
    close()
    command('AXO')
    cue('corner')
    glide(674, 479)
    end(1.8)

    begin('a1')
    glide(778, 470)
    key('Left', 'Left')
    hold(1.8)
    key('Right')
    hold(1.2)
    key('Right')
    hold(1.2)
    command('AXO')
    end(1.2)

    begin('a2')
    glide(628, 508, .8)
    glide(655, 449, .8)
    hold(.9)
    glide(632, 551, .8)
    end(1.2)

    begin('a3')
    command('FRON')
    cue('front')
    glide(705, 535, .8)
    hold(1.4)
    glide(630, 535, 1.1)
    hold(1.2)
    glide(630, 765, 1.25)
    end(2.1)
    command('AXO')

    begin('e1')
    command('BEGT')
    click(576, 644)
    key('Return')
    cue('tree')
    hold(.85)
    glide(610, 202)
    hold(1.2)
    glide(590, 330)
    end(1.5)
    command('ENDG')
    key('Return')
    close()

    begin('e2')
    command('FRON')
    command('DIST')
    points('X50,Y50,Z-90')
    points('X50,Y50,Z-10')
    cue('distance')
    hold(.85)
    glide(1000, 48)
    end(1.0)
    close()

    begin('e3')
    cue('front')
    glide(667, 489)
    hold(1.3)
    glide(667, 535, .95)
    hold(1.4)
    glide(688, 421, 1.4)
    end(1.5)
    command('AXO')

    finish()


def finish():
    begin('e4')
    save('post-foot-fitted.ids')
    end(1.0)
    close()

    begin('f1')
    command('AXO')
    command('MOVE')
    click(576, 257)
    points('X0,Y0,Z0', 'X0,Y250,Z0', delay=83)
    key('Return')
    cue('moved')
    hold(.85)
    close()
    command('AXO')
    end(1.2)

    begin('f2')
    click(500, 840, 1)
    click(576, 644, 1.0)
    cue('coloured')
    hold(.55)
    key('Escape')
    close()
    command('AXO')
    end(.85)

    begin('save-apart')
    save('post-foot-apart.ids')
    end(.7)
    close()

    begin('lamp')
    command('AXO')
    tool(32, 225, 82, 120, .75)
    click(200, 142)
    points('X550,Y-200,Z400', 'X-50,Y-600,Z-100', delay=40)
    key('Return')
    close()
    command('AXO')
    tool(32, 225, 32, 120, .75)
    click(280, 274)
    cue('shaded')
    end(1.6)

    begin('f3')
    glide(655, 473, .9)
    hold(.5)
    glide(762, 538, 1.5)
    hold(.8)
    glide(655, 525, .8)
    hold(.45)
    glide(762, 590, 1.45)
    hold(.75)
    glide(878, 644, .75)
    end(3.5)
    exports()


def exports():
    begin('vrml')
    command('AXO')
    command('VRML')
    click(576, 644)
    click(708, 350)
    key('Return', 'Return')
    file_dialog('post-foot-apart.wrl')
    close()
    end()

    begin('iges')
    command('AXO')
    command('POLD')
    click(576, 644)
    key('Return')
    click(708, 350)
    key('Return')
    close()
    command('AXO')
    command('>IGS')
    click(576, 644)
    click(708, 350)
    key('Return', 'Return')
    file_dialog('post-foot-apart.igs')
    end()


with (args.take / f'{args.part}-capture.log').open('w') as log:
    start = time.monotonic()
    capture = subprocess.Popen(['ffmpeg', '-hide_banner', '-loglevel', 'warning', '-n',
        '-f', 'x11grab', '-draw_mouse', '1', '-video_size', '1152x864', '-framerate', '30',
        '-i', args.display, '-vf', 'format=yuv444p', '-c:v', 'libx264', '-threads', '3',
        '-preset', 'ultrafast', '-crf', '14', str(args.take / f'{args.part}.mkv')],
        stdin=subprocess.PIPE, stdout=log, stderr=log)
    try:
        hold(1.25)
        if capture.poll() is not None:
            raise RuntimeError('Capture did not start. See ' + log.name)
        {'build': build, 'finish': finish, 'exports': exports}[args.part]()
    finally:
        if capture.poll() is None:
            capture.communicate(b'q\n', timeout=12)
        if capture.returncode:
            print(f'Capture exited with status {capture.returncode}')
