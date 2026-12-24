#!/usr/bin/env python3
"""prn2png.py IN.prn OUT.png [SCALE] - draws a 24-pin Epson print file (ESC * 39, 180 dots an inch) as a picture. -i lists the commands instead"""
import sys,collections
from PIL import Image
d=open(sys.argv[1],'rb').read(); im=Image.new('L',(1500+1500,1500+1500),255); px=im.load(); i=0; x=y=0; feed=24; seen=collections.Counter(); W=H=0
while i<len(d):
    b=d[i]
    if b==27:
        c=chr(d[i+1])
        if c=='@': i+=2
        elif c in 'Us': seen[c+str(d[i+2])]+=1; i+=3
        elif c=='3': feed=d[i+2]; seen['3 '+str(feed)]+=1; i+=3
        elif c=='J': y+=d[i+2]; seen['J '+str(d[i+2])]+=1; i+=3
        elif c=='*':
            m=d[i+2]; n=d[i+3]|d[i+4]<<8; i+=5; k=3 if m>=32 else 1; seen[f'* {m}']+=1
            for q in range(n):
                v=int.from_bytes(d[i+q*k:i+q*k+k],'big')
                if v:
                    for r in range(8*k):
                        if v>>(8*k-1-r)&1 and x<3000 and y+r<3000: px[x,y+r]=0; W=max(W,x); H=max(H,y+r)
                x+=1
            i+=n*k
        else: seen['?'+c+repr(d[i+2:i+5])]+=1; i+=2
    elif b==13: x=0; i+=1
    elif b==10: y+=feed*(1 if feed!=24 or True else 1); x=0; i+=1; seen['LF']+=1
    else: seen['byte %d'%b]+=1; i+=1
print(sys.argv[1].split('/')[-1],dict(seen),'inked to',W,H)
if len(sys.argv)>2:
    s=float(sys.argv[3]) if len(sys.argv)>3 else 1; im=im.crop((0,0,W+20,H+20)); im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS).save(sys.argv[2]) if s!=1 else im.convert('1').save(sys.argv[2],optimize=True)
