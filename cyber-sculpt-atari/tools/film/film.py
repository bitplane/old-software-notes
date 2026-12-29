#!/usr/bin/env python3
"""film.py model|solid - the two takes of the film: Cyber Sculpt, then the same file in CAD-3D. Each line of the script starts at a cue, and the
hand works while it is spoken. look() says what the picture shows, fast() marks a stretch that the edit runs quicker."""
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from play import *
L=json.load(open(W+'/wav/len.json'))
class Film(Hand):
    def __init__(s,*a): super().__init__(*a); s.cur=None; s.looks=[]; s.fasts=[]; s.note=[]; s.closed={}
    def ft(s,f=None):                       # film seconds since the start of the take
        f=s.f if f is None else f; t=f
        for a,b,v in s.fasts:
            b=s.f if b is None else b
            if f>a: t-=(min(f,b)-a)*(1-1/v)
        return t/FPS
    def fast(s,v): s.slow(); s.fasts.append([s.f,None,v])
    def slow(s):
        if s.fasts and s.fasts[-1][1] is None: s.fasts[-1][1]=s.f
    def cue(s,k,gap=.45):
        s.end(gap); s.cur=(k,s.ft()); s.marks.append((k,s.f))
    def end(s,gap=.45):
        if s.cur:
            k,t=s.cur; used=s.ft()-t; s.note.append(f'{k} {L[k]:.1f}/{used:.1f}'); left=t+L[k]+gap-s.ft()
            if left>0: s.w(left)
            s.cur=None
    def at(s,sec):                          # wait until so many seconds into the line
        left=s.cur[1]+sec-s.ft()
        if left>0: s.w(left)
    def look(s,x=320,y=200,h=400,sec=.9): s.looks.append((s.f,x,y,h,sec))
    def done(s,name,**k):
        s.end(); s.slow(); print(' '.join(s.note)); print('film',round(s.ft(),1)); s.run(name,**k)
        json.dump(dict(marks=s.marks,looks=s.looks,fasts=s.fasts,end=s.f),open(f'{W}/run/{name}.json','w'))
    def box(s,a,b,c,d,sec=1.2): s.ctrl(1); s.g(a,b,c,d,sec); s.w(.6); s.ctrl(0)
    def pick(s,x,y): s.ctrl(1); s.c(x,y,after=1.4); s.ctrl(0)
def sx(p): return 94+(547-94)*p/100
S=dict(A=(0,[(32,-16),(64,0),(64,16),(32,32)]),B=(18,[(64,-80),(144,-16),(144,64),(64,112)]),C=(45,[(112,-144),(224,-48),(224,64),(96,144)]),
 D=(72,[(96,-144),(208,-64),(208,64),(96,144)]),E=(92,[(64,-112),(144,-48),(144,48),(64,96)]),F=(100,[(32,-64),(80,-32),(80,16),(32,48)]))
