#!/usr/bin/env python3
"""pi3.py FILE.PI3 [OUT.png] - Degas high-resolution picture (640x400, one plane) to PNG."""
import sys,struct,zlib
b=open(sys.argv[1],'rb').read()
res=struct.unpack('>H',b[:2])[0]
if res!=2 or len(b)<34+32000: sys.exit('not a high-resolution Degas picture')
white=struct.unpack('>H',b[2:4])[0]&1   # bit 0 of colour 0: 1 = set pixels are black
rows=b''
for y in range(400):
    r=b[34+80*y:34+80*(y+1)]
    rows+=b'\0'+(bytes(v^255 for v in r) if white else r)
def chunk(t,d): return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d))
out=sys.argv[2] if len(sys.argv)>2 else sys.argv[1].rsplit('.',1)[0]+'.png'
open(out,'wb').write(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',640,400,1,0,0,0,0))+chunk(b'IDAT',zlib.compress(rows,9))+chunk(b'IEND',b''))
