#!/usr/bin/env python3
"""readcad.py FILE.CAD... - lists the records of a CAD project .CAD file and checks its checksum (see ../format.md)."""
import struct,sys
def read(path):
    d=open(path,'rb').read()
    if len(d)<92 or (len(d)-92)%36: raise ValueError(f'{path}: {len(d)} bytes, not 92+36*n')
    recs=[struct.unpack('>5i2H5Hh'.replace('h','H'),d[o:o+36]) for o in range(92,len(d),36)]
    total=sum(struct.unpack('>6I',d[o:o+24])[i] for o in range(92,len(d),36) for i in range(6))&0xffffffff
    return d[:88],struct.unpack('>I',d[88:92])[0],total,recs
STYLE={0:'solid',0x10:'dotted',0x20:'dashed'}   # bits 4-5 of the second attribute word; bits 7-9 = pen number - 1
def describe(r):
    k,x1,y1,x2,y2,a,b,*w,end=r
    if k in(-201,199): return ''
    return f"  {STYLE.get(b&0x30,'style?')}, pen {(b>>7&7)+1}, fill/outline word {a:04x}"
if __name__=='__main__':
    for p in sys.argv[1:]:
        head,chk,total,recs=read(p)
        print(f'{p.split("/")[-1]}: {len(recs)} records, header 0x48: {head[0x48:0x58].rstrip(bytes(1)).hex()}, checksum {chk:08x} '+('ok' if chk==total else 'ok in the low 30 bits' if (chk-total)%(1<<30)==0 else f'computed {total:08x}'))
        raw=open(p,'rb').read()
        for i,r in enumerate(recs[:12]):
            k,x1,y1,x2,y2,a,b,*w,end=r
            print(f'  type {k:5d}  ({x1/1e5:g},{y1/1e5:g})-({x2/1e5:g},{y2/1e5:g})  {a:04x} {b:04x}  '+' '.join(f'{v:04x}' for v in w)+('' if end==0xaaaa else f' end={end:04x}')+describe(r))
            if k==199:
                o=92+36*i+24; print('    text:',repr(raw[o:o+10].split(b'\x03')[0].decode('latin-1').rstrip()))
        if len(recs)>12: print(f'  ... {len(recs)-12} more')
