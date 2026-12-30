#!/usr/bin/env python3
"""hand.py - mouse and keyboard for GFA Draft Plus in Hatari on hidden display :333 (run inside tools/box).
Positions are pixels of the Atari's own 640x400 screen. While Hatari records its AVI, all waits are counted in
recorded (emulated) frames, so that a slow machine neither speeds the hand up nor drops a picture.
usage: camp.py CMD [CMD...]: m:X,Y c:X,Y[,B] d:X,Y k:KEY t:TEXT w:SEC s:NAME"""
import ctypes, math, os, struct, subprocess, sys, time
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DISP = ':333'
FPS = 71.47                      # monochrome frame rate, for turning seconds into recorded frames
X = ctypes.CDLL('libX11.so.6'); T = ctypes.CDLL('libXtst.so.6'); P = ctypes.c_void_p
T.XTestFakeRelativeMotionEvent.argtypes = [P, ctypes.c_int, ctypes.c_int, ctypes.c_ulong]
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
    def __init__(self):
        self.d = X.XOpenDisplay(DISP.encode())
        if not self.d: sys.exit('no display ' + DISP)
        self.avi = Avi(W + '/takes/' + os.environ.get('TAKE','t') + '.avi')
        self.recording = True
        self.deadline = time.time() + float(os.environ.get('LIMIT', '4000'))
    # ---- time
    def frame(self):
        return self.avi.count()
    def wait_frame(self, target):
        last, since = -1, time.time()
        while True:
            n = self.frame()
            if n >= target: return n
            if n != last: last, since = n, time.time()
            if time.time() - since > 60: sys.exit('the recording stands still at frame %d' % n)
            if time.time() > self.deadline: sys.exit('time limit')
            time.sleep(.003)
    def frames(self, k):
        if self.recording: self.wait_frame(self.frame() + k)
        else: time.sleep(k / FPS * 1.6)
    def wait(self, seconds):
        self.frames(max(1, round(seconds * FPS)))
    # ---- recording
    def fifo(self, line):
        with open(W + '/hatari.fifo', 'w') as f: f.write(line + '\n')
    # ---- mouse
    # The program itself moves the pointer to the end of each typed command, so the pointer's place is read
    # from the Atari's memory (EmuTOS 1.3, $21EC) and the hand sends steps relative to it, with the mouse grabbed.
    def pos(self):
        import re
        with open(W + '/hatari.log', 'rb') as log:
            log.seek(0, 2); self.fifo('hatari-debug m b $21EC-$21F0'); t = time.time(); buf = b''
            while time.time() - t < 20:
                time.sleep(.004); buf += log.read()
                m = re.search(rb'000021EC: ((?:[0-9A-Fa-f]{2} ){4})', buf)
                if m: return struct.unpack('>HH', bytes.fromhex(m[1].decode()))
        sys.exit('no pointer position')
    def fifo(self, line):
        fd = os.open(W + '/hatari.fifo', os.O_WRONLY | os.O_NONBLOCK); os.write(fd, (line + '\n').encode()); os.close(fd)
    def nudge(self, dx, dy):
        T.XTestFakeRelativeMotionEvent(self.d, int(dx), int(dy), 0); X.XSync(self.d, 0)
    def move(self, x, y, t=None):
        x, y = round(x), round(y); x0, y0 = self.pos(); L = math.hypot(x - x0, y - y0)
        if L >= 1:
            if t is None: t = .25 + .13 * math.log2(1 + L / 14)
            n = max(2, round(t * FPS / 2)); start = self.frame(); sx, sy = x0, y0
            for i in range(1, n + 1):
                u = i / n; e = u * u * u * (u * (6 * u - 15) + 10)
                px, py = round(x0 + (x - x0) * e), round(y0 + (y - y0) * e)
                if (px, py) != (sx, sy): self.nudge(px - sx, py - sy); sx, sy = px, py
                self.wait_frame(start + 2 * i)
            for i in range(8):
                self.frames(3); q = self.pos()
                if q == (x, y): break
                if i == 7: print('pointer at', q, 'not', (x, y), flush=True)
                self.nudge(x - q[0], y - q[1])
        self.frames(3)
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
    # ---- GFA Draft Plus
    @staticmethod
    def at(x, y): return 1 + x / .15, 376 - y / .15      # inches at 1:12 to screen pixels
    MENU = dict(Desk=40, Preset=96, Lines=155, Window=215, Symbols=283, Options=355, Image=427, File=487)
    def opened(self, tx):                           # an open menu's title is white on black
        g = subprocess.run(['import', '-display', DISP, '-window', 'root', '-crop', '30x14+%d+3' % (tx - 15), '-depth', '8', 'gray:-'],
                           capture_output=True, timeout=60).stdout
        return sum(b < 128 for b in g) > len(g) / 2
    def menu(self, title, y, x=None, read=.5):
        tx = self.MENU[title]
        for i in range(5):
            self.move(tx, 60); self.move(tx, 9, .35); self.wait(.4)
            if self.opened(tx): break
            print('menu', title, 'did not open', flush=True)
        self.move(x or tx + 10, y); self.wait(read); self.press(); self.wait(.9)
    def hold(self, x=None, y=None):                 # a long right press leaves a tool
        if x is not None: self.move(x, y)
        self.press(3, 80); self.wait(.4)
    def drag(self, a, b, t=1.4):
        self.move(*a); self.wait(.25); self.button(1, 1); self.wait(.35); self.move(*b, t); self.wait(.3); self.button(1, 0); self.wait(.5)
    def command(self, text, gap=.07):               # the first key opens the box; the next is lost if it comes at once
        self.type(text[0]); self.wait(1.0); self.type(text[1:], gap)
    def cmd(self, text): self.command(text); self.key('Return'); self.wait(1.2)
    def name(self, text):
        self.wait(1.5); self.key('Escape'); self.wait(.4); self.key('Escape'); self.wait(.3); self.type(text, .1); self.wait(.4); self.key('Return'); self.wait(3)
    def shot(self, name):
        subprocess.run(['import', '-display', DISP, '-window', 'root', '-crop', '640x400+0+0', '+repage',
                        '%s/shots/%s.png' % (W, name)], check=True, timeout=60)
    def do(self, c):
        k, _, a = c.partition(':')
        v = [float(q) for q in a.split(',')] if k in ('m', 'c', 'd', 'w') else []
        if k == 'm': self.move(*v)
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
