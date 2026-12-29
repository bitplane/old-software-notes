# Draws an HP-GL file from Power CADD (PA PU PD AA CI SI LB) to a PNG: render_plt.py IN.PLT OUT.png
import sys, re, math
from PIL import Image, ImageDraw
s=open(sys.argv[1],encoding='latin1').read()
segs=[]; texts=[]; pos=(0,0); down=False; ch=254
for m in re.finditer(r'LB([^\x03]*)\x03|([A-Z]{2})([^A-Z;]*);?',s):
    if m[1] is not None: texts.append((pos,m[1],ch)); continue
    op=m[2]; n=[float(v) for v in re.findall(r'-?\d+(?:\.\d+)?',m[3])]
    if op in ('PU','PD'): down=op=='PD'
    if op in ('PU','PD','PA'):
        for i in range(0,len(n)-1,2):
            q=(n[i],n[i+1])
            if down: segs.append((pos,q))
            pos=q
    elif op=='SI' and n: ch=n[1]*400
    elif op=='CI':
        c=[(pos[0]+n[0]*math.cos(k/60*math.pi),pos[1]+n[0]*math.sin(k/60*math.pi)) for k in range(121)]
        segs+=list(zip(c,c[1:]))
    elif op=='AA':
        cx,cy,a=n[:3]; r=math.hypot(pos[0]-cx,pos[1]-cy); t=math.atan2(pos[1]-cy,pos[0]-cx)
        for k in range(1,121):
            u=t+math.radians(a)*k/120; q=(cx+r*math.cos(u),cy+r*math.sin(u))
            if down: segs.append((pos,q))
            pos=q
xs=[p[0] for g in segs for p in g]; ys=[p[1] for g in segs for p in g]
k=1500/max(max(xs)-min(xs),max(ys)-min(ys))
W,H=int((max(xs)-min(xs))*k)+440,int((max(ys)-min(ys))*k)+40
im=Image.new('L',(W,H),255); d=ImageDraw.Draw(im)
for a,b in segs: d.line([(220+(p[0]-min(xs))*k, H-20-(p[1]-min(ys))*k) for p in (a,b)],fill=0,width=2)
from PIL import ImageFont
for p,t,h in texts:
    d.text((220+(p[0]-min(xs))*k, H-20-(p[1]-min(ys))*k), t, fill=0, anchor='ls', font=ImageFont.truetype('DejaVuSansMono.ttf',int(h*k*1.35)))
im.save(sys.argv[2]); print(len(segs),'segments',W,H, 'size in inches', (max(xs)-min(xs))/1016, (max(ys)-min(ys))/1016)
