#!/usr/bin/env python3
"""proj.py DRAWING.GVF PICTURE.png [WINDOW] - works out from the file alone where its lines are on the screen, and says how much of the program's own picture (640x480) that explains.
With -o OUT.png it also saves its own picture"""
import sys,math,struct
from gvf import read,header
def turn(P,rot):
    a,b,c=[math.radians(t) for t in rot]; ca,sa,cb,sb,cc,sc=math.cos(a),math.sin(a),math.cos(b),math.sin(b),math.cos(c),math.sin(c); O=[]
    for x,y,z in P:
        y,z=y*ca-z*sa,y*sa+z*ca        # about x, anticlockwise
        x,z=x*cb+z*sb,z*cb-x*sb        # about y, anticlockwise
        x,y=x*cc+y*sc,y*cc-x*sc        # about z, CLOCKWISE
        O.append((x,y,z))
    return O
def flat(P,w):
    if w['proj']==2:
        vx,vy,d=w['view']; P=[(vx+(x-vx)*d/(d-z),vy+(y-vy)*d/(d-z),z) for x,y,z in P if z<d]
    l,b,r,t=w['edge']; x0,y0,x1,y1=w['clip']
    return [(x0+(x-l)/(r-l)*(x1-x0),y1-(y-b)/(t-b)*(y1-y0)) for x,y,z in P]
def segs(b,i=0,layers=None):
    w=header(b)['windows'][i]; out=[]
    for k,F,R in read(b):
        if k in(30,31,32) and (layers is None or F['layer'] in layers):
            for r in R:
                q=flat(turn(r[2],w['rot']),w); out+=[(q[j],q[j+1],F['col']) for j in range(len(q)-1)]
    return w,out
if __name__=='__main__':
    import numpy as np
    from PIL import Image,ImageDraw
    a=sys.argv[1:]; o=a.pop(a.index('-o')+1) if '-o' in a else None; a=[x for x in a if x!='-o']; b=open(a[0],'rb').read(); w,S=segs(b,int(a[2]) if len(a)>2 else 0); im=np.asarray(Image.open(a[1]).convert('RGB')).astype(int).max(2)>100
    x0,y0,x1,y1=w['clip']; mine=Image.new('L',(640,480)); d=ImageDraw.Draw(mine)
    for p,q,c in S: d.line([p,q],fill=255)
    if o: mine.save(o)
    m=np.asarray(mine)>0; near=np.zeros_like(m)
    for dy in(-1,0,1):
        for dx in(-1,0,1): near|=np.roll(np.roll(m,dy,0),dx,1)
    R=im.copy(); R[:y0+2]=0; R[y1-1:]=0; R[:,:x0+2]=0; R[:,x1-1:]=0; m[:y0+2]=0; m[y1-1:]=0; m[:,:x0+2]=0; m[:,x1-1:]=0
    nr=np.zeros_like(m)
    for dy in(-1,0,1):
        for dx in(-1,0,1): nr|=np.roll(np.roll(R,dy,0),dx,1)
    print(f'{a[0]}: {(R&near).sum()} of {R.sum()} lit dots explained; {(m&nr).sum()} of {m.sum()} of ours are lit')
