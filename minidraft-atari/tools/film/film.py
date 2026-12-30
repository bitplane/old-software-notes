#!/usr/bin/env python3
"""film.py WORK TAKE [--rehearse] [--to CUE] - draws the smokehouse in MiniDraft while Hatari records TAKE.avi.
All waiting is counted in recorded (emulated) frames, so a busy machine can't upset the pace.
Writes TAKE-marks.json: for each cue its first and last frame, and the zoom views chosen on the way."""
import ctypes, json, math, os, subprocess, sys, time, wave
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from frames import Frames

W, TAKE = sys.argv[1], sys.argv[2]
REHEARSE = '--rehearse' in sys.argv
LAST = sys.argv[sys.argv.index('--to') + 1] if '--to' in sys.argv else '99'
HZ = 71.47
os.makedirs(W + '/shots', exist_ok=True)
DISP = ':307'
X = ctypes.CDLL('libX11.so.6'); T = ctypes.CDLL('libXtst.so.6'); P = ctypes.c_void_p
X.XOpenDisplay.restype = P; X.XFlush.argtypes = [P]; X.XStringToKeysym.restype = ctypes.c_ulong
X.XKeysymToKeycode.argtypes = [P, ctypes.c_ulong]; X.XKeysymToKeycode.restype = ctypes.c_ubyte
T.XTestFakeMotionEvent.argtypes = [P, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_ulong]
T.XTestFakeButtonEvent.argtypes = [P, ctypes.c_uint, ctypes.c_int, ctypes.c_ulong]
T.XTestFakeKeyEvent.argtypes = [P, ctypes.c_uint, ctypes.c_int, ctypes.c_ulong]
dpy = X.XOpenDisplay(DISP.encode())
frames = Frames(TAKE + '.avi')
NAMES = {' ': 'space', '.': 'period', '-': 'minus', '_': 'underscore'}

def now():
    return frames.count()

def wait(n):
    """wait n recorded frames"""
    goal = now() + int(n); last = now(); t = time.time()
    while True:
        c = now()
        if c >= goal: return
        if c != last: last, t = c, time.time()
        elif time.time() - t > 60: sys.exit('the recording has stopped at frame %d' % c)
        time.sleep(0.008)

def sec(s): wait(s * HZ)
def code(n): return X.XKeysymToKeycode(dpy, X.XStringToKeysym(NAMES.get(n, n).encode()))
def raw(n, on): T.XTestFakeKeyEvent(dpy, code(n), on, 0); X.XFlush(dpy)

def key(s, after=8):
    *m, k = s.split('+')
    for i in m: raw(i, 1); wait(4)
    raw(k, 1); wait(5); raw(k, 0); wait(4)
    for i in reversed(m): raw(i, 0); wait(3)
    wait(after)

def typ(t, gap=7):
    for c in t:
        if c.isupper(): key('Shift_L+' + c.lower(), 0)
        else: key(c, 0)
        wait(gap)

pointer = [0, 0]
def put(x, y): T.XTestFakeMotionEvent(dpy, -1, round(x), round(y), 0); X.XFlush(dpy)

def move(x, y, t=None):
    x0, y0 = pointer; L = math.hypot(x - x0, y - y0)
    if L < 0.5: return
    t = t or 0.2 + 0.17 * math.log2(1 + L / 20)
    n = max(3, int(t * HZ / 2)); start = now()
    for i in range(1, n + 1):
        u = i / n; e = u * u * (3 - 2 * u)
        put(x0 + (x - x0) * e, y0 + (y - y0) * e)
        d = start + 2 * i - now()
        wait(max(1, d))
    pointer[:] = [x, y]
    wait(5)

def home():
    put(1300, 900); wait(8)
    for i in range(30): put(1300 - 1300 * (i + 1) / 30, 900 - 900 * (i + 1) / 30); wait(2)
    wait(5); put(0, 0); wait(5); pointer[:] = [0, 0]

def button(b, on): T.XTestFakeButtonEvent(dpy, b, on, 0); X.XFlush(dpy)

def click(x=None, y=None, before=10, after=16, hold=32):
    if x is not None: move(x, y)
    wait(before); button(1, 1); wait(hold); button(1, 0); wait(after)

def rclick(after=30):
    wait(10); button(3, 1); wait(34); button(3, 0); wait(after)

def drag(a, b, t=1.4):
    move(*a); wait(20); button(1, 1); wait(20); move(*b, t); wait(20); button(1, 0); wait(30)

TITLES = {'Desk': 39, 'File': 87, 'Edit': 135, 'Graphics': 199, 'Tools': 267}
def menu(title, x, y, read=0.5):
    tx = TITLES[title]
    move(tx, 32); move(tx, 9, 0.25); wait(40)
    move(x, y); sec(read); click(before=6, after=45)

ICON = dict(arch=36, line=130, circle=148, arc=166, text=184, box=201, polygon=219, ellipse=237, polyline=275,
            magnify=301, eye=334)
def icon(n, after=55): click(18, ICON[n], after=after)

def field(text, at=None):
    if at: click(*at, after=10)
    key('Escape'); typ(text)

def shot(n):
    subprocess.run(['import', '-display', DISP, '-window', 'root', '-crop', '640x400+0+0', '+repage',
                    f'{W}/shots/{n}.png'], check=True)

marks = []
def view(name):
    marks[-1]['views'].append([now(), name])

def cue(n, fn):
    wav = f'{W}/voice/{n}.wav'
    with wave.open(wav) as w: length = w.getnframes() / w.getframerate()
    start = now()
    marks.append({'cue': n, 'start': start, 'voice': length, 'views': []})
    fn()
    marks[-1]['acted'] = now()
    need = start + int((length + 0.45) * HZ) - now()
    if need > 0 and not REHEARSE: wait(need)
    marks[-1]['end'] = now()
    shot(n)
    json.dump(marks, open(TAKE + '-marks.json', 'w'), indent=1)
    print(n, 'voice %.1f took %.1f s' % (length, (marks[-1]['acted'] - start) / HZ), flush=True)
    if n >= LAST: sys.exit(0)

exec(open(os.path.dirname(os.path.abspath(__file__)) + '/scene.py').read())
