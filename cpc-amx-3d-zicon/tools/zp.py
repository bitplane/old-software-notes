"""zp.py: find and move the Zicon pointer. Coordinates are those of the 768x540 screenshot (tip of the arrow).
Import in the box:  from zp import *   (needs DISPLAY). CPC graphics x = sx-64, y = 470-sy."""
import subprocess as sp, time, io, os
from PIL import Image
def win(): return sp.run("xdotool search --name '^Caprice32' | tail -1", shell=True, capture_output=True, text=True).stdout.strip()
W = win()
def grab(save=None):
    b = sp.run(['import', '-window', W, 'png:-'], capture_output=True).stdout
    if save: open(save, 'wb').write(b)
    return Image.open(io.BytesIO(b)).convert('L')
def find(im=None):
    im = im or grab(); p = im.load(); w, h = im.size; best = (0, None)
    pts = []
    for k in range(7):
        pts += [(-1, 2*k, 1), (k+1, 2*k, 1)] + [(i, 2*k, 0) for i in range(k+1)]
    for y in range(66, h-15):
        for x in range(60, w-9):
            if p[x, y] > 60 or p[x-1, y] < 200: continue
            s = 0
            for dx, dy, white in pts:
                v = p[x+dx, y+dy]
                s += (v > 200) if white else (v < 60)
            if s > best[0]: best = (s, (x, y))
    return best[1] if best[0] >= len(pts)-4 else None
def key(k, t):
    sp.run(['xdotool', 'keydown', k]); time.sleep(t); sp.run(['xdotool', 'keyup', k]); time.sleep(.15)
def hold(keys, t):
    for k in keys: sp.run(['xdotool', 'keydown', k])
    time.sleep(t)
    for k in keys: sp.run(['xdotool', 'keyup', k])
    time.sleep(.2)
def goto(tx, ty, tol=10, tries=30):
    for n in range(tries):
        pos = find()
        if pos is None: key(*[('Up', .15), ('Right', .25), ('Down', .07), ('Left', .1)][n % 4]); continue     # hidden at a screen edge
        dx, dy = tx-pos[0], ty-pos[1]
        if abs(dx) <= tol and abs(dy) <= tol: return pos
        if abs(dx) > tol: key('Right' if dx > 0 else 'Left', max(.01, (abs(dx)-14)/255))
        if abs(dy) > tol: key('Down' if dy > 0 else 'Up', max(.005, (abs(dy)-15)/460))
    return find()
def joyfire(k, t=.2, wait=1.0): key(k, t); time.sleep(wait)
def execute(w=1.0): joyfire('x', .2, w)
def cancel(w=1.0): joyfire('z', .2, w)
def move(w=1.0): joyfire('Next', .2, w)
def click(x, y, w=1.0): p = goto(x, y); execute(w); return p
def lit(x0, x1):
    """which row of an open pull-down menu is inverted (0 = top), or None"""
    im = grab(); p = im.load()
    for i in range(6):
        y0 = 131 + 16*i
        black = sum(p[x, y] < 60 for x in range(x0, x1) for y in range(y0, y0+15))
        if black > (x1-x0)*15*.5: return i
def is_open(x0):
    p = grab().load()
    return sum(p[x, 228] < 60 for x in range(x0, x0+84)) > 80          # the menu's bottom edge over the white canvas
def menu(header_x, row, w=1.5):
    """open the pull-down at (header_x, 108) and pick row 0..5 (an open menu shows no pointer, only a highlight)"""
    x0 = {140: 82, 448: 394, 560: 506, 660: 602}[header_x]
    for again in range(3):
        goto(header_x, 112, tol=6); key('x', .12); time.sleep(1.0)
        if is_open(x0): break
        time.sleep(2)
    else: print('menu did not stay open'); return False
    for want in [row]:
        for n in range(24):
            i = lit(x0, x0+84)
            if i == want: break
            key('Up' if (i is not None and i > want) else 'Down', .005); time.sleep(.3)
        print('row', i)
        if i != want: print('row not reached'); return False
    execute(w); return True
