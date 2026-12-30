#!/usr/bin/env python3
"""take.py - in the box, after start.sh and setup.sh: open a new drawing, A4 on its side at Full view, then draw it
while ffmpeg records the RISC OS screen. Steps come from draw.py, lines from W/script.txt + W/voice (ids are a step name,
or STEP+CUE for a sentence that starts at that step's cue). Writes W/raw.mkv, W/take.json and W/shots/."""
import json, signal, subprocess, time, wave
from acorn import *
import draw
text = dict(l.rstrip('\n').split('\t', 1) for l in open(W + '/script.txt'))
def dur(n):
    with wave.open(f'{W}/voice/{n}.wav') as w: return w.getnframes() / w.getframerate()
lines, cams = [], []; free = 0; step = ''
def say(n, gap=.35):
    global free
    time.sleep(max(0, free + gap - time.time())); t = time.time(); lines.append([t, n]); free = t + dur(n); print(n, flush=True)
# camera: centre x, centre y, width of the 16:9 window on the 960x540 screen
ALL, DRUM, TOOLS, BOX, MENU, TOP_, LOW = (480, 270, 960), (490, 278, 820), (470, 270, 880), (500, 270, 720), (560, 360, 700), (513, 165, 600), (505, 390, 600)
def cam(v, d=1.0): cams.append([time.time(), *v, d])
CAM = {'rim': TOOLS, 'rim+pick': DRUM, 'rim+fill': BOX, 'head': DRUM, 'head+fill': BOX, 'lug': TOP_, 'lug+tick': DRUM, 'merge': DRUM, 'merge+menu': MENU,
       'merge+grey': BOX, 'lugs': BOX, 'back': DRUM, 'back+colour': BOX, 'backr': BOX, 'front': DRUM, 'front+colour': BOX, 'frontr': BOX,
       'seeds': DRUM, 'seeds+box': BOX, 'seeds+small': DRUM, 'interp': (513, 280, 520), 'interp+f8': BOX, 'words': TOP_, 'words+band': LOW,
       'font': DRUM, 'font+font': BOX, 'font+size': BOX, 'font+tcol': BOX}
# cues after which the camera goes back to the drawing to see what happened
def cue(name):
    n = f'{step}+{name}'
    if name in ('box', 'fill', 'width', 'colour', 'tcol', 'font', 'size', 'number', 'f8'):
        v = CAM.get(n, BOX); cam(v if name != 'font' or step != 'font' else BOX, .8)
    if n in text: say(n)
    if n in CAM: cam(CAM[n])
    elif name == 'ok': time.sleep(.3)
draw.cue = cue
def prep():
    click(842, 505); time.sleep(3); click(671, 9); time.sleep(2); key('Control_L+F7'); time.sleep(3)
    click(796, 68); time.sleep(2); click(823, 102); time.sleep(1.5); click(767, 145); time.sleep(3); key('Home'); time.sleep(3); move(760, 420); shot('start')
prep(); LOG['clicks'].clear()
rec = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-thread_queue_size', '512', '-f', 'x11grab', '-draw_mouse', '0', '-framerate', '30',
                        '-video_size', SIZE, '-i', f'{DISP}+0,{TOP}', '-c:v', 'libx264', '-preset', 'ultrafast', '-qp', '0', '-threads', '4', '-copyts', W + '/raw.mkv'], stdin=subprocess.PIPE)
time.sleep(1.5); begin = time.time(); cam(ALL, .1)
try:
    for step in draw.STEPS:
        say(step); cam(CAM[step]); time.sleep(.6); getattr(draw, step)(); cam(DRUM)
        time.sleep(max(0, free + .2 - time.time())); shot(step)
    step = 'end'; key('Control_L+z'); time.sleep(.6); move(800, 440); cam(ALL); 
    say('demo'); cam(BOX); time.sleep(3.0); move(*draw.PARK); key('F3'); time.sleep(.5); shot('refused'); time.sleep(max(0, free - 2.5 - time.time()))
    key('Return'); time.sleep(1.0); move(800, 440); cam(DRUM)
    time.sleep(max(0, free + .5 - time.time())); finish = time.time(); shot('final')
finally:
    time.sleep(1); rec.send_signal(signal.SIGINT); rec.wait(timeout=30)
json.dump(dict(begin=begin, finish=finish, lines=lines, cams=cams, clicks=LOG['clicks']), open(W + '/take.json', 'w'))
print('took', round(finish - begin, 1))
