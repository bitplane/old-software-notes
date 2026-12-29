"""python3 film.py SCENE [record]    films one scene from its snapshot; every line's picture lasts as long as its words."""
import sys,time,os,wave,zlib,json; sys.path.insert(0,'scripts')
from cadm import *
LINES={l.split('|')[0]:(l.split('|')[1],float(l.split('|')[2])) for l in open('script.txt') if l[0]!='#'}
def vlen(i):
    w=wave.open('voice/%s.wav'%i); return w.getnframes()/w.getframerate()
class Rec:
    def __init__(s,f): s.f=open(f,'wb'); s.n=0; s.last=None
    def write(s,b):
        z=zlib.compress(b,1); s.f.write(struct.pack('<I',len(z))+z); s.n+=1
class Film(Cad):
    end=0; t0=0; sp=1; acc=0; ping=False
    def hold_by_ping(s): s.cmd(0x15,struct.pack('<IB',s.cpn,0)); s.ping=True
    def _tick(s,n):
        "without the checkpoint: a ping queued behind the last 'continue' leaves VICE stopped one frame later"
        if not s.ping: return super()._tick(n)
        s.out=b''; want=set()
        for i in range(n):
            if s.rec:
                s.acc+=1/(2*s.sp)
                if s.acc>=1-1e-6: s.acc-=1; want.add(s._q(0x84,b'\x01\x00'))
            s._q(0xaa); s.n+=1
        last=s._q(0x81); s.k.sendall(s.out)
        while True:
            ty,err,rid,b=s.resp()
            if rid in want: s.rec.write(s._im(b).tobytes())
            if rid==last: break
    def begin(s,name): s.name=name; s.rec=Rec('raw/%s.raw'%name); s.cue=[]; s.acc=0; s.end=0
    def now(s): return s.rec.n/30
    def tick(s,n=1):
        while n>0: m=min(n,90); s._tick(m); n-=m
    def speed(s,k): s.sp=k
    def say(s,i):
        s.speed(1)
        if s.now()<s.end: s.wait(s.end-s.now())
        s.t0=s.now(); s.end=s.t0+vlen(i)+LINES[i][1]; s.cue.append([s.rec.n,'say',i]); print(round(s.now(),1),i,round(time.time()-T0),flush=True)
    def at(s,t):
        "go on when T seconds of the line have been said"
        d=s.t0+t-s.now()
        if d>0: s.speed(1); s.wait(d)
    def view(s,*v): s.cue.append([s.rec.n,'view',list(v)])
    def close(s):
        s.speed(1)
        if s.now()<s.end: s.wait(s.end-s.now())
        json.dump(s.cue,open('raw/%s.json'%s.name,'w')); s.rec.f.close(); print(s.name,'end',round(s.now(),1),round(time.time()-T0),s.xyz()); s.rec=None
# views: x centre, y top, width in C64 dots; the height follows
FULL=(160,-4,494); WORK=(160,52,356); LOW=(160,66,322); READ=(200,142,150); MENU=(160,94,262)
def pt(b,x,y,z,gap=.13): b.coords(x,y,z,gap); b.m1('putpnt',after=.4)
def fresh(b): b.m2('minus',look=.1,after=.4); b.m2('plus',look=.1,after=.4)
def turn(b,d,sec,sp=3):
    b.stick('down'); b.wait(.35); b.stick('fire'); b.wait(.3); b.sp=sp; b.stick('fire+'+d); b.wait(sec); b.stick(); b.wait(2.2); b.sp=1
def pre(b): b.m2('bndry',after=5)
def a1(b): b.view(160,-4,494); b.say('a1'); turn(b,'right',28,3)
def a2(b): b.view(160,-4,494); b.say('a2'); b.wait(.2); b.view(160,40,400); 
def bb(b):
    b.view(*FULL); b.say('b1'); b.at(2.0); b.view(*LOW); b.at(4.2)
    for d in ('up','left','down','right'): b.push(d,.1,.5)
    b.say('b2'); b.at(1.6); b.m1('menu2',after=.5); b.m2on('menu3'); b.at(3.1); b.fire(after=.9); b.view(110,86,230)
    b.to(1,14); b.at(4.8); b.fire(after=.4); b.to(0,16); b.at(6.4); b.fire(after=.7); b.type('\n'); b.wait(.8); b.view(*FULL)
def c1(b):
    b.say('c1'); b.view(*WORK); b.at(2.0); b.m1('coords',after=.5); b.view(235,132,170); b.at(4.2); b.type(b.ft(-3.5),.17); b.at(5.7); b.type(b.ft(-14),.17); b.at(7.7); b.type(b.ft(8),.17); b.wait(.3); b.type('\n'); b.view(*WORK); b.wait(.4); b.at(9.4); b.m1('putpnt')
    b.say('c2'); b.at(.2); b.sp=2; pt(b,-3.5,1,8); pt(b,-9.5,6,8); b.sp=3; pt(b,-15.5,1,8); pt(b,-15.5,-14,8)
    b.say('c3'); b.m1('enter',after=1.2); b.view(110,40,300)
    b.say('c4'); b.view(*WORK); b.at(1.9); b.m2('cube',after=1); b.sp=1.6; b.coords(-15.5,-14,-8,.13); b.wait(.6); b.sp=1; b.at(7.4); b.m1('enter',after=.8); b.sp=2; b.wait(3); b.sp=1; b.view(120,30,330)
    b.say('c5'); b.view(*WORK); b.sp=2; fresh(b); b.coords(-11.5,-5,8,.13); b.sp=1; b.m2('box',after=.6); b.sp=1.6; b.coords(-7.5,-1,8,.13); b.sp=1; b.wait(.3); b.m1('enter',after=1.5)
