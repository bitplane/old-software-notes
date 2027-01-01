# g.py - build one 3D Studio object from a spec, save it, print its data. Uses d.py.
import json, time, os
from d import *
BARX = [80,224,368,512,608]
def bar(i):
    for t in range(10):
        h = hl()
        if h and abs(h[1]-BARX[i]) < 24 and h[0] < 180: return
        x = h[1] if h else 0
        k('Right' if x < BARX[i] else 'Left')
    shot('err'); raise SystemExit('bar %d %s' % (i, hl()))
def new():                      # from the first menu
    h = hl()
    if not h or h[0] not in (296,312): shot('err'); raise SystemExit('not on Creation %s' % (h,))
    ent(1); load()
def is_bar():
    h = hl(); return bool(h) and h[0] < 180 and any(abs(h[1]-x) < 24 for x in BARX)
def is_obj():
    h = hl(); return bool(h) and abs(h[1]-192) < 12 and 110 < h[0] < 420
def until(f, what, t=40):
    t0 = time.time()
    while not f():
        if time.time()-t0 > t: shot('err'); raise SystemExit('waited for '+what)
        time.sleep(.5)
def valid():
    ent(1); load(); until(is_bar, 'editor bar'); stable(1)
def sub(i, row):                # open bar item i, choose submenu row
    bar(i); ent(1); sel(row); ent(1)
def back(n=2): esc(n)
def num(v): line(str(v), .5)
def pts(*l):
    sub(2, 216)
    for n,x,y,z in l: line(n,.5); num(x); num(y); num(z)
    back()
def edges(*l):
    sub(1, 184)
    for e in l: line(e,1.5)
    back()
def cursor():                 # x of the right end of the text on the input line
    import numpy as np
    m = (np.asarray(grab().crop((70,430,690,450))).max(2) < 60)
    xs = np.where(m.any(0))[0]
    return int(xs[-1]) if len(xs) else 0
def faces(*l):
    sub(0, 184)
    for f in l:
        stable(2.0, gap=.6, need=3)
        for go in range(4):
            x0 = cursor(); typ(f); time.sleep(.5); x1 = cursor()
            if abs((x1-x0) - 16*len(f)) <= 4: break
            print('retype face', f, x0, x1, flush=True); shot('retype')
            for i in range(len(f)+1): tap('BackSpace'); time.sleep(.2)
            stable(1.5)
        ent(1.5)
    stable(2.0)
    back()
def delete(i, *l):              # i: 0 face, 1 edge, 2 point
    for n in l:
        sub(i, 216 if i < 2 else 184); line(str(n), 1.0)
        shot('del'); 
        if hl() is None: esc()
        esc()
def mid(*l):
    sub(2, 248)
    for n,seg in l: typ(n); ent(.6); line(seg, .8)
    back()
def images(kind, params, pairs):
    sub(2, {'t':280,'h':312,'r':344,'a':376}[kind])
    if kind == 't':
        for v in params: num(v)
        ent(.8)
    elif kind == 'h':
        c, xyz, ratio = params; typ(c); ent(.8)
        if xyz:
            for v in xyz: num(v)
        num(ratio)
    else:
        ax, val = params
        for i in range(2-'xyz'.index(ax)): k('Left')
        ent(.8); num(val)
    for n,src in pairs: typ(n); ent(.6); typ(src); ent(1)
    ent(.8); esc()
def dec(n):
    bar(3); ent(.8)
    for i in range(n-2): k('Up')
    shot('dec'); ent(.8)
def toobj():                    # bar -> object menu
    until(is_bar, 'bar before object menu'); esc(); load(); until(is_obj, 'object menu')
def toedit():
    sel(153); ent(1); load(); until(is_bar, 'editor bar')
def op(kind, *v):               # whole object, from the object menu
    sel({'r':281,'a':313,'t':345}[kind]); ent(1); load(); stable(2.0)
    if kind == 't':
        for x in v: num(x)
    else:
        for i in range(2-'xyz'.index(v[0])): k('Left')
        ent(.8); num(v[1])
    ent(1); load()
def save(name):
    sel(185); ent(1); load(); ent(.8); line(name, 1); shot('save'); ent(1); load(); until(is_obj, 'menu after save')
def pdata(name):
    n = os.path.getsize('printer.dat')
    sel(121); ent(1); load(); time.sleep(.5)
    open('out/%s.txt' % name, 'wb').write(open('printer.dat','rb').read()[n:])
def is_first():
    h = hl(); return bool(h) and h[0] in (296,312)
def other():
    sel(409); ent(1); load(); until(is_first, 'first menu')
def maxes(f=20,e=40,p=30,kk=8):   # in the box "Nombre maximum de"
    for row,v,d0 in ((280,f,20),(312,e,40),(344,p,30),(376,kk,8)):
        if v != d0:
            sel(row)
            for i in range(abs(v-d0)): tap('Right' if v > d0 else 'Left'); time.sleep(.35)
            stable(); ent(.8)
    sel(408)
def build(n, s):
    new()
    if 'max' in s: maxes(*s['max'])
    valid()
    s['run']()
    save(n); pdata(n); other()
