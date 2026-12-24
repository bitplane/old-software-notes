#!/usr/bin/env python3
"""dcdump.py FILE [-s] [-a] - list a DesignCAD .dc or .dcd drawing: its streams (-s) and the tags of its Contents.
Without -a, only the objects are shown. Reads OLE2 by itself."""
import sys, struct
def ole(b):
    U = lambda o, n=1: struct.unpack_from('<%dI' % n, b, o)
    assert b[:8] == bytes.fromhex('d0cf11e0a1b11ae1'), 'not OLE2'
    ss = 1 << struct.unpack_from('<H', b, 30)[0]; ms = 1 << struct.unpack_from('<H', b, 32)[0]
    nfat, dirs, cut, mfat, nm, dif, nd = U(44)[0], U(48)[0], U(56)[0], U(60)[0], U(64)[0], U(68)[0], U(72)[0]
    sec = lambda s: b[(s + 1) * ss:(s + 2) * ss]
    fl = list(U(76, 109))
    while dif < 0xfffffff0:
        x = struct.unpack('<%dI' % (ss // 4), sec(dif)); fl += x[:-1]; dif = x[-1]
    fat = []
    for s in fl[:nfat]:
        fat += struct.unpack('<%dI' % (ss // 4), sec(s))
    def chain(s, f, get):
        o = []
        while s < 0xfffffff0 and len(o) < len(f) + 1: o.append(get(s)); s = f[s]
        return b''.join(o)
    d = chain(dirs, fat, sec); mf = chain(mfat, fat, sec); mf = struct.unpack('<%dI' % (len(mf) // 4), mf)
    mini = None; out = {}
    ents = []
    for i in range(0, len(d), 128):
        e = d[i:i + 128]; n = struct.unpack_from('<H', e, 64)[0]
        ents.append((e[:max(0, n - 2)].decode('utf-16le', 'replace'), e[66], *struct.unpack_from('<3I', e, 68), *struct.unpack_from('<2I', e, 116)))
    root = ents[0]; mini = chain(root[5], fat, sec)
    def walk(i, path):
        if i >= len(ents): return
        n, t, l, r, c, s, z = ents[i]
        walk(l, path)
        if t == 2:
            out[path + n] = (chain(s, fat, sec) if z >= cut else chain(s, mf, lambda k: mini[k * ms:(k + 1) * ms]))[:z]
        elif t == 1: walk(c, path + n + '/')
        walk(r, path)
    walk(root[4], ''); return out
def tags(b):
    o = 0; n = len(b)
    while o + 2 <= n:
        at = o; t = struct.unpack_from('<H', b, o)[0]; o += 2; k = t // 1000
        if t < 1000: v = None
        elif k == 1: v = struct.unpack_from('<d', b, o)[0]; o += 8
        elif k == 2: v = struct.unpack_from('<3d', b, o); o += 24
        elif k == 3:
            c = struct.unpack_from('<H', b, o)[0]; o += 2; m = 3 if t < 3600 else 4
            v = [struct.unpack_from('<%dd' % m, b, o + 8 * m * i) for i in range(c)]; o += 8 * m * c
        elif k == 4: v = b[o]; o += 1
        elif k == 5: c = struct.unpack_from('<H', b, o)[0]; v = b[o + 2:o + 2 + c]; o += 2 + c
        elif k == 6: v = struct.unpack_from('<H', b, o)[0]; o += 2
        elif k == 7: v = struct.unpack_from('<I', b, o)[0]; o += 4
        elif k == 8: v = b[o:o + 8].hex(); o += 8
        else: yield at, t, 'UNKNOWN ' + b[at:at + 40].hex(); return
        yield at, t, v
        if t == 999: yield o, 'left', b[o:].hex()[:200] if o < n else ''; return
def show(v):
    if v is None: return ''
    if isinstance(v, float): return '%.10g' % v
    if isinstance(v, tuple): return '(' + ' '.join('%.10g' % x for x in v) + ')'
    if isinstance(v, list): return ' '.join(show(x) for x in v)
    if isinstance(v, bytes): return repr(v.decode('latin1'))
    return str(v)
if __name__ == '__main__':
    S = ole(open(sys.argv[1], 'rb').read())
    if '-s' in sys.argv:
        for k, v in S.items(): print('stream %-30r %7d  %s' % (k, len(v), v[:24].hex()))
    line = []; inobj = False
    for at, t, v in tags(S['Contents']):
        if t == 100: inobj = True; print('OBJECT')
        if inobj or '-a' in sys.argv: print('   ', t, show(v))
        if t == 101: inobj = False
