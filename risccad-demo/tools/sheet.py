#!/usr/bin/env python3
# sheet.py OUT SCALE NAME... - labelled sheet of shots, two across
import sys,os
from PIL import Image,ImageDraw
D=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'shots')
out,s,*n=sys.argv[1:]; s=float(s); ims=[Image.open(f'{D}/{i}.png').convert('RGB') for i in n]
w=int(1003*s); h=int(700*s); c=Image.new('RGB',(w*2+6,(h+16)*((len(n)+1)//2)),'red'); d=ImageDraw.Draw(c)
for i,(im,nm) in enumerate(zip(ims,n)):
    x=(i%2)*(w+6); y=(i//2)*(h+16); d.text((x+4,y+2),nm,fill='white'); c.paste(im.crop((0,20,1003,720)).resize((w,h),Image.LANCZOS),(x,y+16))
c.save(f'{D}/{out}.png')
