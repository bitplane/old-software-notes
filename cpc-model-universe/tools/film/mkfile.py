"""mkfile.py: STAND from mame/file.bin (RAM after readback.lua), with its AMSDOS header"""
import os, sys; sys.path.insert(0, os.environ['SHOP'] + '/programs/cpc-model-universe/new/notes/tools'); import mu_read
d = open('mame/file.bin', 'rb').read(); h = bytearray(d[0x7000:0x7040]); n = h[24] | h[25] << 8
hd = h + bytes(64); hd[64:67] = n.to_bytes(3, 'little'); s = sum(hd[:67]) & 0xffff; hd[67] = s & 255; hd[68] = s >> 8
# AMSDOS itself undoes the scrambling when it reads a protected file (type bit 0), so put it back as it is on the disk
p = bytes(c ^ mu_read.KEY[i % 128] for i, c in enumerate(d[0x4000:0x4000 + n])); b = bytes(hd) + p
open('STAND', 'wb').write(b + bytes(-len(b) % 128))
