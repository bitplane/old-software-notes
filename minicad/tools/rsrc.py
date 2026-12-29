#!/usr/bin/env python3
"""Read MiniCAD's .RSR and .OVL files: Macintosh resource-fork layout. usage: rsrc.py FILE [TYPE [ID]]"""
import sys, struct, collections

def read(path):
    d = open(path, 'rb').read()
    bo = '>'
    dataoff, mapoff, datalen, maplen = struct.unpack_from(bo + '4I', d, 0)
    m = mapoff
    typeoff, nameoff = struct.unpack_from(bo + 'HH', d, m + 24)
    tl = m + typeoff
    ntypes = struct.unpack_from(bo + 'h', d, tl)[0] + 1
    res = collections.OrderedDict()
    for t in range(ntypes):
        typ, n, ro = struct.unpack_from(bo + '4sHH', d, tl + 2 + 8 * t)
        items = []
        for i in range(n + 1):
            rid, noff, a, _ = struct.unpack_from(bo + 'hhII', d, tl + ro + 12 * i)
            off = dataoff + (a & 0xffffff)
            ln = struct.unpack_from(bo + 'I', d, off)[0]
            name = ''
            if noff != -1:
                p = m + nameoff + noff
                name = d[p + 1:p + 1 + d[p]].decode('cp1252', 'replace')
            items.append((rid, name, d[off + 4:off + 4 + ln]))
        res[typ.decode('latin1')] = items
    return res

if __name__ == '__main__':
    r = read(sys.argv[1])
    if len(sys.argv) == 2:
        for t, it in r.items():
            print(repr(t), len(it), [i for i, _, _ in it][:8])
    else:
        for rid, name, data in r[sys.argv[2]]:
            if len(sys.argv) < 4 or int(sys.argv[3]) == rid:
                print(rid, repr(name), len(data), data[:400])
