#!/usr/bin/env python3
"""The take: restart Easymodel, then draw the stacking toy live while ffmpeg records the hidden display.
Run inside tools/box. Writes film/raw.mkv and film/take.json, then saves every format and reopens the file."""
import json, os, subprocess as sp, time, wave
H = os.path.abspath(os.environ.get('W', '.')); S = H + '/scripts'; os.environ['DISPLAY'] = ':359'
text = dict(l.rstrip('\n').split('\t', 1) for l in open(H + '/script.txt'))
def x(*a): sp.run(['xdotool', *map(str, a)], check=True, timeout=20)
def sh(*a): sp.run(['bash', f'{S}/{a[0]}', *a[1:]], timeout=180)
def shot(n): sp.run(['import', '-window', 'root', f'{H}/shots/{n}.png'], timeout=30)
P = [700, 700]
def boot():
    sh('kill.sh'); sh('start.sh'); time.sleep(9)
    for a in ((415, 349),):
        x('mousemove', *a); time.sleep(.3); x('mousedown', 1); time.sleep(.1); x('mouseup', 1); time.sleep(1.5)
    x('mousemove', 636, 228); time.sleep(.3); x('mousedown', 1); time.sleep(.3); x('mousemove', 630, 240); x('mousemove', 625, 250); time.sleep(.3); x('mouseup', 1); time.sleep(1)
    x('mousemove', *P); time.sleep(1)
log = dict(lines=[], clicks=[], cams=[]); free = 0; cur = None
def say(n, gap=.45):
    global free, cur
    if cur: shot('L' + cur)
    time.sleep(max(0, free + gap - time.time()))
    with wave.open(f'{H}/voice/{n}.wav') as w: d = w.getnframes() / w.getframerate()
    t = time.time(); log['lines'].append([t, n, d]); free = t + d; cur = n; print(n, flush=True)
def part(f):
    t, n, d = log['lines'][-1]; time.sleep(max(0, t + f * d - time.time()))
def cam(cx, cy, w, dur=1.1): log['cams'].append([time.time(), cx, cy, w, dur])
def move(px, py, dur=None):
    x0, y0 = P; dist = ((px - x0) ** 2 + (py - y0) ** 2) ** .5
    dur = dur or min(1.0, .3 + dist / 700); n = max(2, int(dur * 30)); t = time.time()
    for i in range(1, n + 1):
        f = i / n; f = f * f * (3 - 2 * f)
        x('mousemove', round(x0 + (px - x0) * f), round(y0 + (py - y0) * f))
        time.sleep(max(0, t + i * dur / n - time.time()))
    P[:] = [px, py]
def click(px, py, b=1, dur=None, after=.25):
    move(px, py, dur); time.sleep(.15); log['clicks'].append([time.time(), px, py]); x('mousedown', b); time.sleep(.12); x('mouseup', b); time.sleep(after)
def dbl(px, py): move(px, py); time.sleep(.1); log['clicks'].append([time.time(), px, py]); x('click', '--repeat', 2, '--delay', 90, 1); time.sleep(.5)
def key(*k): x('key', '--delay', 120, *k); time.sleep(.2)
def typed(s):
    for c in s: x('type', '--', c); time.sleep(.16)

FULL = (512, 308, 1024); FRONT = (380, 258, 760); WORK = (380, 520, 760); TOOLS = (625, 395, 600); MENU = (250, 168, 560); MAT = (350, 200, 750)
ONE = (400, 340, 800)
SEL, ON, OFF = (667, 487), (660, 456), (706, 456)
RING, BOX, CIRCLE, TUBE, SPHERE = (516, 305), (545, 305), (516, 334), (602, 381), (516, 278)
COL = dict(purple=(691, 547), blue=(671, 563), green=(631, 563), yellow=(651, 563), red=(611, 563))

def build():
    cam(*FULL, .1); say('04'); part(.16); move(250, 200, 1.0); part(.33); move(240, 560, 1.0); part(.5); move(660, 130, 1.0); part(.85); move(630, 340, .9)
    say('05'); cam(*TOOLS); part(.3); click(620, 408); part(.55); key('End', 'shift+Home'); part(.72); typed('10'); key('Tab'); part(.9); move(690, 420)
    say('06'); cam(*FRONT); part(.2); move(300, 200); part(.55); move(230, 370, 1.0); part(.82); click(230, 370, 3)
    say('07'); part(.05); cam(*TOOLS); part(.12); click(*CIRCLE); part(.38); cam(*WORK); move(230, 550, 1.0); part(.6); click(230, 550); part(.72); move(270, 590, .8); move(330, 650, .8)
    say('08', .3); part(.12); move(360, 550, .9); part(.36); move(360, 680, 1.1); time.sleep(.2); click(360, 680); part(.72); move(360, 706, .9); click(360, 706)
    say('09'); part(.05); cam(*TOOLS); click(602, 381); part(.3); cam(*FRONT); move(208, 112, 1.0); part(.5); click(208, 112); move(230, 220, .8); part(.72); move(252, 346, .9); click(252, 346)
    say('10'); part(.1); cam(*FRONT); click(*SEL, dur=1.0); part(.5); click(130, 357, dur=1.0); part(.8); move(100, 345, .5); move(362, 372, 1.0)
    say('11'); cam(*MENU); click(46, 30, after=.5); part(.14); click(70, 292, after=.5); part(.24); click(330, 292, after=.8); cam(*MAT)
    dbl(44, 70); part(.66); click(43, 196, after=.6); part(.82); click(173, 37, after=1.0); cam(*FRONT)
    say('12'); part(.1); move(300, 357, .8); part(.45); cam(*MENU); click(46, 30, after=.4); move(120, 198); time.sleep(.6); move(300, 200, .5); click(366, 210, after=.8); cam(*FRONT)
    say('13'); part(.05); cam(380, 400, 720); click(*OFF); part(.3); click(130, 357, dur=1.0); part(.55); click(*SEL, dur=.9); part(.75); move(691, 547, .9)

