#!/usr/bin/env python3
"""Drive the guest. Coordinates are guest (800x600) pixels.
g.py cmd args ; several commands separated by ':'"""
import os, subprocess, sys, time
W = os.environ.get('OC_W') or os.path.expanduser('~/work/landscape-3d-btw')
# where the guest screen sits inside the 1280x960 X screen
OX, OY = map(int, os.environ.get('OC_OFF', '320,280').split(','))
GW, GH = map(int, os.environ.get('OC_SIZE', '800,600').split(','))
env = dict(os.environ, DISPLAY=':' + os.environ.get('OC_DISP', '2738'))
def x(*a):
    subprocess.run(['xdotool'] + [str(i) for i in a], env=env, check=True)
def rel(dx, dy, step=25):
    while dx or dy:
        sx = max(-step, min(step, dx)); sy = max(-step, min(step, dy))
        x('mousemove_relative', '--', sx, sy); time.sleep(.012)
        dx -= sx; dy -= sy
def pos():
    try: return tuple(map(int, open(W + '/mouse.pos').read().split()))
    except Exception: return None
def setpos(px, py): open(W + '/mouse.pos', 'w').write('%d %d' % (px, py))
def home():
    for _ in range(22): x('mousemove_relative', '--', -50, -50); time.sleep(.012)
    time.sleep(.1); setpos(0, 0)
def move(px, py):
    home()
    rel(px, py); setpos(px, py); time.sleep(.25)
def shot(name, crop=True):
    p = W + '/shots/' + name + '.png'
    a = ['import', '-window', 'root']
    if crop: a += ['-crop', '%dx%d+%d+%d' % (GW, GH, OX, OY), '+repage']
    subprocess.run(a + [p], env=env, check=True)
def run(c):
    op, a = c[0], c[1:]
    if op == 'move': move(int(a[0]), int(a[1]))
    elif op in ('click', 'rclick', 'dclick'):
        move(int(a[0]), int(a[1]))
        b = 3 if op == 'rclick' else 1
        for _ in range(2 if op == 'dclick' else 1):
            x('mousedown', b); time.sleep(.08); x('mouseup', b); time.sleep(.08)
    elif op in ('to', 'tc'):   # relative from where we are (pointer may be clipped)
        px, py = pos(); rel(int(a[0]) - px, int(a[1]) - py, 12); setpos(int(a[0]), int(a[1])); time.sleep(.35)
        if op == 'tc': x('mousedown', 1); time.sleep(.08); x('mouseup', 1)
    elif op == 'dbl':       # double click where we are
        for _ in range(2):
            x('mousedown', 1); time.sleep(.05); x('mouseup', 1); time.sleep(.05)
    elif op == 'here':      # click without moving
        x('mousedown', 1); time.sleep(.08); x('mouseup', 1)
    elif op == 'rhere':
        x('mousedown', 3); time.sleep(.08); x('mouseup', 3)
    elif op == 'down': x('mousedown', 1); time.sleep(.15)
    elif op == 'up': x('mouseup', 1); time.sleep(.15)
    elif op == 'drag':
        x1, y1, x2, y2 = map(int, a[:4])
        move(x1, y1); x('mousedown', 1); time.sleep(.2)
        rel(x2 - x1, y2 - y1, 10); setpos(x2, y2); time.sleep(.3); x('mouseup', 1)
    elif op == 'drag':
        x1, y1, x2, y2 = map(int, a); move(x1, y1); x('mousedown', 1); time.sleep(.3); rel(x2 - x1, y2 - y1, 8); setpos(x2, y2); time.sleep(.3); x('mouseup', 1)
    elif op == 'by':
        dx, dy = int(a[0]), int(a[1]); rel(dx, dy, 10)
        p = pos() or (0, 0); setpos(p[0] + dx, p[1] + dy); time.sleep(.2)
    elif op == 'key':
        for k in a: x('key', '--delay', 60, k); time.sleep(.15)
    elif op == 'type': x('type', '--delay', 90, a[0]); time.sleep(.2)
    elif op == 'sleep': time.sleep(float(a[0]))
    elif op == 'shot': shot(a[0])
    else: sys.exit('unknown ' + op)
    time.sleep(.15)
cmds, cur = [], []
for arg in sys.argv[1:]:
    if arg == ':': cmds.append(cur); cur = []
    else: cur.append(arg)
cmds.append(cur)
for c in cmds:
    if c: run(c)
