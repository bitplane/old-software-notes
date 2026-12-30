#!/usr/bin/env python3
"""cpcdsk.py new IMAGE.dsk | cpcdsk.py IMAGE.dsk [get OUTDIR] - make, list or extract a CPC data/system format disk (DSK or extended DSK, side 0)."""
import sys, os
def sectors(path):
    d = open(path,'rb').read(); ext = d[:8] == b'EXTENDED'
    nt, ns = d[0x30], d[0x31]; off = 0x100; tracks = []
    for i in range(nt*ns):
        size = d[0x34+i]*256 if ext else d[0x32] + 256*d[0x33]
        if not size: tracks.append({}); continue
        h = d[off:off+256]; p = off+256; t = {}
        for k in range(h[0x15]):
            e = h[0x18+8*k:0x20+8*k]
            n = (e[6] | e[7]<<8) if ext else 128 << h[0x14]
            t[e[2]] = d[p:p+n]; p += n
        tracks.append(t); off += size
    return tracks[::ns]
def files(path):
    tr = sectors(path); first = min(tr[0]) if tr[0] else 0
    res = {0xC1:0, 0x41:2}.get(first & 0xC1, 0)
    data = b''.join(tr[t][s] for t in range(res, len(tr)) for s in sorted(tr[t]))
    out = {}
    for i in range(64):
        e = data[32*i:32*i+32]
        if len(e) < 32 or e[0] > 15: continue
        name = bytes(c & 0x7f for c in e[1:9]).decode('latin1').rstrip(); x = bytes(c & 0x7f for c in e[9:12]).decode('latin1').rstrip()
        if not all(32 <= ord(c) < 127 for c in name+x): continue
        out.setdefault((e[0], name+('.'+x if x else '')), []).append((e[12] + 32*e[14], e[15], e[16:32]))
    res_files = {}
    for k, ex in out.items():
        b = b''
        for n, rc, al in sorted(ex):
            chunk = b''.join(data[1024*a:1024*(a+1)] for a in al if a)
            b += chunk[:rc*128]
        res_files[k] = b
    return first, res_files
def blank(path):
    """a formatted, empty 40-track data-format disk"""
    h = b'EXTENDED CPC DSK File\r\nDisk-Info\r\n' + b'cpcdsk        ' + bytes([40,1,0,0]) + bytes([0x13]*40)
    d = h.ljust(256, b'\0')
    for t in range(40):
        th = b'Track-Info\r\n' + bytes(4) + bytes([t,0,0,0,2,9,0x4e,0xe5])
        th += b''.join(bytes([t,0,0xc1+i,2,0,0,0,2]) for i in (0,5,1,6,2,7,3,8,4))
        d += th.ljust(256, b'\0') + b'\xe5'*4608
    open(path,'wb').write(d)
if __name__ == '__main__':
    if sys.argv[1] == 'new':
        blank(sys.argv[2]); sys.exit()
    first, f = files(sys.argv[1])
    print('first sector &%02X, %d files:' % (first, len(f)), ' '.join('%s%s(%d)' % (('%d:'%u) if u else '', n, len(b)) for (u,n), b in sorted(f.items())))
    if len(sys.argv) > 3 and sys.argv[2] == 'get':
        os.makedirs(sys.argv[3], exist_ok=True)
        for (u,n), b in f.items():
            open(os.path.join(sys.argv[3], os.path.basename(n.replace('/','_'))), 'wb').write(b)
