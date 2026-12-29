#!/usr/bin/env python3
"""Drive TerrainMap on hidden display :313, one still per step, and log the pointer for the edit.
Run in the box: tools/box python3 .../tools/take.py"""
import json, math, os, shutil, subprocess, time
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.environ['DISPLAY'] = ':313'
DRV = W + '/wineprefix/drive_c/tmap'
ST = W + '/stills'
os.makedirs(ST, exist_ok=True)
n = 0; pos = (600, 420); scenes = {}; cur = None

def sh(*a): subprocess.run([str(x) for x in a], check=True)
def xdo(*a): sh('xdotool', *a)
def wait(s): time.sleep(s)
def shot():
    global n
    n += 1
    name = f's{n:04d}.png'
    sh('import', '-window', 'root', '-define', 'png:compression-level=1', f'{ST}/{name}')
    return name
def ev(**k):
    if cur is not None: scenes[cur].append(k)
def scene(i):
    global cur
    cur = i; scenes[i] = []
    ev(k='still', still=shot(), pos=pos); print('scene', i, flush=True)
def off():
    global cur
    cur = None
def at(f): ev(k='at', f=f)
def zoom(x, y, w, dur=0.8): ev(k='zoom', rect=[x, y, w], dur=dur)
def full(dur=0.8): zoom(0, 0, 960, dur)

def move(x, y, track=False, dur=None):
    global pos
    x0, y0 = pos
    d = math.hypot(x - x0, y - y0)
    dur = dur or min(1.3, 0.3 + d / 900)
    if cur is None:
        xdo('mousemove', x - 3, y - 2); xdo('mousemove', x, y); pos = (x, y); return
    frames = []
    steps = max(2, int(dur * (10 if track else 0))) if track else 1
    for s in range(1, steps + 1):
        f = s / steps; e = f * f * (3 - 2 * f)
        px, py = round(x0 + (x - x0) * e), round(y0 + (y - y0) * e)
        if s == steps:
            xdo('mousemove', x - 2, y - 1); wait(.05)
        xdo('mousemove', px, py); wait(.12 if track else .25)
        frames.append((f, shot()))
    ev(k='move', a=pos, b=(x, y), dur=dur, frames=frames)
    pos = (x, y)

def click(x, y, settle=1.2, dur=None, double=False):
    move(x, y, dur=dur); wait(.1)
    xdo('mousedown', 1); wait(.15); down = shot() if cur else None; xdo('mouseup', 1)
    if double:
        wait(.08); xdo('click', 1)
    wait(settle)
    ev(k='click', p=pos, down=down, after=shot() if cur else None, double=double)

def typ(text, cps=7):
    stills = []
    for ch in text:
        if ch == '\n': xdo('key', 'Return')
        else: xdo('type', '--delay', 0, '--', ch)
        wait(.12)
        if cur: stills.append(shot())
    ev(k='type', stills=stills, cps=cps)

def key(*k, settle=.6):
    xdo('key', '--delay', 80, *k); wait(settle)
    ev(k='show', still=shot() if cur else None, dur=.2) if cur else None

def drag(x1, y1, x2, y2, dur=1.4):
    global pos
    move(x1, y1); wait(.2)
    xdo('mousedown', 1); wait(.3)
    ev(k='click', p=pos, down=shot(), after=None)
    frames = []
    for s in range(1, 11):
        f = s / 10; e = f * f * (3 - 2 * f)
        xdo('mousemove', round(x1 + (x2 - x1) * e), round(y1 + (y2 - y1) * e)); wait(.15)
        frames.append((f, shot()))
    ev(k='move', a=(x1, y1), b=(x2, y2), dur=dur, frames=frames)
    pos = (x2, y2)
    xdo('mouseup', 1); wait(1.5)
    ev(k='show', still=shot(), dur=.3)

def setfield(x, y, text):
    click(x, y, settle=.3)
    xdo('click', '--repeat', 2, '--delay', 80, 1); wait(.2)
    key('End', settle=.1); key('shift+Home', settle=.3)
    typ(text, 5)

