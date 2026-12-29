#!/usr/bin/env python3
"""riscad.py FILE... - print the header of RiscCAD drawings (RISC OS type &020) and any layer names found."""
import struct,sys
for f in sys.argv[1:]:
    d=open(f,'rb').read()
    if d[:5]!=b'RCAD\r': print(f,'not a RiscCAD drawing'); continue
    ver=struct.unpack_from('<I',d,12)[0]; w,h=struct.unpack_from('<II',d,16)
    print(f'{f}: version {ver}, paper {w/1000:g} x {h/1000:g} mm, {len(d)} bytes')
    p=d.find(b'Drawing_border_light\r'); names=[]
    while 0<=p<len(d):
        n=d[p:p+28].split(b'\r')[0]
        if not n or not all(32<=c<127 for c in n): break
        names.append(n.decode()); p+=32
    if names: print('  layers:',', '.join(names))
