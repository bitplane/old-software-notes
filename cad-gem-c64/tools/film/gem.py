"""gem.py SCENE...: drives CAD GEM in VICE frame by frame over the binary monitor (emulated time, so a busy
computer cannot spoil it). Frames at 30 a second of C64 time go to raw/em/SCENE.raw, cues and rings to SCENE.json."""
import sys, os, time, struct, zlib, json, subprocess, wave
sys.path.insert(0, 'em'); from bm import Bm, HB, VB
import numpy as np
from PIL import Image
W = os.getcwd()

class Rec:
    def __init__(s, f): s.f = open(f, 'wb'); s.n = 0
    def write(s, b):
        z = zlib.compress(b, 1); s.f.write(struct.pack('<I', len(z)) + z); s.n += 1

IO = 3
class Gem(Bm):
    sp = 1; acc = 0.0; ev = []
    def _tick(s, n):
        # one 'continue' is taken per frame; a ping queued behind the last one leaves VICE stopped
        s.out = b''; want = set()
        for i in range(n):
            if s.rec:
                s.acc += 0.6 / s.sp
                if s.acc >= 1 - 1e-6: s.acc -= 1; want.add(s._q(0x84, b'\x01\x00'))
            s._q(0xaa); s.n += 1
        last = s._q(0x81); s.k.sendall(s.out)
        while True:
            ty, err, rid, b = s.resp()
            if rid in want: s.rec.write(s._im(b).tobytes())
            if rid == last: break
    def wait(s, sec): s.tick(max(1, int(round(sec * 50))))
    def palette(s):
        b = s.cmd(0x91, b'\x01'); n, = struct.unpack('<H', b[:2]); i = 2; out = []
        for _ in range(n):
            size = b[i]; out.append(list(b[i + 1:i + 4])); i += size + 1
        return out
    def png(s, name):
        I = Image.fromarray(s.shot().copy(), 'P'); I.putpalette(sum(s.pal[:16], [])); I.save('shots/' + name + '.png')
    def settle(s, quiet=0.4, limit=30.0):
        a = s.shot().tobytes(); still = 0.0; t = 0.0
        while still < quiet and t < limit:
            s.wait(0.1); t += 0.1; b = s.shot().tobytes(); still = still + 0.1 if a == b else 0.0; a = b
    def until_change(s, before, limit=4.0):
        t = 0.0
        while t < limit:
            s.wait(0.06); t += 0.06
            if s.shot().tobytes() != before: return True
        return False
    def key(s, c, gap=0.2, quiet=0.3):
        before = s.shot().tobytes(); s.keys(c)
        if not s.until_change(before): print('no answer to', c, flush=True)
        s.settle(quiet); s.wait(gap)
    def typ(s, text, gap=0.16):
        for c in text: s.key(c.upper().encode(), gap=gap, quiet=0.1)   # PETSCII: unshifted letters are capitals
    def ent(s, gap=0.2, quiet=0.5): s.key(b'\r', gap=gap, quiet=quiet); s.ready(); s.settle(0.2)
    def pos(s):
        m = s.cmd(1, struct.pack('<BHHBH', 0, 0xd000, 0xd001, 0, IO))[2:]; hi = s.cmd(1, struct.pack('<BHHBH', 0, 0xd010, 0xd010, 0, IO))[2]
        return m[0] + 256 * (hi & 1), m[1]
    def goto(s, x, y, tol=3):
        for _ in range(800):
            px, py = s.pos(); d = []
            if py - y > tol: d.append('up')
            elif y - py > tol: d.append('down')
            if px - x > tol: d.append('left')
            elif x - px > tol: d.append('right')
            if not d: break
            s.stick('+'.join(d)); s.wait(0.02)
        else: print('goto stopped at', s.pos(), 'wanted', x, y, flush=True)
        s.stick(); s.wait(0.15)
    def push(s, d, limit=8.0):
        "hold the stick until the arrow stops"
        last = None; t = 0.0
        while t < limit:
            s.stick(d); s.wait(0.1); t += 0.1; p = s.pos()
            if p == last: break
            last = p
        s.stick(); s.wait(0.15)
    def fire(s, after=0.4):
        s.stick('fire'); s.wait(0.3); s.stick(); s.wait(after)
    def ready(s, limit=90.0):
        "wait while the drive's motor or light is on (the program loads its parts as it goes)"
        t = idle = 0.0
        while idle < 0.6 and t < limit:
            s.wait(0.2); t += 0.2
            v = s.cmd(1, struct.pack('<BHHBH', 0, 0x1c00, 0x1c00, 1, 0))[2]
            idle = idle + 0.2 if not v & 0x0c else 0.0
    def press(s, quiet=1.0):
        before = s.shot().tobytes(); s.fire(0.1)
        s.until_change(before); s.settle(quiet); s.ready(); s.settle(0.4)
    def menu(s, x):
        s.goto(x, 58); s.push('up', 2); s.press()
    def leave(s):
        s.goto(184, 200); s.push('down'); s.press()
    def stop(s):
        "RUN/STOP: the program takes it from the keyboard buffer as character 3"
        before = s.shot().tobytes(); s.keys(b'\x03'); s.until_change(before); s.settle(0.6); s.ready()
    def disk(s, path):
        # the text monitor only listens while the machine runs
        rec, s.rec = s.rec, None
        s.cmd(0xaa)
        with open(W + '/kb.fifo', 'w') as f: f.write('attach "%s" 8\n' % path)
        time.sleep(3); s.cmd(0x81); s.rec = rec; s.wait(1)
    def nudge(s, y):
        "move a picked-up point until its arrow is at sprite y"
        for _ in range(600):
            py = s.pos()[1]
            if py == y: break
            s.stick('up' if py > y else 'down'); s.wait(0.02 if abs(py - y) > 4 else 0.02); s.stick()
            if abs(py - y) <= 4: s.wait(0.1)
        s.stick(); s.wait(0.3)
    def snap(s, name):
        f = (W + '/raw/em/' + name + '.vsf').encode(); s.cmd(0x41, struct.pack('<BBB', 1, 1, len(f)) + f)
    def unsnap(s, name):
        f = (W + '/raw/em/' + name + '.vsf').encode(); s.cmd(0x42, bytes([len(f)]) + f); s.stick(); s.wait(0.2)
    def begin(s, name): s.rec = Rec('raw/em/%s.raw' % name); s.ev = []; s.acc = 0.0; s.sp = 1; s.name = name; s.t0 = time.time()
    def mark(s, kind, value): s.ev.append([s.rec.n if s.rec else 0, kind, value])
    def cue(s, i): s.mark('cue', i); print('cue', i, round(s.rec.n / 30, 1), round(time.time() - s.t0), flush=True)
    def close(s):
        json.dump(s.ev, open('raw/em/%s.json' % s.name, 'w')); s.rec.f.close(); s.png('end_' + s.name)
        print('SCENE', s.name, 'saved', round(s.rec.n / 30, 1), 's', flush=True); s.rec = None