def d(b):
    b.say('d1'); b.view(*WORK); b.at(.4); b.m2('top',after=2); b.at(3.4); b.m2('col2',after=.6); b.sp=2.5; fresh(b); b.coords(2,-14,-5,.13); b.sp=1; b.m2('box',after=.6); b.sp=1.5; b.coords(12,-14,5,.13); b.sp=1; b.wait(.4); b.view(190,56,330); b.wait(.6); b.m1('enter',after=1)
    b.say('d2'); b.view(*WORK); b.at(.1); b.m2('cube',after=1.2); b.sp=1.6; b.coords(3.5,6,-3.5,.13); b.sp=1; b.wait(1)
    b.say('d3'); b.at(1.2); b.m2('grow',after=.7); b.view(*LOW); b.size('up',7,1.0); 
    b.say('d4'); b.view(*WORK); b.m1('enter',after=.6); b.sp=6; b.wait(5); b.sp=1; b.m2('deflt',after=1); b.view(*FULL); b.wait(1.6)
def e1(b):
    b.say('e1'); b.view(*WORK); b.at(.8); b.m2('col3',after=.5); b.sp=3; b.m2('top',after=3); fresh(b); b.sp=1.6; b.coords(7,6,0,.13); b.sp=1; b.at(5); b.m2('circle',after=.7); b.view(*LOW); b.sp=1.6; b.size('down',8,4.05); b.sp=1; b.m1('enter',after=1.4)
def e2(b):
    b.say('e2'); b.view(*WORK); b.at(.2); b.m2('cube',after=1.4); b.sp=1.6; b.coords(7,12,float(b.text(24,25,7)),.13); b.sp=1; b.wait(1); b.m1('enter',after=.5); b.sp=6; b.wait(17); b.sp=2; b.m2('deflt',after=1); b.view(*FULL); b.sp=1; b.wait(4)
def e3(b):
    assert 1
    b.say('e3'); b.view(*WORK); b.sp=3; b.m2('col2',after=.5); b.m2('top',after=3); fresh(b); b.coords(7,12,0,.13); b.sp=1; b.m2('circle',after=.6); b.view(*LOW); b.sp=3; b.size('down',9,4.35); b.m1('enter',after=2); b.sp=1; b.m2('cube',after=1); b.sp=2; b.wait(2.5); b.coords(7,15,.2,.13); b.wait(.6); b.sp=1; b.m2('grow',after=.8); b.sp=4; b.size('up',.9,14.5,4); b.sp=1; b.m1('enter',after=.5); b.sp=8; b.wait(18); b.sp=2; b.m2('deflt',after=1); b.view(*FULL); b.sp=1; b.wait(3.5)
    b.say('e4'); b.view(190,14,300)
def f(b):
    b.say('f1'); b.view(*WORK); b.sp=3; b.m2('col3',after=.5); fresh(b); b.sp=1.5; pt(b,7,6,0); pt(b,7,-14,0); pt(b,-5,-14,0); pt(b,-5,-3,0); b.sp=3; pt(b,-5,-14,0); pt(b,7,-14,0); b.sp=1; b.m1('enter',after=1.6)
    b.say('f2'); b.at(.2); b.sp=2; b.coords(7,6,0,.13); b.sp=1; b.view(*LOW); b.at(3.9); b.sp=2; b.coords(-5,-3,0,.13); b.sp=1
    b.say('f3'); b.view(*FULL)
def g(b):
    b.say('g1'); b.view(*WORK); b.at(.1); b.m2('bndry',after=.6); b.sp=3; b.wait(1.5); b.sp=1; b.view(160,-4,494); b.at(2.6); turn(b,'right',17)
    b.say('g2'); b.view(*WORK); b.at(.1); b.m2('hide',after=.5); b.sp=2; b.wait(2); b.sp=1; b.view(160,-4,494); turn(b,'right',13)
def h1(b):
    b.hold_by_ping()   # the disk menu stops CAD-M's raster interrupt
    b.say('h1'); b.view(*WORK); b.at(1.6); b.m2('disc',after=.9); b.view(*LOW); b.push('left',.1,.3); b.push('left',.1,.3); b.push('down',.1,.3); b.wait(.3); b.fire(after=.6); b.type('TANK',.25); b.wait(.6)
    b.type('\n'); b.wait(.8); b.speed(4); b.wait(12); b.speed(1); b.wait(.4); b.type('\n'); b.wait(1.2)
def h2(b):
    b.say('h2'); b.view(*FULL); turn(b,'right',15)
SC=dict(a1=('s_f',a1,None),a2=('main0',a2,None),b=('main_nd',bb,'s_b'),c=('s_b',c1,'s_c'),d=('s_c',d,'s_d'),e1=('s_d',e1,'s_e1'),e2=('s_e1',e2,'s_e2'),e3=('s_e2',e3,'s_e3'),
  f=('s_e3',f,'s_f'),g=('s_f',g,'s_g'),h1=('s_g',h1,None),h2=('s_g',h2,None))
T0=time.time()
if __name__=='__main__':
    T0=time.time()
    for n in sys.argv[1:]:
        src,fn,dst=SC[n]
        if n==sys.argv[1]: b=Film.start(src)
        if n=='a1': pre(b)
        b.begin(n); fn(b); b.close(); b.png('end_'+n)
        if dst: b.snap(dst)
        print('SCENE',n,'saved',flush=True)
        if n=='h1': b.cmd(0xbb)   # quit VICE properly, so the file is closed on the disk
    b.wait(1) if 0 else None
