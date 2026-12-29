#!/usr/bin/env python3
"""sheet.py OUT.png NAME... - puts run/shots/NAME.png pictures on one sheet, two across."""
import os,sys
from PIL import Image,ImageDraw
D=os.environ.get('ATHENA_WORK',os.path.expanduser('~/tmp/oc-learn-athena-ii'))+'/run/shots'
ims=[(n,Image.open(f'{D}/{n}.png').convert('L')) for n in sys.argv[2:]]
w,h=640,416
o=Image.new('L',(w*min(2,len(ims)),h*((len(ims)+1)//2)),128); dr=ImageDraw.Draw(o)
for i,(n,m) in enumerate(ims):
    x,y=(i%2)*w,(i//2)*h; o.paste(m,(x,y)); dr.text((x+4,y+402),n,fill=0)
o.save(sys.argv[1])
