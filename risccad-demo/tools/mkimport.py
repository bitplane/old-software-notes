#!/usr/bin/env python3
"""mkimport.py OUTDIR - write our own small import tests: shapes.dxf (R12, one LINE, CIRCLE, ARC, TEXT)
and shapes.draw (RISC OS Draw: one line, one triangle, one text). No names or paths inside."""
import struct,sys,os
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
def dxf(*p): return ''.join(f'{p[i]}\r\n{p[i+1]}\r\n' for i in range(0,len(p),2))
d=dxf(0,'SECTION',2,'ENTITIES',
 0,'LINE',8,'0',10,20,20,20,11,120,21,20,
 0,'CIRCLE',8,'0',10,60,20,80,40,25,
 0,'ARC',8,'0',10,140,20,80,40,30,50,0,51,90,
 0,'TEXT',8,'0',10,20,20,130,40,8,1,'DXF test',
 0,'ENDSEC',0,'EOF')
open(os.path.join(out,'shapes.dxf'),'w',newline='').write(d)
M=46080//25.4 if False else 46080/25.4   # Draw units per mm
u=lambda mm:int(round(mm*M))
def obj(t,body): return struct.pack('<II',t,8+len(body))+body
def path(pts,close=False):
    xs=[u(p[0]) for p in pts]; ys=[u(p[1]) for p in pts]
    b=struct.pack('<4i',min(xs),min(ys),max(xs),max(ys))+struct.pack('<IIiI',0xffffffff,0,0,0)
    for i,(x,y) in enumerate(zip(xs,ys)): b+=struct.pack('<Iii',2 if i==0 else 8,x,y)
    if close: b+=struct.pack('<I',5)
    b+=struct.pack('<I',0)
    return obj(2,b)
def text(x,y,s):
    s=s.encode()+b'\0'; s+=b'\0'*(-len(s)%4)
    b=struct.pack('<4i',u(x),u(y),u(x+40),u(y+8))+struct.pack('<IIIii',0,0xffffff00,0,u(5),u(7))+struct.pack('<ii',u(x),u(y))+s
    return obj(1,b)
objs=path([(20,20),(120,20)])+path([(20,40),(80,40),(50,90),(20,40)],True)+text(20,110,'Draw test')
hdr=b'Draw'+struct.pack('<II',201,0)+b'testdata'.ljust(12)+struct.pack('<4i',u(20),u(20),u(120),u(120))
open(os.path.join(out,'shapes.draw'),'wb').write(hdr+objs)
