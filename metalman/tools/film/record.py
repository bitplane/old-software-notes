#!/usr/bin/env python3
"""Drive the MetalMan controls on Xvfb and record the real cursor and window."""
import argparse
import csv
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import select
import time
import wave

SCRIPT = Path(__file__).with_name('script.tsv')
DISPLAY = os.environ.get('MM_DISPLAY', ':1002')
APP = Path('prefix/drive_c/MM')
POINT = (0, 0)
FAST = False


def run(*command, **kwargs):
    return subprocess.run(command, check=True, **kwargs)


def xd(*args):
    run('xdotool', *map(str, args))


def confirm_window():
    windows = subprocess.check_output(['xwininfo', '-root', '-tree'], text=True)
    if not re.search(r'"MetalMan(?:[" ]).*metalman\.exe', windows):
        raise RuntimeError('MetalMan is no longer on the hidden display')


def wait(seconds):
    time.sleep(max(.06, seconds * (.34 if FAST else 1)))


def move(x, y, seconds=.52):
    global POINT
    a, b = POINT
    steps = max(1, round(seconds * (15 if FAST else 30)))
    started = time.monotonic()
    for i in range(1, steps + 1):
        u = (1 - math.cos(math.pi * i / steps)) / 2
        xd('mousemove', round(a + (x - a) * u), round(b + (y - b) * u))
        target = started + seconds * i / steps * (.40 if FAST else 1)
        time.sleep(max(0, target - time.monotonic()))
    POINT = (x, y)


def click(x, y, button=1):
    move(x, y)
    wait(.22)
    xd('click', button)
    wait(.29)


def point(x, y, seconds=1):
    move(x, y)
    wait(seconds)


def drag(x, y, x2, y2):
    move(x, y)
    wait(.28)
    xd('mousedown', 1)
    try:
        wait(.36)
        move(x2, y2, 2.6)
        wait(.75)
    finally:
        xd('mouseup', 1)
    wait(.45)


def field(x, y, text):
    click(x, y)
    xd('key', 'Home', 'shift+End')
    xd('type', '--delay', 145, text)
    wait(.28)
    xd('key', 'Tab')


def menu(x, dest_x, dest_y):
    click(x, 37)
    click(dest_x, dest_y)


def view(y):
    menu(97, 115, y)


def construct_y150():
    menu(145, 151, 150)


def window(y):
    menu(254, 281 if y == 152 else 275, y)


def radius():
    click(455, 61)
    click(363, 115)
    point(534, 61)


def snap(folder, name):
    run('import', '-window', 'root', str(folder / f'{name}.png'))


def select_brake():
    click(145, 37)
    point(195, 56, .7)
    move(222, 56, .26)
    click(358, 57)
    click(181, 61)


def punch_size():
    click(479, 61)
    move(384, 180)
    xd('click', '--repeat', 22, '--delay', 64, 5)
    wait(.42)
    click(380, 179)


def display_options():
    menu(202, 225, 74)
    click(305, 332)
    click(305, 380)
    click(296, 529)
    click(691, 317)


def load_script():
    with SCRIPT.open() as source:
        return [(key, float(length), framing, line) for key, length, framing, line
                in csv.reader((line for line in source if not line.startswith('#')), delimiter='\t')]


def action(beat, dest):
    match beat:
        case 'B1':
            point(23, 61, 1.5)
            click(23, 61)
        case 'B2':
            point(405, 309, 1.3)
            point(431, 335, 1.2)
            point(457, 439, 1.2)
            point(547, 500)
        case 'B3':
            wait(.85)
            field(428, 528, '12')
            wait(1.4)
            field(545, 528, '8')
            snap(dest, 'stock')
        case 'B4':
            click(641, 281)
            wait(2.25)
            view(73)
            snap(dest, 'blank-top')
        case 'C1':
            wait(1.15)
            click(114, 61)
            wait(.65)
            click(181, 61)
        case 'C2':
            wait(1.55)
            punch_size()
            point(365, 61)
            snap(dest, 'punch-tool')
        case 'C3':
            wait(.95)
            click(536, 61)
        case 'C4':
            point(137, 512, 1.7)
            snap(dest, 'punch-start')
        case 'C5' | 'E4' | 'H3':
            pass
        case 'C6':
            drag(137, 512, 137, 292)
            snap(dest, 'punched-top')
        case 'D1':
            wait(1.1)
            select_brake()
        case 'D2':
            wait(1.0)
            radius()
            snap(dest, 'brake-tool')
        case 'D3':
            wait(.65)
            click(45, 622, 3)
            snap(dest, 'brake-one-start')
        case 'D4':
            wait(.75)
            drag(45, 622, 962, 622)
        case 'D5':
            click(181, 61)
            wait(1.4)
            view(57)
            point(410, 468, 1.1)
            snap(dest, 'first-bend')
        case 'E1':
            view(73)
            wait(1.15)
            construct_y150()
            wait(.5)
            snap(dest, 'first-bend-flat')
        case 'E2':
            click(181, 61)
            wait(.55)
            radius()
        case 'E3':
            wait(.85)
            move(962, 182, .85)
            wait(1.3)
            for _ in range(3):
                xd('click', 3)
                wait(.48)
            snap(dest, 'brake-two-start')
        case 'E5':
            wait(.55)
            drag(962, 182, 45, 182)
            snap(dest, 'second-bend-flat')
        case 'E6':
            click(181, 61)
            wait(.8)
            construct_y150()
        case 'E7':
            view(107)
        case 'E8':
            point(500, 460, 1.25)
            snap(dest, 'end-view')
        case 'F1':
            view(57)
            wait(.6)
            display_options()
            snap(dest, 'isometric')
        case 'F2':
            wait(.45)
            menu(62, 98, 211)
        case 'F3':
            point(267, 145, 3.0)
            point(267, 158, 1.0)
            point(267, 171, 1.7)
            snap(dest, 'sequence')
        case 'G1':
            click(328, 177)
            wait(.65)
            window(152)
            snap(dest, 'shop-pattern')
        case 'G2':
            point(151, 286, 1.45)
            point(151, 507, 1.35)
            point(66, 174)
        case 'G3':
            point(490, 171, 1.2)
            move(620, 180, 1.6)
        case 'G4':
            point(506, 633, 1.8)
            move(805, 619, 1.85)
        case 'H1':
            window(168)
            wait(1.6)
            window(133)
        case 'H2':
            point(240, 335, .7)
            point(349, 349, 1.5)
            point(349, 362, 1.25)
            point(349, 375, 1.2)
            snap(dest, 'quikspec-folded')
            shutil.copyfile(APP / 'MECHRPT.TXT', dest / 'MECHRPT-folded.TXT')
        case 'I1':
            window(168)
            run('xrefresh')
            wait(.35)
            point(182, 339, 1.0)
            point(787, 582, 2.1)
            move(959, 91, .7)
            snap(dest, 'isometric')
        case 'A1':
            point(533, 448, 1.6)
            move(771, 584, 1.45)
        case 'A2':
            point(323, 247, 2.25)
            point(177, 331, 1.9)
        case 'A3':
            point(525, 292, .8)
            point(768, 588, 2.0)
            move(960, 91, .75)
        case _:
            raise ValueError(beat)


