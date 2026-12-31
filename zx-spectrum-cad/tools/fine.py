# fine.py make|reopen NAME... : draw, save and re-open the fine test drawings of Spectrum C.A.D. Run in the box.
# Needs in ~/work/zx-spectrum-cad: 48.rom, prog.tzx, base.szx (snapshot with the program loaded), if1-2.rom, and
# mem.py and spectrum_cad.py in scripts/. Run in the box with OLDCAD=<workshop folder>. Also: save NAME, print NAME, mdr x, mdrload x.
import os, sys, time, signal, subprocess, shutil, json
sys.dont_write_bytecode = True
H = os.environ['HOME']; W = H + '/tmp/oc-data-zx-spectrum-cad'; DISP = ':438'
OLDCAD = os.environ['OLDCAD']
sys.path.insert(0, W + '/scripts'); import mem, spectrum_cad as sc
env = dict(os.environ, DISPLAY=DISP)
SPEED = int(os.environ.get('SPEED', '200'))
def xd(*a): subprocess.run(['xdotool', *a], env=env, check=True)
def press(k, hold=0.1):
    fk = {'F1':'67','F2':'68','F6':'72','F10':'76'}.get(k, k)
    xd('keydown', fk); time.sleep(hold); xd('keyup', fk); time.sleep(0.12)
def chord(*ks):
    for k in ks: xd('keydown', k); time.sleep(0.08)
    time.sleep(0.08)
    for k in ks: xd('keyup', k)
    time.sleep(0.2)
def text(s):
    for ch in s: press({' ':'space', '.':'period', '-':'minus', '_':'underscore'}.get(ch, ch))
def shot(name):
    subprocess.run(['import','-window','root','-crop','320x240+160+140','+repage',f'{W}/shots/{name}.png'], env=env, check=True)
def xserver():
    if subprocess.run(['xdotool','getmouselocation'], env=env, capture_output=True).returncode:
        for n, c in (('xvfb', ['Xvfb', DISP, '-screen','0','640x480x24','-nolisten','tcp']), ('openbox', ['openbox'])):
            p = subprocess.Popen(c, env=env, stdout=open(f'{W}/{n}.log','w'), stderr=subprocess.STDOUT, start_new_session=True)
            open(f'{W}/{n}.pid','w').write(str(p.pid)); time.sleep(1.2)
class Fuse:
    def __init__(self, tape, snap=W+'/base.szx', extra=()):
        self.p = subprocess.Popen([OLDCAD+'/tools/sandbox','--display',DISP[1:],W,'--','env','SDL_VIDEODRIVER=x11','SDL_AUDIODRIVER=dummy',
            'fuse-sdl','--no-sound','--no-statusbar','--no-auto-load','--speed',str(SPEED),'--machine','48','--rom-48',W+'/48.rom','--tape',tape,*(('--snapshot',snap) if snap else ()),*extra],
            stdout=open(W+'/fuse.log','w'), stderr=subprocess.STDOUT, start_new_session=True)
        time.sleep(3.5)
    def state(self, name):
        f = f'{W}/{name}.szx'
        if os.path.exists(f): os.remove(f)
        press('F2'); time.sleep(0.8); press('Tab'); time.sleep(0.4); text(name + '.szx'); press('Return'); time.sleep(1.2)
        shutil.move(f, f'{W}/snaps/{name}.szx')
        m = mem.szx(f'{W}/snaps/{name}.szx')
        np_, ne, E, Q, rest = mem.state(m)
        return dict(E=[tuple(e) for e in E], P=Q, cur=tuple(m[0xc759:0xc75c]))
    def quit(self):
        press('F10'); time.sleep(0.6); press('Return'); time.sleep(0.8)
        if self.p.poll() is None:
            os.killpg(self.p.pid, signal.SIGTERM); self.p.wait(10)

