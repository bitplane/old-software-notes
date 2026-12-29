#!/usr/bin/env python3
"""sheet.py OUT IMG... : images side by side, half size, 3 per row, names printed by order"""
import sys
from PIL import Image
ims=[Image.open(p).convert('RGB') for p in sys.argv[2:]]
w,h=ims[0].width//2,ims[0].height//2
s=Image.new('RGB',(w*min(3,len(ims)),h*((len(ims)+2)//3)),(255,0,0))
for i,im in enumerate(ims): s.paste(im.resize((w-4,h-4)),(i%3*w,i//3*h))
s.save(sys.argv[1])
