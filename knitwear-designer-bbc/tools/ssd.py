#!/usr/bin/env python3
"""DFS single-sided disc images.
ssd.py new IMG [TITLE] | ssd.py ls IMG | ssd.py get IMG OUTDIR (files plus .inf: load exec length)
ssd.py put IMG NAME FILE [load [exec]] (hex)"""
import sys, os
def cat(d):
    n = d[0x105] // 8
    for i in range(n):
        a = d[8+8*i:16+8*i]; b = d[0x108+8*i:0x110+8*i]
        name = chr(a[7] & 127) + '.' + bytes(c & 127 for c in a[:7]).decode('latin1').rstrip()
        m = b[6]
        load = b[0] | b[1] << 8 | (m >> 2 & 3) << 16
        ex = b[2] | b[3] << 8 | (m >> 6 & 3) << 16
        ln = b[4] | b[5] << 8 | (m >> 4 & 3) << 16
        sec = b[7] | (m & 3) << 8
        yield name, load, ex, ln, sec
cmd, img = sys.argv[1], sys.argv[2]
if cmd == 'new':
    d = bytearray(80*10*256)
    t = (sys.argv[3] if len(sys.argv) > 3 else 'TEST').ljust(12, '\0').encode()
    d[0:8] = t[:8]; d[0x100:0x104] = t[8:12]
    d[0x106] = 800 >> 8; d[0x107] = 800 & 255
    open(img, 'wb').write(d); sys.exit()
d = bytearray(open(img, 'rb').read())
if cmd == 'ls':
    for name, load, ex, ln, sec in cat(d):
        print('%-10s load %05X exec %05X len %5d sector %d' % (name, load, ex, ln, sec))
elif cmd == 'get':
    os.makedirs(sys.argv[3], exist_ok=True)
    for name, load, ex, ln, sec in cat(d):
        safe = ''.join(c if c.isalnum() or c in '.$_-' else '_' for c in name)
        open(os.path.join(sys.argv[3], safe), 'wb').write(d[sec*256:sec*256+ln])
        open(os.path.join(sys.argv[3], safe + '.inf'), 'w').write('%s %06X %06X %06X\n' % (name, load, ex, ln))
elif cmd == 'put':
    name, data = sys.argv[3], open(sys.argv[4], 'rb').read()
    load = int(sys.argv[5], 16) if len(sys.argv) > 5 else 0
    ex = int(sys.argv[6], 16) if len(sys.argv) > 6 else load
    dr, _, nm = name.rpartition('.')
    d.extend(bytes(max(0, 800*256 - len(d))))
    n = d[0x105] // 8
    sec = max([2] + [s + (l + 255)//256 for _, _, _, l, s in cat(d)])
    a = nm.ljust(7).encode() + (dr or '$').encode()
    m = (ex >> 16 & 3) << 6 | (len(data) >> 16 & 3) << 4 | (load >> 16 & 3) << 2 | sec >> 8
    b = bytes([load & 255, load >> 8 & 255, ex & 255, ex >> 8 & 255, len(data) & 255, len(data) >> 8 & 255, m, sec & 255])
    d[0x10:0x10+8*n] = d[8:8+8*n]; d[0x110:0x110+8*n] = d[0x108:0x108+8*n]
    d[8:16] = a; d[0x108:0x110] = b; d[0x105] = 8*(n+1)
    d[sec*256:sec*256+len(data)] = data
    open(img, 'wb').write(d)
