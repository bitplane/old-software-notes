#!/usr/bin/python3 -I
# xdr.py FILE... : reader for X-CAD Designer 1.0 and X-CAD 2000 flat drawings (.xdr) and symbols (.sym). Prints sheet, layers in use and every object. See format.md.
import sys,struct,math,re
u16=lambda b,p: struct.unpack_from('>H',b,p)[0]
u32=lambda b,p: struct.unpack_from('>I',b,p)[0]
def chunk_at(b,p):
    if p+6>len(b): return None
    k,s,n=b[p],b[p+1],u32(b,p+2)
    return (p,k,s,b[p+6:p+6+n]) if 2<=k<=0x20 and n<=len(b)-p-6 else None
def records(b):
    """headers: u16 index (from 0x401), u32 address, u8 layer, u8 type, u8 shown (0x10 shown, 0 hidden), u8 0x60 | view"""
    return [p for p in range(16,len(b)-31) if 4<=b[p]<16 and b[p+8] in(0,0x10) and b[p+9]&0xf0==0x60 and b[p+2:p+4]!=b'\0\0' and b[p+30] in range(3,0x20) and b[p+32:p+34]==b'\0\0']
def objects(b):
    for p in records(b):
        o=dict(shown=b[p+8]==0x10,at=p,cls=b[p],view=b[p+9]&15,num=u16(b,p)-1024,layer=b[p+6],type=b[p+7],chunks=[])
        c=chunk_at(b,p+30)
        while c:
            o['chunks'].append(c); q=c[0]+6+len(c[3]); c=chunk_at(b,q+4)
        yield o
