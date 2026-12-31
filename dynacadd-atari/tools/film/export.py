#!/usr/bin/env python3
"""take.py AVI LOG [LAST]   draws the bell from the parameters box on; each cue of the narration is marked in the log.
Stops after cue LAST if given."""
import sys
sys.path.insert(0,'~/work/dynacadd-atari/tools')
from emu import *
last='zz'
e=Emu(sys.argv[1],sys.argv[2]); cur=''
def cue(n):
    global cur
    if cur: e.wait(.3); e.shot('c'+cur)
    if cur>=last: e.note(a='end'); sys.exit()
    cur=n; e.note(a='cue',c=n); print(n,e.avi.n(),flush=True)
def do(*l):
    for c in l: e.do(c)
def calc(x,y,v):   # a number icon, then the figures are pressed on the program's calculator
    keys={'0':(30,250),'.':(62,250),'1':(30,226),'2':(62,226),'3':(94,226),'4':(30,201),'5':(62,201),'6':(94,201),'7':(30,178),'8':(62,178),'9':(94,178)}
    e.move(x,y); e.click(); e.wait(1.2); e.note(a='calc',v=v)
    for ch in v: e.move(*keys[ch]); e.click(); e.wait(.35)
    e.move(128,298); e.click(); e.wait(1.5)
def home():
    e.note(a='home0'); e.home(); e.wait(.4); e.note(a='home1',x=e.p[0],y=e.p[1])
def until(f,what,limit=900):
    n=e.avi.n()
    while not f():
        e.wait(.5)
        if e.avi.n()-n>limit*FPS: e.shot('stuck'); sys.exit(what)
def loc(p):   # Return opens the box, the place is typed, Return
    e.key('Return'); e.wait(.9); e.typ(p); e.wait(.4); e.key('Return'); e.wait(.9)
# run after take.py on the same AVI and log: File Transfer, on camera
cue('12a'); home(); do('m:122,60','m:122,0','w:3','m:150,123','w:1','c:150,123','w:4','s:x1','c:404,192','w:4','s:x2','t:BELL3D','w:1','k:Return','w:8','s:x3','m:380,370','w:4')
cue('end')
e.note(a='end')
