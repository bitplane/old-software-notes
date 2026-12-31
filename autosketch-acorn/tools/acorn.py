#!/usr/bin/env python3
"""acorn.py - mouse and keyboard for RISC OS in RPCEmu on a hidden X display (XTest), at a human pace.
Coordinates are RISC OS screen pixels from the top left (the RPCEmu window sits at 0,0; its menu bar is TOP lines high).
As a command:  acorn.py c:X,Y a:X,Y n:X,Y d:X,Y m:X,Y g:X1,Y1,X2,Y2 k:KEY+KEY t:TEXT w:SECS s:NAME
(c Select, a Adjust, n Menu, d double, m move, g drag, k key, t type, w wait, s picture of the screen into $W/shots).
As a module: move(), click(), drag(), key(), typed(), shot(); clicks and times are kept in LOG."""
import ctypes, math, os, subprocess, sys, time
W = os.environ.get('W') or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DISP = ':' + os.environ.get('DN', '2719'); TOP = int(os.environ.get('TOP', '20'))
SIZE = os.environ.get('MODE', '640x480')
X = ctypes.CDLL('libX11.so.6'); T = ctypes.CDLL('libXtst.so.6'); P = ctypes.c_void_p
X.XOpenDisplay.restype = P; X.XFlush.argtypes = [P]; X.XStringToKeysym.restype = ctypes.c_ulong
X.XKeysymToKeycode.argtypes = [P, ctypes.c_ulong]; X.XKeysymToKeycode.restype = ctypes.c_ubyte
I, U = ctypes.c_int, ctypes.c_ulong
T.XTestFakeMotionEvent.argtypes = [P, I, I, I, U]; T.XTestFakeButtonEvent.argtypes = [P, ctypes.c_uint, I, U]; T.XTestFakeKeyEvent.argtypes = [P, ctypes.c_uint, I, U]
d = X.XOpenDisplay(DISP.encode())
if not d: sys.exit('no display ' + DISP)
SHIFTED = dict(zip('~!@#$%^&*()_+{}|:"<>?', "`1234567890-=[]\\;',./"))
NAMES = {' ': 'space', '`': 'grave', '-': 'minus', '=': 'equal', '[': 'bracketleft', ']': 'bracketright', '\\': 'backslash', ';': 'semicolon', "'": 'apostrophe', ',': 'comma', '.': 'period', '/': 'slash'}
LOG = dict(clicks=[])
def code(n): return X.XKeysymToKeycode(d, X.XStringToKeysym(NAMES.get(n, n).encode()))
def raw(n, on): T.XTestFakeKeyEvent(d, code(n), on, 0); X.XFlush(d)
def key(s, hold=.13):
    *m, k = s.split('+')
    for i in m: raw(i, 1); time.sleep(.09)
    raw(k, 1); time.sleep(hold); raw(k, 0); time.sleep(.08)
    for i in reversed(m): raw(i, 0); time.sleep(.06)
def typed(t, gap=.13):
    for c in t:
        if c in SHIFTED: key('Shift_L+' + NAMES.get(SHIFTED[c], SHIFTED[c]))
        elif c.isupper(): key('Shift_L+' + c.lower())
        else: key(c)
        time.sleep(gap)
def put(x, y): T.XTestFakeMotionEvent(d, -1, round(x), round(y) + TOP, 0); X.XFlush(d); LOG.setdefault('path', []).append([time.time(), round(x, 1), round(y, 1)])
def pos():
    try: return tuple(map(float, open(W + '/pos.txt').read().split()))
    except Exception: return (480., 270.)
def move(x, y, t=None):
    x0, y0 = pos(); L = math.hypot(x - x0, y - y0); t = t or (.18 + .13 * math.log2(1 + L / 14)); n = max(2, int(t * 60)); t0 = time.time()
    for i in range(1, n + 1):
        u = i / n; e = u * u * (3 - 2 * u); put(x0 + (x - x0) * e, y0 + (y - y0) * e); w = t0 + t * i / n - time.time()
        if w > 0: time.sleep(w)
    open(W + '/pos.txt', 'w').write(f'{x} {y}'); time.sleep(.1)
def btn(b, on): T.XTestFakeButtonEvent(d, b, on, 0); X.XFlush(d)
def click(x, y, b=1, t=None, after=.3):
    move(x, y, t); time.sleep(.08); LOG['clicks'].append([time.time(), x, y]); btn(b, 1); time.sleep(.11); btn(b, 0); time.sleep(after)
def adjust(x, y, **k): click(x, y, 3, **k)
def menu(x, y, **k): click(x, y, 2, **k)
def drag(x1, y1, x2, y2, b=1, t=None):
    move(x1, y1); LOG['clicks'].append([time.time(), x1, y1]); btn(b, 1); time.sleep(.35); move(x2, y2, t); time.sleep(.3); btn(b, 0); time.sleep(.3)
def shot(n):
    subprocess.run(['import', '-display', DISP, '-window', 'root', '-crop', f'{SIZE}+0+{TOP}', '+repage', f'{W}/shots/{n}.png'], timeout=30)
def do(c):
    k, _, a = c.partition(':'); v = [float(q) for q in a.split(',')] if k in ('m', 'c', 'a', 'n', 'd', 'g', 'G', 'w') else []
    if k == 'm': move(*v)
    elif k in 'can': click(*v, b={'c': 1, 'a': 3, 'n': 2}[k])
    elif k == 'd': click(*v, after=.05); click(*v, t=.05)
    elif k in 'gG': drag(*v, b=1 if k == 'g' else 3)
    elif k == 'k': key(a)
    elif k == 't': typed(a, .08)
    elif k == 'w': time.sleep(v[0])
    elif k == 's': shot(a)
    else: sys.exit('what is ' + c)
    time.sleep(.05)
if __name__ == '__main__':
    for c in sys.argv[1:]: do(c)
