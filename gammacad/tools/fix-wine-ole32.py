#!/usr/bin/env python3
# fix-wine-ole32.py IN OUT - private copy of Wine 11.0's own 32-bit ole32.dll that treats STGM_DELETEONRELEASE (0x04000000)
# as Windows 95 did: streams may be asked for with it, and a named document is not deleted when it closes.
# Only Wine is changed, not GammaCAD. GammaCAD PRO 3 needs this to save under Wine.
import sys,struct
b=bytearray(open(sys.argv[1],'rb').read())
pe=struct.unpack_from('<I',b,0x3c)[0]; ns=struct.unpack_from('<H',b,pe+6)[0]; so=pe+24+struct.unpack_from('<H',b,pe+20)[0]
for va,old,new in ((0x40ab2,'f7c600000104','f7c600000100'),(0x3f8bd,'81e300000104','81e300000100'),(0x49cf3,'2500000004','2500000000')):
    for i in range(ns):
        vs,v,rs,r=struct.unpack_from('<4I',b,so+40*i+8)
        if v<=va<v+vs: o=va-v+r
    old=bytes.fromhex(old); assert b[o:o+len(old)]==old,hex(va); b[o:o+len(old)]=bytes.fromhex(new)
open(sys.argv[2],'wb').write(b); print('done')