TYPES={0x43:'string',0x44:'circle/arc',0x45:'ellipse',0x46:'cpoint',0x47:'polygon',0x48:'line',0x49:'spline',0x4a:'hatch',0x4b:'text',0x4d:'dimension',0x4e:'symbol'}
UNITS={0:'mm',1:'cm',2:'m',3:'km',4:'in'}
def dbl(d,i=0,n=1): return ' '.join('%g'%v for v in struct.unpack_from('>%dd'%n,d,i))
def pts(d): return ' '.join('(%g,%g)'%struct.unpack_from('>2d',d,i) for i in range(0,len(d)-15,16))
def show(k,s,d):
    if k==3: return ('closed ring ' if s&2 else 'points ')+pts(d)
    if k==4 and len(d)==2: return f'pen weight {d[0]} style {d[1]}'
    if k==4 and len(d)==104:
        out='pen weight %d style %d'%(d[0],d[1])
        if d[18]&1: out+=' width %g%s'%(struct.unpack_from('>f',d,34)[0],' filled' if d[18]&0x20 else '')
        n=u16(d,38)
        if n: out+=' dashes '+','.join('%g'%v for v in struct.unpack_from('>%df'%n,d,40))
        return out
    if k==5: return 'radius %s start %g end %g deg'%(dbl(d),*(math.degrees(v) for v in struct.unpack_from('>2d',d,8)))
    if k==6: a,b,r,f,t=struct.unpack('>5d',d); return f'semi-axes {a:g} {b:g} turned {math.degrees(r):g} start {math.degrees(f):g} end {math.degrees(t):g} deg'
    if k==8: return 'hatch spacing %g angle %g deg'%(struct.unpack_from('>d',d)[0],math.degrees(struct.unpack_from('>d',d,8)[0]))
    if k==0x0c: return 'string %r'%d.split(b'\0')[0].decode('latin-1')
    if k==0x0b and len(d)>=36:
        h,w,a,sp,sl=struct.unpack_from('>5f',d,10)
        return 'textstyle %s height %g width %g angle %g spacing %g slant %g deg justify %d %s linespacing %g'%(d[:10].split(b'\0')[0].decode(),h,w,math.degrees(a),sp,math.degrees(sl),struct.unpack_from('b',d,30)[0],'uniform' if d[31]&1 else 'proportional',struct.unpack_from('>f',d,32)[0])
    if k==0x10 and len(d)==26: x,y,a=struct.unpack_from('>3d',d); return 'placed scale %g %g turned %g deg flags %04x'%(x,y,math.degrees(a),u16(d,24))
    if k==0x11 and len(d)==40:
        w=struct.unpack('>2H4fdH2B',d[:32])
        return 'dimension settings fractions %d flags %04x gap %g ext %g arrow length %g ratio %g scale %g denominator %d precision %d'%(w[0],w[1],w[2],w[3],w[4],w[5],w[6],w[7],w[8])
    if k==0x13: return 'dimension kind %d doubles '%d[0]+' '.join('%g'%v for v in struct.unpack_from('>%dd'%((len(d)-2)//8),d,2))
    return d.hex(' ',2)
def settings(b,end):
    print('  layers not default (0x80 = shown, colour 0):',{i:'%02x'%v for i,v in enumerate(b[52:308]) if v!=0x80} or 'none')
    pal=b[318:336]; print('  palette',' '.join('%03x'%u16(pal,i) for i in range(0,18,2)))
    i=b.find(b'\x02\x01\x00\x00\x00\x12',300,end)
    while i>0: print('  layer list name %r rest %s'%(b[i+6:i+22].split(b'\0')[0].decode('latin-1'),b[i+22:i+24].hex())); i=b.find(b'\x02\x01\x00\x00\x00\x12',i+6,end)
    i=b.find(b'\x01\x00\x00\x00\x00\x62',300)
    while i>0:
        d=b[i+6:i+104]; w,h=struct.unpack_from('>2d',d,22); u=u16(d,38)
        line='  view %r size %g x %g units %s'%(d[:6].split(b'\0')[0].decode('latin-1'),w,h,UNITS.get(u,u))
        if not d.startswith(b'SHEET\0'): line+=' at sheet (%g,%g)'%struct.unpack_from('>2d',d,82)
        j=b.find(b'\x12\x00\x00\x00\x00\x08',i+104,i+124)
        if j>0: line+=' scale %g'%struct.unpack_from('>d',b,j+6)
        print(line); i=b.find(b'\x01\x00\x00\x00\x00\x62',i+6)
def symfile(b):
    """ACSY, u16 1, u32 size, u32 entities, handle f64 x,y at 0x30; from 0x80: u16 1, u32 length, record"""
    n=u32(b,10); yield ('head',u32(b,6),n,struct.unpack_from('>2d',b,0x30))
    p=0x80
    for i in range(n):
        ln=u32(b,p+2); r=b[p+6:p+6+ln]; ch=[]; c=chunk_at(r,12)
        while c: ch.append(c); c=chunk_at(r,c[0]+10+len(c[3]))
        yield ('object',u16(r,0)-1024,r[2],r[3],ch); p+=6+ln
def main(fn):
    b=open(fn,'rb').read()
    if b[:4]==b'ACSY':
        it=symfile(b); _,size,n,h=next(it)
        print(f'== {fn.rsplit("/",1)[-1]}: symbol, size {size}, {n} entities, handle ({h[0]:g},{h[1]:g}) (file {len(b)})')
        for _,num,layer,type_,ch in it:
            print(f"  no {num} {TYPES.get(type_,'type %02x'%type_)} layer {layer}")
            for p,k,s,d in ch: print(f'     {k:02x}.{s:02x}[{len(d)}] {show(k,s,d)}')
        return
    if b[:4]!=b'ACDR': return print(fn,'not ACDR')
    print(f'== {fn.rsplit("/",1)[-1]}: version {u16(b,4)} count {u32(b,6)} size {u32(b,10)} (file {len(b)})')
    o_=list(objects(b)); settings(b,o_[0]['at'] if o_ else len(b))
    for o in o_:
        print(f"  no {o['num']} {TYPES.get(o['type'],'type %02x'%o['type'])} layer {o['layer']}"+(f" in viewport {o['view']}" if o['view'] else '')+('' if o['shown'] else ' (hidden)'))
        for p,k,s,d in o['chunks']: print(f'     @{p} {k:02x}.{s:02x}[{len(d)}] {show(k,s,d)}')
if __name__=='__main__':
    for f in sys.argv[1:]: main(f)
