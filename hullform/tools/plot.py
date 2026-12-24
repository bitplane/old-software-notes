"""plot.py IN.PLT OUT.png - draws the program's plotter file as a pen on white paper, 4x smoothed. The file: SR letter size, SP pen, PU and PD with positions, LB text"""
import re,sys
from PIL import Image,ImageDraw
t=open(sys.argv[1],encoding='latin1').read(); P=[]; at=None; seen={}
for c in re.split(r';',t):
    c=c.strip()
    m=re.match(r'(PU|PD)\s+(-?[\d.]+)[ ,]+(-?[\d.]+)$',c)
    if m:
        q=(float(m[2]),float(m[3]))
        if m[1]=='PD' and at: P.append((at,q))
        at=q
    else: seen[c[:12]]=seen.get(c[:12],0)+1
print('other commands',seen,'strokes',len(P)); X=[p[0] for l in P for p in l]; Y=[p[1] for l in P for p in l]; print(min(X),max(X),min(Y),max(Y))
W,H=1280*2,960*2; k=min((W-240)/(max(X)-min(X)),(H-240)/(max(Y)-min(Y))); ox=(W-k*(max(X)+min(X)))/2; oy=(H+k*(max(Y)+min(Y)))/2
im=Image.new('RGB',(W,H),(250,249,244)); d=ImageDraw.Draw(im)
for a,b in P: d.line([(ox+k*a[0],oy-k*a[1]),(ox+k*b[0],oy-k*b[1])],fill=(25,30,60),width=4)
im.resize((1280,960),1).save(sys.argv[2])
