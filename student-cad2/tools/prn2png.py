#!/usr/bin/env python3
"""prn2png.py PRINT PNG - draws a page that STudent-CAD2 printed for the Taxan KP-810.
80 strips of 8 needles, each printed twice (the second 1/216 inch lower); 1600 dots across at 240 to the inch."""
import sys
from PIL import Image
d=open(sys.argv[1],'rb').read()
if len(sys.argv)>3: k=len(d)//2; d=d[:k] if sys.argv[3]=='1' else d[k:]   # two pages in one file
i=0; y=0; hits=[]
while i<len(d):
    if d[i]==27 and d[i+1:i+2]==b'*':
        n=d[i+3]+256*d[i+4]; row=d[i+5:i+5+n]; i+=5+n; hits.append((y,row))
    elif d[i]==27 and d[i+1:i+2]==b'3': step=d[i+2]; i+=3
    elif d[i]==27: i+=2
    else:
        if d[i]==10: y+=step
        i+=1
im=Image.new('1',(1600,y+24),1); p=im.load()
for y,row in hits:
    for x,b in enumerate(row):
        for k in range(8):
            if b>>(7-k)&1:
                for q in range(2): 
                    if y+3*k+q<im.height: p[x,y+3*k+q]=0
im.convert('L').resize((667,round(im.height*100/216)),Image.LANCZOS).save(sys.argv[2])
print('%d strips, %.0f by %.0f mm'%(len(hits),1600/240*25.4,y/216*25.4))
