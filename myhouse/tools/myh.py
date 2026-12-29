#!/usr/bin/env python3
"""List the streams of a myHouse .myh file (an OLE2 compound file).  Usage: python3 -I myh.py FILE.myh"""
import struct, sys

def streams(d):
    assert d[:8] == bytes.fromhex('d0cf11e0a1b11ae1'), 'not an OLE2 file'
    ss, mss = 1 << struct.unpack_from('<H', d, 30)[0], 1 << struct.unpack_from('<H', d, 32)[0]
    ndir, cutoff = struct.unpack_from('<I', d, 48)[0], struct.unpack_from('<I', d, 56)[0]
    sec = lambda n: d[(n + 1) * ss:(n + 2) * ss]
    difat = list(struct.unpack_from('<109I', d, 76))
    nxt = struct.unpack_from('<I', d, 68)[0]
    while nxt < 0xFFFFFFFA:
        v = struct.unpack('<%dI' % (ss // 4), sec(nxt)); difat += v[:-1]; nxt = v[-1]
    fat = []
    for n in difat:
        if n < 0xFFFFFFFA:
            fat += struct.unpack('<%dI' % (ss // 4), sec(n))
    def chain(n):
        seen = 0
        while n < 0xFFFFFFFA and seen <= len(fat):
            yield n; n = fat[n]; seen += 1
    dirs = b''.join(sec(n) for n in chain(ndir))
    ents = []
    for o in range(0, len(dirs), 128):
        ln = struct.unpack_from('<H', dirs, o + 64)[0]
        name = dirs[o:o + max(ln - 2, 0)].decode('utf-16le', 'replace')
        typ = dirs[o + 66]
        left, right, child = struct.unpack_from('<III', dirs, o + 68)
        start, size = struct.unpack_from('<II', dirs, o + 116)
        ents.append((name, typ, left, right, child, start, size))
    def walk(i, path):
        if i >= len(ents):
            return
        name, typ, left, right, child, start, size = ents[i]
        yield from walk(left, path)
        yield path + name, typ, size
        if typ == 1:
            yield from walk(child, path + name + '/')
        yield from walk(right, path)
    yield from walk(ents[0][4], '')

if __name__ == '__main__':
    for path, typ, size in streams(open(sys.argv[1], 'rb').read()):
        print('%s%s' % (path, '/' if typ == 1 else '\t%d' % size))
