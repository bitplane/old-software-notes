#!/usr/bin/env python3
"""mb.py FILE.bin OUT.rsrc OUT.data : split MacBinary."""
import sys,struct
d=open(sys.argv[1],'rb').read(); dl,rl=struct.unpack('>II',d[83:91]); p=128+((dl+127)&~127)
open(sys.argv[2],'wb').write(d[p:p+rl]); open(sys.argv[3],'wb').write(d[128:128+dl])