MCREATE, MEDIT, MVIEW, MDISK, DSAVE, DLOAD = 48, 108, 172, 240, 113, 55
VROT, VSHIFT = 48, 116
RDOWN, RRIGHT, RLEFT = (56, 69), (60, 77), (184, 69)
POINTS = [(-80, 50, -40), (80, 50, -40), (80, 50, 40), (-80, 50, 40), (-90, 0, -50), (90, 0, -50), (90, 0, 50), (-90, 0, 50), (-99, -60, 0), (99, -60, 0)]

def boot(g):
    "to the title screen"
    f = (W + '/cadgem.d64:cad gem').encode(); g.cmd(0xdd, struct.pack('<BHB', 1, 0, len(f)) + f)
    for i in range(400):
        g.wait(1)
        im = g.shot()
        yellow = sum(int((im == c).sum()) for c, (r, gg, b) in enumerate(g.pal[:16]) if r > 150 and gg > 150 and b < 140)
        if yellow > 2500: break
    else: raise SystemExit('no title screen')
    g.settle(1.0); g.png('em_title'); g.snap('s_title')

def point(g, i, gap):
    x, y, z = POINTS[i]
    for v in (x, y, z):
        g.typ(str(v), gap); g.ent(gap, 0.3)
    g.mark('ring', [160 + x, 100 + y])

