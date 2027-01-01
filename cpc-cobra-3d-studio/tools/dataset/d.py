import subprocess, time, os, hashlib, sys
from PIL import Image
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.environ['DISPLAY'] = ':445'
os.chdir(W)
def sh(*a): return subprocess.run(a, capture_output=True, text=True, timeout=20).stdout
def win(): return sh('xdotool','search','--name','^Caprice32').split()[-1]
WIN = None
def focus():
    global WIN
    WIN = win(); sh('xdotool','windowactivate','--sync',WIN); time.sleep(.3)
def tap(k, hold=.13, after=.1):
    sh('xdotool','keydown',k); time.sleep(hold); sh('xdotool','keyup',k); time.sleep(after)
def grab(name=None):
    p = name or W+'/shots/_t.png'
    sh('import','-window',WIN,p)
    return Image.open(p).convert('RGB')
def shot(name): grab(W+'/shots/%s.png' % name)
def sig(): return grab().tobytes()
def stable(mn=.25, mx=60, gap=.22, need=2):
    "wait until the screen stays the same"
    time.sleep(mn); t = time.time(); last = sig(); n = 0
    while time.time()-t < mx:
        time.sleep(gap); s = sig()
        n = n+1 if s == last else 0; last = s
        if n >= need: return
    print('not stable', flush=True)
warped = False
def warp(on):
    global warped
    if on != warped: tap('F9', .3, .3); warped = on
def longwait(mn=1.0, mx=120, need=3):
    warp(True); stable(mn, mx, .4, need); warp(False); time.sleep(.3)
def stap(k):
    sh('xdotool','keydown','Shift_L'); time.sleep(.1); tap(k); time.sleep(.1); sh('xdotool','keyup','Shift_L'); time.sleep(.15)
PL = dict(zip(" .,;-=/'", ['space','period','comma','semicolon','minus','equal','slash','apostrophe']))
SH = dict(zip('"|!?+*():$#&<>@_%^{}~', 'apostrophe backslash 1 slash equal 8 9 0 semicolon 4 3 7 comma period 2 minus 5 6 bracketleft bracketright grave'.split()))
def typ(s):
    for c in s:
        if c.isdigit() or ('a' <= c <= 'z'): tap(c)
        elif 'A' <= c <= 'Z': stap(c.lower())
        elif c in PL: tap(PL[c])
        elif c in SH: stap(SH[c])
        else: raise ValueError(c)
def k(*keys, gap=.25):
    for x in keys:
        tap(x); time.sleep(.1); stable(gap)
def ent(mn=.8): k('Return', gap=mn*.5)
def esc(n=1):
    for i in range(n): k('Escape', gap=.4)
def line(s, mn=.8):
    typ(s); time.sleep(.15); ent(mn)
INST = Image.open(W+'/scr/instant.png').convert('RGB').tobytes()
def busy(): return grab().crop((300,465,520,481)).tobytes() == INST
def load(mx=150):
    "wait (at warp) until 'Un instant...' is gone and the screen is still"
    time.sleep(.3); warp(True); t = time.time()
    while busy() and time.time()-t < mx: time.sleep(.4)
    stable(.2, 60, .25, 2)
    while busy() and time.time()-t < mx: time.sleep(.4)
    warp(False); time.sleep(.2)
def hl():
    "rows (y centres) that hold the red highlight, and leftmost x"
    im = grab(); import numpy as np
    a = np.asarray(im).astype(int)
    m = (a[:,:,0]>200)&(a[:,:,1]<60)&(a[:,:,2]<60)
    m[:40] = False
    ys = np.where(m.sum(1)>12)[0]
    if not len(ys): return None
    # last block of consecutive rows = the deepest menu
    blocks = [[ys[0]]]
    for y in ys[1:]:
        if y-blocks[-1][-1] <= 1: blocks[-1].append(y)
        else: blocks.append([y])
    b = blocks[-1]; y = int((b[0]+b[-1])/2); xs = np.where(m[y])[0]
    return (y, int(xs[0]))
def sel(y, tries=16):
    "move the highlight of a vertical menu to the row at screen y"
    for i in range(tries):
        h = hl()
        if h and abs(h[0]-y) <= 8: return
        k('Down' if (h is None or h[0] < y) else 'Up', gap=.5)
    shot('err'); raise SystemExit('sel %d failed, at %s' % (y, hl()))
TL = open(W+'/out/timing.log','a')
def timed(f):
    def g(*a, **kw):
        t = time.time(); f(*a, **kw); TL.write('%s %s %.1f\n' % (f.__name__, a[:1], time.time()-t)); TL.flush()
    return g
stable = timed(stable); load = timed(load)
