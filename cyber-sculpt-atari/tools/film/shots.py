#!/usr/bin/env python3
"""shots.py FILM.avi OUT.png FRAME[,X,Y,W,H] ...   stills of the recording side by side on a sheet"""
import sys
from PIL import Image,ImageDraw
from avi import Avi
a,o,*r=sys.argv[1:]; ims=[]; v=Avi(a)
for q in r:
    n,*c=[int(float(z)) for z in q.split(',')]
    i=v[n].convert('RGB')
    if c: i=i.crop((c[0],c[1],c[0]+c[2],c[1]+c[3]))
    ImageDraw.Draw(i).text((2,i.height-12),str(n),fill=(255,0,0)); ims.append(i)
k=2 if len(ims)<5 else 3 if len(ims)<13 else 4
w=max(i.width for i in ims); h=max(i.height for i in ims); s=Image.new('RGB',(k*(w+4),((len(ims)+k-1)//k)*(h+4)),(200,60,60))
for j,i in enumerate(ims): s.paste(i,((j%k)*(w+4),(j//k)*(h+4)))
s.save(o)