def pts(n): q=S[n][1]; return [(197+x/2,200-y/2) for x,y in q+[(-x,y) for x,y in q[::-1]]]
def model():
    h=Film(); h.look(320,200,400,0); h.m(380,300); h.w(1.0); h.marks.append(('start',h.f))
    h.look(320,210,230,1.5); h.cue('02b'); h.at(1.9); h.c(287,232,after=1.3)
    h.look(320,200,400); h.cue('02a',.2); h.menu(39,27); h.w(.6); h.look(320,200,250,1.2); h.s(); h.at(8.9); h.k('Return'); h.w(.5); h.look()
    h.cue('03a'); h.at(3.2); h.m(TOOLS,8); h.look(230,130,260); h.at(4.6); h.m(147,60,.6); h.c(155,91,after=1.0); h.s(); h.look(328,200,330)
    h.cue('03b'); h.at(1.2); h.m(100,150,.8); h.m(540,150,1.6); h.at(6.6); h.m(60,168,.9); h.at(8.8)
    h.cue('03c',.2); h.g(60,168,sx(0),168,.7,after=.5); h.g(60,168,sx(100),168,1.2,after=.4)
    h.look(328,195,322); h.fast(1.7)
    for p in (45,18,72,92): h.g(60,168,sx(p),168,.8,after=.25)
    h.slow(); h.s()
    h.cue('03d'); h.m(sx(18),146,.7); h.m(sx(72),146,1.6); h.at(4.6); h.look(230,230,220); h.m(190,287,1.0); h.at(8.3); h.look()
    h.cue('04a'); h.at(1.4); h.m(sx(45),168); h.at(2.4); h.d(sx(45),168,after=2.2); h.s()
    h.cue('04b'); h.look(505,230,250); h.at(.3); h.c(588,302,after=.8); h.at(1.9); h.c(420,267,after=.6); h.at(4.2); h.c(534,267,after=.6); h.at(6.3); h.c(477,267,after=.6); h.look(320,200,400,1.0)
    P=pts('C'); h.cue('04c'); h.at(1.0); h.p(*P[0]); h.look(400,125,250,1.4); h.at(3.6); h.m(*P[1],1.2)
    h.cue('04d',.3); h.look(400,116,232,5); h.at(3.0); h.s(); h.at(5.6); h.p(*P[1]); h.look(250,190,330,1.5)
    h.p(*P[2]); h.fast(2)
    for q in P[3:]: h.p(*q)
    h.slow()
    h.cue('04e',.2); h.r(); h.closed['C']=h.f; h.s(); h.look(210,200,250,1.4)
    h.cue('04f'); h.m(85,205,1.0); h.m(309,205,1.6); h.m(255,290,.9); h.m(140,290,.9); h.look()
    h.cue('05a'); h.c(448,353,after=1.2); h.d(sx(0),168,after=1.8); h.look(260,190,300,1.4); P=pts('A')
    for q in P[:3]: h.p(*q)
    h.fast(3)
    for q in P[3:]: h.p(*q)
    h.r(); h.closed['A']=h.f; h.slow(); h.s(); h.look(320,200,400,1.0); h.end(.3)
    h.fast(9); h.c(448,353,after=1.2); h.cue('05b')
    for n in 'BDE':
        h.d(sx(S[n][0]),168,after=2.3)
        for q in pts(n): h.p(*q)
        h.r(); h.closed[n]=h.f; h.s(); h.w(1.5); h.c(448,353,after=1.4)
    h.d(sx(100),168,after=2.3); P=pts('F'); h.fast(3)
    for q in P[:-2]: h.p(*q)
    h.slow(); h.cue('05c'); h.fast(2); h.p(*P[-2]); h.p(*P[-1]); h.r(); h.closed['F']=h.f; h.s(); h.c(448,353,after=1.2)
    h.look(328,215,322); h.field(515,281,'BODY'); h.w(.2); h.s(); h.c(255,313,after=.6); h.slow(); h.look()
    h.cue('05d'); h.w(1.0); h.m(330,220,1.0); h.s()
    h.cue('06a'); h.menu(TOOLS,125); h.look(320,200,290); h.c(245,163,after=.8)
    h.cue('06b'); h.look(320,200,240)
    h.w(.1); h.k('Escape'); h.w(.25); h.type('HEAD',.08)
    for x,y,t in ((358,201,'200'),(365,217,'12')): h.c(x,y,after=.15); h.w(.2); h.k('Escape'); h.w(.25); h.type(t,.1)
    h.s(); h.c(276,249,after=.6)
    h.cue('06c'); h.at(2.2); h.s(); h.c(275,231,after=1.2); h.look()
    h.cue('06d'); h.m(FILE,8); h.w(.5); h.c(100,75,after=1.0); h.look(470,200,330); h.file('TEAL.3D2'); h.s(); h.w(1.0); h.look()
    h.cue('07a'); h.menu(TOOLS,27); h.w(.8)
    h.cue('07b'); h.s(); h.at(3.6); h.look(420,230,320,1.2); h.c(477,267,after=.7); h.c(571,302,after=1.5); h.c(522,319,after=1.2); h.look(200,200,250,1.3); h.s()
    h.cue('07c'); h.m(75,175,.8); h.m(118,165,.5)
    for x,y in ((186,155),(249,155),(303,168),(323,182)): h.m(x,y,.45)
    h.at(4.4); h.m(222,215,.9); h.at(6.5); h.look(320,200,400,1.0)
    h.cue('07d'); h.at(4.9); h.c(591,216,after=.3); h.at(6.1); h.c(534,233,after=.3); h.look(210,215,300,1.2); h.at(8.2); h.pick(150,205); h.s()
    h.cue('07e'); h.look(); h.c(477,47,after=.3); h.look(210,215,290,1.2); h.g(150,205,150,264,1.6,after=1.2); h.s()
    h.cue('07f'); h.at(1.6); h.pick(197,200); h.c(477,47,after=.3); h.g(197,200,280,200,1.8,after=1.2); h.s()
    h.look(); h.cue('08a'); h.c(420+57,216,after=.3); h.c(591,233,after=.3); h.look(300,205,200,1.4); h.at(4.4); h.box(297,192,318,208); h.s()
    h.cue('08b',.8); h.look(330,170,300,.8); h.c(477,47,after=.3); h.look(300,205,200,1.0); h.g(305,200,329,203,1.4,after=1.6); h.s(); h.w(.8)
    h.look(); h.cue('08c'); h.c(560,319,after=.9); h.look(230,120,230,1.4); h.s(); h.at(4.6); h.c(477,98,after=.3); h.look(210,110,150,1.4); h.g(240,95,208,95,1.6,after=1.8); h.s()
    h.look(); h.cue('09a'); h.c(522,319,after=.9); h.look(200,220,240,1.4); h.m(62,250,.9); h.m(110,232,.8); h.m(62,250,.8)
    h.cue('09b'); h.at(3.0); h.look(); h.box(50,228,130,298); h.s(); h.at(6.7); h.look(460,190,280,1.2); h.g(588,166,551,166,1.4,after=.5); h.s()
    h.cue('09c'); h.look(320,200,400,1.0); h.c(420,166,after=.3); h.look(170,235,200,1.4); h.m(66,253); h.at(2.7); h.g(66,253,68,225,2.2,after=1.0); h.s()
    h.look(200,220,260,1.4)
    h.cue('10a'); h.fast(1.5); h.look(); h.c(591,216,after=.25); h.c(534,233,after=.25); h.pick(275,190); h.c(591,132,after=.8); h.look(380,200,330,1.0); h.c(323,300,after=.7); h.s(); h.c(275,353,after=.9)
    h.slow(); h.look(); h.cue('10b'); h.c(420,233,after=.3); h.c(408,319,after=1.1); h.s(); h.c(560,319,after=1.1); h.c(522,319,after=1.2); h.s()
    h.cue('10c'); h.c(507,353,after=.8); h.m(FILE,8); h.w(.5); h.c(100,75,after=1.0); h.s(); h.look(470,200,330); h.k('Return'); h.w(1.6); h.look(); h.s()
    h.done('model')
