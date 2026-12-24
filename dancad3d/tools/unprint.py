#!/usr/bin/env python3
"""unprint.py IN OUT.png - turns DANCAD3D's LaserJet (ESC*b..W rows) or 9-pin printer file (ESC Z graphics, ESC 3 and line feeds) into a picture"""
import sys,re
from PIL import Image, ImageOps
b=open(sys.argv[1],'rb').read()
if b'\x1b*b' in b:
    rows=[]; i=0
    for m in re.finditer(rb'\x1b\*b(\d+)W',b):
        if m.start()<i: continue
        n=int(m[1]); rows.append(b[m.end():m.end()+n]); i=m.end()+n
    w=max(map(len,rows)); im=Image.frombytes('1',(w*8,len(rows)),b''.join(r.ljust(w,b'\0') for r in rows))
else:
    dots=[]; y=0; sp=36; i=0
    while i<len(b):
        c=b[i]
        if c==27:
            k=b[i+1:i+2]
            if k in b'KLYZ': 
                n=b[i+2]+256*b[i+3]
                for j,v in enumerate(b[i+4:i+4+n]):
                    if v: dots+=[(j,y+3*p) for p in range(8) if v>>(7-p)&1]
                i+=4+n; continue
            if k in b'J3AU@2x': 
                if k==b'J': y+=b[i+2]
                if k==b'3': sp=b[i+2]
                i+=2 if k in b'@2' else 3; continue
            print('other',b[i:i+4].hex()); i+=2; continue
        if c==10: y+=sp
        i+=1
    im=Image.new('1',(max(d[0] for d in dots)+20,max(d[1] for d in dots)+20))
    for d in dots: im.putpixel(d,1)
print(im.size); im=ImageOps.invert(im.convert('L')); im.thumbnail((900,1100)); im.save(sys.argv[2])