def validate_report(out):
    folded = (out / 'MECHRPT-folded.TXT').read_text(encoding='cp1252')
    required = ('12.0000', '6.0954', '1.0477', '0.4792', '2024-T3')
    if not all(value in folded for value in required):
        raise RuntimeError('Folded QuikSpec differs from the rehearsal. Inspect the screenshots and report.')


def evidence(out):
    window(152)
    window(133)
    shutil.copyfile(APP / 'MECHRPT.TXT', out / 'MECHRPT-flat.TXT')
    window(168)
    window(115)
    shutil.copyfile(APP / 'COSTRPT.TXT', out / 'COSTRPT.TXT')
    window(168)


def record(out, opening, rehearsal, resume_from):
    global FAST, POINT
    if not re.fullmatch(r':100[0-9]', DISPLAY):
        raise ValueError('Use a hidden display in :1000–:1009')
    os.environ['DISPLAY'] = DISPLAY
    run('xdpyinfo', stdout=subprocess.DEVNULL)
    out.mkdir(parents=True, exist_ok=True)
    FAST = rehearsal
    POINT = (962, 90)
    xd('mousemove', *POINT)
    if not opening and not resume_from:
        for name in ('MECHRPT.TXT', 'COSTRPT.TXT'):
            (APP / name).unlink(missing_ok=True)
    points = [(key, duration) for key, duration, _, _ in load_script()
              if key.startswith('A') == opening]
    if resume_from:
        if opening or resume_from not in dict(points):
            raise ValueError('Choose a build cue for --resume-from')
        points = points[[key for key, _ in points].index(resume_from):]
    track = 'opening' if opening else 'finish' if resume_from else 'build'
    if not rehearsal:
        for key, duration in points:
            with wave.open(str(Path('audio') / (key + '.wav'))) as wav:
                seconds = wav.getnframes() / wav.getframerate()
            if seconds + .42 > duration:
                raise RuntimeError(f'{key} needs more time for its {seconds:.2f} seconds of speech')
    recording = None
    clock = time.monotonic()
    with (out / f'{track}.tsv').open('w') as marks, \
         (out / 'capture.log').open('a') as capture_log:
        if not rehearsal:
            raw = out / f'{track}.mkv'
            recording = subprocess.Popen([sys.executable, str(SCRIPT.with_name('capture.py')), str(raw)],
                                         stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                         stderr=capture_log, text=True)
        try:
            if recording:
                readable, _, _ = select.select([recording.stdout], [], [], 8)
                first = recording.stdout.readline().strip() if readable else ''
                if not first:
                    raise RuntimeError('Capture did not report any frames')
                clock = float(first)
                wait(.35)
            for key, duration in points:
                confirm_window()
                if recording and recording.poll() is not None:
                    raise RuntimeError('The screen capture exited during the take')
                print(key, flush=True)
                start = time.monotonic()
                start_frame = round((start - clock) * 30)
                marks.write(f'{key}\t{start_frame}\t{round(duration * 30)}\n')
                marks.flush()
                action(key, out)
                if not rehearsal:
                    remaining = start + duration - time.monotonic()
                    if remaining < 0:
                        print(f'{key} overran by {-remaining:.2f}s. Check its cut against the capture.', file=sys.stderr)
                    time.sleep(max(0, remaining))
            if recording:
                wait(.29)
        finally:
            if recording and recording.poll() is None:
                try:
                    recording.stdin.write('q\n')
                    recording.stdin.flush()
                    recording.wait(timeout=15)
                except subprocess.TimeoutExpired:
                    recording.terminate()
                    recording.wait(timeout=5)
        if recording and recording.returncode:
            raise RuntimeError(f'Capture exited with {recording.returncode}')
    if not opening:
        validate_report(out)
        if not rehearsal:
            evidence(out)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--rehearsal', action='store_true')
    parser.add_argument('--opening', action='store_true')
    parser.add_argument('--resume-from', metavar='CUE')
    options = parser.parse_args()
    record(options.output, options.opening, options.rehearsal, options.resume_from)
