# render.py IN.PLF OUT.png - our own drawing of a plot file (HPGL or DM/PL), a second opinion beside the program's screen
import re,sys
from PIL import Image,ImageDraw
def hpgl(t):
    seg=[];txt=[];pos=(0,0);down=False;pen=1
    for m in re.finditer(r'LB([^\x03]*)\x03|(PU|PD|PA|SP|SM)([-\d.,]*)(\S?)',t):
        if m[1] is not None: txt.append((pos,m[1],pen)); continue
        c=m[2]; a=[float(x) for x in m[3].split(',') if x]
        if c=='SP' and a: pen=int(a[0])
        if c=='PU': down=False
        if c=='PD': down=True
        if c=='SM' and (m[3] or m[4]=='+'): pass
        for i in range(0,len(a)-1,2):
            if c in('PA','PU','PD'):
                q=(a[i],a[i+1])
                if down: seg.append((pos,q,pen))
                pos=q
    return seg,txt
def dmpl(t):
    seg=[];txt=[];pos=(0,0);down=False;pen=1
    for m in re.finditer(r'S\(S\d+\)([^\x03]*)\x03|M\(S\d+\)\d|P(\d)|L\d+|([UD])|(-?\d+),(-?\d+)',t.split('ET03',1)[-1]):
        if m[1] is not None: txt.append((pos,m[1],pen))
        elif m[2]: pen=int(m[2])
        elif m[3]: down=m[3]=='D'
        elif m[4]:
            q=(int(m[4]),int(m[5]))
            if down: seg.append((pos,q,pen))
            pos=q
    return seg,txt
t=open(sys.argv[1],'rb').read().decode('cp437')
seg,txt=(dmpl if t.startswith(';:') else hpgl)(t)
P=[p for s in seg for p in s[:2]]+[p for p,_,_ in txt]
x0,y0=min(p[0] for p in P),min(p[1] for p in P); x1,y1=max(p[0] for p in P),max(p[1] for p in P)
S=0.085 if t.startswith(';:') else 0.085*1000/1016   # one scale for all: 85 dots to the inch of paper
W,H=int((x1-x0)*S)+80,int((y1-y0)*S)+40
C={1:(0,0,0),2:(0,140,0),3:(0,120,160),4:(200,0,0),5:(180,0,180),6:(140,90,0),7:(90,90,90),8:(0,0,200)}
im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im); xy=lambda p:(20+(p[0]-x0)*S,H-20-(p[1]-y0)*S)
for a,b,pen in seg: d.line([xy(a),xy(b)],fill=C.get(pen,(0,0,0)))
for p,s,pen in txt:
    x,y=xy(p); d.text((x,y-11),s,fill=C.get(pen,(0,0,0)))
for m in re.finditer(r'PA(-?\d+),(-?\d+);',t):
    x,y=xy((int(m[1]),int(m[2]))); d.line([(x-3,y),(x+3,y)],fill='black'); d.line([(x,y-3),(x,y+3)],fill='black')
im.quantize(16,dither=Image.Dither.NONE).save(sys.argv[2])
