#!/usr/bin/env python3
"""compare.py DRAWING SCREEN.png [...] - draws what pcdogs.py read at the scale of the program's 640x480 screen and compares the two.
Prints how many of the reader's points are lit on the screen, and how many of the screen's points the reader has too, within 1 dot. Letters count as their box, since the program shows small ones as a bow tie."""
import math,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode=True
import pcdogs as P
import numpy as np
from PIL import Image,ImageDraw
def grow(a):
    b=a.copy()
    for dy in(-1,0,1):
        for dx in(-1,0,1): b|=np.roll(np.roll(a,dy,0),dx,1)
    return b
a=sys.argv[1:]; worst=1
for f,s in zip(a[::2],a[1::2]):
    d=P.Drawing(P.words(f)); L,T=P.strokes(d); S=np.asarray(Image.open(s).convert('L').resize((640,480),0))>25
    X0,Y0=51,447; k=min(588/d.paper[0],416/d.paper[1]); q=lambda p:(X0+p[0]*k,Y0-p[1]*k)
    m=Image.new('L',(640,480)); g=ImageDraw.Draw(m); dash=m.copy(); gd=ImageDraw.Draw(dash); t=m.copy(); gt=ImageDraw.Draw(t)
    for pen,pts,style in L: (gd if style else g).line([q(p) for p in pts],fill=255)
    for v,w in d.views.items():        # construction points are single dots, and aren't plotted
        for it in w.items:
            if it.kind=='point' and not it.dead and v!=40: g.point(q(it.xy),fill=255)
    for pen,(x,y),h,ang,txt,it,un in T:
        w=h*6/7*len(txt); c,n=math.cos(math.radians(ang)),math.sin(math.radians(ang)); gt.polygon([q((x+u*c-v*n,y+u*n+v*c)) for u,v in((-1,-1),(w+1,-1),(w+1,h+1),(-1,h+1))],fill=255)
        if un: gt.line([q((x-v*n-0*c,y+v*c)) for v in(-h*.6,-h*.6)],fill=255)
    R=np.asarray(m)>0; D=np.asarray(dash)>0; B=np.asarray(t)>0; S=S.copy(); keep=np.zeros_like(S); keep[33:446,54:638]=1
    # the mark at 0,0 belongs to the screen
    keep[438:447,51:60]=0; lit=S&keep; mine=R&keep&~grow(B); have=(grow(S)&mine).sum()/mine.sum() if mine.any() else 1; back=(lit&grow(grow(R|D|B))).sum()/lit.sum() if lit.any() else 1; worst=min(worst,have,back)
    print(f"{os.path.basename(f):10} reader's points on the screen {have:7.1%}   screen's points in the reader {back:7.1%}")
print(f'worst {worst:.1%}')
