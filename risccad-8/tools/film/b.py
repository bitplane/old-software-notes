#!/usr/bin/env python3
"""b.py - like a.py, but with the film driver's hand (acorn.py): coordinates are X display pixels (20 lines of RPCEmu menu).
c: a: n: d: m:X,Y  g:X1,Y1,X2,Y2  G: (Adjust drag)  k:KEY+KEY  t:TEXT  u:TEXT (Ctrl-U first)  w:SECS  s:NAME
H:KEY / R:KEY hold and release a key."""
import os,sys,time
os.environ.setdefault('DN',os.environ.get('N','264')); os.environ.setdefault('MODE','1280x1024')
import acorn
# acorn.TOP = 20: the RPCEmu menu bar
def do(c):
    k,_,a=c.partition(':')
    if k=='p':
        v=[float(q) for q in a.split(',')]; acorn.move(*v); acorn.btn(1,1); time.sleep(.8); acorn.btn(1,0); time.sleep(.5)
    elif k=='u': acorn.key('Control_L+u'); time.sleep(.3); acorn.typed(a,.06); time.sleep(.3)
    elif k=='t': acorn.typed(a,.06)
    elif k=='H': acorn.raw(a,1); time.sleep(.4)
    elif k=='R': acorn.raw(a,0); time.sleep(.3)
    else: acorn.do(c); time.sleep(.25 if k in 'cand' else .05)
if __name__=='__main__':
    for c in sys.argv[1:]: do(c)
