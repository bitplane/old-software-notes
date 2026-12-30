"""Home Designer 2.4 on x128: keys and joystick through VICE's binary monitor on top of bm.py (frame by frame)."""
import os,sys,struct,time,zlib; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from bm import *
from PIL import Image
F=os.path.dirname(os.path.abspath(__file__))+'/'
class HD(Bm):
    IO=0
    def banks(s):
        b=s.cmd(0x82); n,=struct.unpack('<H',b[:2]); o=2; d={}
        for i in range(n):
            l=b[o]; bid,=struct.unpack('<H',b[o+1:o+3]); nl=b[o+3]; d[b[o+4:o+4+nl].decode()]=bid; o+=l+1
        return d
    def io(s,a,n=1): return s.cmd(1,struct.pack('<BHHBH',0,a,a+n-1,0,s.IO))[2:]
    def pos(s):
        v=s.io(0xd000,17); return v[0]+256*(v[16]&1), v[1]
    def palette(s):
        b=s.cmd(0x91,b'\x01'); n,=struct.unpack('<H',b[:2]); o=2; p=[]
        for i in range(n): l=b[o]; p.append(tuple(b[o+1:o+4])); o+=1+l
        return p
    def png(s,f,scale=2):
        a=s.shot(); I=Image.fromarray(np.ascontiguousarray(a),'P'); I.putpalette([v for c in s.palette() for v in c]); I=I.convert('RGB')
        if scale!=1: I=I.resize((I.width*scale,I.height*scale),0)
        I.save(F+'shots/'+f+'.png')
    def cue(s,*a):
        if s.rec: s.cues.append([s.rec.n,*a])
    def type(s,t,gap=.16):
        for c in t:
            o={'\r':13,'\x1b':27}.get(c, ord(c))
            if 'a'<=c<='z': o-=32
            s.cue('key',c); s.keys(bytes([o])); s.wait(gap)
    def ret(s,after=.5): s.type('\r',after)
    def still(s,sec=1.0,limit=60):
        "wait until the picture has not changed for sec"
        last=None; same=0; t=0
        while same<sec and t<limit:
            s.wait(.3); t+=.3; a=s.shot().tobytes(); same=same+.3 if a==last else 0; last=a
        return t
    def goto(s,x,y,limit=600,tol=0):
        "steer the crosshair (sprite 0) to pixel x,y of the 320x200 picture with the stick"
        tx,ty=x+12,y+40; px,py=s.pos(); n=0; cur=''
        while n<limit:
            dx,dy=tx-px,ty-py
            if abs(dx)<=tol and abs(dy)<=tol: break
            d=[]
            if dx>tol: d.append('right')
            if dx<-tol: d.append('left')
            if dy>tol: d.append('down')
            if dy<-tol: d.append('up')
            far=max(abs(dx),abs(dy))
            if far>s.NEAR:
                s.stick("+".join(d)); s.tick(2); n+=2
            else:
                s.stick('+'.join(d)); s.tick(s.HOLD); s.stick(); s.tick(s.REST); n+=s.HOLD+s.REST
            px,py=s.pos()
        s.stick(); s.tick(3); px,py=s.pos()
        if abs(tx-px)>tol or abs(ty-py)>tol: print('goto',x,y,'stopped at',px-12,py-40,flush=True)
        return px-12,py-40
    NEAR=5; HOLD=2; REST=3
    def fire(s,hold=.16,after=.6):
        s.cue('fire'); s.stick('fire'); s.wait(hold); s.stick(); s.wait(after)
    def at(s,x,y,after=.6): s.goto(x,y); s.wait(.2); s.fire(after=after)
    def reset(s): s.cmd(0xcc,b'\x01')
    @classmethod
    def start(c):
        b=c(); b.cmd(0x81); b.IO=b.banks()['io']; b.setirq(); return b

def boot(b,fast=True):
    "from power on to the editor's # prompt"
    b.stick(); b.wait(24); b.still(3,40); b.type('2'); b.ret(1)
    t=0
    while b.io(0xd015)[0]&1==0 and t<200: b.wait(2); t+=2
    b.wait(4); b.stick()