def title(g):
    g.unsnap('s_title'); g.begin('title'); g.cue('01'); t0 = g.shot().tobytes(); g.wait(10.0)
    print('title after 10 s', 'same' if g.shot().tobytes() == t0 else 'gone', flush=True)
    g.cue('02'); g.wait(0.8); g.fire(0.3)
    print('after button', 'same' if g.shot().tobytes() == t0 else 'changed', round(g.rec.n / 30, 1), flush=True)
    t = 0
    while t < 60 and int((g.shot()[16 + 1:16 + 10, 24:344] != g.shot()[16 + 100, 30]).sum()) < 300 or g.shot().tobytes() == t0:
        g.wait(1.0); t += 1
        if t > 60: break
    g.ready(); g.settle(1.0); print('menu after', t, 's', round(g.rec.n / 30, 1), flush=True); g.png('em_menu'); g.close(); g.snap('s_menu')

def create(g):
    g.begin('create'); g.cue('04'); g.wait(0.5); g.mark('view', 'menu'); g.menu(MCREATE)
    g.cue('05'); g.mark('view', 'box'); g.typ('tote', 0.3); g.ent(); g.typ('y', 0.3); g.ent(0.3, 1.0); g.close(); g.snap('s_create')

def points(g):
    g.begin('points'); g.mark('view', 'readout'); g.cue('06'); g.wait(1.0); point(g, 0, 0.3)
    g.mark('view', 'full'); g.cue('07'); point(g, 1, 0.25)
    g.cue('08'); g.sp = 3; point(g, 2, 0.15); point(g, 3, 0.15); point(g, 4, 0.15); point(g, 5, 0.15)
    g.cue('09'); point(g, 6, 0.15); point(g, 7, 0.15); point(g, 8, 0.15); point(g, 9, 0.15); g.sp = 1; g.wait(1.0); g.png('em_points')
    g.cue('11'); g.wait(2.0); g.mark('rings', 'off'); g.stop(); g.wait(1.0); g.close(); g.snap('s_points')

def join(g):
    def set_(): g.ent(0.1, 0.25)
    def hops(n):
        for _ in range(abs(n)): g.key(b'+' if n > 0 else b'-', gap=0.1, quiet=0.15)
    def line(n): set_(); hops(n); set_()
    g.unsnap('s_points'); g.begin('join')
    g.cue('12'); g.wait(1.0); line(1)
    g.cue('13'); line(1); line(1); line(-3)
    g.cue('14'); hops(4); line(1); hops(2); line(-1)
    g.cue('15'); hops(4); line(4); line(4); line(-1); line(-4)
    g.cue('16'); hops(-2); line(4); line(4); line(-3); line(-4)
    g.cue('17'); hops(6); line(1); g.wait(1.5); g.png('em_joined'); g.close(); g.snap('s_join')

def edit(g):
    g.begin('edit'); g.cue('18'); g.wait(2.5); g.stop()
    g.cue('19'); g.mark('view', 'menu'); g.menu(MEDIT); g.goto(56, 50); g.press(); g.mark('view', 'readout'); g.key(b'G', gap=0.5); g.typ('9', 0.5); g.ent(); g.mark('view', 'full')
    g.cue('20'); g.wait(1.5); g.ent(); g.wait(0.5); g.nudge(75); g.wait(0.5)
    g.cue('21'); g.press(); g.mark('view', 'readout'); g.key(b'G', gap=0.3); g.mark('view', 'full'); g.typ('10', 0.3); g.ent(); g.ent(); g.nudge(75); g.press()
    g.cue('22'); g.wait(2.5); g.png('em_raised')
    g.cue('23'); g.stop(); g.wait(0.5); g.leave(); g.png('em_main'); g.close(); g.snap('s_edit')

