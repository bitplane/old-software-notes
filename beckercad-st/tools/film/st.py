"""Drive BeckerCAD in Hatari on :294. Guest pixels = screen pixels (window at 0,0)."""
import ctypes as C, os, subprocess, time, math, sys, struct
from PIL import ImageGrab
W = os.environ['FILM_WORK']
os.environ['DISPLAY'] = ':294'
x11 = C.CDLL('libX11.so.6'); xt = C.CDLL('libXtst.so.6'); P = C.c_void_p
x11.XOpenDisplay.restype = P; x11.XDefaultRootWindow.argtypes = [P]; x11.XDefaultRootWindow.restype = C.c_ulong
x11.XFlush.argtypes = [P]
x11.XQueryPointer.argtypes = [P, C.c_ulong] + [C.POINTER(C.c_ulong)]*2 + [C.POINTER(C.c_int)]*4 + [C.POINTER(C.c_uint)]
xt.XTestFakeMotionEvent.argtypes = [P, C.c_int, C.c_int, C.c_int, C.c_ulong]
D = x11.XOpenDisplay(None); ROOT = x11.XDefaultRootWindow(D)
SPEED = float(os.environ.get('SPEED', '1'))     # <1 = faster rehearsal

def pos():
    a, b = C.c_ulong(), C.c_ulong(); x, y, wx, wy = (C.c_int() for _ in range(4)); m = C.c_uint()
    x11.XQueryPointer(D, ROOT, C.byref(a), C.byref(b), C.byref(x), C.byref(y), C.byref(wx), C.byref(wy), C.byref(m))
    return x.value, y.value

def vbl():
    """The ST's own frame counter (_frclock): everything is timed by this, since the machine may run slow."""
    f = f'{W}/vbl.bin'
    if os.path.exists(f): os.remove(f)
    fd = os.open(f'{W}/hatari.fifo', os.O_WRONLY | os.O_NONBLOCK)
    os.write(fd, f'hatari-debug savebin {f} 0x466 4\n'.encode()); os.close(fd)
    for _ in range(600):
        if os.path.exists(f) and os.path.getsize(f) == 4:
            return struct.unpack('>I', open(f, 'rb').read())[0]
        time.sleep(0.01)
    raise RuntimeError('no frame counter')

def esleep(s):
    """Sleep s seconds of the ST's time."""
    end = vbl() + int(round(s*71.4))
    while True:
        left = end - vbl()
        if left <= 0: return
        time.sleep(min(0.5, max(0.008, left/90)))

def pause(s): esleep(max(0.06, s*SPEED))

def gpos():
    """The ST's own mouse position (EmuTOS GCURX/GCURY), read through the debugger."""
    f = f'{W}/gpos.bin'
    if os.path.exists(f): os.remove(f)
    fd = os.open(f'{W}/hatari.fifo', os.O_WRONLY | os.O_NONBLOCK)
    os.write(fd, f'hatari-debug savebin {f} 0x21f0 4\n'.encode()); os.close(fd)
    for _ in range(150):
        if os.path.exists(f) and os.path.getsize(f) == 4:
            d = open(f, 'rb').read(); return struct.unpack('>hh', d)
        time.sleep(0.01)
    raise RuntimeError('no mouse position')

def glide(x, y, rate):
    x0, y0 = pos(); d = math.hypot(x-x0, y-y0)
    if d < 1: return
    dur = max(0.22 if d > 20 else 0.08, d/rate) * max(SPEED, 0.6)
    n = max(int(dur*71.4/2), int(d*1.5/14)+1); f0 = vbl()
    for i in range(1, n+1):
        u = i/n; u = u*u*(3-2*u)
        xt.XTestFakeMotionEvent(D, -1, round(x0+(x-x0)*u), round(y0+(y-y0)*u), 0); x11.XFlush(D)
        want = f0 + dur*71.4*i/n
        while vbl() < want: time.sleep(0.006)

