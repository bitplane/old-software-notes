#!/usr/bin/env python3
"""drive the emulator on :362 like a person: smooth pointer, typed text. Steps:
  c X Y (click)  dc X Y  rc X Y  m X Y  k KEY...  t TEXT  s SECONDS
  drv.py NAME step step ...   then saves shots/NAME.png"""
import os, sys, time, subprocess, math
W = os.path.expanduser('~/work/roadeng-early')
env = dict(os.environ, DISPLAY=':362')
def x(*a): subprocess.run(['xdotool', *map(str, a)], env=env, check=True)
pos = None
def load():
    global pos
    try: pos = list(map(int, open(W + '/out/pos').read().split()))
    except Exception: home()
def save(): open(W + '/out/pos', 'w').write('%d %d' % tuple(pos))
def home():
    global pos
    for i in range(24): x('mousemove_relative', '--', -60, -60); time.sleep(.02)
    pos = [0, 0]; save()
def move(tx, ty, speed=600.0):
    global pos
    sx, sy = pos
    d = math.hypot(tx - sx, ty - sy)
    if d < 1: return
    dur = min(max(d / speed, .25), 1.1)
    n = max(int(dur * 40), 1)
    t0 = time.time()
    for i in range(1, n + 1):
        u = i / n; u = u * u * (3 - 2 * u)
        nx, ny = round(sx + (tx - sx) * u), round(sy + (ty - sy) * u)
        dx, dy = nx - pos[0], ny - pos[1]
        if dx or dy: x('mousemove_relative', '--', dx, dy); pos = [nx, ny]
        w = t0 + dur * i / n - time.time()
        if w > 0: time.sleep(w)
    save()
def btn(b=1):
    x('mousedown', b); time.sleep(.11); x('mouseup', b)
def key(k):
    x('keydown', k); time.sleep(.07); x('keyup', k); time.sleep(.09)
def typ(s, cps=.13):
    for ch in s:
        x('type', '--delay', '0', '--', ch); time.sleep(cps)
def step(s):
    a = s.split()
    c = a[0]
    if c in ('c', 'dc', 'rc', 'm'):
        move(int(a[1]), int(a[2])); time.sleep(.12)
        if c == 'c': btn()
        elif c == 'dc': btn(); time.sleep(.1); btn()
        elif c == 'rc': btn(3)
    elif c == 'g':
        move(int(a[1]), int(a[2])); time.sleep(.2); x('mousedown', 1); time.sleep(.2); move(int(a[3]), int(a[4]), 300); time.sleep(.2); x('mouseup', 1)
    elif c == 'k':
        for k in a[1:]: key(k)
    elif c == 't': typ(s[2:])
    elif c == 's': time.sleep(float(a[1]))
    elif c == 'home': home()
def shot(n):
    subprocess.run(['import', '-window', 'root', W + '/shots/%s.png' % n], env=env, check=True)
if __name__ == '__main__':
    load()
    for s in sys.argv[2:]:
        step(s); time.sleep(.35)
    shot(sys.argv[1])
