"""Drives VICE x64sc frame by frame over its binary monitor and records each second frame (NTSC, 29.9 a second),
so the film runs in emulated time however busy the computer is. Runs inside the sandbox, beside x64sc."""
import socket,struct,time,sys,os,zlib
import numpy as np
class Bm:
    def __init__(s,port=6502):
        for _ in range(240):
            try: s.k=socket.create_connection(('127.0.0.1',port)); break
            except OSError: time.sleep(.5)
        s.k.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1); s.buf=b''; s.rid=1; s.stopped=False
        s.n=0; s.rec=None; s.log=[]; s.joy=0; s.t0=0
    def _get(s,n):
        while len(s.buf)<n:
            d=s.k.recv(1<<20)
            if not d: raise SystemExit('VICE gone')
            s.buf+=d
        r,s.buf=s.buf[:n],s.buf[n:]; return r
    def resp(s):
        h=s._get(12); l,=struct.unpack('<I',h[2:6]); rid,=struct.unpack('<I',h[8:12]); return h[6],h[7],rid,s._get(l)
    def cmd(s,t,body=b''):
        s.rid+=1; s.k.sendall(struct.pack('<BBIIB',2,2,len(body),s.rid,t)+body)
        while 1:
            ty,err,rid,b=s.resp()
            if ty==0x62: s.stopped=True
            if ty==0x63: s.stopped=False
            if rid==s.rid:
                if err: print('monitor error',hex(t),err,flush=True)
                return b
    def go(s):
        s.stopped=False; s.rid+=1; s.k.sendall(struct.pack('<BBIIB',2,2,0,s.rid,0xaa))
        while not s.stopped:
            if s.resp()[0]==0x62: s.stopped=True
    def setup(s):
        s.cp=[]
        for line in (0xfb,0x60):
            b=s.cmd(0x12,struct.pack('<HHBBBB',0,0xffff,1,1,4,0)); n,=struct.unpack('<I',b[:4]); s.cp.append(n)
            c=b'RL == $%02x'%line; s.cmd(0x22,struct.pack('<IB',n,len(c))+c)
        s.cmd(0x15,struct.pack('<IB',s.cp[0],0))
        s.cur=1
    acc=0; sp=1
    def setirq(s):
        b=s.cmd(0x12,struct.pack('<HHBBBB',0,0xffff,1,1,4,0)); s.cpn,=struct.unpack('<I',b[:4])
        c=b'RL == $fb'; s.cmd(0x22,struct.pack('<IB',s.cpn,len(c))+c); s.cmd(0x15,struct.pack('<IB',s.cpn,1)); s.cmd(0xaa); s.hold()
    def hold(s):
        while s.resp()[0]!=0x62: pass
    def _q(s,t,body=b''):
        s.rid+=1; s.out+=struct.pack('<BBIIB',2,2,len(body),s.rid,t)+body; return s.rid
    def tick(s,n=1):
        """n frames in one go: VICE takes one 'continue' at every frame, so all of them are sent at once
        and the busy computer can't slow it down. A checkpoint on the program's raster interrupt holds it at the end."""
        while n>120: s._tick(120); n-=120
        if n>0: s._tick(n)
    def _tick(s,n):
        s.out=b''; want=set(); s._q(0x15,struct.pack('<IB',s.cpn,0))
        for i in range(n):
            if i==n-1: s._q(0x15,struct.pack('<IB',s.cpn,1))
            if s.rec:
                s.acc+=1/(2*s.sp)
                if s.acc>=1-1e-6: s.acc-=1; want.add(s._q(0x84,b'\x01\x00'))
            last=s._q(0xaa); s.n+=1
        s.k.sendall(s.out); seen=False; hit=False
        while not (seen and hit):
            ty,err,rid,b=s.resp()
            if rid in want: s.rec.write(s._im(b).tobytes())
            if rid==last: seen=True
            if ty==0x62 and seen: hit=True
    def shot(s):
        return s._im(s.cmd(0x84,b'\x01\x00'))
    def _im(s,b):
        hl,=struct.unpack('<I',b[:4])
        dw,dh,ox,oy,iw,ih,bpp=struct.unpack('<HHHHHHB',b[4:17]); dl,=struct.unpack('<I',b[17:21])
        im=np.frombuffer(b[-dw*dh:],np.uint8).reshape(dh,dw); s.geo=(dw,dh,ox,oy,iw,ih)
        return im[oy-VB:oy+ih+VB, ox+OX-HB:ox+OX+iw+HB]
    def wait(s,sec): s.tick(int(round(sec*60)))
    BIT=dict(up=1,down=2,left=4,right=8,fire=16)
    def stick(s,names=''):
        v=0
        for d in names.split('+') if names else []: v|=s.BIT[d]
        s.joy=v; s.cmd(0xa2,struct.pack('<HH',1,255^v))
    def push(s,names,sec,rest=.1): s.stick(names); s.wait(sec); s.stick(); s.wait(rest)
    def keys(s,b): s.cmd(0x72,bytes([len(b)])+b)
    def mem(s,a,b): return s.cmd(1,struct.pack('<BHHBH',0,a,b,0,0))[2:]
    def mark(s,name): s.log.append((s.n//2-s.t0,name)); print('mark',s.n//2,name,flush=True)
    def save(s,f): s.cmd(0x41,struct.pack('<BBB',0,0,len(f))+f.encode())
    def load(s,f): s.cmd(0x42,bytes([len(f)])+f.encode())
HB,VB,OX=24,16,4
