#!/usr/bin/env python3
"""g.py CMD... - drive GIGA-CAD Plus in VICE (run inside tools/box). Commands, in order:
 go:X,Y  move the joystick cursor to screenshot pixel X,Y    c:X,Y  go there and press fire
 m:X     click the menu-bar item at pixel column X
 f  fire     j:DIR:SEC  hold joystick (up down left right)   k:KEY  tap a key (xdotool name)   h:KEY:SEC  hold a key
 t:TEXT  type     w:SEC  wait     warp  toggle warp          s:NAME  screenshot shots/NAME.png
 where  print cursor position
Display from $D (default 132), work folder from $W."""
import os, sys, time, subprocess, io
from PIL import Image
W = os.environ.get('W', os.path.expanduser('~/work/giga-cad-plus'))
os.environ['DISPLAY'] = ':' + os.environ.get('D', '132')
def x(*a): return subprocess.run(['xdotool', *a], capture_output=True, text=True).stdout.strip()
win = x('search', '--name', r'VICE \(C64SC\)').split()[-1]
x('windowactivate', '--sync', win); x('windowfocus', win)
KEY = dict(up='KP_Divide', down='KP_Multiply', left='KP_Subtract', right='KP_Add', fire='KP_Enter')
def hold(keys, sec):
    for k in keys: x('keydown', k)
    time.sleep(sec)
    for k in keys: x('keyup', k)
def tap(k): hold(k.split('+') if len(k) > 1 else [k], 0.12); time.sleep(0.18)
def grab():
    png = subprocess.run(['import', '-window', win, '-crop', '720x544+0+0', '+repage', 'png:-'], capture_output=True).stdout
    return Image.open(io.BytesIO(png)).convert('RGB')
def find(im):
    g = im.convert('L').load(); hits = []
    D = lambda x, y: g[x, y] < 150 and 66 <= x < 702
    for y in range(114, 505):
        for i in range(66, 702):
            if not (D(i-8, y) and D(i+8, y) and D(i, y+8) and D(i-4, y) and D(i+4, y) and D(i, y+4)): continue
            up = D(i, y-4) and D(i, y-8)
            if not up and y > 125: continue
            if sum(not D(a, b) for a, b in ((i-13, y), (i+13, y), (i, y+13), (i, y-13))) < 2 and y > 130: continue
            low = sum(not D(i+a, y+b) for a, b in ((-5, 5), (6, 5)))
            high = sum(not D(i+a, y+b) for a, b in ((-5, -5), (6, -5)))
            if low + (high if y > 125 else 2) < 3: continue
            hits.append((i, y))
    return hits
def warping():
    png = subprocess.run(['import', '-window', 'root', '-crop', '6x4+214+648', '+repage', 'png:-'], capture_output=True).stdout
    r, g_, b = Image.open(io.BytesIO(png)).convert('RGB').getpixel((2, 2))
    return g_ > 120 and r < 120
def setwarp(on):
    for i in range(4):
        if warping() == on: return
        x('keydown', 'Alt_L', 'key', 'w', 'keyup', 'Alt_L'); time.sleep(0.5)
    print('warp stuck')
def cursor():
    h = find(grab())
    return h[0] if h else None
TOL = int(os.environ.get('TOL', '1'))
SP = W + '/speed'
def go(tx, ty):
    try: speed = float(open(SP).read())
    except Exception: speed = 80.0
    end = time.time() + 25; miss = 0; boost = 1.0; prev = None
    while time.time() < end:
        time.sleep(0.15); c = cursor()
        if c: miss = 0
        if c is None:
            miss += 1
            if miss > 14: print('cursor not found'); return False
            k = 'down' if miss < 4 else 'left' if miss < 7 else 'up' if miss < 10 else 'right'
            hold([KEY[k]], 0.06 if miss < 4 else 0.12); time.sleep(0.2); continue
        dx, dy = tx - c[0], ty - c[1]
        if prev:
            moved = abs(c[0]-prev[0][0]) + abs(c[1]-prev[0][1])
            if moved: speed = max(60, min(1500, 0.5*speed + 0.5*moved/prev[1])); boost = 1.0
            else: boost = min(boost*1.6, 12)
        if abs(dx) <= TOL and abs(dy) <= TOL: break
        if abs(dx) > TOL: d, k = dx, 'right' if dx > 0 else 'left'
        else: d, k = dy, 'down' if dy > 0 else 'up'
        t = max(0.015, min(1.2, abs(d) / speed * (0.5 if abs(d) < 30 else 0.75))) * boost
        if os.environ.get('V'): print(c, k, round(t, 3), round(speed), flush=True)
        hold([KEY[k]], t); prev = (c, t)
    open(SP, 'w').write(str(speed))
    c = cursor(); print('at', c)
    return bool(c) and abs(tx-c[0]) <= max(TOL, 4) and abs(ty-c[1]) <= max(TOL, 4)
def fire(): hold([KEY['fire']], 0.5); time.sleep(0.6)
for a in sys.argv[1:]:
    c, _, v = a.partition(':')
    if c == 'go': go(*map(int, v.split(',')))
    elif c == 'c':
        if go(*map(int, v.split(','))): fire()
        else: sys.exit('no click: cursor not at ' + v)
    elif c == 'm':
        if not go(int(v), 118): sys.exit('no click: menu ' + v)
        hold([KEY['up']], 0.15)
        time.sleep(0.3); fire()
    elif c == 'f': fire()
    elif c == 'j': d, s = v.split(':'); hold([KEY[i] for i in d.split('+')], float(s)); time.sleep(0.2)
    elif c == 'k': tap(v)
    elif c == 'h': k, s = v.split(':'); hold(k.split('+') if len(k) > 1 else [k], float(s)); time.sleep(0.5)
    elif c == 't':
        for ch in v: tap({' ': 'space', '.': 'period', '-': 'minus', '+': 'plus', ':': 'colon', ',': 'comma', '=': 'equal', '*': 'asterisk'}.get(ch, ch))
    elif c == 'w': time.sleep(float(v))
    elif c == 'won': setwarp(True)
    elif c == 'woff': setwarp(False)
    elif c == 'warp': x('keydown', 'Alt_L', 'key', 'w', 'keyup', 'Alt_L'); time.sleep(0.3)
    elif c == 'where': print(cursor())
    elif c == 's': grab().save(f'{W}/shots/{v}.png')
