#!/usr/bin/env python3
"""Drive CAD4 on the hidden display and, if asked, keep a still for every step.
Frames are the 800x600 guest screen; the timeline is written as JSON for render.py.
Usage as a module: R = Rec(outdir or None); R.move/click/type/key/hold; R.seg(name); R.close()."""
import hashlib, json, math, os, subprocess, sys, time
from PIL import Image, ImageGrab
import numpy as np

W = os.environ.get('W') or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DISP = ':315'
BOX = (192, 163, 992, 763)   # the guest picture inside the 1024x768 X screen
FPS = 30


# Windows 3.1 pointers as CAD4 shows them: pixels relative to the hot spot, for checking where the pointer really is
def _arrow():
    rows = """##
#.#
#..#
#...#
#....#
#.....#
#......#
#.......#
#........#
#.........#
#......#####
#...#..#
#..##..#
#.#.##..#
##...#..#
#.....#..#
......#..#
.......#..#
.......#..#
........##""".split()
    blk = [(i, j) for j, r in enumerate(rows) for i, c in enumerate(r) if c == '#']
    wht = [(i, j) for j, r in enumerate(rows) for i, c in enumerate(r) if c == '.' and '#' in r[:i] and '#' in r[i:]]
    return blk, wht, []

def _black():
    spans = {2: [(0, 1)], 3: [(0, 2)], 4: [(0, 3)], 5: [(0, 4)], 6: [(0, 5)], 7: [(0, 6)], 8: [(0, 7)], 9: [(0, 8)], 10: [(0, 9)],
             11: [(0, 9)], 12: [(0, 5)], 13: [(0, 6)], 14: [(0, 1), (4, 6)]}
    blk = [(i, j) for j, s in spans.items() for a, b in s for i in range(a, b + 1)]
    clear = [(-2, j) for j in range(2, 14)] + [(s[-1][1] + 3, j) for j, s in spans.items() if j < 10]
    return blk, [], clear

def _box():
    pts = []
    for sx in (-9, 9):
        for sy in (-9, 9):
            pts += [(sx - k * (1 if sx > 0 else -1), sy) for k in range(6)]
            pts += [(sx, sy - k * (1 if sy > 0 else -1)) for k in range(6)]
    return sorted(set(pts)), [(0, 0)], []

CURSORS = [_arrow(), _black(), _box()]


def locate(im, near, reach):
    g = np.asarray(im.convert('RGB'))
    black, white = np.pad(g.max(axis=2) < 40, 100), np.pad(g.min(axis=2) > 230, 100)
    nx, ny = near
    best = None
    for blk, wht, clear in CURSORS:
        x0, x1 = max(0, nx - reach), min(800, nx + reach + 1)
        y0, y1 = max(0, ny - reach), min(600, ny + reach + 1)
        acc = np.ones((y1 - y0, x1 - x0), bool)
        for pts, a in ((blk, black), (wht, white), (clear, ~black)):
            for i, j in pts:
                acc &= a[100 + y0 + j:100 + y1 + j, 100 + x0 + i:100 + x1 + i]
        ys, xs = np.nonzero(acc)
        for y, x in zip(ys + y0, xs + x0):
            d = abs(x - nx) + abs(y - ny)
            if best is None or d < best[0]:
                best = (d, int(x), int(y))
    return None if best is None else best[1:]


