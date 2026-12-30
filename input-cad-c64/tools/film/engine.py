# Drives INPUT-CAD in VICE one television picture (1/50 s) at a time, so the recording doesn't depend on the PC's speed.
import sys, os, zlib, json, struct, time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from bmon import Mon, W
K=dict(RIGHT=0x1d,DOWN=0x11,LEFT=0x9d,UP=0x91,HOME=0x13,CLR=0x93,RET=0x0d,STOP=0x03,F1=0x85,F3=0x86,F5=0x87,F7=0x88,
 F2=0x89,F4=0x8a,F6=0x8b,STEP=0x5f,SPACE=0x20,DEL=0x14,SH1=0x21,SH2=0x22,SH3=0x23,SH4=0x24,SH5=0x25,SH6=0x26,SH7=0x27,
 SH8=0x28,SH9=0x29,PLUS=0x2b,MINUS=0x2d,STAR=0x2a,DOT=0x2e,COMMA=0x2c,SHS=0xd3,SHE=0xc5)
X0,Y0,FW,FH=108,43,384,216      # the part of VICE's 504x312 picture that is kept: 16:9, five times that is 1920x1080
class Eng:
    def __init__(s,snap=None,basic=False):
        s.m=Mon()
        if snap: s.m.undump(snap)
        s.b=s.m.brk(0xff48); s.hz=60 if basic else 50; basic or s.m.cond(s.b,'RL < $3c'); s.f=0; s.rec=None; s.keys=[]; s.pace=.10; s.m.go(); s.stopped=False
        s.frame()
    def lin(s):
        b=s.m.cmd(0x31,b'\0'); n,=struct.unpack('<H',b[:2]); p=2
        for i in range(n):
            if b[p+1]==0x35: return struct.unpack('<H',b[p+2:p+4])[0]
            p+=1+b[p]
    def frame(s,n=1):
        "run n pictures and stop at the start of the next"
        for _ in range(n):
            if s.stopped: s.m.go()
            s.m.wait(); s.stopped=True
            s.f+=1
            if s.rec: s.rec(s)
    def free(s,addr,val):
        "run without stops until the byte at addr is val"
        s.m.unbrk(s.b); s.m.go(); t=time.time()
        while time.time()-t<900:
            time.sleep(1); v=s.m.mem(addr,addr)[0]
            if v==val: break
            s.m.go()
        s.b=s.m.brk(0xff48); s.stopped=True
    def disk(s,sec=20):
        "run without stops until the picture has stayed the same for sec seconds"
        s.m.unbrk(s.b); s.m.go(); p=None; t=t0=time.time()
        while time.time()-t<sec and time.time()-t0<400:
            time.sleep(2); q=s.pic(); s.m.go()
            if q!=p: p=q; t=time.time()
        s.b=s.m.brk(0xff48); s.hz==60 or s.m.cond(s.b,'RL < $3c'); s.m.go(); s.stopped=False
    def pic(s):
        d=s.m.disp()[6]; return b''.join(d[(Y0+y)*504+X0:(Y0+y)*504+X0+FW] for y in range(FH))
    def key(s,name,code=None,cap=None):
        s.m.feed(bytes([K[name] if name in K else ord(name.upper()) if code is None else code])); s.keys.append((s.f,cap or name))
        f0=s.f; s.frame()
        while s.m.mem(0xc6,0xc6)[0] and s.f-f0<1500: s.frame()
        n=round(s.pace*s.hz)-(s.f-f0)
        if n>0: s.frame(n)
    def wait(s,sec): s.frame(max(1,round(sec*s.hz)))
    def do(s,line):
        "KEY[*n]  t:text(_=space)  w:seconds  p:pace  s:shot  snap:file"
        for a in line.split():
            k,_,v=a.partition(':')
            if k=='t' and v:
                for c in v: s.key('SPACE' if c=='_' else c)
            elif k=='w' and v: s.wait(float(v))
            elif k=='p' and v: s.pace=float(v)
            elif k=='disk': s.disk()
            elif k=='s' and v: s.shot(v)
            elif k=='snap': s.m.snap(v)
            else:
                n,_,c=a.partition('*')
                for i in range(int(c or 1)): s.key(n)
    def shot(s,n):
        p=s.m.pal(); d=s.pic(); raw=b''.join(b'\0'+d[y*FW:y*FW+FW] for y in range(FH))
        ch=lambda t,b: struct.pack('>I',len(b))+t+b+struct.pack('>I',zlib.crc32(t+b))
        open(W+'/shots/%s.png'%n,'wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',FW,FH,8,3,0,0,0))+
          ch(b'PLTE',b''.join(bytes(c) for c in p))+ch(b'IDAT',zlib.compress(raw))+ch(b'IEND',b''))
    def close(s): s.m.unbrk(s.b); s.m.go()
if __name__=='__main__':      # engine.py SNAP|- "ACTIONS"
    e=Eng(None if sys.argv[1]=='-' else sys.argv[1]); t=time.time()
    try: e.do(sys.argv[2]); print(e.f,'frames',round(time.time()-t),'s')
    finally: e.close()
