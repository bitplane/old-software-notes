#!/usr/bin/python3 -I
# bigstack.py IN OUT - copy Wine's own 16-bit host (winevdm.exe) with a 64 MB stack instead of 2 MB.
# Wine 11 has a fault: when 16-bit code raises an exception between two stacks, it writes the record to the address SS:SP read as one
# number, about 0x02F70000. Nothing is there, so the program ends without a word. With a big idle stack that address is inside it.
import sys,struct
d=bytearray(open(sys.argv[1],'rb').read()); o=struct.unpack_from('<I',d,60)[0]+24
assert struct.unpack_from('<H',d,o)[0]==0x10b and struct.unpack_from('<I',d,o+72)[0]==0x200000
struct.pack_into('<I',d,o+72,0x4000000); open(sys.argv[2],'wb').write(d)
