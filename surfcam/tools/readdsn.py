"""readdsn.py FILE.dsn... - reads SURFCAM .dsn files as the 6.1 IGES converter writes them (see format.md)"""
import sys, struct

def u16(d, o): return struct.unpack_from('<H', d, o)[0]
def dbl(d, o, n): return list(struct.unpack_from('<%dd' % n, d, o))
def cstr(b): return b.split(b'\0')[0].decode('latin1')

def read(d):
    assert d[:4] == b'\xe5\xe5\x58\x02', 'not a .dsn'
    out = {'maker': cstr(d[0x24:0x2c]), 'layers': {}, 'entities': [], 'end': 0x5e}
    o = 0x5e
    while o < len(d):
        t = u16(d, o) & 0xff; hi = d[o+1]
        if t == 6:                                   # layer: number, 4 zero bytes, name
            out['layers'][u16(d, o+2)] = cstr(d[o+8:o+42]); o += 42; out['end'] = o; continue
        e = {'type': t, 'hi': hi, 'layer': d[o+2], 'colour': d[o+3], 'flags': struct.unpack_from('<I', d, o+4)[0]}
        b = o + 8
        if t == 1:   e.update(kind='point', p=dbl(d, b, 3)); o = b+24
        elif t == 2: e.update(kind='line', p1=dbl(d, b, 3), p2=dbl(d, b+24, 3)); o = b+48
        elif t == 7:
            v = dbl(d, b, 11)
            e.update(kind='arc', centre=v[0:3], normal=v[3:6], start=v[6:9], sweep=v[9], radius=v[10]); o = b+88
        elif t == 3:
            n = u16(d, b); v = dbl(d, b+2, 3*n)
            e.update(kind='polyline', points=[v[i:i+3] for i in range(0, 3*n, 3)]); o = b+2+24*n
        elif t == 8:
            n = u16(d, b); v = dbl(d, b+4, 5+7*n)
            e.update(kind='spline', head=v[:5], nodes=[(v[i:i+3], v[i+3:i+6], v[i+6]) for i in range(5, 5+7*n, 7)]); o = b+4+8*(5+7*n)
        elif t == 12:
            k, n = u16(d, b), u16(d, b+2); r = dbl(d, b+4, 4); v = dbl(d, b+36, n+k+4*n)
            e.update(kind='curve', order=k, n=n, range=r, knots=v[:n+k],
                     points=[v[n+k+3*i:n+k+3*i+3] for i in range(n)], weights=v[n+k+3*n:]); o = b+36+8*(n+k+4*n)
        elif t == 13:
            ku, kv, nu, nv = struct.unpack_from('<4H', d, b); m = nu*nv
            r = dbl(d, b+12, 6); c = nu+ku+nv+kv; v = dbl(d, b+60, c+4*m)
            e.update(kind='surface', orders=(ku, kv), n=(nu, nv), range=r, uknots=v[:nu+ku], vknots=v[nu+ku:c],
                     points=[v[c+3*i:c+3*i+3] for i in range(m)], weights=v[c+3*m:]); o = b+60+8*(c+4*m)
        else:
            e.update(kind='unknown', at=o); out['entities'].append(e); return out
        if o > len(d): e['kind'] = 'short'; out['entities'].append(e); return out
        out['entities'].append(e); out['end'] = o
    return out

def brief(e):
    r = lambda v: '(%s)' % ','.join('%g' % round(x, 7) for x in v)
    k = e['kind']; s = '%s L%d c%d' % (k, e['layer'], e['colour'])
    if k == 'point': s += ' ' + r(e['p'])
    if k == 'line': s += ' ' + r(e['p1']) + r(e['p2'])
    if k == 'arc': s += ' c%s n%s s%s sweep %g r %g' % (r(e['centre']), r(e['normal']), r(e['start']), round(e['sweep']*57.2957795, 3), e['radius'])
    if k == 'polyline': s += ' ' + ''.join(r(p) for p in e['points'])
    if k == 'spline': s += ' %d nodes %s..%s' % (len(e['nodes']), r(e['nodes'][0][0]), r(e['nodes'][-1][0]))
    if e['hi']: s += ' [flag %#x]' % e['hi']
    if k == 'curve': s += ' order %d n %d %s%s' % (e['order'], e['n'], ''.join(r(p) for p in e['points'][:4]), ' w%s' % r(e['weights']) if set(e['weights']) != {1} else '')
    if k == 'surface': s += ' orders %s n %s %s..%s' % (e['orders'], e['n'], r(e['points'][0]), r(e['points'][-1]))
    return s

if __name__ == '__main__':
    for f in sys.argv[1:]:
        d = open(f, 'rb').read(); x = read(d); es = x['entities']
        name = f.rsplit('/', 1)[-1]
        print('%-22s %4d ent, layers %s, %s%s' % (name, len(es), list(x['layers']), '; '.join(brief(e) for e in es[:3]),
              '' if x['end'] == len(d) else '  !! stopped at %#x of %#x' % (x['end'], len(d))))
