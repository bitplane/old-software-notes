#!/usr/bin/env python3
"""helpdump.py V2D.HLP OUT.txt : dump the pages of VersaCAD's help file.
Layout: u16 count, count x (u32 offset, u8 lines), then NUL-ended lines."""
import struct, sys
d = open(sys.argv[1], 'rb').read()
n = struct.unpack_from('<H', d, 0)[0]
ent = [struct.unpack_from('<IB', d, 2 + 5*i) for i in range(n)]
pages = {}
for i, (off, lines) in enumerate(ent):
    pages.setdefault((off, lines), []).append(i)
with open(sys.argv[2], 'w') as f:
    for (off, lines), ids in sorted(pages.items()):
        p, out = off, []
        for _ in range(lines):
            e = d.find(b'\0', p)
            if e < 0: break
            out.append(d[p:e].decode('cp437')); p = e + 1
        f.write(f'===== page at {off:#x}, entries {ids[:12]}{" ..." if len(ids) > 12 else ""}\n')
        f.write('\n'.join(out) + '\n')
print(n, 'entries,', len(pages), 'distinct pages')
