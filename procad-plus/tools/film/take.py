#!/usr/bin/env python3
"""take.py - in the box, after boot.sh: open a new drawing full size, then run draw.py's steps while ffmpeg records the
RISC OS screen. Writes W/raw.mkv, W/take.json, W/shots/. REHEARSE=1: no recording, no waiting, a picture per step.
ONLY=name,name runs just those steps on the drawing as it is."""
import json, os, signal, subprocess, time, wave
from acorn import *
import draw
R = os.environ.get('REHEARSE')
def dur(n):
    with wave.open(f'{W}/voice/{n}.wav') as w: return w.getnframes() / w.getframerate()
lines, cams = [], []; free = 0
def say(n):
    global free
    if not R: time.sleep(max(0, free + .35 - time.time()))
    t = time.time(); lines.append([t, n]); free = t + dur(n); print(n, round(t - begin, 1), flush=True)
def cam(v, d=1.0): cams.append([time.time(), *v, d])
draw.say, draw.cam = say, cam
def prep():
    click(532, 236); time.sleep(3); menu(843, 505, after=2); click(870, 436, after=3); click(525, 185, after=3)
    for y, v in ((351, '5.5'), (377, '5.5')): click(459, y, after=.5); key('Control_L+u'); typed(v, .1); time.sleep(.5)
    click(497, 516, after=2); click(843, 505); time.sleep(5); key('Control_L+q'); time.sleep(3); click(581, 48); time.sleep(3); move(720, 300); shot('start')
only = os.environ.get('ONLY')
if not only: prep()
LOG['clicks'].clear(); LOG['typing'].clear()
if not R:
    rec = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-thread_queue_size', '512', '-f', 'x11grab', '-draw_mouse', '0', '-framerate', '30',
                            '-video_size', SIZE, '-i', f'{DISP}+0,{TOP}', '-c:v', 'libx264', '-preset', 'ultrafast', '-qp', '0', '-threads', '4', '-copyts', W + '/raw.mkv'], stdin=subprocess.PIPE)
    time.sleep(1.5)
begin = time.time(); cam((416, 236, 832), .1)
try:
    for step in draw.STEPS:
        if only and step.__name__ not in only.split(','): continue
        step(); shot(step.__name__); print('done', step.__name__, round(time.time() - begin, 1), flush=True)
    if not R: time.sleep(max(0, free + .5 - time.time()))
    finish = time.time(); shot('final')
finally:
    if not R: time.sleep(1); rec.send_signal(signal.SIGINT); rec.wait(timeout=30)
json.dump(dict(begin=begin, finish=finish, lines=lines, cams=cams, clicks=LOG['clicks'], typing=LOG['typing']), open(W + '/take.json' if not R else W + '/rehearse.json', 'w'))
print('took', round(finish - begin, 1))
