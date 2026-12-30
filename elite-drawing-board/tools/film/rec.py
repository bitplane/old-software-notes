"""rec.py - drive Drawing Board on the hidden display and take a still after every step.
The film is made from the stills and the logged pointer positions, so a busy machine can't make it stutter."""
import ctypes, json, os, subprocess, time
from PIL import Image, ImageChops
D = ':335'
os.environ['DISPLAY'] = D
W = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
X = ctypes.CDLL('libX11.so.6'); F = ctypes.CDLL('libXfixes.so.3')
X.XOpenDisplay.restype = ctypes.c_void_p; X.XGetImage.restype = ctypes.c_void_p
X.XDefaultRootWindow.restype = ctypes.c_ulong
dpy = X.XOpenDisplay(D.encode())
root = X.XDefaultRootWindow(ctypes.c_void_p(dpy))

class XImage(ctypes.Structure):
    _fields_ = [('width', ctypes.c_int), ('height', ctypes.c_int), ('xoffset', ctypes.c_int), ('format', ctypes.c_int),
                ('data', ctypes.c_void_p), ('byte_order', ctypes.c_int), ('unit', ctypes.c_int), ('bit_order', ctypes.c_int),
                ('pad', ctypes.c_int), ('depth', ctypes.c_int), ('bpl', ctypes.c_int), ('bpp', ctypes.c_int)]
class CurImg(ctypes.Structure):
    _fields_ = [('x', ctypes.c_short), ('y', ctypes.c_short), ('w', ctypes.c_ushort), ('h', ctypes.c_ushort),
                ('xhot', ctypes.c_ushort), ('yhot', ctypes.c_ushort), ('serial', ctypes.c_ulong),
                ('pixels', ctypes.POINTER(ctypes.c_ulong)), ('atom', ctypes.c_ulong), ('name', ctypes.c_char_p)]
F.XFixesGetCursorImage.restype = ctypes.POINTER(CurImg)
X.XDestroyImage.argtypes = [ctypes.c_void_p]
SW, SH = 1280, 720

def grab():
    p = X.XGetImage(ctypes.c_void_p(dpy), ctypes.c_ulong(root), 0, 0, SW, SH, ctypes.c_ulong(0xffffffff), 2)
    im = ctypes.cast(p, ctypes.POINTER(XImage)).contents
    raw = ctypes.string_at(im.data, im.bpl * im.height)
    out = Image.frombuffer('RGB', (SW, SH), raw, 'raw', 'BGRX', im.bpl, 1).copy()
    X.XDestroyImage(p)
    return out

def cursor():
    c = F.XFixesGetCursorImage(ctypes.c_void_p(dpy)).contents
    raw = b''.join(int(c.pixels[i] & 0xffffffff).to_bytes(4, 'little') for i in range(c.w * c.h))
    return Image.frombytes('RGBA', (c.w, c.h), raw, 'raw', 'BGRA'), (c.xhot, c.yhot)

def xdo(*a): subprocess.run(['xdotool', *map(str, a)], check=True)
def same(a, b): return ImageChops.difference(a, b).getbbox() is None

class Rec:
    def __init__(self, out=None):
        self.out = out; self.ev = []; self.n = 0; self.last = None; self.curs = {}; self.p = (640, 400)
        if out: os.makedirs(out, exist_ok=True)
        if out and os.environ.get('APPEND') and os.path.exists(out + '/events.json'):
            self.ev = json.load(open(out + '/events.json'))
            self.n = max(e['img'] for e in self.ev if e['t'] == 'screen'); self.last = Image.open(f'{out}/{self.n:04}.png').convert('RGB')
            for i in range(99):
                if not os.path.exists(f'{out}/cur{i}.png'): break
                c = Image.open(f'{out}/cur{i}.png').convert('RGBA'); hot = ([e['hot'] for e in self.ev if e.get('cur') == i] or [[0, 0]])[0]
                self.curs[(c.tobytes(), tuple(hot))] = i
    def log(self, **k):
        self.ev.append(k)
    def save(self):
        if self.out: json.dump(self.ev, open(self.out + '/events.json', 'w'), indent=0)
    def settle(self, least=.5, most=6):
        time.sleep(least); a = grab(); t = time.time()
        while time.time() - t < most:
            time.sleep(.2); b = grab()
            if same(a, b): break
            a = b
        return a
    def shot(self, least=.5, most=6, **k):
        im = self.settle(least, most) if least else grab()
        if not self.out: self.last = im; return im
        c, hot = cursor(); key = (c.tobytes(), hot)
        if key not in self.curs:
            self.curs[key] = len(self.curs); c.save(f'{self.out}/cur{self.curs[key]}.png')
        if self.last is None or not same(im, self.last):
            self.n += 1; im.save(f'{self.out}/{self.n:04}.png', compress_level=1)
        self.last = im
        self.log(t='screen', img=self.n, cur=self.curs[key], hot=hot, **k); self.save()
        return im
    def cue(self, name): self.log(t='cue', name=name); print(name, flush=True)
    def go(self, x, y):
        x0, y0 = self.p
        for i in range(1, 6): xdo('mousemove', round(x0 + (x - x0) * i / 5), round(y0 + (y - y0) * i / 5)); time.sleep(.03)
        self.p = (x, y)
    def move(self, x, y, least=.35, **k):
        self.go(x, y); self.log(t='move', to=[x, y], **k); self.shot(least, 2)
    def click(self, x=None, y=None, b=1, least=.6, most=6, n=1, **k):
        if x is not None: self.move(x, y, .3, **k)
        self.log(t='click', b=b, n=n)
        for i in range(n): xdo('mousedown', b); time.sleep(.09); xdo('mouseup', b); time.sleep(.05)
        self.shot(least, most)
    def drag(self, x0, y0, x1, y1, mod=None, steps=14, least=.7, dur=None):
        self.move(x0, y0, .3); self.log(t='down')
        if mod: xdo('keydown', mod)
        xdo('mousedown', 1); time.sleep(.3); self.shot(.1, .5)
        for i in range(1, steps + 1):
            f = i / steps; f = f * f * (3 - 2 * f)
            x, y = round(x0 + (x1 - x0) * f), round(y0 + (y1 - y0) * f)
            xdo('mousemove', x, y); self.log(t='dragto', to=[x, y], n=steps); self.shot(.1, .4)
        time.sleep(.2); xdo('mouseup', 1); self.p = (x1, y1)
        if mod: xdo('keyup', mod)
        self.log(t='up'); self.shot(least)
    def key(self, *k, least=.6, most=6, quiet=False):
        self.log(t='key', k=k); xdo('key', '--delay', 60, *k); self.shot(least, most)
    def type(self, s):
        for ch in s:
            xdo('type', '--', ch); self.log(t='char'); self.shot(.12, .3)
        self.shot(.4, 1)
    def wait(self, s): time.sleep(s); self.shot(.1)
    def pause(self, s): self.log(t='pause', s=s)
    def zoom(self, x, y, w, s=1.0): self.log(t='zoom', box=[x, y, w], s=s)
