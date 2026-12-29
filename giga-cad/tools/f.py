#!/usr/bin/env python3
"""f.py = d.py plus: sw (reset stopwatch), t? (print C64 seconds since sw), txt (print text screen),
till:WORD,SEC (warp until the text screen at $0400 shows WORD in text mode; prints C64 seconds)."""
import os, sys, time, re
here = os.path.dirname(os.path.abspath(__file__))
src = open(here + '/d.py').read().split('for a in sys.argv[1:]: one(a)')
exec(src[0])
base = one
def screen():
    s = mem(0x400, 0x7e7)
    t = ''.join(chr(96 + c) if 1 <= c <= 26 else (chr(c) if 32 <= c < 96 else ' ') for c in (b & 127 for b in s))
    return [t[i:i + 40] for i in range(0, 1000, 40)]
def bitmap(): 
    m = re.search(r'>C:d011  ([0-9a-f]{2})', mon('bank io;m d011 d011')); return bool(int(m.group(1), 16) & 32)
def clock():
    v = mon('stopwatch'); n = re.findall(r'Stopwatch:\s+(\d+)', v)
    return v.strip() if not n else '%.0f s C64 (%s cycles)' % (int(n[-1]) / 985248.0, n[-1])
def one(a):
    c, _, v = a.partition(':')
    if c == 'sw': mon('stopwatch reset')
    elif c == 't?': print('time', clock())
    elif c == 'txt': print('\n'.join(l.rstrip() for l in screen() if l.strip()))
    elif c == 'till':
        word, _, sec = v.partition(','); warp(True); t = time.time(); hit = False
        while time.time() - t < float(sec or 300):
            time.sleep(1.5)
            if not bitmap() and any(word in l.lower() for l in screen()): hit = True; break
        print('till', word, 'hit' if hit else 'TIMEOUT', clock(), 'host %.0f s' % (time.time() - t)); warp(False); time.sleep(0.7)
    elif c == 'bm':
        warp(True); t = time.time()
        while time.time() - t < float(v or 120):
            time.sleep(1.5)
            if bitmap(): break
        print('bitmap', bitmap(), 'host %.0f s' % (time.time() - t)); time.sleep(3); warp(False); time.sleep(0.7)
    else: base(a)
for a in sys.argv[1:]: one(a)
