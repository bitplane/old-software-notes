# reopen.py : the saved cake loaded in a freshly started CAD 64 (snapshot "ready"), for testdata.
# perform.py : the whole film in one run from snapshot "ready" (CREATE FIGURE 1). Records rec/all.bin and all.json.
from cad import *
import json,wave
print=__import__('functools').partial(print,flush=True)
DUR={}
for l in open(W+'/script.txt'):
    i=l.split('|')[0]; w=wave.open(f'{W}/voice/{i}.wav'); DUR[i]=w.getnframes()/w.getframerate()
class Take(Cad):
    out=0.; end=0; every=2; ev=None
    def tick(s,n=1):
        rec=s.rec
        for _ in range(n):
            s.rec=None; Cad.tick(s,1); s.rec=rec
            if rec is not None:
                s.out+=1/(s.every/2)
                while s.out/2>=s.frames+1: s.grab()
    def say(s,i,gap=.35):
        s.until(s.end+gap*60); s.ev.append(['say',s.out/60,i]); s.end=s.out+DUR[i]*60; print(i,round(s.out/60,1))
    def until(s,o):
        e,s.every=s.every,2
        while s.out<o: s.tick()
        s.every=e
    def at(s,f): i=[e for e in s.ev if e[0]=='say'][-1]; s.until(i[1]*60+DUR[i[2]]*60*f)
    def hhold(s,extra=.2): s.until(s.end+extra*60)
    def cam(s,cx=160,cy=100,w=380,t=1.0): s.ev.append(['cam',s.out/60,cx,cy,w,t])
    def pic(s): return s.crop()[0]
    def regpc(s):
        d=s.cmd(0x31,b'\0'); i=2
        for _ in range(struct.unpack('<H',d[:2])[0]):
            l=d[i]
            if d[i+1]==3: return struct.unpack('<H',d[i+2:i+4])[0]
            i+=l+1
    def done(s,speed=10,most=30000):   # wait, sped up, until the program is back at its stick-reading loop
        s.every=speed; q=0; k=0
        while k<most and q<90:
            s.tick(); k+=1; q=q+1 if 0x9900<=s.regpc()<0x9d80 else 0
        s.every=2; print('  done after',k/60,'s emulated')
    top_y,step=63,16
    def hand(s):   # the row (in the picture) of the pointing hand, or None
        p=s.pic(); ys=[y for y in range(53,187) for x in range(280,305) if p[y*384+x]&15!=15]
        return (min(ys)+max(ys))/2 if ys else None
    def to_y(s,y):
        for k in range(16):
            h=s.hand()
            if h is None or abs(h-y)<=7: break
            s.hold('down' if y>h else 'up',10,14)
        print('  hand',s.hand(),'want',y)
    def pick(s,n,after=45): s.to_y(s.top_y+s.step*n); s.tick(10); s.fr(after)
    def to(s,n): s.to_y(s.top_y+s.step*n)
    def z(s): return s.get(0x804f)[0]+256*s.get(0x8050)[0]
    def setz(s,t):
        s.stick(1); k=0
        while s.z()<t and k<600: s.tick(); k+=1
        s.stick(0); s.tick(12); print('  after hold',s.z(),k)
        for _ in range(8 if s.z()>t else 0): s.z()>t and s.hold('down',10,14)
        for _ in range(8): s.z()<t and s.hold('up',10,14)
        print('  Z',s.z())
v=Take(); v.start(); v.ev=[]; v.undump('ready')
def shot(n): v.shot(n)
def name():
    assert v.get(0xadbd,2) in (b'\x86\xc6',b'\xea\xea')
    v.put(0xadbd,0xea,0xea)   # its name prompt empties the key buffer each pass: stop that, so keys can be put in (RAM only)
    v.tick(30)
    for c in 'BAKE': v.put(0x277,ord(c)); v.put(0xc6,1); v.tick(24)
    v.tick(30); shot('n%d'%(name.n)); name.n+=1; v.put(0x277,13); v.put(0xc6,1); v.tick(60); v.done(4,6000)
name.n=1
v.fr(60); v.fr(60); v.fr(40); v.step=32; v.pick(2,50); v.step=16; v.fr(150); v.pick(6,90); v.pick(7,120)
v.pick(4,90); v.pick(1,45); v.pick(3,60); name(); v.to_y(170); v.tick(10); v.fr(90); v.pick(1,90); v.pick(5,20); v.done(); v.shot('reopened')
v.pick(7,90); v.pick(4,90); v.pick(1,60); v.pick(2,60); name(); v.pick(1,60); v.pick(3,60); name(); v.pick(2,60); name(); v.shot('scrload')
