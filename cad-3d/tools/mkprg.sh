#!/bin/bash
# mkprg.sh - builds MEDFIX.PRG from medfix.s with the m68k tools
cd ~/tmp/cad-3d-learn; m68k-linux-gnu-as -m68000 -o medfix.o tools/medfix.s && m68k-linux-gnu-objcopy -O binary -j .text medfix.o medfix.bin && python3 -c "
import struct; t=open('medfix.bin','rb').read(); open('MEDFIX.PRG','wb').write(struct.pack('>HIIIIIIH',0x601a,len(t),0,32100,0,0,0,0)+t+bytes(4)); print(len(t),'bytes')"
