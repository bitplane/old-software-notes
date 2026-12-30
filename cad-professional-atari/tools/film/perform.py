#!/usr/bin/env python3
"""perform.py CUE [CUE...] | FROM-      works the cues of the film, one AVI and one log each, and keeps a memory state before every cue.
perform.py = CUE...   first goes back to the state before the first cue named."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from atari import *
import atari
S=5.644                                   # screen dots per inch of the real thing, sheet at 1:12, normal view
def P(x,y): return round(x*S), round(y*S)
TOP=dict(line=100,circle=189,rect=299,copy=342,all=364,group=584,hand=628)
def top(n,b=1): click(TOP[n],10,b)
def bottom(x,b=1): click(x,391,b)
def left(y,b=1): click(11,y,b)
def right(y,b=1): click(629,y,b)
def pattern(x,y):
    bottom(364,3); settle(.8); click(x,y); wait(.5); click(174,346); settle(.8)
def rect(*v):
    top('rect',3); settle(.8); fields(*v); wait(.6); key('Return'); settle(1)
def pq(x,y): return D.save(x,y)

def c00a():
    D.home(); wait(6); settle(6,2.5,60)
def c01c():
    wait(.8); move(330,60,1.2); wait(3.0); move(60,18,1.0); move(600,18,1.5); move(618,360,1.1); move(40,382,1.5); move(20,60,1.0); wait(.4)
def c01d(): move(311,339); wait(.3); key('Return'); settle(3,1.5); move(330,230)
def c02a(): settle(.5); move(400,185); wait(.6); click(452,187); settle(.5); click(454,188); settle(.6)
def c02b(): move(230,219); wait(1); click(410,245); settle(.8)
def c02c():
    move(300,300); wait(.4); fields(1,12); wait(1.2); click(170,338); settle(2.5)
def c03a(): click(189,117); settle(1); click(414,323); wait(.4); key('Escape'); typ('FERRY'); settle(.8)
def c03b(): click(290,296); settle(1); wait(1.5); key('Return'); settle(1); click(88,358); settle(1.5)
def c03c(): click(166,391); settle(1.5)
def c04a(): bottom(364,3); settle(.8); move(196,98,.9); wait(.3); move(262,170,.8); wait(.2); click(296,205); wait(.8); click(174,346); settle(.8)
def c04b(): move(299,40); wait(.6); click(299,10,3); settle(.8)
def c04c(): fields(18,20); wait(.8)
def c04d(): key('Down'); wait(.15); fields(34,60); wait(1.2); key('Return'); settle(1.5)
def c04e(): move(*P(26,40),1.2); wait(.5)
def c04f(): rect(62,20,78,60); move(*P(48,40)); wait(.3)
def let_go(): click(627,391); settle(.8)
def c05a(): let_go(); pattern(230,277)
def c05b(): rect(17,18,35,20); move(*P(42,26)); wait(.3)
def c05c(): rect(61,18,79,20); move(*P(48,30)); wait(.3)
def c07a(): click(627,391); settle(.8); pattern(163,61)
def c07b(): rect(24,4,28,18); move(*P(32,20)); wait(.3)
def c07c(): top('line'); wait(.4); a,b=P(24,11),P(28,11); drag(*a,b[0],a[1],1.2); settle(.8); move(*P(32,18))
def c08a(): rect(64,11,76,18); move(*P(80,22)); wait(.3)
def c08b():
    top('circle',3); settle(.8); fields(70,11,12); wait(.6)
def c08c(): key('Down'); wait(.15); fields(0,180); wait(1.2); key('Return'); settle(1.2); move(*P(82,16))
def c09a(): click(627,391); settle(.8); pattern(163,97)
def c09b():
    top('rect'); wait(.4); drag(*P(65,11.5),*P(75,16.5),1.4); settle(.6); drag(*P(28,11.5),*P(28.7,16.5),1.0); settle(.8); move(*P(36,20))
def c09c():
    top('rect'); wait(.4)                        # not the circle button: a tiny dragged circle crashes the program
    for yy in (12.6,14.9): drag(*P(28.7,yy),*P(29.9,yy+1.2),.6); settle(.8)
    move(*P(36,20))
def c10a(): let_go(); pattern(196,61); top('rect'); wait(.3); drag(*P(8,60),*P(100,63),1.8); settle(.8)
def c10b():
    let_go(); top('line'); wait(.3); a,b=P(31,14),P(51,14); drag(*a,*b,.8); settle(.6); let_go()
    bottom(453); settle(.5); bottom(475); settle(.5); a,b=P(48,60),P(48,14); top('line'); wait(.2); drag(a[0],a[1]-1,b[0],b[1]+1,1.6); settle(.8)
def c10c(): let_go(); right(99); settle(.6); click(*P(50,40)); wait(.5); typ('46 IN.'); settle(.8)
def c10d(): move(*P(47,16),1.2); wait(.6); move(*P(47,56),1.6)
def c10e(): click(*P(83,9)); wait(.5); typ('FERRY LANDING'); wait(.4); click(*P(83,14)); wait(.5); typ('1 IN. = 1 FT.'); settle(.8)
def c11a(): right(99); settle(1); right(27); settle(2,1)
def c11b(): left(244); settle(1); wait(1.2); key('Return'); settle(2.5,1.2)
def c12a(): move(*P(26,40),1.0); wait(1.5); move(*P(70,9),1.4); wait(1); move(*P(47,30),1.0)
def c12b(): move(*P(90,40),1.2); wait(1)
def c03x(): settle()
CUES={k[1:]:f for k,f in list(globals().items()) if k[0]=='c' and k[1:3].isdigit()}
def state(n):
    p=f'{W}/run/{n}.sav'; fifo('hatari-path memsave '+p); time.sleep(.3)
    if os.path.exists(p): os.remove(p)
    fifo('hatari-shortcut savemem'); t=time.time()
    while not os.path.exists(p) and time.time()-t<30: time.sleep(.1)
    time.sleep(1.2); open(p+'.pos','w').write('%s %s'%D.pos())
if __name__=='__main__':
    a=sys.argv[1:]; back=a[0]=='='; a=a[1:] if back else a
    if a[0].endswith('-'): l=list(CUES); a=l[l.index(a[0][:-1]):]
    if back:                    # the Atari was just started from the state before the first cue: put the pointer where it was
        start('home'); wait(.5); D.home(); wait(.6); x,y=map(float,open(f'{W}/run/{a[0]}.sav.pos').read().split()); move(x,y); wait(.3); stop('home')
    for n in a:
        if not back: state(n)
        back=False; start(n); CUES[n](); note('end'); stop(n); print(n,round(atari.now(),1),flush=True)
