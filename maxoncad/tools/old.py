import struct,sys
d=open(sys.argv[1],'rb').read(); o=4
i=lambda n: struct.unpack_from(f'>{n}i',d,o)
while o<len(d):
    t=struct.unpack_from('>I',d,o)[0]; 
    if t==0xffffff01: print('01',[hex(x&0xffffffff) for x in struct.unpack_from('>5i',d,o)]); o+=20
    elif t==0xffffff0e: print('0e',[hex(x&0xffffffff) for x in struct.unpack_from('>3i',d,o)]); o+=12
    elif t==0xffffff03:
        e=d.index(b'\0',o+4); n=e-o-4; k=(n+1+1)//2*2; print('03',d[o+4:e],d[o+4+k:o+8+k].hex()); o+=8+k
    elif t>>24==0x41: print('line',hex(t),struct.unpack_from('>I4i',d,o+4)); o+=24
    else: print('??',o,d[o:o+80].hex(' ',4)); break