def ring(y, r, col):
    cam(*FRONT); click(230, y, 3, after=.3); click(*COL[col]); click(*RING)
def draw(r, slow=1.0):
    click(230, 550, dur=.8 * slow); move(230 + r // 2, 550 + r // 2, .6 * slow); move(230 + r, 550 + r, .7 * slow); click(230 + r, 550 + r)
    move(250 + r, 570 + r, .7 * slow); time.sleep(.2); click(250 + r, 570 + r)

def rings():
    say('14'); part(.02); cam(*FRONT); click(230, 326, 3, dur=1.0); part(.62); cam(*TOOLS); click(*COL['purple']); part(.82); click(*RING)
    say('15'); cam(*WORK); part(.08); move(230, 550, 1.0); part(.25); click(230, 550); part(.42); move(280, 600, .7); move(330, 650, .9); time.sleep(.2); click(330, 650); part(.78); move(350, 670, .9); click(350, 670)
    say('16'); part(.05); cam(*FRONT); move(110, 326, .9); part(.25); move(350, 326, 1.4); part(.55); move(350, 306, .5); move(350, 346, .7); part(.8); cam(*FULL); move(690, 150)
    say('17'); ring(286, 88, 'blue'); cam(*WORK); draw(88)
    say('18', .3); ring(246, 76, 'green'); cam(*WORK); draw(76, .85)
    say('19', .3); ring(206, 64, 'yellow'); cam(*FULL); draw(64); move(660, 160, .8); part(.9)
    say('20'); ring(166, 52, 'red'); cam(*WORK); draw(52); part(.55); cam(*FRONT); move(198, 166, .7); move(208, 166, .5)

def finish():
    say('21'); part(.02); cam(*FRONT); click(*SPHERE); click(230, 112, dur=.9); move(246, 128, .5); move(262, 144, .6); click(262, 144)
    say('22'); click(*SEL); click(*ON); click(230, 88); cam(*MENU); click(46, 30, after=.3); click(70, 292, after=.3); click(330, 292, after=.6); cam(*MAT)
    dbl(44, 70); click(43, 196, after=.3); click(173, 37, after=.7); cam(*FRONT); click(*OFF); click(230, 88); click(*SEL)
    say('23'); part(.1); cam(*FRONT); click(162, 51, dur=1.0); part(.5); move(420, 120, 1.0); part(.75); cam(280, 225, 560); move(440, 300, 1.2)
    say('25'); cam(*FULL); part(.1); key('alt+f'); time.sleep(.5); key('s'); time.sleep(.6); shot('savebox'); part(.3); key('alt+n'); key('ctrl+a'); typed('stacker'); part(.75); key('Return'); time.sleep(.8)
    say('26'); click(132, 30, after=.5); move(156, 101); time.sleep(.6); click(292, 119, after=.8); cam(*ONE)
    say('27'); part(.02); click(230, 240, 3, dur=.8); cam(430, 300, 860); move(723, 265, 1.0); part(.4)
    for f in (.55, .72, .9): part(f); click(723, 265, dur=.2, after=.15); move(735, 288, .25)
    say('28'); part(.02); click(60, 145, 3, dur=1.0); part(.35); click(132, 30, after=.4); move(160, 76); time.sleep(.5); click(264, 178, after=.6); part(.72)
    click(132, 30, after=.3); move(148, 119); time.sleep(.5); click(255, 136, after=.3); move(700, 700, .8); cam(0, 0, 0, .1)
    say('29'); time.sleep(.2); shot('hero'); say('30')
    time.sleep(free - time.time() + 2.2); shot('L30')

boot()
rec = sp.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'x11grab', '-draw_mouse', '1', '-framerate', '30', '-video_size', '1024x768', '-i', ':359',
                '-c:v', 'libx264', '-preset', 'ultrafast', '-qp', '0', '-pix_fmt', 'yuv444p', '-copyts', H + '/film/raw.mkv'], stdin=sp.PIPE)
try:
    time.sleep(1.5); build(); rings(); finish()
finally:
    rec.communicate(b'q', timeout=60); json.dump(log, open(H + '/film/take.json', 'w'))
# every format from the saved file, then the reopened file after a restart
em = H + '/wp/drive_c/em'
boot(); sh('load.sh', 'stacker.emd'); shot('reopened'); sh('save.sh', 'stacker', 'dxf', 'wrl1', 'wrl2', '3ds', 'bmp', 'jpg')
time.sleep(1); sh('kill.sh'); sh('stop.sh')
print(sorted(f for f in os.listdir(em) if f.startswith('stacker')))
