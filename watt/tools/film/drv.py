"""Drive WATT on :379 and log what happens (run inside tools/box).
After every step a picture and the real X cursor; the running linkage is kept as timed pictures.
The pointer is drawn moving in the edit from the logged positions."""
import os, time, json, subprocess, ctypes as C, hashlib
from PIL import Image, ImageGrab
os.environ['DISPLAY'] = ':379'
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = W + '/take/t'; os.makedirs(OUT, exist_ok=True); LOG = []
_x = C.CDLL('libX11.so.6'); _f = C.CDLL('libXfixes.so.3')
_x.XOpenDisplay.restype = C.c_void_p
class CI(C.Structure):
    _fields_ = [('x', C.c_short), ('y', C.c_short), ('w', C.c_ushort), ('h', C.c_ushort), ('xhot', C.c_ushort),
                ('yhot', C.c_ushort), ('serial', C.c_ulong), ('pix', C.POINTER(C.c_ulong))]
_f.XFixesGetCursorImage.restype = C.POINTER(CI); _f.XFixesGetCursorImage.argtypes = [C.c_void_p]
_d = _x.XOpenDisplay(b':379')
def xd(*a): subprocess.run(['timeout', '60', 'xdotool'] + [str(v) for v in a], check=True)
def cursor():
    c = _f.XFixesGetCursorImage(_d).contents
    raw = bytearray()
    for i in range(c.w * c.h):
        p = c.pix[i] & 0xffffffff
        a = p >> 24; r, g, b = (p >> 16) & 255, (p >> 8) & 255, p & 255
        if a: r, g, b = [min(255, v * 255 // a) for v in (r, g, b)]
        raw += bytes((r, g, b, a))
    name = 'cur-%s-%d-%d.png' % (hashlib.md5(raw).hexdigest()[:8], c.xhot, c.yhot)
    if not os.path.exists(OUT + '/' + name):
        Image.frombytes('RGBA', (c.w, c.h), bytes(raw)).save(OUT + '/' + name)
    return name
def grab():
    im = ImageGrab.grab(xdisplay=':379').convert('RGB')
    h = hashlib.md5(im.tobytes()).hexdigest()[:12]
    return h, im
def keep(h, im):
    p = OUT + '/s-%s.png' % h
    if not os.path.exists(p): im.save(p, compress_level=1)
    return 's-%s.png' % h
def snap(wait=0.8, shot=None):
    time.sleep(wait)
    h, im = grab()
    LOG.append({'t': 'state', 'img': keep(h, im), 'cur': cursor()})
    if shot: im.save(W + '/shots/%s.png' % shot)
def ev(**k): LOG.append(k)
def line(i): ev(t='line', id=i)
def at(f): ev(t='at', f=f)
def zoom(x=0, y=0, w=1024, dur=0.9): ev(t='zoom', x=x, y=y, w=w, dur=dur)
def pause(s): ev(t='pause', s=s)
def mv(x, y, wait=0.3):
    xd('mousemove', x, y); ev(t='move', x=x, y=y); time.sleep(wait)
def click(x, y, b=1, wait=1.0):
    mv(x, y); ev(t='click', b=b); xd('click', b); snap(wait)
def dbl(x, y, wait=1.5):
    mv(x, y); ev(t='click', b=1); ev(t='click', b=1); xd('click', '--repeat', 2, '--delay', 120, 1); snap(wait)
def key(k, wait=0.6):
    xd('key', k); ev(t='key'); snap(wait)
def drag(x0, y0, x1, y1):
    mv(x0, y0); snap(.3); xd('mousedown', 1); time.sleep(.6); ev(t='pause', s=.15)
    for i in (1, 2, 3, 4):
        x, y = x0 + (x1 - x0) * i // 4, y0 + (y1 - y0) * i // 4
        xd('mousemove', x, y); ev(t='move', x=x, y=y, fast=1); snap(.35)
    xd('mouseup', 1); snap(1.2)
def clip(secs, fit=False, shot=None, pp=False):
    """record every changed picture for secs; fit=True: squeeze it into the line in the edit"""
    t0 = time.time(); frames = []; last = None
    while time.time() - t0 < secs:
        t = time.time() - t0
        h, im = grab()
        if h != last: frames.append([round(t, 4), keep(h, im)]); last = h
        time.sleep(max(0, (0.5 if fit else 0.012) - (time.time() - t0 - t)))
    LOG.append({'t': 'clip', 'frames': frames, 'dur': secs, 'fit': fit, 'pp': pp, 'cur': cursor()})
    LOG.append({'t': 'state', 'img': frames[-1][1], 'cur': cursor(), 'quiet': 1})
    if shot: im.save(W + '/shots/%s.png' % shot)
    return len(frames)
def save_log(name): json.dump(LOG, open(OUT + '/%s.json' % name, 'w'))
def silent(x, y):
    """a press the viewer need not see (rewind, start); the pointer is parked afterwards"""
    xd('mousemove', x, y); xd('click', 1); xd('mousemove', 900, 560); time.sleep(.3)
def play(): silent(356, 113); time.sleep(.5); silent(427, 113)
