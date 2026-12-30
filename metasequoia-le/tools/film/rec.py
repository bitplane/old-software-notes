#!/usr/bin/env python3
"""The take, as stills: one per screen change and per step of a drag, with the pointer's targets logged.
Run in tools/box: rec.py PART...   (1 bowl, 2 pestle, 3 board and save, 4 restart and reopen, 5 turntable)"""
import json, os, struct, subprocess as sp, sys, time, zlib
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.environ['DISPLAY'] = ':391'
LOG = W + '/take/log.json'
S = json.load(open(LOG)) if os.path.exists(LOG) else dict(ev=[], n=0, last=None, mode='none', p=[640, 400], parts={})
SIZE = [1280, 720]; PARK = (1000, 712)
def x(*a): sp.run(['xdotool', *map(str, a)], check=True, timeout=30)
def grab():
    return sp.run(['import', '-window', 'root', '-crop', '%dx%d+0+0' % tuple(SIZE), '+repage', '-depth', '8', 'rgb:-'], stdout=sp.PIPE, check=True, timeout=30).stdout
def png(path, raw):
    w, h = SIZE; row = w * 3
    data = b''.join(b'\0' + raw[y * row:(y + 1) * row] for y in range(h))
    chunk = lambda t, d: struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d))
    open(path, 'wb').write(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0)) + chunk(b'IDAT', zlib.compress(data, 1)) + chunk(b'IEND', b''))
def black(raw):                                     # a solid black patch: Wine's repainting fault
    row = SIZE[0] * 3; pat = bytes(72)
    for y in range(24, SIZE[1] - 20, 6):
        i = raw.find(pat, y * row, (y + 1) * row)
        if i >= 0 and all(raw[i + k * row:i + k * row + 72] == pat for k in (4, 8, 12)): return (i % row // 3, y)
    return None
def real(px, py): x('mousemove', px, py)
def tap(px, py):
    real(px, py); time.sleep(.15); x('mousedown', 1); time.sleep(.1); x('mouseup', 1)
def fix(): real(*PARK); time.sleep(1.0)
def ev(*a): S['ev'].append(list(a))
def still(repair=True, kind='frame', at=None):
    raw = grab()
    if repair and False:
        for i in range(2):
            b = black(raw)
            if not b: break
            print('patch at', b, 'in', S['mode']); fix(); raw = grab()
        if black(raw): print('STILL PATCHED', S['n'])
    h = '%08x' % zlib.crc32(raw)
    if h == S.get('h'): f = S['last']
    else:
        S['n'] += 1; f = '%04d.png' % S['n']; png(W + '/take/' + f, raw); S['h'] = h; S['last'] = f
    ev(kind, f, *(at or []))
def line(n): ev('line', n); print('line', n, 'at frame', S['n'], flush=True)
def cam(cx, cy, w, dur=1.0): ev('cam', cx, cy, w, dur)
def move(px, py): ev('move', px, py); S['p'] = [px, py]; real(px, py)
def hover(px, py): move(px, py); time.sleep(1.2); still(False)
def click(px, py, settle=1.0, park=True, repair=True):
    move(px, py); time.sleep(.15); ev('press', px, py); x('mousedown', 1); time.sleep(.1); x('mouseup', 1)
    time.sleep(.15)
    if park: real(*PARK)
    time.sleep(settle); still(repair)
def menu(px, py, settle=.8): click(px, py, settle, park=False, repair=False)
def drag(a, b, c, d, btn=1, n=18, settle=.8):
    move(a, b); time.sleep(.2); ev('press', a, b, btn); x('mousedown', btn); time.sleep(.25)
    for i in range(1, n + 1):
        px, py = round(a + (c - a) * i / n), round(b + (d - b) * i / n); real(px, py); time.sleep(.12); still(False, 'drag', [px, py])
    S['p'] = [c, d]; x('mouseup', btn); time.sleep(.2); real(*PARK); time.sleep(settle); still()
def keys(*k, settle=.6, repair=True): x('key', '--delay', 100, *k); time.sleep(settle); still(repair)
def typed(s):
    x('key', '--delay', 80, 'End', 'shift+Home'); time.sleep(.2); still(False)
    for c in s: x('type', '--', c); time.sleep(.12); still(False, 'type')
def rest(s): ev('wait', s)
exec(open(W + '/scripts/parts.py').read())

for p in sys.argv[1:]:
    if p in S['parts']: S['ev'] = S['ev'][:S['parts'][p]]
    S['parts'][p] = len(S['ev'])
    try: globals()['part' + p]()
    finally: json.dump(S, open(LOG, 'w'))
    print('part', p, 'done, frames', S['n'])
