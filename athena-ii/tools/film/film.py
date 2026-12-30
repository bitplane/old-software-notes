#!/usr/bin/env python3
"""film.py - the film's actions, cue by cue, on the rig. film.py rehearse|record CUE CUE ...   (cues in scene order; ranges a..b)
Rehearsing saves a picture after each cue. Recording saves each cue's pictures in WORK/takes/CUE.npz, as long as its voice line."""
import json,os,sys,wave
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from rig import Rig,W,FPS,D
import numpy as np
F=D+'/programs/athena-ii/new/film'
SCRIPT=[l.rstrip('\n').split(' | ',1) for l in open(F+'/plan/script.txt') if ' | ' in l]
TEXT=dict(SCRIPT); ORDER=[c for c,_ in SCRIPT]
def P(x,y): return round(318+36*x),round(210-30*y)
class Film(Rig):
    LEAD=.25
    def begin(s,cue):
        s.cue=cue; s.imgs=[]; s.seq=[]; s.presses=[]; s.dur=0
        f=f'{W}/voice/{cue}.wav'
        if s.rec: s.dur=(lambda w:w.getnframes()/w.getframerate())(wave.open(f))
    def at(s,frac):
        "wait until this part of the spoken line"
        if s.rec: s.hold(max(0,(s.LEAD+frac*s.dur)-len(s.seq)/FPS))
    def end(s,tail=.55):
        if s.rec:
            s.hold(max(0,s.LEAD+s.dur+tail-len(s.seq)/FPS)); os.makedirs(W+'/takes',exist_ok=True)
            np.savez_compressed(f'{W}/takes/{s.cue}.npz',imgs=np.array(s.imgs),seq=np.array(s.seq),presses=np.array(s.presses).reshape(-1,4))
            print(s.cue,'voice %.1f picture %.1f'%(s.dur,len(s.seq)/FPS),flush=True)
        else: s.shot('c_'+s.cue); print(s.cue,flush=True)
    def pt(s,x,y,**k): s.click(*P(x,y),**k)
    def rt(s,wait=40): s.click(right=True,wait=wait)
    def to(s,x,y,t=None): s.move(*P(x,y),t)
def c01a(s): s.to(-5,2.3); s.at(.55); s.to(-1,-2.2,1.6)
def c01b(s): s.at(.45); s.to(-5,.9,.9); s.to(5,.9,2.0)
def c01c(s): s.at(.42); s.to(2.5,1.5,1.3); s.at(.62); s.to(-3,1.5,1.2)
def c02a(s): pass
def c02b(s):
    s.at(.18); s.move(32,25); s.move(32,375,1.8); s.at(.5); s.move(608,25,1.1); s.move(608,375,1.5); s.at(.86); s.click(32,80)
def c02c(s): s.at(.05); s.move(316,250,.9); s.at(.45); s.move(608,125,1); s.move(608,375,1.2)
def c03a(s):
    s.click(608,225); s.at(.35); s.click(462,197); s.at(.6); s.type('.5'); s.key('Return'); s.type('.5'); s.key('Return')
def c03b(s):
    s.click(608,225); s.click(320,197); s.at(.62); s.click(181,197)
def c03c(s):
    s.click(608,125); s.at(.35); s.click(315,227); s.at(.6); s.click(315,205)
def c04a(s):
    s.click(32,25); s.at(.3); s.move(478,134); s.move(478,311,1.4); s.at(.62); s.click(478,196)
def c04b(s): s.click(146,154); s.pt(-5,1.5); s.at(.5); s.pt(-1,1.5)
def c04c(s): s.pt(-1,1.5); s.at(.15); s.pt(5,1.5)
def c05a(s): s.click(32,25); s.click(478,134); s.at(.3); s.click(608,275); s.at(.75); s.click(145,205)
def c05b(s):
    for p in ((-5,1.5),(-4.5,2.5),(-2.5,3),(.5,3),(3.5,2)): s.pt(*p,wait=12)
def c05c(s): s.at(.1); s.rt(); s.at(.35); s.to(-5,1.5,.9); s.at(.5); s.to(3.5,2,.9); s.at(.72); s.to(-2.5,3,.8)
def c05d(s):
    s.click(608,275); s.click(363,205); s.pt(-2.5,3); s.at(.75); s.pt(-2.5,3.5)
def c05e(s): s.to(-1,4.2)
def c06a(s):
    s.click(608,275); s.click(145,205)
    for p in ((3.5,2),(4,2.5),(5,3.5)): s.pt(*p,wait=12)
    s.rt()
