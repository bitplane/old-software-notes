#!/usr/bin/env python3
"""hand.py - mouse and keyboard for ESCAD in Hatari on hidden display :325 (run inside tools/box).
Positions are pixels of the Atari's own 640x400 screen. While Hatari records its AVI, all waits are counted in
recorded (emulated) frames, so that a slow machine neither speeds the hand up nor drops a picture.
usage: hand.py CMD [CMD...]: home rec stoprec m:X,Y c:X,Y[,B] d:X,Y k:KEY t:TEXT w:SEC s:NAME"""
import ctypes, math, os, struct, subprocess, sys, time
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DISP = ':325'
FPS = 71.47                      # monochrome frame rate, for turning seconds into recorded frames
X = ctypes.CDLL('libX11.so.6'); T = ctypes.CDLL('libXtst.so.6'); P = ctypes.c_void_p
X.XOpenDisplay.restype = P; X.XFlush.argtypes = [P]; X.XSync.argtypes = [P, ctypes.c_int]
X.XStringToKeysym.restype = ctypes.c_ulong
X.XKeysymToKeycode.argtypes = [P, ctypes.c_ulong]; X.XKeysymToKeycode.restype = ctypes.c_ubyte
T.XTestFakeMotionEvent.argtypes = [P, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_ulong]
T.XTestFakeButtonEvent.argtypes = [P, ctypes.c_uint, ctypes.c_int, ctypes.c_ulong]
T.XTestFakeKeyEvent.argtypes = [P, ctypes.c_uint, ctypes.c_int, ctypes.c_ulong]

class Avi:
    """follows a growing AVI file and counts its finished video chunks"""
    def __init__(self, path):
        self.path, self.pos, self.n = path, 0, 0
    def count(self):
        try: size = os.path.getsize(self.path)
        except OSError: return 0
        if size < self.pos: self.pos, self.n = 0, 0
        with open(self.path, 'rb') as f:
            while self.pos + 12 <= size:
                f.seek(self.pos); cc, n = struct.unpack('<4sI', f.read(8))
                if cc in (b'RIFF', b'LIST'):
                    kind = f.read(4)
                    if kind in (b'AVI ', b'AVIX', b'movi', b'hdrl', b'strl', b'odml'):
                        self.pos += 12; continue
                if cc[:1] == b'\0':                    # Hatari pads some odd chunks and not others
                    if cc[1:].isalnum(): self.pos += 1; continue
                    break
                if n == 0 and cc != b'JUNK': break
                if self.pos + 8 + n > size: break
                if cc[:2] == b'00' and cc[2:] in (b'db', b'dc'): self.n += 1
                self.pos += 8 + n
        return self.n

