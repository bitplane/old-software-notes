import sys,os
from PIL import Image, ImageDraw
def bm(p):
    d=open(p,'rb').read()[2:8002]
    im=Image.new('1',(320,200),1); px=im.load()
    for i,b in enumerate(d):
        c=i//8; y=(c//40)*8+i%8; x=(c%40)*8
        for k in range(8):
            if b&(128>>k): px[x+k,y]=0
    return im
def sheet(files,out,cols=3,s=2):
    r=(len(files)+cols-1)//cols
    S=Image.new('L',(cols*(320*s+10),r*(200*s+22)),128); dr=ImageDraw.Draw(S)
    for n,f in enumerate(files):
        x=(n%cols)*(320*s+10); y=(n//cols)*(200*s+22)
        dr.text((x+2,y+2),os.path.basename(f),fill=0); S.paste(bm(f).convert('L').resize((320*s,200*s),0),(x,y+14))
    S.save(out)
sheet(sys.argv[2:],sys.argv[1])
