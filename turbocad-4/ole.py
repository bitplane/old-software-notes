"""ole.py FILE [STREAM] - list the streams of an OLE2 file, or show one as hex. Also: streams(bytes) -> {path: bytes}"""
import struct, sys
def streams(d):
    if d[:8] != bytes.fromhex('D0CF11E0A1B11AE1'): raise ValueError('not OLE2')
    ss = 1 << struct.unpack_from('<H', d, 30)[0]; ms = 1 << struct.unpack_from('<H', d, 32)[0]
    nfat, dirs, _, cut, mf, nmf, dif, nd = struct.unpack_from('<IIIIIIII', d, 44)
    sec = lambda n: d[(n+1)*ss:(n+2)*ss]
    fl = [x for x in struct.unpack_from('<109I', d, 76) if x < 0xFFFFFFFA]
    while dif < 0xFFFFFFFA and nd:
        t = struct.unpack('<%dI' % (ss//4), sec(dif)); fl += [x for x in t[:-1] if x < 0xFFFFFFFA]; dif = t[-1]; nd -= 1
    fat = [y for x in fl for y in struct.unpack('<%dI' % (ss//4), sec(x))]
    def chain(n, f, get):
        o = []; seen = 0
        while n < 0xFFFFFFFA and seen <= len(f): o.append(get(n)); n = f[n]; seen += 1
        return b''.join(o)
    mfat = struct.unpack('<%dI' % (nmf*ss//4), chain(mf, fat, sec)[:nmf*ss]) if nmf else ()
    dd = chain(dirs, fat, sec); ent = []
    for i in range(0, len(dd), 128):
        e = dd[i:i+128]; n = struct.unpack_from('<H', e, 64)[0]
        ent.append((e[:max(n-2, 0)].decode('utf-16le', 'replace'), e[66], *struct.unpack_from('<III', e, 68), struct.unpack_from('<I', e, 116)[0], struct.unpack_from('<I', e, 120)[0], e[80:96]))
    mini = chain(ent[0][5], fat, sec); out = {}
    def walk(i, pre):
        if i >= len(ent): return
        n, t, l, r, c, st, sz, cl = ent[i]; walk(l, pre)
        p = pre + n
        if t == 2: out[p] = (chain(st, mfat, lambda k: mini[k*ms:(k+1)*ms]) if sz < cut else chain(st, fat, sec))[:sz]
        elif t == 1: out[p + '/'] = cl; walk(c, p + '/')
        walk(r, pre)
    walk(ent[0][4], ''); out['/'] = ent[0][7]; return out
def dump(b, n=None):
    for i in range(0, len(b[:n]), 16):
        r = b[i:min(i+16, n or len(b))]; print('%05x  %-47s  %s' % (i, r.hex(' '), ''.join(chr(c) if 32 <= c < 127 else '.' for c in r)))
if __name__ == '__main__':
    s = streams(open(sys.argv[1], 'rb').read())
    if len(sys.argv) > 2: dump(s[sys.argv[2]])
    else:
        for k, v in s.items(): print('%7d %r' % (len(v), k))
