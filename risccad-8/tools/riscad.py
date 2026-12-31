#!/usr/bin/env python3
"""riscad.py FILE... - lists the objects of RiscCAD drawings (filetype &020): RiscCAD 8 drawings, the short
QCAD form used for symbols and the clipboard, and the older "RiscCAD 310" files. See format.md."""
import os,struct,sys
DIMS={0x46:'linear internal',0x47:'linear external',0x48:'linear external, text at the left',0x49:'linear external, text at the right',
 0x50:'horizontal internal',0x51:'horizontal external',0x5A:'vertical internal',0x5B:'vertical external',
 0x64:'diameter internal',0x65:'diameter external 1',0x66:'diameter external 2',0x67:'diameter external 3',0x68:'diameter external 4',
 0x6E:'radius internal',0x6F:'radius external 1',0x70:'radius external 2',0x71:'radius external 3',0x72:'radius external 4'}
POINTERS={0x82:'arrow at one end',0x83:'arrows at both ends',0x84:'bubble',0x85:'bubble on a bent pointer'}
SYMBOLS=['Dot','Resistor 1','Resistor 2','Shunt','Capacitor 1','Capacitor 2','Diode','Zener','LED','Thyristor','Transistor 1','Transistor 2',
 'FET 1','FET 2','Coil 1','Coil 2','Terminal 1','Terminal 2','Chassis','Earth','N link','Fuse','Voltmeter','Ammeter','Op-amp','Motor','Crystal',
 'Contact N/O','Contact N/C','Button N/O','Button N/C','Switch N/O','Switch N/C','Relay','Lamp']