def solid():
    h=Film(700); h.c(271,240); h.w(3); h.look(320,200,400,0); h.marks.append(('start',h.f)); h.w(.3)
    h.cue('11a'); h.at(1.0); h.menu(FILE,43); h.look(400,200,350,1.2); h.at(3.8); h.k('Escape'); h.w(.3); h.type('TEAL.3D2'); h.w(.4); h.k('Return'); h.w(1.6); h.look(); h.at(7.2); h.c(230,136,after=1.4)
    h.cue('11b'); h.fast(2); h.look(210,115,235,1.2); h.g(55,79,120,79,1.0,after=.3); h.c(42,57,after=.3); h.g(90,79,132,79,1.1,after=.3); h.g(195,137,195,133,.6,after=.4); h.s(); h.c(300,120,after=2.2); h.s()
    h.w(.8); h.slow(); h.look(); h.c(55,280,after=0); h.m(620,20,1.0); h.w(3.5); h.marks.append(('picture',h.f)); h.s()
    h.cue('11c',1.0); h.w(1); h.end(1.2)
    h.r(); h.w(1.5); h.g(132,79,122,79,1.0,after=.4); h.c(300,120,after=2); h.s(); h.c(55,280,after=0); h.m(620,20,1.0); h.w(9); h.marks.append(('picture2',h.f)); h.s(); h.w(10)
    h.done('solid',drive=W+'/cad',prog='C:\\CAD3D2.PRG')
if __name__=='__main__': globals()[sys.argv[1]]()
