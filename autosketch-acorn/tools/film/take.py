"""take.py - in the box, after boot.sh: film the compass rose. ffmpeg records the Acorn's 640x480 screen while
the steps run; say() and cam() note when each line is spoken and where the camera looks. Writes W/raw.mkv, W/take.json,
W/shots/. ONLY=1 (rehearsal) records nothing."""
import json, os, signal, subprocess, time, wave
from au import *
R = os.environ.get('REHEARSE')
lines, cams = [], []; free = 0; begin = time.time()
def dur(n):
    with wave.open(f'{W}/voice/{n}.wav') as w: return w.getnframes() / w.getframerate()
def say(n, lead=.5):
    global free
    time.sleep(max(0, free + .3 - time.time()))
    t = time.time(); lines.append([t, n]); free = t + dur(n); print(n, round(t - begin, 1), flush=True); time.sleep(lead)
def cam(v, d=1.2): cams.append([time.time(), *v, d])
FULL = (320, 240, 854); LEFT = (250, 140, 500); MID = (300, 140, 500); RIGHT = (420, 150, 500); DLG = (320, 245, 470); TDLG = (320, 243, 540)
NORTH = (310, 140, 430); QUAD = (360, 160, 420); STAR = (308, 240, 640)
def step_helps():
    say('a1'); cam(LEFT); m('assist', 2); m('assist', 3); m('assist', 4)
    say('a2'); cam(MID); m('settings', 14, after=1.0); cam(DLG); click(360, 227, after=.4); enter('0.5', .4, False); click(360, 235, after=.4); enter('0.5', .5, False); click(272, 267, after=.8)
def step_rings():
    say('b1'); cam(LEFT); m('draw', 2); cam(FULL); enter('6,4.5')
    say('b2'); enter('r(4,0)', 1.2)
    say('b3'); enter('6,4.5', .5); enter('r(3.4,0)', 1.0)
def step_north():
    say('c1'); cam(MID); m('settings', 3, after=1.0); cam(DLG); click(308, 235); click(272, 283, after=.8)
    say('c2'); cam(LEFT); m('draw', 4); cam(NORTH); pt(6, 4.5)
    say('c3', 1.2); enter('p(3.4,90)')
    say('c4'); pt(5.5, 5, after=1.0); pt(6, 4.5, after=1.5)
    say('c5'); cam(LEFT); m('draw', 8); cam(NORTH); pt(6, 4.5); enter('6,7.9'); pt(6.5, 5); pt(6, 4.5, after=1.0)
def step_between():
    say('d1'); cam(MID); m('settings', 3, after=.8); cam(DLG); click(308, 203); click(272, 283, after=.8)
    say('d2'); cam(LEFT); m('draw', 4); cam(QUAD); pt(6.5, 5); enter('7.8,6.3'); enter('6.4,5.7'); pt(6.5, 5, after=1.0)
    say('d3'); cam(LEFT); m('draw', 8); cam(QUAD); pt(6.5, 5); enter('7.8,6.3'); enter('7.2,4.9'); pt(6.5, 5, after=1.0)
def step_group():
    say('e1'); cam(STAR); move(*xy(6.02, 7.7), t=1.0); move(*xy(7.7, 6.2), t=1.2); move(*xy(6.6, 4.7), t=.8)
    say('e2'); cam(LEFT); m('change', 3); cam((360, 220, 560)); pt(5, 4, after=.6); move(*xy(8.5, 8.5), t=2.4); click(*xy(8.5, 8.5), after=.8)
    say('e3'); cam(QUAD)
def step_array():
    say('f1'); cam(LEFT); m('change', 18); cam(FULL); pt(5.5, 5, after=1.2); pt(6, 4.5, after=3.0)
    say('f2'); cam(DLG)
    say('f3', .4); click(272, 243, after=.3); cam(STAR); time.sleep(3.0)
def step_letters():
    say('g1'); cam(MID); m('settings', 3, after=.8); cam(DLG); click(308, 251); click(272, 283, after=.8)
    cam(MID); m('settings', 15, after=1.0); cam(TDLG); click(104, 219); click(196, 259, after=2.0)
    say('g2'); click(516, 203, after=.8); click(370, 275, after=.4); enter('0.42', .8, False); click(232, 315, after=1.5)
    say('g3'); cam(LEFT); m('draw', 9); cam((310, 130, 440)); enter('5.8,7.98'); enter('N', 1.0)
    say('g4', .1); cam((430, 240, 440)); enter('9.5,4.29', .5); enter('E', .8)
    say('g5', .1); cam((310, 350, 440)); enter('5.83,0.57', .5); enter('S', .8)
    say('g6', .1); cam((190, 240, 440)); enter('2.02,4.29', .5); enter('W', 1.2)
