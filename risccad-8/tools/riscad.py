#!/usr/bin/env python3
"""riscad.py FILE... - lists the objects of a RiscCAD 8 drawing (filetype &020). See notes/format.md."""
import struct,sys
TYPES={1:'point',2:'line',3:'circle',4:'arc',5:'text',0x46:'dimension (linear external)',0x51:'dimension (horizontal external)',0x5B:'dimension (vertical external)',0xC8:'group',0xFF:'end'}
def objects(d,o,end,depth=0):
    while o+4<=end:
        w0=struct.unpack_from('<I',d,o)[0]; t=w0&255
        if t==255: return
        box=struct.unpack_from('<4i',d,o+4); n=struct.unpack_from('<I',d,o+20)[0]
        if n<24 or o+n>end: print('bad record length at',o); return
        data=d[o+24:o+n]; extra=''
        if t==0xC8: extra=''
        elif t==5: extra='x,y=%d,%d angle=%d size=%d(0.1mm) text=%r'%(struct.unpack_from('<4i',data)+(data[16:].split(b'\r')[0].decode('latin-1'),))
        elif t==1: extra='x,y=%d,%d'%struct.unpack_from('<2i',data)
        else: extra='words='+str(list(struct.unpack('<%di'%(len(data)//4),data[:len(data)//4*4])))
        print('  '*depth+'%s layer=%d flags=%04x box=%s %s'%(TYPES.get(t,'type %02x'%t),(w0>>8)&31,w0>>16,box,extra))
        if t==0xC8: objects(d,o+24,o+n,depth+1)
        o+=n
def layers(d,o,end):
    s=set()
    while o+24<=end and d[o]!=255:
        n=struct.unpack_from('<I',d,o+20)[0]
        if n<24: break
        s.add(d[o+1]&31)
        if d[o]==0xC8: s|=layers(d,o+24,o+n)
        o+=n
    return s
for f in sys.argv[1:]:
    d=open(f,'rb').read()
    if d[:4]==b'QCAD':
        print(f.split('/')[-1],'version',struct.unpack_from('<I',d,4)[0],'clipboard or symbol, measured from the reference point')
        objects(d,16,len(d)); continue
    if d[:4]!=b'RCAD': print(f,': not a RiscCAD drawing'); continue
    print(f.split('/')[-1],'version',struct.unpack_from('<I',d,4)[0],'paper %dx%d um'%struct.unpack_from('<2i',d,16))
    used=layers(d,0xC8+32*32,len(d))
    for i in range(32):
        r=d[0xC8+32*i:0xC8+32*i+32]
        if i in used: print('  layer %d %s: thickness %.1f mm, colour %d, line style %d'%(i,r[:24].split(b'\r')[0].decode('latin-1'),r[27]/10,r[28],r[31]))
    objects(d,0xC8+32*32,len(d))
