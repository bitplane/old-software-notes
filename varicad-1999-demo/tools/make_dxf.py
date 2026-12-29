#!/usr/bin/env python3
"""Write our own small R12 DXF test files (CRLF, exact round coordinates). usage: make_dxf.py OUTDIR"""
import sys, os
def g(*p): return [str(x) for x in p]
def line(x1,y1,x2,y2,layer='0',colour=None,ltype=None):
    e=g(0,'LINE',8,layer)
    if ltype: e+=g(6,ltype)
    if colour is not None: e+=g(62,colour)
    return e+g(10,x1,20,y1,30,0,11,x2,21,y2,31,0)
def circle(x,y,r): return g(0,'CIRCLE',8,'0',10,x,20,y,30,0,40,r)
def arc(x,y,r,a,b): return g(0,'ARC',8,'0',10,x,20,y,30,0,40,r,50,a,51,b)
def text(x,y,h,s,rot=0):
    e=g(0,'TEXT',8,'0',10,x,20,y,30,0,40,h,1,s)
    return e+g(50,rot) if rot else e
def pline(pts,closed=0):
    e=g(0,'POLYLINE',8,'0',66,1,70,closed)
    for x,y in pts: e+=g(0,'VERTEX',8,'0',10,x,20,y,30,0)
    return e+g(0,'SEQEND',8,'0')
def point(x,y): return g(0,'POINT',8,'0',10,x,20,y,30,0)
def solid(p):
    e=g(0,'SOLID',8,'0')
    for i,(x,y) in enumerate(p): e+=g(10+i,x,20+i,y,30+i,0)
    return e
def layers(ls):
    e=g(0,'SECTION',2,'TABLES',0,'TABLE',2,'LAYER',70,len(ls))
    for n,c in ls: e+=g(0,'LAYER',2,n,70,0,62,c,6,'CONTINUOUS')
    return e+g(0,'ENDTAB',0,'ENDSEC')
def ltypes():
    return g(0,'SECTION',2,'TABLES',0,'TABLE',2,'LTYPE',70,2,
        0,'LTYPE',2,'CONTINUOUS',70,0,3,'Solid',72,65,73,0,40,0,
        0,'LTYPE',2,'DASHED',70,0,3,'Dashed',72,65,73,2,40,7.5,49,5,49,-2.5,0,'ENDTAB',0,'ENDSEC')
def doc(ents,tables=None,blocks=None):
    d=g(0,'SECTION',2,'HEADER',9,'$ACADVER',1,'AC1009',0,'ENDSEC')
    if tables: d+=tables
    if blocks: d+=g(0,'SECTION',2,'BLOCKS')+blocks+g(0,'ENDSEC')
    d+=g(0,'SECTION',2,'ENTITIES')+ents+g(0,'ENDSEC',0,'EOF')
    return '\r\n'.join(d)+'\r\n'
# a linear dimension 10..110 at y=20, dimension line y=40, with its anonymous block
dimblk=g(0,'BLOCK',8,'0',2,'*D1',70,1,10,0,20,0,30,0,3,'*D1')+line(10,20,10,42)+line(110,20,110,42)+line(10,40,110,40)+text(55,41,5,'100')+g(0,'ENDBLK',8,'0')
dim=g(0,'DIMENSION',8,'0',2,'*D1',10,110,20,40,30,0,11,60,21,43,31,0,70,0,1,'',13,10,23,20,33,0,14,110,24,20,34,0)
blk=g(0,'BLOCK',8,'0',2,'SQ',70,0,10,0,20,0,30,0,3,'SQ')+pline([(0,0),(10,0),(10,10),(0,10)],1)+g(0,'ENDBLK',8,'0')
ins=g(0,'INSERT',8,'0',2,'SQ',10,30,20,40,30,0)
files={
 'empty':doc([]),
 'line_a':doc(line(10,20,110,70)),
 'line_b':doc(line(10,20,110,80)),
 'lines2':doc(line(10,20,110,70)+line(20,90,120,90)),
 'circle_a':doc(circle(50,40,20)),
 'circle_b':doc(circle(50,40,25)),
 'arc':doc(arc(50,40,20,30,120)),
 'text_a':doc(text(10,20,5,'ABC 123')),
 'text_b':doc(text(10,20,10,'ABC 123',30)),
 'text_cz':doc(text(10,20,5,'\u017elu\u0165ou\u010dk\u00fd k\u016f\u0148')),
 'text_1250':doc(text(10,20,5,'\u017elu\u0165ou\u010dk\u00fd k\u016f\u0148')),
 'pline':doc(pline([(10,10),(60,10),(60,40),(90,70)])),
 'point':doc(point(30,40)),
 'solid':doc(solid([(10,10),(60,10),(10,40),(60,40)])),
 'layers2':doc(line(10,20,110,20,'AAA')+line(10,40,110,40,'BBB'),layers([('0',7),('AAA',1),('BBB',3)])),
 'colors2':doc(line(10,20,110,20,colour=1)+line(10,40,110,40,colour=3)),
 'dashed':doc(line(10,20,110,20,ltype='DASHED'),ltypes()),
 'dim':doc(dim,blocks=dimblk),
 'block':doc(ins,blocks=blk),
}
for n,t in files.items():
    # text_cz is cp852 (what the converter expects); text_1250 is the same words in cp1250
    open(os.path.join(sys.argv[1],n+'.dxf'),'wb').write(t.encode('cp852' if n=='text_cz' else 'cp1250'))
print(len(files))