def step_ticks():
    say('h1'); cam(STAR)
    for a in (60, 120, 240): move(308 + 190 * __import__('math').cos(a / 57.3), 240 - 190 * __import__('math').sin(a / 57.3), t=.8)
    say('h2'); cam(LEFT); m('assist', 4)
    say('h3'); cam(MID); m('settings', 13, after=1.0); cam(DLG); click(440, 235, after=.4); enter('8', .9, False); click(232, 299, after=1.5)
    say('h4'); cam(LEFT); m('draw', 5); cam((390, 100, 430)); enter('7.3,7.64'); enter('7.53,8.2', 1.0)
    say('h5'); cam(LEFT); m('change', 18); cam((390, 100, 430)); pt(7.415, 7.92, after=1.0); cam(FULL); enter('6,4.5', 3.0); click(272, 243, after=2.5)
def step_dim():
    say('i1'); cam(MID); m('settings', 16, after=1.0); cam(DLG); click(262, 227, after=.6); click(372, 283, after=.5); enter(' ft', .7, False); click(256, 299, after=1.2)
    say('i2'); cam(MID); m('assist', 5); cam(MID); m('measure', 10); cam((330, 130, 430)); pt(6, 8.5, after=1.0)
    say('i3'); cam(FULL); pt(6, 0.5, after=.8); pt(11, 4.5, after=1.0); cam((470, 240, 440)); time.sleep(1.5)
def step_bearing():
    say('j1'); cam(RIGHT); m('measure', 5); cam((310, 170, 480)); pt(6, 4.5, after=.8); pt(6, 7.9, after=1.5)
    say('j2', 3.0); cam((320, 243, 360)); time.sleep(2.0); click(312, 251, after=1.0); cam(STAR)
def step_save():
    say('k1'); cam((420, 130, 500)); m('file', 4, after=1.0); cam(DLG); click(360, 235, after=.5); enter('ROSE', .6, False); click(256, 251, after=2.0); cam((470, 400, 420)); time.sleep(.8)
    say('k2'); cam((420, 130, 500)); m('file', 0, after=1.5); cam(FULL); time.sleep(.8)
    say('k3'); cam((420, 130, 500)); m('file', 2, after=1.0); cam(DLG); move(231, 203, t=1.0); click(192, 203, after=1.0); click(256, 315, after=1.0); cam(FULL); time.sleep(3.5)
    say('k4'); cam(STAR); move(600, 440, t=1.5)
STEPS = [step_helps, step_rings, step_north, step_between, step_group, step_array, step_letters, step_ticks, step_dim, step_bearing, step_save]
move(470, 300); LOG['clicks'].clear(); LOG['typing'] = []
rec = None
if not R:
    rec = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-thread_queue_size', '512', '-f', 'x11grab', '-draw_mouse', '0', '-framerate', '30',
                            '-video_size', SIZE, '-i', f'{DISP}+0,{TOP}', '-c:v', 'libx264', '-preset', 'ultrafast', '-qp', '0', '-pix_fmt', 'yuv444p', '-threads', '4', '-copyts', W + '/raw.mkv'], stdin=subprocess.PIPE)
    time.sleep(1.5)
begin = time.time(); cam(FULL, .1)
try:
    time.sleep(.5)
    for step in STEPS:
        step(); shot(step.__name__); print('done', step.__name__, round(time.time() - begin, 1), flush=True)
    time.sleep(max(0, free + .8 - time.time())); finish = time.time()
finally:
    if rec: rec.send_signal(signal.SIGINT); rec.wait(timeout=30)
json.dump(dict(begin=begin, finish=finish, lines=lines, cams=cams, clicks=LOG['clicks'], typing=LOG['typing'], path=LOG['path']), open(W + '/take.json', 'w'))
print('took', round(finish - begin, 1))
# the finished drawing without the grid dots, for both ends of the film
m('assist', 3); m('view', 10, after=4); move(635, 455); time.sleep(1); shot('hero')
