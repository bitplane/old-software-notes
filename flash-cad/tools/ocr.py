import os
from PIL import Image
import glob,collections,pickle,sys, os
W=os.environ['W']+'/man/'
files=sorted(glob.glob(W+'p*.png'))
pages=[]
cnt=collections.Counter(); 
def load(fn):
    im=Image.open(fn).convert('RGB')
    if im.size!=(640,350): im=im.crop((192,184,832,534))
    return im
def cells(fn):
    im=load(fn); px=im.load(); out=[]
    for r in range(16):
        line=[]
        for k in range(74):
            x0=24+8*k; y0=70+14*r; bits=[]; col=None
            for y in range(14):
                v=0
                for x in range(8):
                    p=px[x0+x,y0+y]
                    if sum(p)>150: v|=1<<(7-x); col=p
                bits.append(v)
            line.append((tuple(bits),col))
        out.append(line)
    return out
allp=[]
for f in [W+'h1.png',W+'h2.png',W+'h3.png']+files:
    c=cells(f); allp.append((f,c))
    for l in c:
        for g,_ in l: cnt[g]+=1
pickle.dump((allp,cnt),open(W+'cells.pkl','wb'))
print(len(cnt), sum(1 for g in cnt if cnt[g]>3))
gl=[g for g,n in cnt.most_common() if any(g)]
pickle.dump(gl,open(W+'glyphs.pkl','wb'))
S=4; per=20
img=Image.new('L',(per*48,((len(gl[:120])+per-1)//per)*76),0)
from PIL import ImageDraw
d=ImageDraw.Draw(img)
for i,g in enumerate(gl[:120]):
    X=(i%per)*48; Y=(i//per)*76
    for y in range(14):
        for x in range(8):
            if g[y]>>(7-x)&1: d.rectangle([X+8+x*S,Y+4+y*S,X+8+x*S+S-1,Y+4+y*S+S-1],fill=255)
    d.text((X+14,Y+63),str(i),fill=180); d.rectangle([X,Y,X+47,Y+75],outline=80)
img.save(W+'glyphs.png')
