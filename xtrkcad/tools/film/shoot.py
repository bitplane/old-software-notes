#!/usr/bin/env python3
"""Drive the real Win16 editor while capturing its dedicated X display."""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess as sp
import time
import wave

from narrate import cues

FPS = 30
SPOKEN_LEAD = .22


def run(*args):
    sp.run(args, check=True, timeout=10)


def x(*args):
    run('xdotool', *map(str, args))


def key(*args):
    x('key', '--clearmodifiers', *args)
    time.sleep(.24)


def move(px, py, seconds=.45):
    location = sp.check_output(['xdotool', 'getmouselocation', '--shell'], text=True)
    x0, y0 = (int(line.split('=')[1]) for line in location.splitlines()[:2])
    steps = max(1, round(seconds * 36))
    command = []
    for i in range(1, steps + 1):
        t = i / steps
        t = t * t * (3 - 2 * t)
        command += ['mousemove', round(x0 + (px - x0) * t), round(y0 + (py - y0) * t),
                    'sleep', seconds / steps]
    x(*command)


def click(px, py):
    move(px, py)
    x('click', 1)
    time.sleep(.24)


def press(px, py):
    move(px, py)
    x('mousedown', 1)
    time.sleep(.16)


def release():
    x('mouseup', 1)
    time.sleep(.28)


def drag(x0, y0, x1, y1, seconds=.85):
    press(x0, y0)
    move(x1, y1, seconds)
    release()


def text(words, delay=50):
    x('type', '--clearmodifiers', '--delay', delay, '--', words)
    time.sleep(.18)


def field(px, py, words):
    click(px, py)
    key('Home', 'shift+End')
    text(words)


def filename(words):
    key('Home', 'shift+End')
    text(words)
    key('Return')


def menu(px, py):
    click(px, 37)
    time.sleep(.65)
    click(px + 17, py)
    time.sleep(.22)


def label(px, py, words, size=386, delay=45):
    key('ctrl+shift+x')
    click(px, py)
    text(words, delay)
    click(size, 832)
    click(px, py)
    key('Return')


def wait(seconds):
    time.sleep(seconds)


def require_window(title):
    windows = sp.check_output(['wmctrl', '-l'], text=True)
    if title not in windows:
        raise RuntimeError(f'Expected {title!r}, got {windows!r}')


def actions(name):
    match name:
        case 'version':
            move(620, 16, .6)
        case 'setup':
            menu(188, 57)
            field(682, 391, 'Creamery runaround')
        case 'setup-title':
            field(683, 418, 'N scale - 72 x 14 in bench')
            wait(1.2)
            click(847, 366)
        case 'grid':
            key('ctrl+alt+g')
            field(513, 460, '12')
            field(605, 460, '12')
        case 'snap':
            field(501, 488, '12')
            field(593, 488, '24')
            click(497, 512)
            click(587, 512)
            wait(1.25)
            click(822, 438)
        case 'library-menu':
            menu(38, 125)
        case 'library':
            click(837, 456)
            filename(r'C:\XTRK\params\pecon55.xtp')
            wait(.55)
            click(497, 569)
            wait(1.5)
            click(835, 387)
        case 'straight-menu':
            menu(144, 91)
        case 'west-lead':
            wait(.6)
            drag(166, 521, 334, 521, 1.35)
        case 'east-lead':
            key('ctrl+g')
            wait(.5)
            drag(838, 521, 1006, 521, 1.35)
        case 'west-picker':
            key('ctrl+t')
            require_window('Turnout Selection')
            click(585, 300)
            wait(.9)
        case 'west-switch':
            press(334, 519)
            move(334, 523, .7)
            release()
            wait(2.8)
            key('Return')
        case 'east-picker':
            key('ctrl+t')
            require_window('Turnout Selection')
            wait(.5)
            run('wmctrl', '-r', 'Turnout Selection', '-e', '0,410,248,-1,-1')
            wait(.55)
            click(555, 283)
        case 'east-switch':
            press(838, 523)
            move(838, 519, .7)
            release()
            wait(2.8)
            key('Return')
        case 'join-menu':
            menu(144, 210)
        case 'main':
            click(397, 523)
            wait(1.0)
            move(774, 523, 1.0)
            x('click', 1)
        case 'bypass':
            key('ctrl+g')
            wait(.7)
            drag(502, 503, 670, 503, 1.4)
            move(586, 480)
        case 'west-join':
            key('ctrl+j')
            click(396, 515)
            wait(1.1)
            press(514, 503)
            move(520, 503, .6)
        case 'west-preview':
            wait(2.8)
            release()
        case 'east-join':
            key('ctrl+j')
            click(776, 515)
            wait(.65)
            press(659, 503)
            move(652, 503, .65)
            wait(1.5)
            release()
        case 'joined':
            move(578, 503, .8)
            wait(1.4)
            move(725, 505, .8)
        case 'curve':
            click(465, 506)
        case 'lead':
            click(230, 521)
        case 'connected':
            key('ctrl+e')
            move(230, 521)
            x('click', '--repeat', 2, '--delay', 95, 1)
            wait(1.4)
            move(580, 492, 1.1)
            wait(2.6)
            key('Escape')
        case 'layer':
            click(838, 57)
            wait(.9)
            key('Down', 'Return')
        case 'draw':
            key('ctrl+shift+d')
            run('wmctrl', '-r', 'XTrkCad Draw', '-e', '0,420,324,-1,-1')
            wait(.4)
            click(598, 333)
            click(551, 357)
            click(487, 411)
        case 'bench':
            drag(154, 425, 1018, 593, 2.1)
        case 'building':
            drag(490, 545, 682, 581, 1.3)
        case 'dock':
            click(430, 333)
            drag(526, 545, 526, 530, .55)
            drag(526, 530, 646, 530, .85)
            drag(646, 530, 646, 545, .55)
            click(774, 334)
            move(581, 531)
        case 'font':
            key('ctrl+alt+f')
            click(224, 182)
            field(330, 164, '80')
            wait(.8)
            click(405, 154)
        case 'first-label':
            key('ctrl+shift+x')
            click(551, 568)
            text('CREAMERY', 140)
            wait(1.2)
            click(386, 832)
            click(551, 568)
            key('Return')
        case 'labels':
            label(531, 490, 'ENGINE BYPASS')
            label(208, 501, 'LEFT LEAD')
            label(883, 501, 'RIGHT LEAD')
            label(165, 580, '72 x 14 IN BENCH')
            label(422, 463, 'CREAMERY RUNAROUND', 463)
            key('ctrl+l')
        case 'save-menu':
            click(38, 37)
            move(70, 109)
        case 'save-and-reopen':
            click(70, 109)
            filename(r'C:\work\CREAMERY.XTC')
            require_window('CREAMERY.XTC')
            key('ctrl+o')
            filename(r'C:\work\CREAMERY.XTC')
            require_window('CREAMERY.XTC')
            move(1070, 644)
        case 'right-move':
            move(584, 521, .9)
            wait(1.1)
            move(949, 521, 3.6)
        case 'reverse':
            move(833, 521, 1.1)
            move(777, 515, .68)
            move(664, 503, 1.25)
            move(519, 503, 1.45)
            move(396, 515, 1.2)
            move(334, 521, .65)
            move(217, 521, 1.1)
        case 'couple':
            wait(.7)
            move(535, 521, 3.4)
        case 'end':
            move(1070, 644, .9)
        case 'opening':
            move(581, 541, 1.2)
            wait(1.2)
            move(594, 521)
        case 'premise':
            move(582, 503, .8)
            wait(1)
            move(725, 506, 1.5)
            move(835, 521, 1.4)
            move(949, 521, 1.25)
        case _:
            raise ValueError(name)


