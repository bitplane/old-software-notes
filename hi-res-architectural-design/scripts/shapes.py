import sys
from PIL import Image, ImageDraw
sys.path.insert(0,sys.argv[1]); import hgr2png
def load(p):
    d=open(p,'rb').read(); out={}
    for n in range(1,min(d[0],77 if d[0]>77 else d[0])+1):
        o=d[2*n]+256*d[2*n+1]; x=y=0; pts=[]
        while o<len(d) and d[o]:
            b=d[o]; o+=1; A,B,C=b&7,(b>>3)&7,b>>6
            vs=[A]
            if B or C: vs.append(B)
            if C: vs.append(C)
            for v in vs:
                if v&4: pts.append((x,y))
                dx,dy=((0,-1),(1,0),(0,1),(-1,0))[v&3]; x+=dx; y+=dy
        out[n]=pts
    return out
def sheet(sh,out,cols=13):
    s=Image.new('RGB',(cols*90,((len(sh)+cols-1)//cols)*90),(0,0,0)); d=ImageDraw.Draw(s)
    for i,(n,p) in enumerate(sorted(sh.items())):
        cx,cy=(i%cols)*90,(i//cols)*90; d.text((cx+2,cy+2),str(n),fill=(255,255,0))
        if not p: continue
        xs=[a for a,b in p]; ys=[b for a,b in p]
        k=max(1,min(3,70//max(1,max(max(xs)-min(xs),max(ys)-min(ys))+1)))
        for x,y in p:
            X,Y=cx+10+(x-min(xs))*k,cy+14+(y-min(ys))*k; d.rectangle((X,Y,X+k-1,Y+k-1),fill=(255,255,255))
        X,Y=cx+10-min(xs)*k,cy+14-min(ys)*k; d.ellipse((X-2,Y-2,X+2,Y+2),outline=(255,0,0))
    s.save(out)
W=sys.argv[2]
for nm in ('ARCH','ALPHNUM'):
    sh=load(f'{W}/lst/{nm}'); sheet(sh,f'{W}/{nm}.png')
    print(nm,len(sh),'; '.join('%d:%dx%d@%d,%d'%(n,max(a for a,b in p)-min(a for a,b in p)+1,max(b for a,b in p)-min(b for a,b in p)+1,min(a for a,b in p),min(b for a,b in p)) if p else '%d:empty'%n for n,p in sorted(sh.items())))
im=Image.new('RGB',(1140,790),(255,0,0))
for i,f in enumerate(('HOUSE','HOUSE2','DECK HOUSE','OO')):
    im.paste(hgr2png.image(open(f'{W}/lst/{f}','rb').read()).resize((560,384),Image.NEAREST),((i%2)*570,(i//2)*394))
im.save(f'{W}/samples.png')
