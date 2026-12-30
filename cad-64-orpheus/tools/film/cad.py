# Steps CAD 64 (VICE) through the binary monitor in emulated time (the program runs with interrupts off,
# so time is counted from the raster line and cycle). One tick = 1/60 s, a picture every second tick.
from vice import *
BIT=dict(up=1,down=2,left=4,right=8,fire=16)
FR=312*63
class Cad(Vice):
    cyc=0; want=0; last_pos=None
    def start(s): s.last_pos=s.where()
    def undump(s,n): Vice.undump(s,n); s.start(); s.patch()
    def where(s):
        d=s.cmd(0x31,b'\0'); n=struct.unpack('<H',d[:2])[0]; i=2; r={}
        for _ in range(n):
            l=d[i]; r[d[i+1]]=struct.unpack('<H',d[i+2:i+4])[0]; i+=l+1
        return r[0x35]*63+r[0x36]
    def adv(s,k):
        s.id+=1; body=struct.pack('<BH',0,k); s.s.sendall(struct.pack('<BBIIB',2,2,len(body),s.id,0x71)+body)
        while 1:
            t,e,i,d=s.pkt()
            if t==0x62: break
        p=s.where(); s.cyc+=(p-s.last_pos)%FR; s.last_pos=p
    def tick(s,n=1):
        for _ in range(n):
            s.want+=985248/60; s.n+=1
            while s.want-s.cyc>200: s.adv(max(20,min(2600,int((s.want-s.cyc)/3.6))))
            if s.rec is not None and s.n%2==0: s.grab()
    # VICE's monitor cannot push the stick under this program, so its three reads of $DC00 are pointed (in RAM
    # only) at a free byte that holds what port 2 would say (bits low = pushed)
    def patch(s):
        s.put(0x2a7,0xff)
        for a in (0x268d,0x9903,0x9cab):
            if s.get(a,3)!=b'\xad\x00\xdc': assert s.get(a,3)==b'\xad\xa7\x02',hex(a)
            s.put(a+1,0xa7,0x02)
    def stick(s,v): s.put(0x2a7,0xff^v)
    def hold(s,dirs,n,after=20):
        v=0
        for d in dirs.split('+'): v|=BIT[d]
        s.stick(v); s.tick(n); s.stick(0); s.tick(after)
    def fr(s,after=90,n=12): s.hold('fire',n,after)
    def feed(s,t):
        b=t.encode(); s.cmd(0x72,bytes([len(b)])+b)
