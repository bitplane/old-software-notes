#!/usr/bin/env python3
"""jx2png.py IN.prn OUT.png - draws an Epson JX-80 colour print file (8 pins, ESC K, 60 by 72 dots an inch, ESC r = ribbon colour) as a picture"""
import sys,collections
from PIL import Image
d=open(sys.argv[1],'rb').read(); seen=collections.Counter(); K=[(0,0,0),(255,0,255),(0,255,255),(143,0,255),(255,255,0),(255,0,0),(0,160,0)]
im=Image.new('RGB',(1000,1000),'white'); px=im.load(); i=x=0; y=0.; feed=36; c=0; W=H=0
while i<len(d):
    b=d[i]
    if b==27:
        k=chr(d[i+1])
        if k in '@#': i+=2; seen[k]+=1
        elif k in 'U3r':
            seen[k+' %d'%d[i+2]]+=1; feed=d[i+2] if k=='3' else feed; c=d[i+2]-48 if k=='r' else c; i+=3
        elif k=='K':
            n=d[i+2]|d[i+3]<<8; i+=4; seen['K']+=1
            for q in range(n):
                v=d[i+q]
                for r in range(8):
                    if v>>(7-r)&1:
                        p=(x,round(y/3)+r)
                        if p[0]<1000 and p[1]<1000: px[p]=tuple(min(a,e) for a,e in zip(px[p],K[c%7])); W=max(W,p[0]); H=max(H,p[1])
                x+=1
            i+=n
        else: seen['?'+k+repr(d[i+2:i+6])]+=1; i+=2
    elif b==13: x=0; i+=1
    elif b==10: y+=feed; x=0; i+=1; seen['LF']+=1
    else: seen['byte %d'%b]+=1; i+=1
print(dict(seen),'inked to',W,H); im.crop((0,0,W+10,H+10)).save(sys.argv[2],optimize=True)
