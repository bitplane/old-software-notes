# render Epson FX graphics (ESC K/L/Y/Z/*) to PNG
import sys
from PIL import Image
d=open(sys.argv[1],'rb').read();i=0;x=0;y=0;pts=[];ls=24;esc={}
while i<len(d):
    c=d[i]
    if c==27:
        k=chr(d[i+1]);esc[k]=esc.get(k,0)+1
        if k in 'KLYZ':
            n=d[i+2]+256*d[i+3];col=d[i+4:i+4+n];i+=4+n
        elif k=='*':
            n=d[i+3]+256*d[i+4];col=d[i+5:i+5+n];i+=5+n
        elif k=='J': y+=d[i+2];i+=3;continue
        elif k in '3A': ls=d[i+2]*(1 if k=='3' else 3);i+=3;continue
        elif k=='@': i+=2;continue
        else: i+=3 if k in 'UlQxkrtSWp-' else 2;continue
        for b in col:
            for j in range(8):
                if b&(128>>j): pts.append((x,y+3*j))
            x+=1
        continue
    if c==10: y+=ls
    elif c==13: x=0
    elif c==12: y+=200
    i+=1
W=max(p[0] for p in pts)+1;H=max(p[1] for p in pts)+3
im=Image.new('1',(W,H),1)
for a,b in pts:
    for k in range(2): im.putpixel((a,b+k),0)
im.save(sys.argv[2]);print(esc,W,H)
