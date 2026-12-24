#!/usr/bin/env python3
# fix-wine-comdlg32.py IN OUT - private copy of Wine 11.0's own 32-bit comdlg32.dll whose font box always lists the screen's fonts.
# GammaCAD PRO 3 asks for screen and printer fonts together, and Wine then shows empty lists and drops the name you type.
# Only Wine is changed, not GammaCAD.
import sys,struct
b=bytearray(open(sys.argv[1],'rb').read())
pe=struct.unpack_from('<I',b,0x3c)[0]; ns=struct.unpack_from('<H',b,pe+6)[0]; so=pe+24+struct.unpack_from('<H',b,pe+20)[0]
for va,old,new in ((0x349b,'f6401402','f6401400'),(0x37d6,'f6401402','f6401400'),(0x44d8,'f6401402','f6401400'),(0x14248,'f6471402','f6471400'),(0x1426c,'f6471402','f6471400')):
    for i in range(ns):
        vs,v,rs,r=struct.unpack_from('<4I',b,so+40*i+8)
        if v<=va<v+vs: o=va-v+r
    old=bytes.fromhex(old); assert b[o:o+len(old)]==old,hex(va); b[o:o+len(old)]=bytes.fromhex(new)
open(sys.argv[2],'wb').write(b); print('done')
