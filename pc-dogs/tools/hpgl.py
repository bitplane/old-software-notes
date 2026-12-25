"""hpgl.py FILE.hp [BASE.png] OUT.png - draws the plotter output (40 steps to the mm; paper 420 mm wide) over a picture of pcdogs.py"""
import sys,re,math
from PIL import Image,ImageDraw
b=open(sys.argv[1],'rb').read().decode('latin-1'); b=re.sub(r'\x1b\.[A-Z@][^:A-Z]*:?','',b); im=Image.open(sys.argv[2]).convert('RGB') if len(sys.argv)>3 else Image.new('RGB',(1201,850),'white')
s=1200/16800; H=int(297*1200/420); g=ImageDraw.Draw(im); x=y=0.; down=False; cnt={}
P=lambda x,y:(x*s,H-y*s)
for c in re.split(r';',b):
    c=c.strip(); m=re.match(r'([A-Z]{2})(.*)',c,re.S)
    if not m: continue
    op,a=m.groups(); cnt[op]=cnt.get(op,0)+1
    if op=='PD': down=True
    elif op=='PU': down=False
    elif op=='PA':
        n=[float(v) for v in a.split(',')if v]
        for X,Y in zip(n[::2],n[1::2]):
            if down: g.line((*P(x,y),*P(X,Y)),fill='red')
            x,y=X,Y
    elif op=='AA':
        cx,cy,sw=[float(v) for v in a.split(',')][:3]; r=math.hypot(x-cx,y-cy); t=math.atan2(y-cy,x-cx); n=max(2,int(abs(sw)/5))
        for i in range(1,n+1):
            X,Y=cx+r*math.cos(t+math.radians(sw*i/n)),cy+r*math.sin(t+math.radians(sw*i/n))
            if down: g.line((*P(x,y),*P(X,Y)),fill='red')
            x,y=X,Y
    elif op=='LB': pass
im.save(sys.argv[-1]); print(sys.argv[1],cnt)