def record(args):
    args.output.mkdir(parents=True, exist_ok=True)
    log = args.output / 'capture.log'
    raw = args.output / 'capture.mkv'
    graph = '[0:v]split[a][b];[b]trim=end_frame=1,showinfo,nullsink;[a]setpts=PTS-STARTPTS[v]'
    with log.open('w') as output:
        capture = sp.Popen(['ffmpeg', '-y', '-nostats', '-thread_queue_size', '64', '-copyts',
                            '-f', 'x11grab', '-framerate', str(FPS), '-video_size', '1280x900',
                            '-draw_mouse', '1', '-i', os.environ['DISPLAY'], '-filter_complex', graph,
                            '-map', '[v]', '-an', '-c:v', 'libx264', '-threads', '4', '-preset',
                            'ultrafast', '-crf', '15', '-g', '30', '-pix_fmt', 'yuv444p',
                            '-r', str(FPS), str(raw)], stdin=sp.PIPE, stderr=output)
        try:
            clock = None
            for _ in range(60):
                clock = re.search(r'\bn:\s*0\s+pts:\s*(\d{15,})', log.read_text())
                if clock:
                    break
                if capture.poll() is not None:
                    raise RuntimeError(log.read_text())
                wait(.1)
            if not clock:
                raise RuntimeError('Capture did not report its first X11 timestamp')
            origin = int(clock[1]) / 1_000_000
            print(f'Capture started at {origin}', flush=True)
            take = {}
            plan = list(cues())
            for name, framing, hold, _ in plan[2:] + plan[:2]:
                if name == 'right-move':
                    actions('save-and-reopen')
                    wait(.45)
                with wave.open(str(args.audio / f'{name}.wav')) as wav:
                    spoken = wav.getnframes() / wav.getframerate()
                start = time.time()
                actions(name)
                target_end = start + spoken + SPOKEN_LEAD + hold
                wait(max(.15, target_end - time.time()))
                end = time.time()
                take[name] = dict(start=start - origin, end=end - origin, framing=framing,
                                  frames=round(max(spoken + SPOKEN_LEAD + hold, end - start) * FPS))
                (args.output / 'take.json').write_text(json.dumps(take, indent=2) + '\n')
                print(f'{name:16} {start - origin:7.2f} {end - start:6.2f}', flush=True)
            wait(.5)
        finally:
            if capture.poll() is None:
                capture.communicate(b'q\n', timeout=20)
        if capture.returncode:
            raise RuntimeError(log.read_text())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('audio', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    if not re.fullmatch(r':\d{3,4}', os.environ.get('DISPLAY', '')) or not os.environ.get('XAUTHORITY'):
        parser.error('set DISPLAY and XAUTHORITY for the private Xvfb display')
    if int(os.environ['DISPLAY'][1:]) < 661:
        parser.error('use a workshop hidden display')
    require_window('XTrkCad(1.1.2) - Untitled')
    record(args)


if __name__ == '__main__':
    main()
