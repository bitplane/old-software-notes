#!/usr/bin/env python3
"""epanet_net.py FILE.net [--tokens] - read an EPANET 2 project file (network and map only)."""
import struct, sys

def extended(b):
    m = int.from_bytes(b[:8], 'little'); e = int.from_bytes(b[8:10], 'little')
    sign, e = (-1 if e >> 15 else 1), e & 0x7fff
    return sign * m * 2.0 ** (e - 16383 - 63) if m else 0.0

def tokens(d):
    """Delphi TWriter value stream -> list of (kind, value)."""
    p, out = 0, []
    while p < len(d):
        t = d[p]; p += 1
        if t == 6:   n = d[p]; out.append(('s', d[p+1:p+1+n].decode('cp1252', 'replace'))); p += 1 + n
        elif t == 2: out.append(('i', struct.unpack_from('<b', d, p)[0])); p += 1
        elif t == 3: out.append(('i', struct.unpack_from('<h', d, p)[0])); p += 2
        elif t == 4: out.append(('i', struct.unpack_from('<i', d, p)[0])); p += 4
        elif t == 5: out.append(('f', extended(d[p:p+10]))); p += 10
        elif t in (12, 20):                                    # long string; 20 = UTF-8 (any non-ASCII text)
            n = struct.unpack_from('<i', d, p)[0]
            out.append(('s', d[p+4:p+4+n].decode('utf-8' if t == 20 else 'cp1252', 'replace'))); p += 4 + n
        elif t == 18:                                          # UTF-16 string (not seen)
            n = struct.unpack_from('<i', d, p)[0]
            out.append(('s', d[p+4:p+4+2*n].decode('utf-16-le', 'replace'))); p += 4 + 2 * n
        elif t in (8, 9): out.append(('b', t == 9))
        elif t == 1: out.append(('[', None))
        elif t == 0: out.append((']', None))
        else: out.append(('?', t))          # seen only in the display settings near the end
    return out

def read(path):
    tk = tokens(open(path, 'rb').read()); i = [0]
    def nxt(kind=None):
        k, v = tk[i[0]]; i[0] += 1
        if kind and k != kind: raise ValueError('token %d: wanted %s, got %s %r' % (i[0]-1, kind, k, v))
        return v
    def lst():
        nxt('['); out = []
        while tk[i[0]][0] != ']': out.append(nxt())
        nxt(); return out
    def many(): return [nxt('s') for _ in range(nxt('i'))]
    if nxt('s') != '<EPANET2>': raise ValueError('not an EPANET 2 .net file')
    r = {'version': nxt('i'), 'counters': []}
    while tk[i[0]][0] == 'i': r['counters'].append(nxt())
    r['title'] = nxt('s'); r['notes'] = lst()
    r['options'] = many(); nxt('b')
    r['patterns'] = [dict(id=nxt('s'), comment=nxt('s'), values=lst()) for _ in range(nxt('i'))]
    r['curves'] = [dict(id=nxt('s'), comment=nxt('s'), type=nxt('s'), x=lst(), y=lst()) for _ in range(nxt('i'))]
    def node(): return dict(id=nxt('s'), x=nxt('f'), y=nxt('f'), props=many())
    r['junctions'] = []
    for _ in range(nxt('i')):
        n = node(); n['demands'] = lst(); r['junctions'].append(n)
    r['reservoirs'] = [node() for _ in range(nxt('i'))]
    r['tanks'] = [node() for _ in range(nxt('i'))]
    def link():
        l = dict(id=nxt('s'), start=nxt('s'), end=nxt('s'))
        l['vertices'] = [(nxt('f'), nxt('f')) for _ in range(nxt('i'))]
        l['props'] = many(); return l
    for kind in ('pipes', 'pumps', 'valves'):
        r[kind] = [link() for _ in range(nxt('i'))]
    r['controls'], r['rules'] = lst(), lst()
    r['labels'] = []
    for _ in range(nxt('i')):
        l = dict(text=nxt('s'), x=nxt('f'), y=nxt('f'), anchor=nxt('s'), font=nxt('s'), size=nxt('i'),
                 bold=nxt('b'), italic=nxt('b'))
        l['meter_type'] = nxt('i'); l['meter_id'] = nxt('s')     # 0 none, 1 node
        r['labels'].append(l)
    r['dimensions'] = [nxt('f') for _ in range(4)]
    r['map_units'] = nxt('i')
    r['backdrop_file'] = nxt('s')
    # display settings that follow: 2 floats (backdrop offset), 16 booleans, then integers. Only these are identified:
    v = [t[1] for t in tk[i[0]:i[0] + 23]]
    r['backdrop_offset'] = v[0:2]
    r['map_options'] = dict(node_ids=v[2], link_ids=v[6], node_size=v[21] + 1, background=v[22])
    return r

if __name__ == '__main__':
    if '--tokens' in sys.argv:
        for k, v in tokens(open(sys.argv[1], 'rb').read()): print(k, '' if v is None else repr(v))
        sys.exit()
    r = read(sys.argv[1])
    print('version', r['version'], 'units', r['options'][0], 'headloss', r['options'][1], 'dimensions', r['dimensions'])
    print('title', repr(r['title']), 'notes', r['notes'], 'backdrop', repr(r['backdrop_file']), 'map options', r['map_options'])
    for k in ('controls', 'rules'):
        for line in r[k]: print(k, line)
    for k in ('patterns', 'curves', 'junctions', 'reservoirs', 'tanks', 'pipes', 'pumps', 'valves', 'labels'):
        for o in r[k]:
            o = dict(o)
            if 'props' in o:
                p = o.pop('props')
                while p and p[-1] == '': p.pop()
                o['props'] = p
            print(k[:-1], ' '.join('%s=%s' % (a, ('%.2f' % b) if isinstance(b, float) else b) for a, b in o.items()))
