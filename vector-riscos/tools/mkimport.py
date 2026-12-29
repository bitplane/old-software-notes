#!/usr/bin/env python3
"""mkimport.py OUTDIR - our own import test files: line (30,30)-(130,30), circle r30 at (80,100), arc r40 at (180,100) 0..90 deg,
text "TEXT ABC 123" 10 high at (40,160); millimetres. R12 DXF, a newer DXF (LWPOLYLINE, ELLIPSE, SPLINE), a Draw file, text, CSV."""
import struct,sys,os
o=sys.argv[1]
def dxf(ents,ver):
    r=['0','SECTION','2','HEADER','9','$ACADVER','1',ver,'0','ENDSEC','0','SECTION','2','ENTITIES']
    for e in ents: r+=[str(x) for x in e]
    return '\r\n'.join(r+['0','ENDSEC','0','EOF',''])
A=[(0,'LINE',8,'BASE',10,30,20,30,11,130,21,30),(0,'CIRCLE',8,'BASE',10,80,20,100,40,30),
   (0,'ARC',8,'CURVES',10,180,20,100,40,40,50,0,51,90),(0,'TEXT',8,'NOTES',10,40,20,160,40,10,1,'TEXT ABC 123')]
open(os.path.join(o,'ourR12,dea'),'w',newline='').write(dxf(A,'AC1009'))
B=[(0,'LINE',8,'BASE',10,30,20,30,11,130,21,30),
   (0,'LWPOLYLINE',8,'BASE',90,4,70,1,10,30,20,60,10,60,20,60,10,60,20,80,10,30,20,80),
   (0,'ELLIPSE',8,'CURVES',10,120,20,120,11,40,21,0,40,0.5,41,0,42,6.283185),
   (0,'SPLINE',8,'CURVES',70,8,71,3,72,8,73,4,40,0,40,0,40,0,40,0,40,1,40,1,40,1,40,1,10,30,20,130,10,60,20,170,10,100,20,130,10,130,20,170),
   (0,'MTEXT',8,'NOTES',10,150,20,40,40,8,1,'MTEXT ABC')]
open(os.path.join(o,'ourNew,dea'),'w',newline='').write(dxf(B,'AC1015'))
U=46080/25.4
def P(v): return int(round(v*U))
def obj(t,body): return struct.pack('<ii',t,8+len(body))+body
def path(els,bbox,fill=-1,col=0,w=0):
    b=struct.pack('<4i',*map(P,bbox))+struct.pack('<IIii',fill&0xffffffff,col,w,0)
    for e in els:
        if e[0]=='m': b+=struct.pack('<iii',2,P(e[1]),P(e[2]))
        elif e[0]=='l': b+=struct.pack('<iii',8,P(e[1]),P(e[2]))
        elif e[0]=='c': b+=struct.pack('<i6i',6,*map(P,e[1:]))
        else: b+=struct.pack('<i',5)
    return obj(2,b+struct.pack('<i',0))
k=0.5523
def circ(x,y,r): return [('m',x+r,y),('c',x+r,y+r*k,x+r*k,y+r,x,y+r),('c',x-r*k,y+r,x-r,y+r*k,x-r,y),('c',x-r,y-r*k,x-r*k,y-r,x,y-r),('c',x+r*k,y-r,x+r,y-r*k,x+r,y),('z',)]
def text(x,y,h,s):
    z=s.encode()+b'\0'; z+=b'\0'*(-len(z)%4)
    return obj(1,struct.pack('<4i',P(x),P(y-h*.3),P(x+h*.8*len(s)),P(y+h))+struct.pack('<IIIii2i',0,0xffffff00,0,int(h*.8*U),int(h*U),P(x),P(y))+z)
body=path([('m',30,30),('l',130,30)],(30,30,130,30))+path(circ(80,100,30),(50,70,110,130))
body+=path([('m',220,100),('c',220,100+40*k,180+40*k,140,180,140)],(180,100,220,140),col=0x0000ff00)
body+=path([('m',150,30),('l',200,30),('l',175,70),('z',)],(150,30,200,70),fill=0x00ff0000,w=1)
body+=text(40,160,10,'TEXT ABC 123')
open(os.path.join(o,'ourDraw,aff'),'wb').write(b'Draw'+struct.pack('<ii',201,0)+b'test        '+struct.pack('<4i',P(30),P(30),P(220),P(170))+body)
open(os.path.join(o,'ourText,fff'),'w').write('TEXT LINE ONE\nTEXT LINE TWO\n')
open(os.path.join(o,'ourCSV,dfe'),'w').write('10,10\n60,10\n60,40\n')