class Hand:
    quick = 1
    def __init__(self):
        self.d = X.XOpenDisplay(DISP.encode())
        if not self.d: sys.exit('no display ' + DISP)
        self.avi = Avi(W + '/takes/take.avi')
        self.recording = os.path.exists(W + '/recording')
        self.deadline = time.time() + float(os.environ.get('LIMIT', '5000'))
    # ---- time
    def frame(self):
        return self.avi.count()
    def wait_frame(self, target):
        last, since = -1, time.time()
        while True:
            n = self.frame()
            if n >= target: return n
            if n != last: last, since = n, time.time()
            if time.time() - since > 300: sys.exit('the recording stands still at frame %d' % n)
            if time.time() > self.deadline: sys.exit('time limit')
            time.sleep(.004)
    def frames(self, k):
        if self.recording: self.wait_frame(self.frame() + k)
        else: time.sleep(k / FPS * 1.6)
    def wait(self, seconds):
        self.frames(max(1, round(seconds * FPS)))
    # ---- recording
    def fifo(self, line):
        with open(W + '/hatari.fifo', 'w') as f: f.write(line + '\n')
    def rec(self):
        if self.recording: return
        if os.path.exists(W + '/takes/take.avi'): os.remove(W + '/takes/take.avi')
        self.fifo('hatari-shortcut recanim')
        open(W + '/recording', 'w').close(); self.recording = True
        self.wait_frame(30)
    def stoprec(self):
        if not self.recording: return
        self.frames(20); self.fifo('hatari-shortcut recanim'); time.sleep(3)
        os.remove(W + '/recording'); self.recording = False
    # ---- mouse
    def put(self, x, y):
        T.XTestFakeMotionEvent(self.d, -1, round(x), round(y), 0); X.XSync(self.d, 0)
    def pos(self):
        try: return tuple(map(float, open(W + '/position').read().split()))
        except Exception: return (0, 0)
    def save(self, x, y):
        open(W + '/position', 'w').write('%s %s' % (x, y))
    def home(self):
        # one jump far to the lower right and small steps back: the Atari's pointer stops at 0,0
        self.put(1279, 799); self.wait(.2)
        for i in range(1, 41): self.put(1279 - 1279 * i / 40, 799 - 799 * i / 40); self.frames(3)
        self.wait(.3); self.save(0, 0)
    def move(self, x, y, t=None):
        x0, y0 = self.pos(); L = math.hypot(x - x0, y - y0)
        if L < .5: return
        if t is None: t = (.25 + .13 * math.log2(1 + L / 14)) * self.quick
        n = max(2, round(t * FPS / 2))
        start = self.frame()
        for i in range(1, n + 1):
            u = i / n; e = u * u * u * (u * (6 * u - 15) + 10)
            self.put(x0 + (x - x0) * e, y0 + (y - y0) * e)
            if self.recording: self.wait_frame(start + 2 * i)
            else: self.frames(1)
        self.save(x, y); self.frames(4)
    def button(self, b, on):
        T.XTestFakeButtonEvent(self.d, b, on, 0); X.XSync(self.d, 0)
    def press(self, b=1, hold=7):
        self.button(b, 1); self.frames(hold); self.button(b, 0); self.frames(6)
    def click(self, x, y, b=1, t=None, rest=.22):
        self.move(x, y, t); self.wait(rest); self.press(b)
    def double(self, x, y, t=None):
        self.move(x, y, t); self.wait(.25); self.press(1, 5); self.frames(1); self.press(1, 5)
    # ---- keys
    SHIFTED = dict(zip('~!@#$%^&*()_+{}|:"<>?', "`1234567890-=[]\\;',./"))
    NAMES = {' ': 'space', '`': 'grave', '-': 'minus', '=': 'equal', '[': 'bracketleft', ']': 'bracketright',
             '\\': 'backslash', ';': 'semicolon', "'": 'apostrophe', ',': 'comma', '.': 'period', '/': 'slash'}
    def raw(self, name, on):
        code = X.XKeysymToKeycode(self.d, X.XStringToKeysym(self.NAMES.get(name, name).encode()))
        T.XTestFakeKeyEvent(self.d, code, on, 0); X.XSync(self.d, 0)
    def key(self, s, after=.12):
        *mods, k = s.split('+')
        for m in mods: self.raw(m, 1); self.frames(3)
        self.raw(k, 1); self.frames(4); self.raw(k, 0); self.frames(3)
        for m in reversed(mods): self.raw(m, 0); self.frames(3)
        self.wait(after)
    def type(self, text, gap=.07):
        for c in text:
            if c in self.SHIFTED: self.key('Shift_L+' + self.NAMES.get(self.SHIFTED[c], self.SHIFTED[c]), gap)
            elif c.isupper(): self.key('Shift_L+' + c.lower(), gap)
            else: self.key(c, gap)
    def shot(self, name):
        subprocess.run(['import', '-display', DISP, '-window', 'root', '-crop', '640x400+0+0', '+repage',
                        '%s/shots/%s.png' % (W, name)], check=True, timeout=60)
    def do(self, c):
        k, _, a = c.partition(':')
        v = [float(q) for q in a.split(',')] if k in ('m', 'c', 'd', 'w') else []
        if k == 'home': self.home()
        elif k == 'rec': self.rec()
        elif k == 'stoprec': self.stoprec()
        elif k == 'm': self.move(*v)
        elif k == 'c': self.click(v[0], v[1], int(v[2]) if len(v) > 2 else 1)
        elif k == 'd': self.double(*v)
        elif k == 'k': self.key(a)
        elif k == 't': self.type(a)
        elif k == 'w': self.wait(v[0])
        elif k == 's': self.shot(a)
        else: sys.exit('what is ' + c)

if __name__ == '__main__':
    h = Hand()
    for c in sys.argv[1:]: h.do(c)