# ---- drawing: cursor is (right, up, deep), starts at (25,20,140) in base.szx
class Draw:
    def __init__(self, wait): self.cur = [25,20,140]; self.step = 5; self.wait = wait
    def setstep(self, s):
        if s != self.step: press('u'); time.sleep(self.wait); self.step = s
    def move(self, axis, n):
        plus, minus = (('8','Right'),('7','Up'),('6','Down'))[axis]
        for i in range(abs(n)):
            press(plus if n > 0 else minus); time.sleep(self.wait)
        self.cur[axis] = (self.cur[axis] + n*self.step) % 256
    def goto(self, v):
        d = [((v[i]-self.cur[i]+128) % 256) - 128 for i in range(3)]
        if any(x % 5 for x in d):
            self.setstep(1)
            for i in range(3):
                r = d[i] - 5*round(d[i]/5); self.move(i, r); d[i] -= r
        self.setstep(5)
        for i in range(3): self.move(i, d[i]//5)
    def p(self): press('p'); time.sleep(self.wait*2)
    def o(self): press('o'); time.sleep(self.wait)
    def line(self, *vs):
        for v in vs: self.goto(v); self.p()
        self.o()
    def lines(self, pls):
        for pl in pls: self.line(*pl)
    def key(self, k, wait=None): press(k); time.sleep(wait or self.wait*3)
    def keys(self, *ks):
        for k in ks: self.key(k)
    def clear(self):
        chord('Shift_L','0'); time.sleep(1.5)
    def erase(self, a, b):
        self.goto(a); self.p(); self.goto(b); self.p(); time.sleep(1); self.key('0'); time.sleep(0.5); self.key('0'); time.sleep(1); self.o()

A,B,C,D=(40,40,40),(120,40,40),(120,120,40),(40,120,40)
E,F,G,Hh=(40,40,120),(120,40,120),(120,120,120),(40,120,120)
cube=[[A,B,C,D,A,E,F,G,Hh,E],[B,F],[C,G],[D,Hh]]
sq=[[A,B,C,D,A]]
O,X,Y,Z=(40,40,40),(120,40,40),(40,100,40),(40,40,80)
def axes(d): d.lines([[O,X],[O,Y],[O,Z]])
def turn(k):
    def f(d): axes(d); d.key(k, 3)
    return f
def moveall(*mv):
    def f(d):
        axes(d); d.keys('h','j')
        for ax, n in mv: d.move(ax, n)
        d.key('h')
    return f
def mark(which, total, *mv):
    def f(d):
        d.lines(cube); d.key('k', 1.5)
        for i in range(1, total+1): d.key('j' if i in which else 'x', 0.8)
        d.key('h')
        for ax, n in mv: d.move(ax, n)
        d.key('h')
    return f
def redraw(a, b, keep):
    def f(d):
        d.line(A,B); d.goto(a); d.p(); d.goto(b); d.p(); time.sleep(1)
        if keep: d.key('a'); time.sleep(1); d.key('a') if False else None
        else: d.key('0'); d.key('0')
        time.sleep(1); d.o()
    return f
def centred(f0):
    def f(d): f0(d); d.key('z', 3)
    return f
def view(d):
    axes(d); d.keys('3','x','x','c','b','n','n'); d.key('1', 2)
def pickjoin(d):
    d.line(A); d.line(B); d.goto(C); d.p(); d.key('k',1.5); d.key('y',1.5); d.p(); d.o(); d.cur = list(A)
def fan(d):
    M=(80,80,80)
    d.lines([[M,v] for v in ((40,40,80),(120,40,80),(120,120,80),(40,120,80))])
def mixed(d):
    d.lines(sq); d.line(A,C); d.erase(B,C); d.line((80,160,40)); d.line((160,80,40),(160,80,40)); d.line(D,(80,160,40),C)
def afterdots(d):
    d.line(A,A); d.line(B,B); d.line(C,C); d.clear(); d.cur=list(d.cur); d.line(A,B)
def grid(d):
    for j in range(10):
        d.line(*[(40+10*i, 40+10*j, 40) for i in (range(10) if j%2==0 else range(9,-1,-1))])
    for i in range(10):
        d.line(*[(40+10*i, 40+10*j, 40) for j in (range(10) if i%2 else range(9,-1,-1))])
DRAW = {
 'line-reversed': lambda d: d.line(B,A),
 'line-plus1': lambda d: d.line((41,41,41),(121,41,41)),
 'line-diagonal': lambda d: d.line((11,22,33),(201,152,103)),
 'line-extremes': lambda d: d.line((0,0,0),(255,255,255)),
 'line-wrapped': lambda d: d.line((245,40,40),(9,40,40)),
 'points-lone': lambda d: d.lines([[A],[B],[C]]),
 'dot-twice': lambda d: d.line(A,A,A),
 'redrawn-kept': redraw(A,B,True),
 'redrawn-erased': redraw(A,B,False),
 'redrawn-backwards-erased': redraw(B,A,False),
 'sq-erased-first': lambda d: (d.lines(sq), d.erase(A,B)),
 'sq-other-way': lambda d: d.lines([[A,D,C,B,A]]),
 'line-to-earlier': lambda d: d.lines([[A,B],[C,A]]),
 'pick-join': pickjoin,
 'fan': fan,
 'axes': axes,
 'axes-turn-w': turn('w'),
 'axes-turn-e': turn('e'),
 'axes-turn-q': turn('q'),
 'axes-centred': centred(axes),
 'odd-line': lambda d: d.line((40,40,40),(45,47,51)),
 'odd-centred': centred(lambda d: d.line((40,40,40),(45,47,51))),
 'axes-moved-all': moveall((0,3),(1,1),(2,2)),
 'axes-moved-wrap': moveall((0,-10)),
 'axes-view-changed': view,
 'cube-corner-moved': mark({7}, 8, (0,2)),
 'cube-top-raised': mark({3,4,7,8}, 8, (1,2)),
 'line-after-dots': afterdots,
 'mixed': mixed,
 'name-long': lambda d: d.line(A,B),
 'name-empty': lambda d: d.line(A,B),
 'grid': grid,
}
TYPED = {'name-long':'abcdefghijkl', 'name-empty':''}

def fileinfo(path):
    (name, start, data), = [f for f in sc.files(open(path,'rb').read()) if f[1] == sc.START]
    pts, edges, other = sc.drawing(data)
    return dict(name=name, size=len(data), P=pts, E=edges, other=other)

def make(n):
    tape = W + '/out/_blank.tzx'
    open(tape,'wb').write(b'ZXTape!\x1a\x01\x14')
    fz = Fuse(tape)
    try:
        d = Draw(float(os.environ.get('WAIT','0.25')))
        d.clear(); DRAW[n](d); time.sleep(2)
        press('1'); time.sleep(2); shot('d_'+n)
        st = fz.state('d_'+n)
        press('F1'); press('e'); press('t'); press('c'); time.sleep(0.6)
        chord('Shift_L','z'); time.sleep(1.5); press('s'); press('Return'); time.sleep(0.8)
        name = TYPED.get(n, n[:10])
        text(name); press('Return'); time.sleep(0.5); press('k'); press('Return'); time.sleep(1.5); press('x'); time.sleep(3)
        out = f'{W}/{n}.tzx'
        if os.path.exists(out): os.remove(out)
        press('F6'); time.sleep(1); press('Tab'); time.sleep(0.5); text(n+'.tzx'); press('Return'); time.sleep(1.5)
        shutil.move(out, f'{W}/out/{n}.tzx')
        fi = fileinfo(f'{W}/out/{n}.tzx')
        same = fi['P'] == st['P'] and fi['E'] == st['E']
        print(n, repr(fi['name']), fi['size'], 'bytes', len(fi['P']), 'pts', len(fi['E']), 'lines', 'file=memory' if same else 'FILE!=MEMORY')
        if len(fi['P']) <= 9: print('   P', fi['P'], 'E', fi['E'])
    finally:
        fz.quit()

def savesnap(n):
    # save the drawing held in snaps/d_NAME.szx (for a model too big to have saved in the first run)
    tape = W + '/out/_blank.tzx'
    fz = Fuse(tape, f'{W}/snaps/d_{n}.szx')
    try:
        time.sleep(1); st = fz.state('s_'+n)
        press('F1'); press('e'); press('t'); press('c'); time.sleep(1)
        chord('Shift_L','z'); time.sleep(3); shot('s1_'+n); press('s'); press('Return'); time.sleep(1.5)
        text(TYPED.get(n, n[:10])); press('Return'); time.sleep(1); press('k'); press('Return'); time.sleep(3); shot('s2_'+n); press('x'); time.sleep(6); shot('s3_'+n)
        out = f'{W}/{n}.tzx'
        if os.path.exists(out): os.remove(out)
        press('F6'); time.sleep(1); press('Tab'); time.sleep(0.5); text(n+'.tzx'); press('Return'); time.sleep(1.5)
        shutil.move(out, f'{W}/out/{n}.tzx')
        fi = fileinfo(f'{W}/out/{n}.tzx')
        print(n, repr(fi['name']), fi['size'], 'bytes', len(fi['P']), 'pts', len(fi['E']), 'lines', 'file=memory' if (fi['P'],fi['E'])==(st['P'],st['E']) else 'FILE!=MEMORY')
    finally:
        fz.quit()

def printer(n):
    out = f'{W}/out/{n}-print.pbm'
    fz = Fuse(f'{W}/out/{n}.tzx', extra=('--printer','--zxprinter','--graphicsfile',out))
    try:
        fi = fileinfo(f'{W}/out/{n}.tzx')
        chord('Shift_L','0'); time.sleep(1.5); chord('Shift_L','z'); time.sleep(1.5); press('l'); press('Return'); time.sleep(0.8)
        text(fi['name']); press('Return'); time.sleep(0.5); press('k'); press('Return'); time.sleep(4); press('1'); time.sleep(3)
        press('9'); time.sleep(8); shot('pr_'+n)
    finally:
        fz.quit()
    print('print', n, os.path.exists(out) and os.path.getsize(out))

def mdr(stage):
    fz = Fuse(f'{W}/aa/md-tape.tzx', snap=None, extra=('--interface1','--rom-interface-1',W+'/if1-2.rom','--microdrive-file',W+'/aa/cart.mdr'))
    try:
        time.sleep(3); shot('m0')
        chord('Shift_L','Control_L'); chord('Control_L','0'); chord('Control_L','p'); press('m'); chord('Control_L','p'); chord('Control_L','o'); press('1'); chord('Control_L','o')
        chord('Control_L','p'); text('cad'); chord('Control_L','p'); shot('m1'); press('Return'); time.sleep(25); shot('m2')
        press('j'); chord('Control_L','p'); chord('Control_L','p'); press('Return'); time.sleep(16); shot('m3')
        for i, n in enumerate(('axes','mixed','cube-corne','grid')):
            chord('Shift_L','z'); time.sleep(2); press('l'); press('Return'); time.sleep(1); text(n); press('Return'); time.sleep(0.8); press('k'); press('Return'); time.sleep(6)
            chord('Shift_L','z'); time.sleep(2); press('s'); press('Return'); time.sleep(1); text(n); press('Return'); time.sleep(0.8); press('m'); press('Return'); time.sleep(1.5); shot(f'm4_{i}'); press('n'); press('Return'); time.sleep(20); shot(f'm5_{i}'); press('c'); press('Return'); time.sleep(3); shot(f'm8_{i}')
        press('F1'); time.sleep(1); press('e'); time.sleep(1); shot('m6'); press('i'); time.sleep(1); press('1'); time.sleep(1); shot('m7'); press('s'); time.sleep(4); shot('m9')
    finally:
        fz.quit()

def mdrload(stage):
    fz = Fuse(W+'/prog.tzx', snap=None, extra=('--interface1','--rom-interface-1',W+'/if1-2.rom','--microdrive-file',W+'/aa/cart.mdr'))
    try:
        time.sleep(3)
        chord('Shift_L','Control_L'); chord('Control_L','9'); press('1'); press('Return'); time.sleep(20); shot('mcat'); press('Return'); time.sleep(1)
        press('j'); chord('Control_L','p'); chord('Control_L','p'); press('Return'); time.sleep(16); chord('Shift_L','0'); time.sleep(2)
        for f, n in (('axes','axes'),('mixed','mixed'),('cube-corner-moved','cube-corne'),('grid','grid')):
            chord('Shift_L','z'); time.sleep(2); press('l'); press('Return'); time.sleep(1); text(n); press('Return'); time.sleep(0.8); press('m'); press('Return'); time.sleep(20); press('1'); time.sleep(2); shot('md_'+f)
            st = fz.state('md_'+f); fi = fileinfo(f'{W}/out/{f}.tzx')
            print('mdr reopen', f, 'ok' if (fi['P'],fi['E'])==(st['P'],st['E']) else 'MISMATCH %d %d' % (len(st['P']), len(st['E'])))
    finally:
        fz.quit()

def reopen(n):
    fz = Fuse(f'{W}/out/{n}.tzx')
    try:
        fi = fileinfo(f'{W}/out/{n}.tzx')
        chord('Shift_L','0'); time.sleep(1.5)
        chord('Shift_L','z'); time.sleep(1.5); press('l'); press('Return'); time.sleep(0.8)
        text(fi['name']); press('Return'); time.sleep(0.5); press('k'); press('Return')
        time.sleep(float(os.environ.get('LOADWAIT','4'))); press('1'); time.sleep(2); shot('r_'+n)
        st = fz.state('r_'+n)
        ok = fi['P'] == st['P'] and fi['E'] == st['E']
        print('reopen', n, 'ok' if ok else f'MISMATCH mem {st["P"][:8]} {st["E"][:8]}')
    finally:
        fz.quit()

xserver()
for n in sys.argv[2:]:
    try: {'make':make,'reopen':reopen,'save':savesnap,'print':printer,'mdr':mdr,'mdrload':mdrload}[sys.argv[1]](n)
    except Exception as e: print(n, 'ERROR', type(e).__name__, e)
    sys.stdout.flush()