def save(g):
    subprocess.check_call(['c1541', '-format', 'ours,01', 'd64', W + '/ours.d64'], stdout=subprocess.DEVNULL)
    g.begin('save'); g.cue('24'); g.wait(1.0); g.menu(MDISK); g.goto(DSAVE, 58); g.wait(0.4); g.push('up', 2); g.press(2.0); g.png('em_askname')
    g.disk(W + '/ours.d64'); g.typ('tote', 0.45); g.ent(0.3, 2.5); g.wait(1.0); g.png('em_saved'); g.disk(W + '/cadgem.d64'); g.close(); g.snap('s_save')

def view(g):
    g.begin('view'); g.cue('25'); g.wait(0.5); g.menu(MVIEW); g.wait(1.5); g.png('em_view0')
    g.cue('26'); g.press(0.5); g.goto(VROT, 50); g.press(0.5); g.goto(*RRIGHT); g.press(0.5); g.typ('35', 0.5); g.ent(0.3, 2.0)
    g.cue('27'); g.wait(3.5); g.png('em_view1')
    g.cue('28'); g.press(0.5); g.goto(VROT, 50); g.press(0.5); g.goto(*RDOWN); g.press(0.5); g.typ('25', 0.4); g.ent(0.3, 2.0); g.wait(1.0); g.png('em_view2')
    g.cue('29'); g.press(0.5); g.goto(VROT, 50); g.press(0.5); g.goto(*RLEFT); g.press(0.5); g.typ('70', 0.4); g.ent(0.3, 2.0); g.wait(2.5); g.png('em_view3'); g.close()

def spin(g):
    "the saved figure, turned ten degrees at a time by the program itself; one picture of each"
    g.unsnap('s_menu'); g.rec = None
    g.menu(MDISK); g.goto(DLOAD, 58); g.push('up', 2); g.press(2.0); g.disk(W + '/ours.d64'); g.press(3.0); g.goto(40, 62); g.press(3.0); g.disk(W + '/cadgem.d64')
    g.menu(MVIEW); g.settle(1.5); g.png('em_loaded')
    bar = lambda: int((g.shot()[16 + 8:16 + 12, 24:344] == g.shot()[16 + 2, 2]).sum()) < 0 or int((g.shot()[16 + 6:16 + 13, 24:344] != g.shot()[16 + 150, 26]).sum(axis=1).max()) > 250
    def body(): return g.shot()[16 + 24:216, 24:344].copy()
    def op(mx, item, amount):
        for attempt in range(4):
            if not bar(): g.press(0.3)
            g.goto(mx, 50); g.press(0.3); g.goto(*item); g.press(0.3)
            before = g.shot().tobytes(); g.keys(amount[0].encode())
            if not g.until_change(before, 2.0): print('again', flush=True); continue
            g.settle(0.1); g.typ(amount[1:], 0.05); g.ent(0.1, 1.5); return
        raise SystemExit('rotation not answered')
    op(VSHIFT, (124, 77), '30'); g.png('em_shifted')
    frames, arrows = [g.shot().copy()], [g.pos()]
    for i in range(35):
        op(VROT, RRIGHT, '10')
        im = g.shot().copy(); frames.append(im); arrows.append(g.pos())
        if i % 9 == 8: g.png('em_spin%02d' % i)
        print('spin', i, 'menu' if bar() else '', flush=True)
    np.save('raw/em/spin.npy', np.stack(frames)); json.dump(arrows, open('raw/em/arrows.json', 'w'))

def probe(g):
    g.unsnap('s_points'); g.png('pr_a'); g.keys(b'\x03'); g.wait(2); g.png('pr_b'); print('91', g.mem(0x90, 0x92).hex(), flush=True)
    if g.shot().tobytes() == g.a0 if hasattr(g, 'a0') else False: pass
    g.stop(); g.png('pr_c'); g.stop(); g.png('pr_d')

g = Gem()
g.cmd(0xaa); time.sleep(3)
g.pal = g.palette(); json.dump(g.pal, open('raw/em/pal.json', 'w'))
g.cmd(0x81)
for name in sys.argv[1:]:
    t = time.time(); globals()[name](g); print('done', name, round(time.time() - t), 's wall', flush=True)
g.cmd(0xbb)
