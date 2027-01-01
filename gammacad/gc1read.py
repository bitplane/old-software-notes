#!/usr/bin/env python3
"""gc1read.py FILE... - read a GammaCAD PRO 2.x/3.00 drawing or symbol (.gc1, .sym), plain or inside an OLE compound file.
Prints the header settings, layers, blocks and objects as JSON. read(path) gives the same as a dict. See format.md."""
import sys, struct, json

def ole_contents(d):
    if d[:8] != bytes.fromhex('d0cf11e0a1b11ae1'): return d
    ss = 1 << struct.unpack_from('<H', d, 30)[0]; ms = 1 << struct.unpack_from('<H', d, 32)[0]
    sec = lambda n: d[(n+1)*ss:(n+2)*ss]
    nfat, dirstart = struct.unpack_from('<II', d, 44); cut, mfstart, _, dif, _ = struct.unpack_from('<5I', d, 56)
    difat = list(struct.unpack_from('<109I', d, 76))
    while dif < 0xfffffffa:
        b = struct.unpack('<%dI' % (ss//4), sec(dif)); difat += b[:-1]; dif = b[-1]
    fat = [x for n in difat[:nfat] for x in struct.unpack('<%dI' % (ss//4), sec(n))]
    def chain(n, table, get):
        out = b''; seen = set()
        while n < 0xfffffffa and n not in seen: seen.add(n); out += get(n); n = table[n]
        return out
    dirs = chain(dirstart, fat, sec); ents = {}
    for i in range(0, len(dirs), 128):
        e = dirs[i:i+128]; n = struct.unpack_from('<H', e, 64)[0]
        if n: ents[e[:n-2].decode('utf-16le')] = (e[66],) + struct.unpack_from('<II', e, 116)
    mini = chain(ents['Root Entry'][1], fat, sec); m = chain(mfstart, fat, sec)
    mfat = struct.unpack('<%dI' % (len(m)//4), m)
    _, start, size = ents['Contents']
    if size < cut: return chain(start, mfat, lambda n: mini[n*ms:(n+1)*ms])[:size]
    return chain(start, fat, sec)[:size]

def string(b, at):
    n = struct.unpack_from('<H', b, at)[0]
    return b[at+2:at+2+n].split(b'\0')[0].decode('cp1252'), at+2+n

def header(d):
    u = lambda a: struct.unpack_from('<H', d, a)[0]; f = lambda a, n=1: list(struct.unpack_from('<%dd' % n, d, a))
    h = dict(version=d[:30].rstrip().decode('ascii'), plot_scale=f(32)[0], view=f(40, 4), extents=f(72, 4), page_origin=f(104, 2),
             grid_origin=f(120, 2), grid_step=f(136, 2), grid_shown=d[152], number_format=u(163), decimals=u(165),
             denominator=u(167), decimal_point=chr(d[169]), metric=d[170])
    h['layer'], a = string(d, 176); h['printer'], a = string(d, a)
    # the start of Windows' DEVMODE, from dmOrientation on
    names = ('orientation', 'paper_size', 'paper_length', 'paper_width', 'scale', 'source')
    h['paper'] = dict(zip(names, struct.unpack_from('<6H', d, a)))
    return h

def records(d):
    new = d[13:14] >= b'3'; i = 32 + struct.unpack_from('<H', d, 30)[0]
    while i + 4 <= len(d):
        if new: n, t = struct.unpack_from('<IH', d, i); h = 6
        else: n, t = struct.unpack_from('<HH', d, i); h = 4
        if n < h or i + n > len(d): raise ValueError('bad record length at %d' % i)
        yield i, t, d[i+h:i+n]
        i += n
    if i != len(d): raise ValueError('bytes left over at %d' % i)

def read(path):
    d = ole_contents(open(path, 'rb').read())
    if not d.startswith(b'GammaCAD PRO '): raise ValueError('not a GammaCAD PRO 2.x/3.00 file')
    v3 = d[13:14] >= b'3'
    out = dict(header=header(d), layers={}, fonts={}, blocks={}, unknown=[], dxf_values=0)
    block = owner = None
    D = lambda b, a, n=1: [round(x, 12) for x in struct.unpack_from('<%dd' % n, b, a)]
    H = lambda b, a: struct.unpack_from('<H', b, a)[0]
    for at, t, b in records(d):
        if t == 4:
            name, a = string(b, 0); block = []; out['blocks'][name] = dict(base=D(b, a, 2), objects=block); owner = None
        elif t == 14:
            name, a = string(b, 3); fl = b[0]
            out['layers'][H(b, 1)] = dict(name=name, on=bool(fl & 4), locked=bool(fl & 8), prints=bool(fl & 16))
        elif t == 13: out['fonts'][H(b, 0)] = b[(30 if v3 else 20):].split(b'\0')[0].decode('cp1252')
        elif t == 21:
            if owner is None: raise ValueError('vertex without a list at %d' % at)
            owner['vertices'].append(D(b, 6, 2))
        elif t in (5, 20): pass
        elif t == 15: out['dxf_values'] += 1
        elif t in (17, 18): pass
        elif t == 99: owner = None
        elif t in (1, 2, 3, 6, 7, 8, 19, 22, 25):
            o = dict(layer=H(b, 0), color='#%02x%02x%02x' % tuple(b[2:5]), at=D(b, 6, 2))
            if t in (1, 2, 6, 19): o.update(linetype=H(b, 22), width=D(b, 24)[0])
            if t == 1: o.update(type='line', to=D(b, 32, 2))
            elif t == 2: o.update(type='arc', start=D(b, 32)[0], end=D(b, 40)[0], radius=D(b, 48)[0])
            elif t == 6: o.update(type='circle', radius=D(b, 32)[0])
            elif t == 3:
                name, a = string(b, 22); o.update(type='insert', name=name, angle=D(b, a)[0], scale=D(b, a+8, 2))
            elif t == 7: o.update(type='point', kind=H(b, 22), size=D(b, 24)[0])
            elif t == 19: o.update(type='polyline', closed=H(b, 32), vertices=[])
            elif t == 22: o.update(type='fill', kind=struct.unpack_from('<h', b, 22)[0], vertices=[])
            elif t == 25: o.update(type='bitmap', scaled=H(b, 22), to=D(b, 24, 2))
            else:
                a = 40 if v3 else 32
                o.update(type='text', font=struct.unpack_from('<h', b, 22)[0], height=D(b, 24)[0], widthfactor=D(b, 32)[0] if v3 else 0,
                         angle=D(b, a)[0], orientation=D(b, a+8)[0], justify=H(b, a+16))
                o['text'], _ = string(b, a+18)
            block.append(o); owner = o if t in (19, 22) else owner
        else: out['unknown'].append([at, t, len(b)])
    return out

if __name__ == '__main__':
    for p in sys.argv[1:]:
        print(p); print(json.dumps(read(p), indent=1))
