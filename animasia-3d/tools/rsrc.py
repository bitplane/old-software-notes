#!/usr/bin/env python3
"""usage: rsrc.py FILE.rsrc OUT.txt ; menus, strings and dialog texts of a IIGS resource fork"""
import struct, sys, re
d = open(sys.argv[1], 'rb').read()
ver, off, size = struct.unpack('<III', d[:12]); m = d[off:off+size]
p = struct.unpack('<H', m[14:16])[0]; R = {}
while p + 20 <= len(m):
    t, i, o, a, s, h = struct.unpack('<HIIHII', m[p:p+20]); p += 20
    if t: R[(t, i)] = d[o:o+s]
def ps(i):
    b = R.get((0x8006, i), b'\0'); return b[1:1+b[0]].decode('mac_roman').replace('\r', '/')
out = []
for (t, i), b in sorted(R.items()):
    if t == 0x8009:
        _, mid, fl, title = struct.unpack('<HHHI', b[:10])
        out.append('MENU %d flags %04x "%s"' % (mid, fl, ps(title)))
        for k in range(10, len(b) - 3, 4):
            r = struct.unpack('<I', b[k:k+4])[0]
            if not r: break
            it = R.get((0x800A, r))
            if not it: out.append('   ? %x' % r); continue
            _, iid, c, ac, chk, f, tr = struct.unpack('<HHBBHHI', it[:14])
            out.append('   %d "%s" key=%s flags=%04x' % (iid, ps(tr), chr(c) if c else '', f))
for t, name in ((0x8006, 'PSTRING'), (0x800B, 'TEXT'), (0x8015, 'ALERT')):
    out.append('=== ' + name)
    for (tt, i), b in sorted(R.items()):
        if tt == t:
            s = ps(i) if t == 0x8006 else b.decode('mac_roman', 'replace').replace('\r', ' / ')
            s = re.sub('\x01.{3}|[\x00-\x1f]', lambda x: '', s) if t != 0x8006 else s
            out.append('%x %s' % (i, s))
open(sys.argv[2], 'w').write('\n'.join(out) + '\n')
