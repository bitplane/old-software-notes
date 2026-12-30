"""Drive AI-CAD and keep every picture it shows. Waits are measured in the emulator's own CPU time, so a busy machine doesn't matter."""
import ctypes as C, ctypes.util, glob, json, mmap, os, struct, subprocess, sys, time
import numpy as np
from PIL import Image
W = os.environ['W']  # the work folder
D = os.environ.setdefault('DISPLAY', ':351')
X = C.CDLL('libX11.so.6'); T = C.CDLL('libXtst.so.6')
X.XOpenDisplay.restype = C.c_void_p; X.XStringToKeysym.restype = C.c_ulong
dpy = C.c_void_p(X.XOpenDisplay(D.encode()))
def flush(): X.XSync(dpy, 0)
fd = open(W + '/fb/Xvfb_screen0', 'rb'); mm = mmap.mmap(fd.fileno(), 0, access=mmap.ACCESS_READ)
h = struct.unpack('>25I', mm[:100]); HDR = h[0] + h[19]*12; BPL = h[12]
CUR = np.load(W + '/scripts/cursor.npy').astype(np.int16)
MASK = np.argwhere((CUR.sum(2) == 144) | (CUR.sum(2) == 765))
def pid():
    for p in glob.glob('/proc/[0-9]*/cmdline'):
        try: s = open(p).read()
        except OSError: continue
        if s.startswith('dosbox-x') and os.path.basename(W) in s: return int(p.split('/')[2])
P = pid()
def cpu():
    a = open(f'/proc/{P}/task/{P}/schedstat').read().split()
    return int(a[0]) / 1e9
OX, OY = 0, 0
def geom():
    global OX, OY
    import re
    w = subprocess.check_output('xdotool search --onlyvisible --name PC98 | tail -1', shell=True, text=True, timeout=30).strip()
    o = subprocess.check_output(['xwininfo', '-id', w], text=True, timeout=30)
    OX, OY = (int(re.search(r'Absolute upper-left %s:\s+(-?\d+)' % c, o)[1]) for c in 'XY')
geom()
def grab():
    a = np.frombuffer(mm, np.uint8, count=600*BPL, offset=HDR).reshape(600, BPL)
    return a[OY:OY+400, OX*4:(OX+640)*4].reshape(400, 640, 4)[:, :, 2::-1].copy()
SHARE = float(os.environ.get('SHARE', '0.16'))   # CPU seconds the emulator uses for one second of PC-98 time
def run(sec):                       # let SEC of PC-98 time pass
    sec *= SHARE; t = cpu(); e = time.time() + 40
    while cpu() - t < sec and time.time() < e: time.sleep(0.004)
frames = []; log = []; rec = None
def start(name):
    global rec, frames, log; rec = name; frames = []; log = []; keep('start')
def keep(kind, **k):
    f = grab()
    if frames and np.array_equal(frames[-1], f): i = len(frames) - 1
    else: frames.append(f); i = len(frames) - 1
    log.append(dict(kind=kind, f=i, **k)); return f
def save():
    if not rec: return
    np.savez_compressed(f'{W}/rec/{rec}.npz', f=np.array(frames)); json.dump(log, open(f'{W}/rec/{rec}.json', 'w'))
    print('saved', rec, len(frames), 'frames', len(log), 'events')
def kc(sym): return X.XKeysymToKeycode(dpy, C.c_ulong(X.XStringToKeysym(sym.encode())))
NAMES = {'.': 'period', '-': 'minus', ' ': 'space'}
def key(sym, wait=0.10, hold=0.05, what=None):
    s = NAMES.get(sym, sym); sh = len(sym) == 1 and sym.isupper(); c = kc(s)
    if sh: T.XTestFakeKeyEvent(dpy, kc('Shift_L'), 1, 0); flush(); run(0.03)
    T.XTestFakeKeyEvent(dpy, c, 1, 0); flush(); run(hold); T.XTestFakeKeyEvent(dpy, c, 0, 0); flush()
    if sh: run(0.02); T.XTestFakeKeyEvent(dpy, kc('Shift_L'), 0, 0); flush()
    run(wait); keep('key', key=what or sym)
def typ(text, ret=True, settle=0.35):
    for ch in text: key(ch)
    if ret: enter(settle)
def enter(settle=0.35): key('Return', settle)
def wait(sec=0.5): run(sec); keep('wait')
LAST = None
MK = MASK[::max(1, len(MASK)//45)]
def _best(a, x0, y0, x1, y1):       # best match with the arrow's tip in x0..x1, y0..y1
    x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(639-CUR.shape[1], x1), min(399-CUR.shape[0], y1)
    s = np.zeros((y1-y0, x1-x0), np.int16)
    for y, x in MK: s += (np.abs(a[y+y0:y+y1, x+x0:x+x1] - CUR[y, x]).sum(2) < 30)
    y, x = np.unravel_index(s.argmax(), s.shape)
    return (int(x)+x0, int(y)+y0) if s[y, x] >= 0.85*len(MK) else None
def find(f=None):
    global LAST
    a = (grab() if f is None else f).astype(np.int16); p = None
    if LAST: p = _best(a, LAST[0]-24, LAST[1]-24, LAST[0]+25, LAST[1]+25)
    if p is None: p = _best(a, 0, 0, 640, 400)
    if p: LAST = p
    return p
def rel(dx, dy): T.XTestFakeRelativeMotionEvent(dpy, int(dx), int(dy), 0); flush()
def go(x, y, tol=3, step=4):        # steer the program's own pointer there in small steps, a picture at each
    p = find(); miss = 0
    for i in range(400):
        if p is None:
            miss += 1; rel(-6, -4) if miss % 2 else rel(-5, 6); run(0.06); p = find()
            if miss > 25: print('pointer lost'); return False
            continue
        dx, dy = x-p[0], y-p[1]; d = max(abs(dx), abs(dy))
        if d <= tol: break
        s = min(8 if d < 48 else 28, max(1, int(d*.7))); mx, my = round(dx*s/d), round(dy*s/d)
        rel(mx, my); run(0.05); q = find()
        if q: keep('move', p=q); 
        p = q
    print('pointer', p, 'for', x, y); return True
def press(x, y, settle=0.6): go(x, y, 4); click(settle)
M = lambda i: (540, 104+32*i)      # menu item i
F = lambda n: ({1:40,2:96,3:152,4:208,5:264,6:328,7:384,8:440,9:496,10:552}[n], 377)
def click(settle=0.6, hold=0.12):
    p = find(); T.XTestFakeButtonEvent(dpy, 1, 1, 0); flush(); run(hold); keep('press', p=p)
    T.XTestFakeButtonEvent(dpy, 1, 0, 0); flush(); run(settle); keep('release', p=p)
def shot(name): Image.fromarray(grab()).resize((1280, 800), 0).save(f'{W}/shots/{name}.png')
def sheet(out, fs, cols=3):
    n = len(fs); r = -(-n//cols); im = Image.new('RGB', (640*cols, 400*r))
    for i, f in enumerate(fs): im.paste(Image.fromarray(f), (640*(i % cols), 400*(i//cols)))
    im.save(f'{W}/shots/{out}.png')
