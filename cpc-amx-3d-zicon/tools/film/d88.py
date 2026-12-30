"""d88.py to IN.dsk OUT.d88 | from IN.d88 OUT.dsk    CPC data disks (9x512, one side) between .dsk and the .d88 that MAME can write."""
import sys
from struct import pack, unpack
m, a, b = sys.argv[1:]
d = open(a, 'rb').read()
if m == 'to':
    ext = d[:8] == b'EXTENDED'; n = min(d[0x30], 40); o = 0x100; tr = []
    for t in range(n):
        size = d[0x34 + t] * 256 if ext else d[0x32] + 256 * d[0x33]
        p = o + 256; s = b''; k = d[o + 0x15]
        for i in range(k):
            e = d[o + 0x18 + 8 * i:o + 0x20 + 8 * i]
            s += bytes(e[:4]) + pack('<H', k) + bytes(8) + pack('<H', 512) + d[p:p + 512]; p += 512
        tr.append(s); o += size
    h = bytes(17) + bytes(9) + b'\0' + b'\0'; tab = []; pos = 0x2b0; body = b''
    for i in range(164):
        if i % 2 == 0 and i // 2 < n: tab.append(pos); body += tr[i // 2]; pos += len(tr[i // 2])
        else: tab.append(0)
    open(b, 'wb').write(h + pack('<I', pos) + pack('<164I', *tab) + body)
else:
    tab = unpack('<164I', d[0x20:0x2b0]); size = unpack('<I', d[0x1c:0x20])[0]; tr = {}
    for t in tab:
        if not t or t >= size: continue
        k = unpack('<H', d[t + 4:t + 6])[0]; p = t
        for i in range(k):
            if p + 16 > len(d): break
            c, h, r, nn = d[p:p + 4]; l = unpack('<H', d[p + 14:p + 16])[0]
            tr.setdefault(c, {})[r] = d[p + 16:p + 16 + l]; p += 16 + l
    out = b'MV - CPCEMU Disk-File\r\nDisk-Info\r\n' + b'\0' * 14
    out = out[:0x30].ljust(0x30, b'\0') + bytes([40, 1]) + pack('<H', 0x1300); out = out.ljust(256, b'\0')
    for t in range(40):
        ids = [0xC1 + i for i in (0, 5, 1, 6, 2, 7, 3, 8, 4)]
        h = b'Track-Info\r\n'.ljust(16, b'\0') + bytes([t, 0, 0, 0, 2, 9, 0x4e, 0xe5]) + b''.join(bytes([t, 0, i, 2, 0, 0, 0, 0]) for i in ids)
        out += h.ljust(256, b'\0') + b''.join(tr.get(t, {}).get(i, b'\xe5' * 512) for i in ids)
    open(b, 'wb').write(out)
