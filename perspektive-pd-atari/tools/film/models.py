#!/usr/bin/env python3
"""models.py OUTDIR - writes BARN.PER and HENS.PER, the two number files that the film starts from. One unit is a yard."""
import math,sys,pathlib
def write(path,head,pts,faces):
    s=[' '.join(f'{v:g}' for v in h) for h in head]
    s+=[f'{n} '+' '.join(f'{v:g}' for v in p) for n,p in pts.items()]+['9999 0 0 0']
    s+=[f'{o} '+' '.join(map(str,f+[f[0]])) for o,f in faces]+['9999']
    pathlib.Path(path).write_bytes(('\r\n'.join(s)+'\r\n').encode())
class M:
    def __init__(s): s.p={}; s.f=[]
    def pt(s,x,y,z):
        k=(round(x,3),round(y,3),round(z,3))
        for n,q in s.p.items():
            if q==k: return n
        s.p[len(s.p)+1]=k; return len(s.p)
    def face(s,o,*c): s.f.append((o,[s.pt(*q) for q in c]))
    def prism(s,o,prof,y0,y1,floor=True):
        "prof: outline in x,z seen from the front (low y), clockwise"
        s.face(o,*[(x,y0,z) for x,z in prof]); s.face(o,*[(x,y1,z) for x,z in reversed(prof)])
        for (a,b),(c,d) in zip(prof,prof[1:]+prof[:1]):
            if b==d and b==min(z for _,z in prof) and not floor: continue
            s.face(o+1,(a,y0,b),(a,y1,b),(c,y1,d),(c,y0,d))
    def front(s,o,x0,x1,z0,z1,y): s.face(o,(x0,y,z0),(x0,y,z1),(x1,y,z1),(x1,y,z0))
    def left(s,o,y0,y1,z0,z1,x): s.face(o,(x,y1,z0),(x,y1,z1),(x,y0,z1),(x,y0,z0))
def barn():
    m=M(); X,Y=1,10
    m.prism(1,[(X,0),(X,3.5),(X+2,6),(X+5,7.5),(X+8,6),(X+10,3.5),(X+10,0)],Y,Y+12)
    a,b=X+3,X+7; y=Y-.1
    for l,r in((a,a+2),(a+2,b)):
        m.front(3,l,r,0,3,y)
        m.face(4,(l,y-.1,0),(r,y-.1,3)); m.face(4,(l,y-.1,3),(r,y-.1,0))
    m.front(5,X+4,X+6,4.2,5.8,y)
    for k in(2,5,8): m.left(6,Y+k,Y+k+1.6,1.4,2.6,X-.1)
    cx,cy,r,n=X+13,Y+6,2,12; c=[(cx+r*math.cos(2*math.pi*(i+.5)/n),cy+r*math.sin(2*math.pi*(i+.5)/n)) for i in range(n)]
    top=(cx,cy,11)
    for (p,q),(u,v) in zip(c,c[1:]+c[:1]):
        # seen from outside, the next corner (counterclockwise in plan) lies to the right
        m.face(7,(p,q,0),(p,q,9.4),(u,v,9.4),(u,v,0)); m.face(8,(p,q,9.4),top,(u,v,9.4))
    return m
def hens():
    m=M(); X,Y=4,26
    m.prism(11,[(X,.8),(X,2.7),(X+2,4),(X+4,2.7),(X+4,.8)],Y,Y+3)
    for x in(X+.2,X+3.8): m.face(12,(x,Y+.2,0),(x,Y+.2,.75))
    y=Y-.1
    m.front(13,X+.5,X+1.6,.8,2.3,y); m.front(14,X+2.3,X+3.5,1.5,2.3,y)
    m.face(14,(X+2.9,y-.1,1.5),(X+2.9,y-.1,2.3))
    m.face(15,(X+.5,Y-2.5,0),(X+.5,y-.1,.75),(X+1.6,y-.1,.75),(X+1.6,Y-2.5,0))
    for t in(.25,.5,.75):
        yy=Y-2.5+t*2.3; z=.75*t+.05; m.face(16,(X+.5,yy,z),(X+1.6,yy,z))
    return m
if __name__=='__main__':
    d=pathlib.Path(sys.argv[1]); b,h=barn(),hens()
    write(d/'BARN.PER',[(-14,-9,9),(8,15,4),(8,15,4)],b.p,b.f)
    write(d/'HENS.PER',[(0,0,2),(8,20,3),(8,20,3)],h.p,h.f)
    print(len(b.p),len(b.f),len(h.p),len(h.f))