class Rec:
    def __init__(self, out=None, state=W + '/pointer.json'):
        self.out, self.state = out, state
        self.segs, self.cur, self.last = [], None, None
        self.env = dict(os.environ, DISPLAY=DISP)
        if out:
            os.makedirs(out + '/f', exist_ok=True)
        self.x, self.y = 400, 300
        self.park = None
        self.home()

    def xdo(self, *a):
        subprocess.run(['xdotool'] + [str(v) for v in a], env=self.env, check=True, timeout=30)

    def home(self):
        a = []
        for _ in range(60):
            a += ['mousemove_relative', '--', -30, -30, 'sleep', 0.035]
        self.xdo(*a)
        time.sleep(0.3)
        self.x = self.y = 0
        self._walk(400, 300)
        self.fix(400, 300, reach=60)

    def _walk(self, x, y):
        while (self.x, self.y) != (x, y):
            dx = max(-20, min(20, x - self.x)); dy = max(-20, min(20, y - self.y))
            self.xdo('mousemove_relative', '--', dx, dy)
            self.x += dx; self.y += dy
            time.sleep(0.035)
        time.sleep(0.2)

    def fix(self, x, y, reach=90):
        """Look for the pointer and put it where it should be."""
        for i in range(5):
            p = self.where((x, y), reach)
            if p is None or p == (x, y):
                if p is None and i == 0:
                    print('pointer not seen near', x, y, flush=True)
                return
            print('pointer off', p, 'wanted', (x, y), flush=True)
            self.x, self.y = p
            self._walk(x, y)

    def where(self, near, reach):
        """The pointer's place once it has stopped (the guest lags when the machine is busy)."""
        last = 'no'
        for i in range(12):
            time.sleep(0.3)
            p = locate(self.grab(), near, reach)
            if p == last:
                break
            last = p
        return last

    def grab(self):
        for i in range(5):
            try:
                return ImageGrab.grab(bbox=BOX, xdisplay=DISP).convert('RGB')
            except OSError:
                time.sleep(0.2)
        raise RuntimeError('grab failed')

    def _store(self, im):
        h = hashlib.md5(im.tobytes()).hexdigest()[:16]
        p = f'{self.out}/f/{h}.png'
        if not os.path.exists(p):
            im.save(p, compress_level=1)
        return h

    def frame(self, n=1, im=None):
        """Add the screen as it is now to the take, shown for n pictures."""
        if not self.out or self.cur is None:
            return
        h = self._store(im or self.grab())
        ev = self.cur['ev']
        if ev and ev[-1][0] == 'f' and ev[-1][1] == h:
            ev[-1][2] += n
        else:
            ev.append(['f', h, n])

    def seg(self, name, say='', view=None):
        self.cur = {'name': name, 'say': say, 'ev': []}
        self.segs.append(self.cur)
        print('SEG', name, flush=True)
        if view is not None:
            self.view(view)
        self.frame(3)

    def view(self, v):
        """v: None/'full' or (x, y, w) in guest dots, 4:3."""
        if self.out and self.cur is not None:
            self.cur['ev'].append(['v', v])

    def beat(self):
        """A place where the picture may rest if the words take longer."""
        if self.out and self.cur is not None:
            self.cur['ev'].append(['b'])

    def move(self, x, y, speed=1.0):
        x, y = int(round(x)), int(round(y))
        x0, y0 = self.x, self.y
        d = math.hypot(x - x0, y - y0)
        if d < 1:
            return
        if not self.out:
            self._walk(x, y)
            self.fix(x, y)
            return
        n = max(4, int(round(FPS * (0.22 + d / 720.0) / speed)))
        for i in range(1, n + 1):
            t = i / n
            s = t * t * (3 - 2 * t)
            bow = math.sin(math.pi * t) * d * 0.035
            tx = x0 + (x - x0) * s - (y - y0) / d * bow
            ty = y0 + (y - y0) * s + (x - x0) / d * bow
            tx, ty = int(round(max(1, min(798, tx)))), int(round(max(1, min(598, ty))))
            if i == n:
                tx, ty = x, y
            dx, dy = tx - self.x, ty - self.y
            while dx or dy:
                a, b = max(-20, min(20, dx)), max(-20, min(20, dy))
                self.xdo('mousemove_relative', '--', a, b)
                self.x += a; self.y += b; dx -= a; dy -= b
            time.sleep(0.045)
            self.frame(1)
        self.fix(x, y)
        self.frame(1)

    def settle(self, most=20.0, quiet=0.8):
        """Wait until the screen has stopped changing."""
        t0 = time.time(); a = self.grab(); same = time.time()
        while time.time() - t0 < most:
            time.sleep(0.25)
            b = self.grab()
            # a blinking text caret must not count as a change
            if (np.asarray(a) != np.asarray(b)).any(axis=2).sum() > 40:
                a, same = b, time.time()
            elif time.time() - same >= quiet:
                return b
        return a

    def click(self, x=None, y=None, button=1, rest=6, quiet=0.8):
        if x is not None:
            self.move(x, y)
        self.frame(4)
        self.xdo('mousedown', button)
        time.sleep(0.25)
        self.frame(4)
        self.xdo('mouseup', button)
        time.sleep(0.3)
        im = self.settle(quiet=quiet)
        self.frame(rest, im)
        self.beat()

    def dclick(self, x, y):
        self.move(x, y)
        self.frame(4)
        # one xdotool call: separate ones can be too far apart for a double click on a busy machine
        self.xdo('mousedown', 1, 'sleep', 0.06, 'mouseup', 1, 'sleep', 0.1, 'mousedown', 1, 'sleep', 0.06, 'mouseup', 1)
        self.frame(12, self.settle())
        self.beat()

    def drag(self, x1, y1, x2, y2):
        self.move(x1, y1)
        self.frame(4)
        self.xdo('mousedown', 1); time.sleep(0.3)
        self.move(x2, y2, speed=0.8)
        self.frame(6)
        self.xdo('mouseup', 1); time.sleep(0.3)
        self.frame(8, self.settle())
        self.beat()

    def shift_right(self):
        """Shift + right button: leave the running command."""
        self.frame(3)
        self.xdo('keydown', 'Shift_L'); time.sleep(0.6)
        self.xdo('mousedown', 3); time.sleep(0.5)
        self.frame(4)
        self.xdo('mouseup', 3); time.sleep(0.8)
        self.xdo('keyup', 'Shift_L'); time.sleep(0.5)
        # a lost key-up would leave Shift held in the guest and spoil typed numbers: tap it once more
        self.xdo('keydown', 'Shift_L'); time.sleep(0.3)
        self.xdo('keyup', 'Shift_L'); time.sleep(0.3)
        self.frame(8, self.settle())
        self.beat()

    def unstick(self):
        """Tap the modifiers: a key-up lost in the guest leaves one held and spoils typing."""
        for m in ('Shift_L', 'Shift_R', 'Control_L'):
            self.xdo('keydown', m); time.sleep(0.15); self.xdo('keyup', m); time.sleep(0.15)

    def key(self, k, rest=6):
        names = {'alt': 'Alt_L', 'ctrl': 'Control_L'}
        parts = k.split('+')
        mods = [names[p] for p in parts[:-1]]
        for m in mods:
            self.xdo('keydown', m); time.sleep(0.3)
        self.xdo('keydown', parts[-1]); time.sleep(0.15); self.xdo('keyup', parts[-1]); time.sleep(0.4)
        for m in reversed(mods):
            self.xdo('keyup', m); time.sleep(0.3)
        self.frame(rest, self.settle(quiet=0.6))

    def type(self, text, per=4):
        self.unstick()
        for ch in text:
            self.xdo('type', '--delay', 60, '--', ch)
            time.sleep(0.25)
            if self.out:
                self.frame(per, self.settle(quiet=0.4, most=6))

    def point(self, a, b):
        """Type a point into CAD4's coordinate box (it opens round the pointer)."""
        if self.park:
            self.move(*self.park)
        self.unstick()
        self.type(a); self.frame(3); self.key('Tab', 3)
        self.type(b); self.frame(8); self.key('Return', 10)
        time.sleep(0.4)
        self.frame(4, self.settle())
        self.beat()

    def hold(self, sec):
        time.sleep(0.2)
        self.frame(int(sec * FPS), self.settle())
        self.beat()

    def shot(self, name):
        self.settle().save(f'{W}/shots/{name}.png')

    def close(self):
        if self.out:
            json.dump(self.segs, open(self.out + '/timeline.json', 'w'))


def run(cmds):
    """Exploring: 'c X Y; t text; k Return; p 1 2; s name; w 2; sr; m X Y' from the command line."""
    r = Rec()
    for c in cmds.split(';'):
        a = c.split()
        if not a:
            continue
        op = a[0]
        if op == 'c': r.click(int(a[1]), int(a[2]))
        elif op == 'rc': r.click(int(a[1]), int(a[2]), button=3)
        elif op == 'm': r.move(int(a[1]), int(a[2]))
        elif op == 't': r.type(' '.join(a[1:]))
        elif op == 'k': r.key(a[1])
        elif op == 'p': r.point(a[1], a[2])
        elif op == 'sr': r.shift_right()
        elif op == 'dd': r.dclick(int(a[1]), int(a[2]))
        elif op == 'drag': r.drag(*[int(v) for v in a[1:5]])
        elif op == 's': r.shot(a[1])
        elif op == 'w': time.sleep(float(a[1]))
        else: raise SystemExit('unknown ' + op)


if __name__ == '__main__':
    run(sys.argv[1])