def move(x, y, rate=300):
    """Put the ST's pointer on x,y: glide, look where it got to, correct."""
    for attempt in range(8):
        g = gpos(); h = pos()
        if abs(g[0]-x) <= 1 and abs(g[1]-y) <= 1: return
        tx, ty = h[0]+x-g[0], h[1]+y-g[1]
        cx, cy = min(639, max(0, tx)), min(399, max(0, ty))
        glide(cx, cy, rate if attempt == 0 else 120); esleep(0.07)
        if (cx, cy) != (tx, ty):
            g = gpos()
            if abs(g[0]-x) <= 1 and abs(g[1]-y) <= 1: return
            # the host pointer is against the window edge: step out of the window and back in elsewhere
            xt.XTestFakeMotionEvent(D, -1, 720, 500, 0); x11.XFlush(D); time.sleep(0.15)
            g = gpos()
            xt.XTestFakeMotionEvent(D, -1, min(639, max(0, x+(320-g[0])//2)), min(399, max(0, y+(200-g[1])//2)), 0); x11.XFlush(D); time.sleep(0.15)
    print('move: ended at', gpos(), 'wanted', (x, y), flush=True)

def xdo(*a): subprocess.run(['xdotool', *map(str, a)], check=True)

def click(x=None, y=None, b=1, rate=300, settle=0.35):
    if x is not None: move(x, y, rate)
    esleep(0.16); xdo('mousedown', b); esleep(0.13); xdo('mouseup', b); pause(settle)

def key(*k):
    for one in k:
        xdo('keydown', one); esleep(0.07); xdo('keyup', one); pause(0.18)

def type_(text, delay=0.13):
    names = {' ': 'space', '.': 'period', ',': 'comma', '-': 'slash'}
    for ch in text:
        k = names.get(ch, 'shift+'+ch.lower() if ch.isupper() else ch)
        xdo('keydown', k); esleep(0.05); xdo('keyup', k); esleep(delay*max(SPEED, 0.6))

def shot(name):
    p = f'{W}/shots/{name}.png'
    ImageGrab.grab(bbox=(0, 0, 640, 400)).convert('L').save(p); return p

def stable(minimum=0.3, need=3, limit=90):
    """Wait until the screen (above the icon bar) has stopped changing."""
    esleep(minimum); last=None; same=0; end=time.monotonic()+limit
    while time.monotonic() < end:
        now = ImageGrab.grab(bbox=(0,0,640,338)).tobytes()
        same = same+1 if now == last else 0; last = now
        if same >= need: return
        esleep(0.18)

def fifo(line):
    fd = os.open(f'{W}/hatari.fifo', os.O_WRONLY | os.O_NONBLOCK)
    os.write(fd, (line+'\n').encode()); os.close(fd); time.sleep(0.25)

def rec_start(name):
    fifo(f'hatari-option --avi-file {W}/avi/{name}.avi'); fifo('hatari-shortcut recanim')
def rec_stop(): fifo('hatari-shortcut recanim'); time.sleep(0.3)

def menu(x, ix, iy, rate=250):
    """Open the GEM menu whose title is at x and pick the item at ix,iy."""
    move(x, 30, rate); move(x, 8, rate); stable(0.35, 2)
    move(x, iy, rate); move(ix, iy, rate); esleep(0.3); click(settle=0.6); stable()

def rng(a, b, rate=300):
    """Range icon, Active, two corners."""
    click(621, 355, settle=0.5, rate=rate); stable(0.5); click(240, 239, settle=0.5, rate=rate); stable(0.5)
    click(*a, rate=rate); click(*b, rate=rate, settle=0.6); stable(0.5)

def rotate(a, b, n, ang, rate=300):
    rng(a, b, rate); key('Control_L+r'); stable(0.8); move(300, 200, rate)
    tab('62', '72'); stable(); type_(n); key('Return'); stable(); type_(ang); key('Return'); stable(1.5, 5)
    click(b=3, settle=0.6); stable()

def tab(xmm, ymm, delay=0.13):
    """Exact point: Tab, X, Return, Y, Return."""
    key('Tab'); stable(); esleep(0.45)
    type_(xmm, delay); key('Return'); stable(); esleep(0.45)
    type_(ymm, delay); key('Return'); stable(0.2, 2)