def fifo(cmd):
    with open(W + '/tools/fifo', 'w') as f: f.write(cmd + '\n')

def pixel(x, y):
    return subprocess.run(['import', '-window', 'root', '-crop', f'1x1+{x}+{y}', 'txt:-'], capture_output=True, text=True).stdout

def start_program():
    off()
    for attempt in range(3):
        fifo('tmap')
        for i in range(30):
            wait(1)
            if '(50,150,250)' in pixel(20, 28):
                break
        else:
            print('no legal note, again', pixel(20, 28), flush=True); fifo('kill'); wait(8); continue
        break
    else:
        raise SystemExit('program did not start')
    wait(2); move(100, 206); xdo('mousedown', 1); wait(.1); xdo('mouseup', 1); wait(3)
    move(355, 35); xdo('mousedown', 1); wait(.1); xdo('mouseup', 1); wait(1)
    move(687, 15); xdo('mousedown', 1); wait(.1); xdo('mouseup', 1); wait(2)

def remove(name):
    if os.path.isfile(os.path.join(DRV, name)): os.remove(os.path.join(DRV, name))

# ---- set up, off camera
for f in ('HILL.XYZ', 'PART.XYZ', 'TANK.TGC', 'TANK.GRD', 'TANK.TIN', 'TANK.CTO'): remove(f)
lines = open(W + '/input/HILL.XYZ', 'rb').read().split(b'\r\n')[:-1]
open(DRV + '/HILL.XYZ', 'wb').write(b''.join(l + b'\r\n' for l in lines[:-3]))
shutil.copy(W + '/input/GULLY.TXT', DRV + '/GULLY.TXT')
fifo('kill'); wait(8)
start_program()
move(600, 420)

