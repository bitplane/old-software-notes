#!/usr/bin/env python3
"""mkdxf.py OUTDIR - our own small DXF files (R12, ENTITIES section only) for TBX_DXF.PRG."""
import sys, os
def doc(ents):
    out=['0','SECTION','2','ENTITIES']
    for kind,codes in ents:
        out+=['0',kind]
        for c,v in codes: out+=[str(c),str(v)]
    out+=['0','ENDSEC','0','EOF']
    return '\r\n'.join(out)+'\r\n'
def line(x1,y1,x2,y2,layer=0,extra=()): return ('LINE',[(8,layer),*extra,(10,x1),(20,y1),(11,x2),(21,y2)])
def circle(x,y,r,layer=0): return ('CIRCLE',[(8,layer),(10,x),(20,y),(40,r)])
def arc(x,y,r,a,b): return ('ARC',[(8,0),(10,x),(20,y),(40,r),(50,a),(51,b)])
def text(x,y,h,s,rot=None): return ('TEXT',[(8,0),(10,x),(20,y),(40,h),(1,s)]+([(50,rot)] if rot is not None else []))
def pline(pts,closed=0):
    e=[('POLYLINE',[(8,0),(66,1),(70,closed)])]
    e+=[('VERTEX',[(8,0),(10,x),(20,y)]) for x,y in pts]
    return e+[('SEQEND',[(8,0)])]
DUMMY=text(0,0,10,'DUMMY')
FILES={
 'LINE':[line(0,0,100,50)],
 'LINEEND':[line(0,0,100,80)],
 'LINELAY3':[line(0,0,100,50,layer=3)],
 'LINEDASH':[line(0,0,100,50,extra=[(6,'DASHED'),(62,1)])],
 'CIRCLE':[circle(50,50,40)],
 'CIRCRAD':[circle(50,50,60)],
 'ARC':[arc(50,50,40,0,90)],
 'ARCREV':[arc(50,50,40,90,0)],
 # TBX_DXF.PRG loses the first TEXT of a file, so each text drawing starts with a throw-away string
 'TEXT':[DUMMY,text(0,0,10,'Sample 123')],
 'TEXT2':[DUMMY,text(0,0,10,'FIRST'),text(0,30,10,'SECOND')],
 'TEXTHIGH':[DUMMY,text(0,0,20,'Sample 123')],
 'TEXTROT':[DUMMY,text(0,0,10,'Sample 123',30)],
 'TEXTONE':[line(0,0,100,0),text(0,20,10,'ONLY ONE')],
 'MIXED':[line(0,0,200,0),line(200,0,200,120),circle(60,60,30),arc(140,60,30,30,210),DUMMY,text(20,100,12,'MIXED TEST')],
 'PLINE':pline([(0,0),(100,0),(100,60),(40,90)]),
 'PLINECLS':pline([(0,0),(100,0),(100,60),(40,90)],1),
 'OTHERS':[line(0,0,100,0),('POINT',[(8,0),(10,20),(20,20)]),('SOLID',[(8,0),(10,40),(20,20),(11,60),(21,20),(12,40),(22,40),(13,60),(23,40)]),
   ('ELLIPSE',[(8,0),(10,50),(20,60),(11,30),(21,0),(40,0.5)]),('3DFACE',[(8,0),(10,0),(20,70),(30,0),(11,40),(21,70),(31,0),(12,40),(22,90),(32,10),(13,0),(23,90),(33,10)]),
   ('LINE',[(8,0),(10,0),(20,100),(30,25),(11,100),(21,100),(31,50)])],
}
os.makedirs(sys.argv[1],exist_ok=True)
for n,e in FILES.items(): open(os.path.join(sys.argv[1],n+'.DXF'),'w',newline='').write(doc(e))
