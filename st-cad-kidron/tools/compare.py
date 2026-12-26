#!/usr/bin/env python3
"""compare.py CAD PICTURE [-r] [-m] - compares our picture of a drawing with a screen of the program. Every black dot of one must have a black dot of the other within 1 dot (2 with -m, a medium screen that was taken at double height). Leaves out the top line and the texts."""
import sys
sys.path.insert(0,__file__.rsplit('/',1)[0])
import st_cad_kidron as S
from PIL import Image,ImageDraw,ImageFilter
a=[q for q in sys.argv[1:] if q[0]!='-']; red='-r' in sys.argv; med='-m' in sys.argv
R=S.read(open(a[0],'rb').read()); scr=Image.open(a[1]).convert('L').point(lambda v:0 if v<128 else 255)
if med:
    # the medium screen: twice as high as its dots, and circles get half the radius upwards
    own=Image.new('L',(640,400),255); d=ImageDraw.Draw(own)
    for k,x,y,t,u,v,last in R:
        if not k: continue
        if k in 'LK': d.line((x,2*y,u,2*v),0)
        elif k in 'CO':
            if red: u,v=abs(u-x),abs(v-y)
            if k=='C': v=u/2
            d.ellipse((x-u,2*y-2*v,x+u,2*y+2*v),None,0)
else: own=S.draw([r for r in R if r[0]!='X'],red)
for im in (own,scr):
    d=ImageDraw.Draw(im); d.rectangle((0,0,640,17),255)
    for k,x,y,t,*_ in R:
        if k=='X': y*=2 if med else 1; d.rectangle((x-1,y-16,x+8*len(t)+1,y+3),255)
n=5 if med else 3; miss=[]
for p,q in((own,scr),(scr,own)):
    fat=q.filter(ImageFilter.MinFilter(n)); P,F=p.load(),fat.load(); miss.append([(x,y) for y in range(400) for x in range(640) if P[x,y]==0 and F[x,y]==255])
print(a[0].split('/')[-1],a[1].split('/')[-1],'dots of ours not on the screen:',len(miss[0]),miss[0][:4],' dots of the screen not in ours:',len(miss[1]),miss[1][:4])
