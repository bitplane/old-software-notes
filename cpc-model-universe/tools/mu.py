#!/usr/bin/env python3
"""Drive Model Universe's design mode (keyboard control) by reading the CURSOR x,y,z off the screen.  Run in the box, DISPLAY set.
mu.py STEP...   steps:  to:X,Y,Z  anchor  line  del  k:KEYSYM[*n]  s:SECONDS  shot:FILE  text:STRING
"""
import os, sys, time, subprocess, json
def x(*a): subprocess.run(['xdotool', *a], check=True)
def hold(k, t=.02, shift=False, after=.15):
    if shift: x('keydown','Shift_L'); time.sleep(.06)
    x('keydown', k); time.sleep(t); x('keyup', k)
    if shift: time.sleep(.04); x('keyup','Shift_L')
    time.sleep(after)
def tap(k, after=.3): hold(k, .08, after=after)
win = subprocess.run(['xdotool','search','--name','^Caprice32'], capture_output=True, text=True).stdout.split()[-1]
FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'glyphs.json')
G = json.load(open(FILE)) if os.path.exists(FILE) else {}
def cells():
    raw = subprocess.run(['import','-window',win,'-crop','112x48+432+433','+repage','-depth','8','gray:-'], capture_output=True).stdout
    for row in range(3):
        yield [''.join('1' if raw[(row*16+2*j)*112 + c*16 + 2*i] > 128 else '0' for j in range(8) for i in range(8)) for c in range(7)]
def read():
    out = []
    for r in cells():
        s = ''.join('' if set(g)=={'0'} else G.get(g,'?') for g in r[1:6])
        out.append(s)
    return out
def val(i):
    for n in range(5):
        s = read()[i]; time.sleep(.25); s = s if read()[i] == s else "?"   # not mid-redraw
        if '?' not in s: return int(s.replace('+',''))
        time.sleep(.2)
    raise SystemExit('unreadable %r (learn glyphs)' % (read(),))
def goto(axis, target):
    for n in range(600):
        v = val(axis); d = target - v
        if not d: return
        key, shift = [('Right' if d>0 else 'Left', False), ('Up' if d>0 else 'Down', False), ('Down' if d>0 else 'Up', True)][axis]
        if abs(d) > 45: hold(key, min(1.6, .6 + abs(d)/400), shift, .4)
        else: hold(key, .02, shift, .12)
    raise SystemExit('cannot reach axis %d = %d' % (axis, target))
if __name__ == '__main__':
    for a in sys.argv[1:]:
        c, _, v = a.partition(':')
        if c == 'to':
            for i, t in enumerate(map(int, v.split(','))): goto(i, t)
        elif c in ('anchor','line','del'): tap({'anchor':'KP_8','line':'KP_7','del':'KP_9'}[c], 1.0)
        elif c == 'k':
            k, _, n = v.partition('*')
            for i in range(int(n or 1)): tap(k, .5)
        elif c == 's': time.sleep(float(v))
        elif c == 'shot': subprocess.run(['import','-window',win,v], check=True)
        elif c == 'read': print(read())
