"""Drive EPANET on :317 and log what happens (run inside tools/box).
The film is built from stills: after every step a screenshot and the real X cursor; the pointer is animated in the edit."""
import os, sys, time, json, subprocess, ctypes as C, hashlib
from PIL import Image
os.environ['DISPLAY'] = ':317'
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = W + '/take'; LOG = []; REC = True
_x = C.CDLL('libX11.so.6'); _f = C.CDLL('libXfixes.so.3')
_x.XOpenDisplay.restype = C.c_void_p
class CI(C.Structure):
    _fields_ = [('x', C.c_short), ('y', C.c_short), ('w', C.c_ushort), ('h', C.c_ushort), ('xhot', C.c_ushort),
                ('yhot', C.c_ushort), ('serial', C.c_ulong), ('pix', C.POINTER(C.c_ulong))]
_f.XFixesGetCursorImage.restype = C.POINTER(CI); _f.XFixesGetCursorImage.argtypes = [C.c_void_p]
_d = _x.XOpenDisplay(b':317')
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
def grab(path):
    subprocess.run(['timeout', '90', 'import', '-window', 'root', '-depth', '8', path], check=True)
_n = [0]; _last = [None, None]
def snap(wait=0.8):
    time.sleep(wait)
    if not REC: return
    p = OUT + '/tmp.png'; grab(p)
    h = hashlib.md5(Image.open(p).convert('RGB').tobytes()).hexdigest()
    cur = cursor()
    if h == _last[0] and cur == _last[1]: return
    name = 's-%s.png' % h[:12]
    os.replace(p, OUT + '/' + name); _last[0], _last[1] = h, cur
    LOG.append({'t': 'state', 'img': name, 'cur': cur})
def ev(**k): LOG.append(k)
def line(i): ev(t='line', id=i)
def at(f): ev(t='at', f=f)                      # next action starts at this fraction of the spoken line
def zoom(x=0, y=0, w=1024, dur=0.9): ev(t='zoom', x=x, y=y, w=w, dur=dur)
def pause(s): ev(t='pause', s=s)
def mv(x, y, wait=0.5):
    xd('mousemove', x, y); ev(t='move', x=x, y=y); snap(wait)
def click(x, y, b=1, wait=1.0):
    mv(x, y); ev(t='click', b=b); xd('click', b); snap(wait)
def dbl(x, y, wait=1.5):
    mv(x, y); ev(t='click', b=1); ev(t='click', b=1); xd('click', '--repeat', 2, '--delay', 120, 1); snap(wait)
def typ(text, wait=0.5, per=None):
    per = per or (3 if len(text) > 12 else 1)
    for i in range(0, len(text), per):
        xd('type', '--delay', 60, text[i:i+per]); ev(t='type', n=len(text[i:i+per])); snap(wait)
def key(k, wait=0.6):
    xd('key', k); ev(t='key'); snap(wait)
def save_log(path):
    json.dump(LOG, open(path, 'w'))
def mark(name): ev(t='mark', name=name)
def drag(x0, y0, x1, y1):
    mv(x0, y0); xd('mousedown', 1); time.sleep(.6); ev(t='pause', s=.15)
    xd('mousemove', (x0 + x1) // 2, (y0 + y1) // 2); time.sleep(.5); xd('mousemove', x1, y1); ev(t='move', x=x1, y=y1); time.sleep(1.0)
    xd('mouseup', 1); snap(1.5)
