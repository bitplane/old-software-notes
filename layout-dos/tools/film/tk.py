"""Drive LayOut in DOSBox-X on display :300 and take a still of the program window after every step."""
import os, subprocess, time, json, hashlib
from PIL import ImageGrab, Image, ImageChops
W = os.environ['WORK']; DISP = ':300'
ENV = dict(os.environ, DISPLAY=DISP)

def x(*a):
    return subprocess.run(['xdotool', *map(str, a)], check=True, timeout=20, env=ENV, capture_output=True, text=True).stdout

def look(img):
    """what counts as the same picture"""
    if img.size == (720, 400):
        img = img.copy(); img.paste((0, 0, 0), (480, 0, 720, 16))   # the running clock in the banner
    return hashlib.sha1(img.tobytes()).digest()

class Session:
    def __init__(self, out=None):
        self.win = x('search', '--name', 'DOSBox').split()[-1]
        self.out = out; self.log = []; self.label = None; self.cue = None; self.quiet = False
        if out: os.makedirs(out, exist_ok=True)

    def grab(self):
        g = dict(l.split('=') for l in x('getwindowgeometry', '--shell', self.win).split())
        X, Y, w, h = (int(g[k]) for k in ('X', 'Y', 'WIDTH', 'HEIGHT'))
        return ImageGrab.grab(bbox=(X, Y, X + w, Y + h), xdisplay=DISP).convert('RGB')

    states = frozenset()

    def settle(self, limit=4.0, still=.3):
        """wait until no new picture has turned up for 'still' seconds. Blinking cursors only go to and fro
        between pictures already seen, and the banner clock is left out of the comparison."""
        end = time.time() + limit; b = self.grab(); seen = {look(b)}; since = time.time()
        while time.time() < end:
            time.sleep(.09); b = self.grab(); k = look(b)
            if k not in seen: seen.add(k); since = time.time()
            elif time.time() - since >= still: break
            if len(seen) > 6: seen = {k}
        self.states = seen
        return b

    def wait_change(self, before, limit):
        end = time.time() + limit; old = set(self.states) | {look(before)}
        while time.time() < end:
            time.sleep(.09)
            if look(self.grab()) not in old: return True
        return False

    def snap(self, dwell, label=None, img=None, **extra):
        if not self.out: return
        img = img or self.settle(1.0)
        name = hashlib.sha1(img.tobytes() + str(img.size).encode()).hexdigest()[:16] + '.png'
        p = os.path.join(self.out, name)
        if not os.path.exists(p): img.save(p)
        self.log.append(dict(img=name, dwell=dwell, label=label, cue=self.cue, **extra))

    # one visible step each
    def key(self, k, dwell=.55, label=None, wait=None, still=1.0, patience=None):
        before = self.grab(); x('key', '--delay', 60, k)
        seen = self.wait_change(before, patience or (3 if k == 'Delete' else 25))
        if not seen and k != 'Delete': print('NOTE: nothing changed after', k, 'in', self.cue, flush=True)
        names = {'Return': 'Enter', 'Escape': 'Esc', 'space': 'Space', 'Delete': 'Del'}
        self.snap(dwell, label if label is not None else names.get(k, k.upper() if len(k) == 1 else k), img=self.settle(20, .25 if k == 'Delete' else still))

    def type(self, text, per=.12, after=.25):
        done = ''
        for c in text:
            before = self.grab(); x('type', '--delay', 60, '--', c); done += c
            self.wait_change(before, 2.5 if c == ' ' else 12)
            self.snap(per, done, img=self.settle(8, .2))
        if self.log: self.log[-1]['dwell'] += after

    def rel(self, dx, dy, dwell=1/30, settle=.06):
        x('mousemove_relative', '--', dx, dy); time.sleep(settle)
        self.snap(dwell, None, img=self.grab() if self.out else None)

    def move(self, dx, dy, secs=None):
        """move the DOS mouse by counts in small eased steps, a still for each"""
        dist = max(abs(dx), abs(dy))
        if not dist: return
        secs = secs or min(1.3, .35 + dist / 320)
        n = max(2, min(int(secs * 30), dist), -(-int(dist * 1.5) // 8)); secs = max(secs, n / 30); px = py = 0
        for i in range(1, n + 1):
            t = i / n; e = t * t * (3 - 2 * t); qx, qy = round(dx * e), round(dy * e)
            if (qx, qy) != (px, py): self.rel(qx - px, qy - py, secs / n)
            else: self.linger(secs / n)
            px, py = qx, qy

    def click(self, button=1, dwell=.55):
        before = self.settle(5, .2); x('mousedown', button); time.sleep(.25); x('mouseup', button)   # the program acts on release
        if not self.wait_change(before, 8): print('NOTE: nothing changed after button', button, 'in', self.cue, flush=True)
        self.snap(dwell, {1: 'left button', 2: 'middle button', 3: 'right button'}[button], click=button, img=self.settle(20, .7))

    def hold(self, secs):
        self.snap(secs, None, img=self.settle(10, .5))

    def at(self, frac):   # don't start what follows before this fraction of the spoken line
        self.log.append(dict(at=frac, cue=self.cue))

    def view(self, rect):   # zoom: (x, y, w) as fractions of the 4:3 picture, or None for the whole screen
        self.log.append(dict(view=rect, cue=self.cue))

    # ----- mouse mode -----
    def cursor(self):
        for attempt in range(5):
            try: return self._cursor()
            except RuntimeError:
                if attempt == 4: self.settle().save(W + '/probe/stuck.png'); raise
                time.sleep(.6)

    def _cursor(self):
        f = json.load(open(W + '/tools/font.json')); im = self.settle(1.5); row = f['row']; out = []; cur = ''
        for c in range(10):
            g = im.crop((c*8, row*16, c*8+8, row*16+16)).convert('L').point(lambda v: 255 if v > 100 else 0).tobytes()
            if any(g): cur += f['font'].get(g.hex(), '6')
            elif cur: out.append(int(cur)); cur = ''
        if cur: out.append(int(cur))
        if len(out) != 2: raise RuntimeError(f'cannot read the cursor position: {out}')
        return out

    def origin(self):
        g = dict(l.split('=') for l in x('getwindowgeometry', '--shell', self.win).split())
        return int(g['X']) + 89, int(g['Y']) + 5

    def host(self, u, v):
        ox, oy = self.origin(); x('mousemove', round(ox + 2*u) + 1, round(oy + 2*v) + 1)

    def arrive(self, u, v, limit=30):
        """set the host pointer and wait for the program to show the arrow there"""
        self.host(u, v); end = time.time() + limit; again = time.time() + 6
        while time.time() < end:
            try:
                if self._cursor() == [u, v]: return True
            except RuntimeError: pass
            if time.time() > again: self.host(u + 1, v); time.sleep(.2); self.host(u, v); again = time.time() + 6
            time.sleep(.1)
        print('WARNING: arrow not seen at', (u, v), 'in', self.cue, flush=True); return False

    def to(self, u, v, secs=None):
        """move the pointer to u,v (drawing units) in eased steps, a still for each. The emulator is not
        holding the mouse, so the DOS arrow goes where the host pointer is."""
        a, b = self.cursor()
        dist = max(abs(u-a), abs(v-b)) * 2
        if not dist: return
        secs = secs or min(1.4, .45 + dist / 320)
        n = max(5, min(18, int(secs * 14)))
        for i in range(1, n + 1):
            t = i / n; e = t*t*(3 - 2*t)
            self.arrive(round(a + (u-a)*e), round(b + (v-b)*e))
            self.snap(secs / n, None, img=self.settle(5, .15))

    def linger(self, secs):
        for e in reversed(self.log):
            if 'dwell' in e: e['dwell'] += secs; return

    def pick(self, letter, dwell=.7):
        """choose a block in mouse mode; the program can drop a key while it is still drawing, so look and press again"""
        for attempt in range(4):
            x('key', '--delay', 90, letter); end = time.time() + 20; ok = False
            while time.time() < end and not ok:
                time.sleep(.2)
                try: self._cursor(); ok = True
                except RuntimeError: pass
            if ok: break
            print('NOTE: key', letter, 'was dropped', flush=True)
        # park the host pointer where the program put its arrow, so that the first move starts there
        self.settle(10, 1.0); at = self.cursor(); self.arrive(*at)
        self.snap(dwell, letter.upper(), img=self.settle(8, .5))
