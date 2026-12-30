"""The CAD System: moves and commands, and the film's clock (30 pictures a second, one for every second NTSC frame)"""
from c64 import *
import zlib,wave,pickle
FPS=29.9133                             # half of the NTSC C64's 59.83 frames a second; shown at 30
def sheet(names,out,cols=3):
    from PIL import Image
    ims=[Image.open(W+'/shots/%s.png'%n) for n in names]; r=(len(ims)+cols-1)//cols
    m=Image.new('RGB',(cols*650,r*380),'white')
    for i,a in enumerate(ims): m.paste(a.resize((640,375)),((i%cols)*650,(i//cols)*380))
    m.save(W+'/shots/%s.png'%out)
def files(img):
    d=open(img,'rb').read(); sec=lambda t:21-2*(t>17)-(t>24)-(t>30)
    at=lambda t,s:(sum(sec(i) for i in range(1,t))+s)*256
    out={}; t,s=18,1
    while t:
        b=d[at(t,s):at(t,s)+256]; t,s=b[0],b[1]
        for i in range(0,256,32):
            e=b[i:i+32]
            if e[2]&7==2:
                x=b''; a,z=e[3],e[4]
                while a: q=d[at(a,z):at(a,z)+256]; a,z=q[0],q[1]; x+=q[2:] if a else q[2:z+1]
                out[e[5:21].rstrip(b'\xa0')]=x
    return out
PRG=files(W+'/cadv3.d64')
class Film:
    def __init__(f,c,out=None,voice=True):
        f.c=c; f.out=out; f.every=0; f.k=0; f.pics=[]; f.seq=[]; f.cams=[(0,160,100,1.0,0)]; f.lines=[]; f.end=0; f.t0=0; f.voice=voice; c.on=f._on; f.sp=6; f.marks=[]
    # --- the film's clock
    def _on(f,c):
        if not f.every: return
        f.k+=1
        if f.k%f.every==0: f._pic()
    def _pic(f):
        if f.out is None: f.seq.append(0); return
        z=zlib.compress(f.c.raw().tobytes(),1)
        if not f.pics or z!=f.pics[-1]: f.pics.append(z)
        f.seq.append(len(f.pics)-1)
    def rec(f,every=2): f.every=every
    def skip(f): f.every=0
    def hold(f,sec):
        if f.seq: f.seq+=[f.seq[-1]]*max(0,round(sec*30))
    def dur(f,i):
        with wave.open(W+'/voice/%s.wav'%i) as w: return w.getnframes()/w.getframerate()
    def say(f,i,gap=.45):
        if not f.seq: f._pic()
        f.hold((f.end-len(f.seq))/30+gap); f.lines.append((len(f.seq),i)); f.t0=len(f.seq); f.end=f.t0+f.dur(i)*30
    def till(f,sec): f.hold((f.t0-len(f.seq))/30+sec)
    def part(f,p): f.till((f.end-f.t0)/30*p)
    def over(f,more=0): f.hold((f.end-len(f.seq))/30+more)
    def cam(f,x,y,z,d=1.0): f.cams.append((len(f.seq),x,y,z,d))
    def save(f):
        pickle.dump(dict(pics=f.pics,seq=f.seq,cams=f.cams,lines=f.lines,pal=f.c.pal()),open(f.out,'wb'))
    # --- the program
    def pos(f):
        m=f.c.mem(0xd000,17); return m[0]+256*(m[16]&1)-12,m[1]-40
    def key(f,k,n=10): f.c.key(k); f.c.frame(n)
    def load(f,k,name=None,tail=14,see=16):
        """a command key: its press is seen, the disk's work is not. Goes on when the command's program is in memory"""
        e=f.every; f.c.key(k)
        if see: f.c.frame(see)
        f.skip(); f.ready(name or k); f.c.frame(60); f.every=e; f.c.frame(tail)
    def ready(f,name):
        p=PRG[name][2:]; n=min(len(p),250); m=len(p)-40
        for i in range(400):
            f.c.frame(5)
            if f.c.mem(0x801,n)==p[:n] and f.c.mem(0x801+m,30)==p[m:m+30]: return
        f.c.png('err'); print(f.text(),f.c.mem(0x801,40)); raise SystemExit('never loaded: %r'%name)
    def step(f,v,n,where=None):
        where=where or f.pos; p=where(); f.c.joy(v); w=0
        while n>0:
            f.c.frame(1); q=where(); w+=1
            if q!=p: n-=1; p=q; w=0
            if w>150: f.c.joy(0); raise SystemExit('cross stuck at %s'%(q,))
        f.c.joy(0); f.c.frame(7)
    def speed(f,s):
        if s!=f.sp: f.key(b'%d'%s,9); f.sp=s
    def go(f,X,Y,tries=6):
        for t in range(tries):
            x,y=f.pos(); dx,dy=X-x,Y-y
            if dx==0 and dy==0: return
            h=RIGHT if dx>0 else LEFT; v=DOWN if dy>0 else UP; ax,ay=abs(dx),abs(dy); s=9 if max(ax,ay)>=9 else max(ax,ay)
            if ax and ay and ax!=ay and max(ax,ay)<9: s=min(ax,ay)
            f.speed(s); n=min(ax//s,ay//s)
            if n: f.step(h|v,n)
            n2=ax//s-n
            if n2>0: f.step(h,n2)
            n2=ay//s-n
            if n2>0: f.step(v,n2)
        if f.pos()!=(X,Y): raise SystemExit('go %s ended at %s'%((X,Y),f.pos()))
    def fire(f,n=14):
        f.c.joy(FIRE); f.c.frame(10); f.c.joy(0); f.c.frame(n)
    def at(f,X,Y,n=14): f.go(X,Y); f.fire(n)
    def still(f,q=40,most=3000):
        a=f.c.raw(); n=0
        for i in range(most//5):
            f.c.frame(5); b=f.c.raw(); n=n+5 if (a==b).all() else 0; a=b
            if n>=q: return
    def text(f): return [''.join(chr((b&127)+64 if (b&127)<32 else b&127) for b in f.c.mem(a,40)).rstrip() for a in range(0x400,0x7c0,40)]
    # --- zoom: the blinking cell (char 91, seen only in one half of the blink)
    def cell(f):
        for i in range(60):
            m=f.c.mem(0x400,1000)
            for k,b in enumerate(m):
                if b&127==91: return (k%40,k//40)
            f.c.frame(2)
        raise SystemExit('no zoom cursor')
    def set_at(f,k):
        """is the dot under cell number k on? looks through a whole blink"""
        for i in range(30):
            b=f.c.mem(0x400+k,1)[0]
            if b&127!=91: return b==160
            f.c.frame(2)
    def dot(f,x,y):
        for i in range(80):
            a,b=f.cell()
            if (a,b)==(x,y): break
            v=(RIGHT if x>a else LEFT) if x!=a else (DOWN if y>b else UP)
            f.c.joy(v); f.c.frame(4); f.c.joy(0); f.c.frame(7)
        else: raise SystemExit('zoom cursor cannot reach %s'%((x,y),))
        for i in range(8):
            if f.set_at(y*40+x): break
            f.c.joy(FIRE); f.c.frame(4); f.c.joy(0); f.c.frame(9)
        else: raise SystemExit('dot not set %s'%((x,y),))
