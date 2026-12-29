import sys
from PIL import Image
d=open(sys.argv[1],'rb').read()[2:]
im=Image.new('L',(320,200),255)
for i in range(8000):
    cy,cx,l=(i//8)//40,(i//8)%40,i%8
    for b in range(8):
        if i<len(d) and d[i]&(128>>b): im.putpixel((cx*8+b,cy*8+l),0)
im.resize((960,600),0).save(sys.argv[2])