def c06b(s):
    for p in ((5,3.5),(4.5,2.5),(4.5,1.5)): s.pt(*p,wait=12)
    s.rt()
def c07a(s): s.at(.1); s.to(-1,2.5,.8); s.at(.6); s.to(-1,.5,1.0)
def c07b(s):
    s.click(608,25); s.click(395,192)
    s.at(.45); s.pick(); s.at(.88); s.rt()
def c07c(s): s.pt(-5,1.5); s.at(.3); s.pt(5,1.5); s.click(608,75); s.click(395,275)
Film.pick=lambda s: [s.click(*q,wait=12) for q in (P(-2.5,3.5),P(4,2.5),P(4.5,2.5))]
def c08a(s):
    s.click(608,275); s.click(145,205)
    for p in ((-1.5,3),(0,4),(1.5,5),(1,3)): s.pt(*p,wait=12)
    s.rt()
    for p in ((0,0),(1,-.5),(2,-1.5),(1.5,.5)): s.pt(*p,wait=12)
    s.rt()
def c08b(s):
    s.click(32,80); s.click(192,127); s.pt(-4,2); s.at(.4); s.pt(-3.5,2)
def c08c(s):
    s.click(32,80); s.click(316,255); s.pt(-3,2.5,wait=12); s.pt(-2.5,1.5,wait=12); s.pt(-3,.5)
def c08d(s):
    s.click(32,25); s.click(478,134); s.click(146,154); s.pt(-4.5,1,wait=12); s.pt(-3.5,.5)
def c09a(s):
    s.click(32,230); s.at(.3); s.move(142,140); s.move(490,140,1.2); s.at(.7); s.move(185,229,1)
def c09b(s):
    s.click(185,229)
    for p in SCALES: s.pt(*p,wait=8)
    s.rt()
def c09c(s): s.at(.1); s.to(1.5,-1.5,.9)
SCALES=[(-2.5,3),(-.5,3),(1.5,2.5),(3.5,1.5),(1.5,.5),(-.5,0),(-2.5,0),(-2,1.5)]
def c10a(s):
    s.click(32,180); s.click(161,155); s.at(.3); s.pt(-3.5,1.5); s.at(.55); s.pt(-3,-1.5); s.to(-4,-2.5,.6)
def c10b(s): s.pt(4,1.5); s.pt(2,-1.5); s.to(3,-2.8,.6)
def c11a(s):
    s.click(32,25); s.click(478,267); s.click(146,154); s.pt(-1,0); s.at(.6); s.pt(-1,-5)
def c11b(s): s.pt(-3.5,-3); s.at(.35); s.pt(1.5,-3)
def text(s,x,y,t):
    s.pt(x,y); s.shot('text1')
    if s.prompt_size(): s.key('Return')
    s.type(t); s.key('Return')
def c11c(s): s.click(32,375); s.click(320,206); s.type('.5'); s.key('Return'); s.at(.55); s.click(32,375); s.click(320,134); s.text(-4.5,-3.5,'W')
def c11d(s): s.text(2,-3.5,'E')
Film.text=text; Film.prompt_size=lambda s: False
def c12a(s):
    s.click(608,375); s.click(155,182); s.shot('sel'); s.key('Escape'); s.type('TROUT.AII',.2); s.at(.9); s.click(219,360,wait=90)
def c12b(s):
    s.click(32,325); s.at(.5); s.click(437,295); s.shot('alert'); s.at(.85); s.click(279,247,wait=90)
def c12c(s):
    s.click(608,375); s.click(372,178); s.key('Escape'); s.type('TROUT.AII'); s.click(219,360,wait=90); s.shot('alert2')
def c12d(s): s.click(279,247,wait=120); s.click(608,75); s.click(395,275); s.shot('loaded')
def c13a(s): s.to(-3,-.9); s.at(.45); s.to(2,-.9,1); s.at(.75); s.to(-5,1.9,1.4)
def c13b(s): s.at(.3); s.to(-1,-5.2,1.6)
if __name__=='__main__':
    m,*cues=sys.argv[1:]; todo=[]
    for c in cues:
        a,_,b=c.partition('..'); todo+=ORDER[ORDER.index(a):ORDER.index(b)+1] if b else [a]
    f=Film(); f.rec=m=='record'
    for c in todo: f.begin(c); globals()['c'+c](f); f.end()
