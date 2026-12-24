#!/usr/bin/env python3
"""heads.py FILE... - the numbers in front of each solid's matrix in a VariCAD drawing (own test files, version 34)"""
import struct,math,sys
def recs(b,o=0xe00):
    while o<len(b)-200:
        m=struct.unpack_from('<12d',b,o)
        if all(abs(x)<=1.0000001 for x in m[:9]) and all(abs(sum(m[3*i+j]**2 for j in range(3))-1)<1e-6 for i in range(3)) and all(math.isfinite(x) and abs(x)<1e4 for x in m[9:]): yield o; o+=72
        else: o+=1
for f in sys.argv[1:]:
    b=open(f,'rb').read(); print('==',f)
    for o in recs(b):
        h=struct.unpack_from('<32I',b,o-128)
        if h[0]<40 and 1<=h[1]<=9: print(hex(o),h[:6],{i:v for i,v in enumerate(h) if i>5 and v})
