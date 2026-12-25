#!/usr/bin/env python3
"""dump.py FILE - lists an Easy Draft drawing or object: its head, then each item with the place it reaches, in the drawing's unit; x right, y down from the top left of the screen that it was drawn on"""
import sys,math
def read(path):
    L=[l.rstrip('\r') for l in open(path,newline='',encoding='cp437').read().split('\n')]
    if L[-1]=='' : L.pop()
    if L[0].strip() in('FT.','IN.'): head=dict(unit=L[0].strip(),across=None,objects=[]); i=1
    else:
        n=int(L[2]); head=dict(across=float(L[0]),unit=L[1],objects=[]); i=3
        for k in range(n): head['objects'].append(tuple(float(v) for v in L[i:i+4])+(L[i+4],)); i+=5
    v=[float(q) for q in L[i:]]; assert len(v)%4==0,len(v); return head,[tuple(v[k:k+4]) for k in range(0,len(v),4)]
def encode(dx,dy):
    """the program's own angle and length for a step dx right, dy down"""
    X,Y=abs(dx),abs(dy); l,s=max(X,Y),min(X,Y)
    if not l: return 0,0
    t=s/l; a=t*(45+14*min(t,1-t)); L=l+s*s/(2.5*l)
    if Y>=X: a=a if dy<0 else 180-a          # from straight up or down
    else: a=90-a if dy<0 else 90+a
    if dx<0: a=360-a
    return a,L
def decode(a,L):
    """the true step dx right, dy down for a stored angle and length"""
    a%=360; q=int(a//45); r=a-45*q if q%2==0 else 45*(q+1)-a       # r: 0 to 45, away from the nearest axis
    t=(-45+math.sqrt(45*45+56*r))/28 if r<=26 else (59-math.sqrt(59*59-56*r))/28
    l=L/(1+t*t/2.5); s=l*t; ax=((q+1)//2)%4      # 0 up 1 right 2 down 3 left
    side=1 if q%2==0 else -1                     # clockwise or not of that axis
    ux,uy=[(0,-1),(1,0),(0,1),(-1,0)][ax]; return l*ux-side*s*uy, l*uy+side*s*ux
if __name__=='__main__':
    for p in sys.argv[1:]:
        h,I=read(p); print(p.split('/')[-1],h); x=y=0
        for a,l,c,t in I:
            if t!=7: dx,dy=decode(a,l); x+=dx; y+=dy
            print(f'{a:10.4f} {l:10.5f} {c:3g} {t:3g}   -> {x:9.4f} {y:9.4f}  dots {x*16:8.2f} {y*16:8.2f}')