UNITS={1000:'mm',10000:'cm',1000000:'m',25400:'inch',304800:'foot',914400:'yard'}
u32=lambda d,o: struct.unpack_from('<I',d,o)[0]
def string(b): return b.split(b'\r')[0].decode('latin-1')
def ints(b): return list(struct.unpack('<%di'%(len(b)//4),b[:len(b)//4*4]))
def flagnames(t,f):
    r=[]
    if f&1: r.append('selected')
    if t==5: r+=[n for b,n in ((0x100,'italic'),(0x200,'underlined'),(0x400,'boxed'),(0x1000,'centred'),(0x2000,'right')) if f&b]
    left=f&~(0x3701 if t==5 else 1)
    if left: r.append('flags %04x'%left)
    return ' '.join(r)
def describe(t,b):
    if t==0xC8: return 'group',''
    v=ints(b)
    if t==1: return 'point','at %d,%d'%tuple(v[:2])
    if t==2: return 'line','%d,%d to %d,%d'%(v[2],v[3],v[0],v[1])
    if t==3:
        r=((v[0]-v[2])**2+(v[1]-v[3])**2)**.5
        return 'circle','centre %d,%d radius %.0f'%(v[2],v[3],r)
    if t==4:
        r=((v[4]-v[2])**2+(v[5]-v[3])**2)**.5
        return 'arc','centre %d,%d radius %.0f anticlockwise from %d,%d to %d,%d'%(v[2],v[3],r,v[4],v[5],v[0],v[1])
    if t==5: return 'text','at %d,%d angle %d size %.1f mm %r'%(v[0],v[1],v[2],v[3]/10,string(b[16:]))
    if t==6: return 'symbol','at %d,%d angle %d size %.1f mm, number %d (%s)'%(v[0],v[1],v[2],v[3]/10,v[4],SYMBOLS[v[4]] if 0<=v[4]<len(SYMBOLS) else '?')
    if t in DIMS:
        # three points: where the text goes, then the two measured (for a circle: its centre and a point on it)
        s=v[6]&0xffffffff
        return 'dimension',(DIMS[t]+' points %d,%d %d,%d %d,%d'%tuple(v[:6])+' decimals %d text %s%s %.1f mm arrow %.1f mm'%(s>>8&255,{1:'left',2:'centred',3:'right'}.get(s>>16&255,'align %d'%(s>>16&255)),' boxed' if s>>24 else '',v[7]/10,v[8]/10)
            +(' before %r'%string(b[40:48]) if b[40]!=13 else '')+(' after %r'%string(b[48:56]) if b[48]!=13 else '')+(' typed value %g'%(v[9]/1000) if s&255 else ''))
    if t in(0x82,0x83): return 'pointer',POINTERS[t]+' %d,%d to %d,%d arrow %.1f mm'%(v[0],v[1],v[2],v[3],v[4]/10)
    if t in(0x84,0x85): return 'pointer',POINTERS[t]+' bubble at %d,%d points %d,%d %d,%d arrow %.1f mm text %.1f mm %r'%(*v[:6],v[6]/10,v[7]/10,string(b[32:44]))
    return 'type %02x'%t,'words='+str(v)
def records(d,o,end):
    """yields (type, layer, flags, box, data, start of data, end of record); raises ValueError on a bad record"""
    while o+4<=end and d[o]!=255:
        if o+24>end: raise ValueError('cut off at %d'%o)
        w=u32(d,o); n=u32(d,o+20)
        if n<24 or o+n>end: raise ValueError('bad record length at %d'%o)
        yield w&255,w>>8&255,w>>16,struct.unpack_from('<4i',d,o+4),d[o+24:o+n],o+24,o+n
        o+=n
def show(d,o,end,depth=1):
    for t,layer,f,box,b,s,e in records(d,o,end):
        n,x=describe(t,b)
        print('  '*depth+' '.join(p for p in (n,x,flagnames(t,f)) if p)+' [layer %d, box %d,%d %d,%d]'%(layer,*box))
        if t==0xC8: show(d,s,e,depth+1)
def layers(d,o,end):
    s=set()
    for t,layer,f,box,b,a,e in records(d,o,end):
        s.add(layer)
        if t==0xC8: s|=layers(d,a,e)
    return s
def layer(d,i):
    r=d[0xC8+32*i:0xE8+32*i]
    return dict(name=string(r[:24]),thickness=r[27]/10,colour=r[28],active=r[29],visible=r[30],style=r[31])
def label(f): return os.fsencode(f).decode('latin-1').split('/')[-1]
def main(f):
    d=open(f,'rb').read(); name=label(f)
    if d[:4]==b'QCAD':
        print(name,'short form, version',d[4],'measured from the reference point'); show(d,16,len(d)); return
    if d[:8]==b'RiscCAD\r':
        end=u32(d,0x14); print(name,'old form',string(d[8:12]),'paper %dx%d um'%(u32(d,0x28),u32(d,0x24)))
        show(d,0x64,end); return
    if d[:4]!=b'RCAD': print(name,': not a RiscCAD drawing'); return
    w,h,ox,oy,unit=struct.unpack_from('<5i',d,16)
    if d[0x40]: w,h=h,w      # upright paper: the header keeps the size lying down
    print(name,'version',d[4],'paper %dx%d um origin %d,%d unit %s scale %d:%d'%(w,h,ox,oy,UNITS.get(unit,'%d um'%unit),u32(d,0x38),u32(d,0x3C)),'current layer',d[0x64])
    off=[n for k,n in enumerate(('points','lines','circles','arcs','text','symbols','dimensions')) if d[0x51+k]]
    more=[n for b,n in ((d[0x41],'paper colour %d'%d[0x41]),(d[0x42],'grid shown'),(d[0x43],'grid dotted'),(off,'not shown: '+', '.join(off)),(not d[0x58],'line styles off'),(not d[0x59],'line weights off'),
        (not d[0x5A],'redraw by layer off'),(d[0x5B],'fast text'),(d[0x5C],'text origin'),(d[0x5D],'page rulers'),(d[0x5E],'print border'),(not d[0x5F],'crossed zero off')) if b]
    print('  grid %g mm in %d%s'%(u32(d,0x44)/1000,u32(d,0x48),''.join(', '+m for m in more)))
    for i in sorted(layers(d,0x4C8,len(d))):
        l=layer(d,i) if i<32 else None
        print('  layer %d'%i,l and '%(name)s: %(thickness).1f mm, colour %(colour)d, line style %(style)d'%l+('' if l['active'] else ', locked')+('' if l['visible'] else ', hidden'))
    show(d,0x4C8,len(d))
if __name__=='__main__':
    for f in sys.argv[1:]:
        try: main(f)
        except (ValueError,struct.error,IndexError) as e: print(label(f),'ERROR',e)
