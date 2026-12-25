#!/usr/bin/env python3
"""pfl.py FILE.PFL OUT.png - draws a PrintCADD 3-D print file: an 86-byte copy of the printer driver, then what goes to the printer"""
import sys,struct
from PIL import Image
b=open(sys.argv[1],'rb').read(); pins,cols,xd,yd=struct.unpack_from('<4H',b,78); print('driver',b[:8],'pins',pins,'columns',cols,'dots per inch',xd,yd)
n=pins//8; head=8 if n==3 else 6; o=95; L=[]
while o+head+cols*n<=len(b):
    if b[o:o+3] not in(b'\r\n\x1b',b'\x0c\n\x1b'): break      # the page's last row starts with a form feed
    L.append(b[o+head:o+head+cols*n]); o+=head+cols*n
im=Image.new('1',(cols,len(L)*pins),1); p=im.load()
for r,l in enumerate(L):
    for c in range(cols):
        for k in range(n):
            v=l[c*n+k]
            for i in range(8):
                if v&(128>>i): p[c,r*pins+k*8+i]=0
print(len(L),'rows, left over',len(b)-o,im.size); im.resize((cols,round(im.size[1]*xd/yd))).save(sys.argv[2])
