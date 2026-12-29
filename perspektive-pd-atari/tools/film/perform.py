#!/usr/bin/env python3
"""perform.py WAVDIR OUT [all|end|shift] - plays the film job from the Atari desktop in one take, timed to the voice lines;
"end" does cues 08a to 08c again from c/YARD0.PER, the yard as saved in cue 08a, and "shift" does 05b to 05d again.
OUT.npz: the different screens (1 bit), which screen each film picture shows, and where the pointer is. OUT.json: cues and clicks."""
import json,os,sys,time,wave
import numpy as np
from rig import Rig
WAV,OUT=sys.argv[1:3]; PART=sys.argv[3] if len(sys.argv)>3 else 'all'
r=Rig(); LEAD=.25; cues={}; ptr=[]
_add=r.add
def add(a,n=1):
    _add(a,n)
    while len(ptr)<len(r.seq): ptr.append((r.x,r.y))
r.add=add
def cue(name,*acts,tail=.45):
    with wave.open(f'{WAV}/{name}.wav') as w: d=w.getnframes()/w.getframerate()
    s=len(r.seq); a0=s+round(LEAD*30)
    for at,fn,*p in acts:
        t=a0+round(at*d*30)
        if t>len(r.seq): r.hold((t-len(r.seq))/30)
        fn(*p)
    end=a0+round((d+tail)*30)
    if end>len(r.seq): r.hold((end-len(r.seq))/30)
    cues[name]=(s,len(r.seq),d); r.shot('t'+name); print(name,s,len(r.seq),f'{(len(r.seq)-s)/30:.1f}s, voice {d:.1f}',time.strftime('%T'),flush=True)
def finish():
    np.savez_compressed(OUT+'.npz',imgs=np.array(r.imgs),seq=np.array(r.seq),ptr=np.array(ptr))
    json.dump(dict(cues=cues,presses=r.presses),open(OUT+'.json','w'))
def menu(x,y,ix=None,wait=.5):
    r.move(x,34); r.move(x,8,.35); r.hold(.35); r.move(ix or x+12,y,.55+y/300); r.hold(.3); r.click(wait=wait)
def draw(): r.settle(3.0,60)
def pick(row): r.click(232,182+16*row,.4); r.hold(.2); r.click(218,360,wait=3.0); 
def dbl(x,y,w=1.5): r.click(x,y,w,True)
def name(t): r.type(t,.14); r.hold(.3); r.click(218,360,wait=2.0)
def fld(t,per=.11): r.key('Escape',.15); r.type(t,per)
L=[]
def C(name,*acts,**k): L.append((name,acts,k))
C('01c',(.55,r.move,250,120,1.2))
C('02a',(.05,dbl,200,45),(.62,dbl,144,160),(.86,r.click,251,236))
C('02b'); C('02c'); C('02d')
C('02e',(0,r.key,'space'))
C('02f')
C('03a',(.05,r.key,'space'),(.3,r.key,'space'),(.6,dbl,224,160,3.0))
C('03b',(0,menu,60,27,90,1.0),(.75,pick,0),(.8,draw))
C('03c',(.12,r.move,300,240,.7),(.42,r.move,365,150,.7),(.55,r.move,350,250,.6),(.68,r.move,240,262,.8),(.88,r.move,420,280,.9))
C('03d',(.02,menu,322,107,345,3.0))
C('03e',(0,draw),(.5,r.move,440,300))
C('04a',(.55,menu,385,107,420,1.0))
C('04b',(.03,fld,'00100',.2),(.68,r.move,397,277),(.8,r.click,None,None,3.0),(.8,draw))
C('04c',(.0,menu,60,43,95,1.0),(.75,pick,1))
C('04d',(0,draw),(.4,r.move,150,280,1.2))
C('04e',(.55,r.move,130,215,1))
C('04f',(0,menu,322,107,345,3.0),(.5,draw),(.55,r.move,310,215,1.0))
C('05a',(.1,menu,60,27,90,1.0),(.6,pick,0),(.8,draw))
C('05b',(0,menu,150,107,190,1.5),(.4,r.move,215,215,.8),(.62,r.move,480,240,.8))
C('05c',(0,r.click,474,172,.4),(.08,r.move,560,262,.7),(.18,fld,'000000050000',.21))
C('05d',(0,r.move,369,283,.8),(.45,r.click,None,None,3.0),(.6,draw))
C('05e',(.3,menu,60,59,90,3.0),(.7,name,'BARN5.PER'))
C('06a',(0,menu,385,107,420,1.0),(.35,fld,'00100',.12),(.75,r.click,397,277,3.0))
C('06b',(0,menu,60,43,95,1.0),(.6,pick,2),(.9,draw))
C('06c',(.3,menu,322,107,345,3.0),(.8,draw),tail=.8)
C('06d',(0,r.move,225,190,1.0),(.2,r.move,262,268,1.2),(.6,r.move,290,250,.8))
C('06e',(.1,r.move,370,300,.8),(.4,r.move,470,310,1.3))
C('01a',(.35,r.move,430,310,1.0),(.62,r.move,225,190,1.6))
C('01b',(.3,r.move,262,268,1.2),(.75,r.move,370,300,1.2))
C('09a',(.25,r.move,470,300,1.6),(.6,r.move,215,285,1.5),tail=3.2)
C('07a',(.05,menu,223,107,270,3.0),(.5,draw))
C('07b',(0,r.move,270,175,.8),(.3,r.move,330,240,.8),(.5,r.move,420,275,1.0))
C('07c',(0,menu,150,27,190,1.5),(.35,fld,'-00000120000',.1),(.4,r.key,'Down',.2),(.42,fld,'000000020000',.1),(.5,r.key,'Down',.2),(.5,fld,'000000070000',.1),(.95,r.click,342,284,3.0))
C('07d',(0,draw),(.65,r.type,'<',.1),(.66,draw),(.8,r.type,'<',.1),(.8,draw),tail=.8)
C('08a',(0,menu,60,59,90,3.0),(.4,name,'YARD.PER'))
C('08b',(.1,menu,385,27,420,3.0),(.65,name,'YARD.CAD'))
C('08c',(.15,menu,60,91,95,3.0),tail=.8)
def load(n):
    r.key('Control_L+l',2.5); r.click(300,119); r.type(n); r.key('Return',4); r.settle(4,60)
r.calibrate(); r.click(420,250); time.sleep(1)
if PART=='all': go=[c[0] for c in L]
elif PART=='end':
    go=['08a','08b','08c']; load('YARD0.PER'); r.key('Control_L+h',4); r.settle(4,60)
    for i in 1,2: r.type('<'); r.settle(4,60)
    os.remove(os.path.dirname(OUT)+'/c/YARD0.PER'); r.move(345,285); time.sleep(1)
else: go=['05b','05c','05d']; load('BARN.PER'); r.move(218,360); time.sleep(1)
r.rec=True
for name,acts,k in L:
    if name in go: cue(name,*acts,**k)
finish()
