#!/usr/bin/env python3
"""hpgl.py PLOT.HPG PICTURE.png - draws a plot file of PrintCADD 3-D, 1000 steps to the inch, at 80 dots an inch. Pens 1 to 8 are its colours"""
import sys,re
from PIL import Image,ImageDraw
t=open(sys.argv[1],encoding='latin1').read(); S=.08; C={1:(0,0,0),2:(0,0,170),3:(0,120,0),4:(0,130,130),5:(170,0,0),6:(170,0,170),7:(130,80,0),8:(90,90,90)}; pos=None; L=[]; pen=1; odd=set()
for c in t.split(';'):
    c=c.strip(); k=c[:2]
    if k=='SP': pen=int(c[2:] or 1)
    elif k in('PA','PU','PD'):
        v=[float(x) for x in re.findall(r'-?[\d.]+',c[2:])]
        for x,y in zip(v[::2],v[1::2]):
            if k!='PU' and pos: L.append((pos,(x,y),pen))
            pos=(x,y)
    elif k: odd.add(k)
xs=[p[0] for a,b,_ in L for p in(a,b)] or [0]; ys=[p[1] for a,b,_ in L for p in(a,b)] or [0]; x0,y1=min(xs)-250,max(ys)+250
im=Image.new('RGB',(int((max(xs)+250-x0)*S)+1,int((y1-min(ys)+250)*S)+1),'white'); d=ImageDraw.Draw(im)
for a,b,p in L: d.line([((q[0]-x0)*S,(y1-q[1])*S) for q in(a,b)],fill=C.get(p,(0,0,0)))
im.save(sys.argv[2],optimize=True); print(sys.argv[1],len(L),'lines',im.size,'other codes',sorted(odd))