scene('02'); at(.45); move(87, 60); at(.65); move(157, 60); at(.8); move(215, 90); off()
fifo('pad HILL.XYZ'); wait(6); xdo('key', 'ctrl+End'); wait(1.5)
scene('03'); zoom(0, 0, 680); at(.3); move(40, 120); at(.5); move(16, 250, dur=1.0); at(.62); move(44, 250); at(.74); move(84, 250); at(.9); move(200, 300)
scene('04'); zoom(0, 120, 480); at(.05); move(190, 330); xdo('mousemove', 190, 330)
typ(''.join(l.decode() + '\n' for l in lines[-3:]), 11)
at(.55); key('ctrl+s'); at(.8); full(); click(498, 16)
scene('05'); at(.15); click(17, 60); click(782, 121); zoom(0, 25, 480); at(.55); click(87, 60); zoom(0, 0, 560)
scene('06'); typ('HILL.XYZ'); at(.8); click(375, 219, settle=2); full()
scene('07'); zoom(150, 135, 660); at(.15); move(330, 250, track=True, dur=1.2); at(.45); move(520, 380, track=True, dur=1.6); at(.8); move(640, 230, track=True, dur=1.2)
scene('08'); full(); at(.12); move(440, 200); at(.35); move(405, 450, dur=1.6); at(.74); click(119, 60); zoom(0, 0, 560); typ('GULLY.TXT', 8); click(375, 219, settle=2)
scene('09'); full(); at(.05); click(17, 90, settle=2); zoom(240, 135, 560); at(.6); move(430, 260, track=True, dur=1.0); at(.85); move(400, 420, track=True, dur=1.4)
scene('10'); full(); at(.4); click(113, 90); click(480, 330, settle=1.5); at(.65); click(145, 90); drag(310, 228, 656, 462); move(700, 480)
scene('11'); zoom(120, 135, 720); at(.1); move(260, 435, track=True, dur=1.2); at(.45); move(420, 300, track=True, dur=1.5); at(.75); move(590, 265, track=True, dur=1.5)
scene('12'); full(); at(.05); click(157, 60); zoom(0, 70, 480); at(.45); move(230, 196, track=True); at(.62); setfield(112, 233, '90'); setfield(112, 258, '2'); click(221, 222, settle=2); full()
scene('13'); at(.1); zoom(200, 150, 640, 1.5); at(.35); move(520, 260, track=True); at(.62); move(435, 290, track=True, dur=1.2); at(.82); move(720, 460, track=True, dur=1.5)
scene('14'); full(); at(.1); click(285, 90); zoom(0, 90, 640); at(.55); click(137, 304); click(114, 439, settle=2); full()
scene('15'); zoom(380, 150, 420); at(.2); move(636, 190, track=True); at(.45); move(590, 242, track=True)
ev(k='at', f=.68); zoom(270, 270, 420, 1.0); move(430, 340, track=True, dur=.9); move(385, 470, track=True, dur=1.6)
scene('16'); zoom(130, 180, 640); at(.3); move(258, 435, track=True, dur=1.3); shutil.copy(f'{ST}/{shot()}', W + '/shots/z_barn.png')
scene('17'); zoom(230, 180, 640); move(590, 240, track=True, dur=1.8); shutil.copy(f'{ST}/{shot()}', W + '/shots/z_knoll.png'); at(.75); move(604, 262, track=True)
scene('18'); full(); at(.2); click(189, 60); zoom(0, 80, 560); at(.45); setfield(120, 180, '31'); setfield(281, 180, '21'); click(52, 234, settle=2.5); full()
scene('19'); at(.05); click(253, 90); zoom(0, 95, 480); at(.3); setfield(111, 155, '3'); at(.55); setfield(111, 207, '-60'); at(.8); click(57, 295); click(55, 343, settle=2); full()
scene('20'); at(.05); click(285, 90); zoom(0, 90, 640); click(137, 206); click(137, 304); click(137, 402); at(.5); click(94, 230); click(126, 298); click(100, 456); click(114, 439, settle=2); full()
scene('21'); at(.05); click(215, 90, settle=2); click(17, 90, settle=2); move(850, 470); zoom(60, 130, 840, 1.5); at(.45); move(590, 300); at(.75); move(455, 440)
shutil.copy(f'{ST}/{shot()}', ST + '/hero.png')
scene('22'); full(); click(253, 90); setfield(111, 207, '-70'); setfield(111, 258, '-30'); click(55, 343, settle=2); click(17, 90, settle=2); click(113, 90); click(480, 300, settle=2); zoom(150, 170, 660, 1.2); move(850, 470)
scene('23'); full(); at(.02); click(183, 90, settle=2); click(285, 90); click(137, 206); click(114, 439, settle=2)
at(.3); click(31, 37); click(47, 100); zoom(0, 0, 560); typ('TANK.TGC'); at(.75); click(375, 219, settle=2)
scene('24'); full(); at(.35); click(131, 37); click(157, 74); zoom(0, 0, 560); typ('TANK.GRD'); click(375, 219, settle=2); full()
scene('25'); at(.05); click(31, 37); click(45, 195, settle=2)
off(); fifo('kill'); wait(8); start_program()
scene('25b'); click(14, 37); click(32, 83); zoom(0, 0, 560); typ('TANK.TGC'); click(375, 219, settle=2); full(); click(782, 121); at(.75); click(285, 90); click(137, 304); click(114, 439, settle=2)
scene('26'); zoom(150, 135, 660, 1.5); at(.05); move(590, 250, track=True); at(.35); move(505, 300, track=True, dur=1.2); at(.55); move(415, 340, track=True, dur=1.2); at(.7); move(262, 430, track=True, dur=1.5); at(.9); full(2.0); move(760, 480)
off()
# the other two formats, off camera
for keys, name in ((('alt+t', 's'), 'TANK.TIN'), (('alt+c', 's'), 'TANK.CTO')):
    xdo('key', '--delay', 300, *keys); wait(1.5); xdo('type', name); xdo('key', 'Return'); wait(2)
json.dump(scenes, open(W + '/scenes.json', 'w'))
print('stills', n, sorted(f for f in os.listdir(DRV) if f.startswith(('TANK', 'HILL'))))
print('HILL same', open(DRV + '/HILL.XYZ', 'rb').read() == open(W + '/input/HILL.XYZ', 'rb').read())
