#!/usr/bin/env python3
"""mkcfg.py IN.cfg OUT.cfg ROMNAME : put roms/general/ROMNAME.rom in slot 12 (B, B+) or 4 (Master)."""
import sys, re
src, dst, rom = sys.argv[1:4]
import os
slot = os.environ.get('SLOT','12')
out, sect = [], ''
for line in open(src):
    s = line.strip()
    if s.startswith('['):
        sect = s
        out.append(line)
        if sect in ('[model_05]', '[model_08]', '[model_16]'): out.append('rom%s=%s\n' % (slot, rom))
        if sect == '[model_10]': out.append('rom04=%s\n' % rom)
        continue
    if s.startswith(('ledlocation=','ledvisibility=')): line = s.split('=')[0] + '=0\n'
    if s.startswith('key_logical='): line = 'key_logical=true\n'
    if s.startswith('mouse_amx='): line = 'mouse_amx=%s\n' % os.environ.get('MOUSE','false')
    if s.startswith(('sndinternal=', 'sndddnoise=', 'sndbeebsid=', 'sndmusic5000=', 'sndtape=')):
        line = s.split('=')[0] + '=false\n'
    out.append(line)
open(dst, 'w').write(''.join(out))
