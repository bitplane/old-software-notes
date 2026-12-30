#!/usr/bin/env python3
"""Drive the guest. Coordinates are guest (800x600) pixels. Library and command line:
g.py click x y : key alt+f : shot NAME : sleep 2   (commands separated by ':')"""
import os, subprocess, sys, time, math
W = os.environ['FILM_WORK']
OX, OY, GW, GH = 320, 280, 800, 600     # where the guest screen sits on the X screen
ENV = dict(os.environ, DISPLAY=':360')
def x(*a): subprocess.run(['xdotool', *map(str, a)], env=ENV, check=True, timeout=20)
def sl(t): time.sleep(t)
def pos(): return list(map(int, open(W + '/mouse.pos').read().split()))
def setpos(px, py): open(W + '/mouse.pos', 'w').write('%d %d' % (px, py))
def rel(dx, dy): x('mousemove_relative', '--', dx, dy)
def move(px, py, dur=None):
    """glide at a human pace, eased, in small relative steps (Windows mouse acceleration is off)"""
    x0, y0 = pos(); d = math.hypot(px - x0, py - y0)
    if d < 1: return
    if dur is None: dur = min(1.0, .25 + d / 700)
    n = max(int(dur * 60), int(d / 9) + 1); t0 = time.time(); cx, cy = x0, y0
    for i in range(1, n + 1):
        u = i / n; v = u * u * (3 - 2 * u)
        nx, ny = round(x0 + (px - x0) * v), round(y0 + (py - y0) * v)
        if nx != cx or ny != cy: rel(nx - cx, ny - cy); cx, cy = nx, ny
        left = t0 + i * dur / n - time.time()
        if left > 0: sl(left)
    setpos(px, py)
def home():
    for _ in range(24): rel(-50, -50); sl(.012)
    sl(.1); setpos(0, 0)
def down(b=1): x('mousedown', b)
def up(b=1): x('mouseup', b)
def click(px=None, py=None, dur=None, b=1):
    if px is not None: move(px, py, dur)
    sl(.2); down(b); sl(.14); up(b); sl(.2)
def dbl(px=None, py=None, dur=None):
    if px is not None: move(px, py, dur)
    sl(.2)
    for _ in range(2): down(); sl(.06); up(); sl(.07)
    sl(.2)
def drag(x1, y1, x2, y2, dur=None, dur2=None):
    move(x1, y1, dur); sl(.2); down(); sl(.25); move(x2, y2, dur2 or max(.6, math.hypot(x2 - x1, y2 - y1) / 350)); sl(.25); up(); sl(.3)
def key(*ks, gap=.15):
    for k in ks: x('key', '--delay', 70, k); sl(gap)
def typ(s, gap=.11):
    for c in s: x('type', '--delay', 0, '--', c); sl(gap)
def shot(name, root=False):
    a = ['import', '-window', 'root']
    if not root: a += ['-crop', '%dx%d+%d+%d' % (GW, GH, OX, OY), '+repage']
    subprocess.run(a + [W + '/shots/' + name + '.png'], env=ENV, check=True, timeout=30)
def run(c):
    op, a = c[0], c[1:]
    if op in ('click', 'dbl', 'move'): {'click': click, 'dbl': dbl, 'move': move}[op](*map(int, a[:2]))
    elif op == 'drag': drag(*map(int, a[:4]))
    elif op == 'key': key(*a)
    elif op == 'type': typ(a[0])
    elif op == 'sleep': sl(float(a[0]))
    elif op == 'shot': shot(*a)
    elif op == 'home': home()
    else: sys.exit('unknown ' + op)
    sl(.1)
if __name__ == '__main__':
    cmds, cur = [], []
    for arg in sys.argv[1:]:
        if arg == ':': cmds.append(cur); cur = []
        else: cur.append(arg)
    cmds.append(cur)
    for c in cmds:
        if c: run(c)
