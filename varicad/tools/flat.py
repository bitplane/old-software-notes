#!/usr/bin/env python3
"""flat.py FILE... - list the flat objects of a VariCAD drawing (own reader, made from test files)"""
import struct,sys
def layers(b):
    # layer names: 26 bytes each, "outline" is the second one here
    i=b.find(b'outline\0'); return i
def find(b):
    if b[0]==0x34: return 0x2de+26*struct.unpack_from('<H',b,0x212)[0]+304
    for o in range(0x2f0,min(len(b),0x900),2):
        t,c,l,y,z,a,n,f,z2=struct.unpack_from('<9H',b,o)
        if 1<=t<=13 and 1<=c<=9 and 1<=l<=7 and y<60 and z==0 and a<500 and n<500 and f<500 and (a+n+f): 
            if b[o-18:o]==bytes(18): return o
def walk(b,o):
    while o+18<len(b):
        h=struct.unpack_from('<9H',b,o)
        if h[0]==0: yield o,h,None,None,None,None; return
        t=h[0]&0x7f; x=b[o+18:o+26]; p=o+26
        s=struct.unpack_from(f'<{h[5]}H',b,p); p+=2*h[5]; txt=b[p:p+h[6]]; p+=h[6]
        w=8 if t in(3,11) or (t==2 and s and s[1]==0) else 4
        v=struct.unpack_from('<%d%s'%(h[7],'d' if w==8 else 'f'),b,p); p+=w*h[7]
        if t==8: p+={1:16,10:24,11:64}.get(s[4],0)
        yield o,h,x,s,txt,v; o=p
if __name__=='__main__':
  for fn in sys.argv[1:]:
    b=open(fn,'rb').read(); o=find(b); print('==',fn.split('/')[-1],len(b),hex(o or 0))
    if o is None: continue
    for o,h,x,s,txt,v in walk(b,o):
        print(hex(o),h[:4],h[4:],x and x.hex(),s,txt,v and [round(q,3) for q in v][:24])
