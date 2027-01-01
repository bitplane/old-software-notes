import sys,os,hashlib
from PIL import Image, ImageDraw, ImageOps
W=os.path.expanduser('~/work/jil2d'); b=sys.argv[1]
names=open(f'{W}/out/names.txt').read().split()
os.makedirs(f'{W}/pics',exist_ok=True); tiles=[]
def load(p):
    d=open(p,'rb').read(); assert len(d)==32034,(p,len(d))
    return ImageOps.invert(Image.frombytes('1',(640,400),d[34:]).convert('L')).convert('1')
for i,n in enumerate(names):
    p=f'{W}/view/D{i:02d}.MON'
    if not os.path.exists(p): print('no picture',n); continue
    im=load(p); im.save(f'{W}/pics/{n}.png',optimize=True)
    q=f'{W}/view/F{i:02d}.MON'
    if not os.path.exists(q): print('no fig picture',n)
    else:
        a=im.crop((0,19,545,350)); c=load(q).crop((0,19,545,350))
        if a.tobytes()!=c.tobytes(): print('FIG differs',n)
    t=im.crop((0,19,545,400)).convert('L').resize((360,252))
    ImageDraw.Draw(t).rectangle((0,0,359,251),outline=128)
    ImageDraw.Draw(t).text((260,4),n,fill=0)
    tiles.append(t)
    os.rename(p,f'{W}/out/{n}.D.mon'); 
    if os.path.exists(q): os.rename(q,f'{W}/out/{n}.F.mon')
S=Image.new('L',(1440,252*((len(tiles)+3)//4) or 252),255)
for k,t in enumerate(tiles): S.paste(t,((k%4)*360,(k//4)*252))
S.save(f'{W}/out/sheet_{b}.png')
