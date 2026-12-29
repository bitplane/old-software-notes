# render a Commodore 1525/MPS-801 graphics capture: 08 = graphics mode, byte>=0x80 = 7 dots, bit 0 on top
import sys
from PIL import Image
d=open(sys.argv[1],'rb').read()
rows=[[]]; other={}
for b in d:
    if b&0x80: rows[-1].append(b&0x7f)
    elif b in (10,13): rows.append([])
    else: other[b]=other.get(b,0)+1
w=max(map(len,rows)); im=Image.new('L',(w,7*len(rows)),255)
for r,row in enumerate(rows):
    for x,v in enumerate(row):
        for i in range(7):
            if v>>i&1: im.putpixel((x,r*7+i),0)
im.save(sys.argv[2]); print('rows',len(rows),'width',w,'size',im.size,'ink box',Image.eval(im,lambda p:255-p).getbbox(),'other bytes',other)
