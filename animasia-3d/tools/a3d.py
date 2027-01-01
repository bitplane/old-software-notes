#!/usr/bin/env python3
"""usage: a3d.py FILE... ; reader of Animasia 3-D project files (ProDOS type $C5, aux $C008), layout in ../format.md.
Prints current time, then each object with its flags, points, edges, surfaces and attribute key records.
parse(bytes) returns the same as a dict."""
import re, struct, sys
TYPES = ['position', 'orientation', 'size', 'color', 'visible', 'ambient', 'body', 'highlight', 'gloss', 'opacity', 'intensity', 'fov', 'hlcolor']
NVAL = {'position': 3, 'orientation': 3, 'size': 3, 'color': 3, 'hlcolor': 3}
u16 = lambda d, p: struct.unpack_from('<H', d, p)[0]
u32 = lambda d, p: struct.unpack_from('<I', d, p)[0]
def fx(d, p, n=3): return tuple(v / 65536 for v in struct.unpack_from('<%di' % n, d, p))

def obj(d, p):
    """object whose name (u16 length + text) starts at p, or None if the bytes there are not one"""
    n = u16(d, p)
    if not 1 <= n <= 40 or p < 0x5a: return None
    name = d[p+2:p+2+n]
    if len(name) != n or not all(32 <= c < 127 or c >= 128 for c in name): return None
    q = p + 2 + n
    if q + 24 > len(d): return None
    S, P, E, A = struct.unpack_from('<4I', d, q)
    if not (13 <= A <= 20000 and 1 <= P <= 20000 and E <= 40000 and S <= 20000): return None
    q += 24
    if q + 16*P + 18*E > len(d): return None
    o = dict(name=name.decode('mac_roman'), at=p, flags=u32(d, p-90), id=u16(d, p-86), look=u16(d, p-80), inherit=u16(d, p-76),
             links=struct.unpack_from('<6I', d, p-70), points=[], edges=[], surfaces=[], attrs=[])
    for i in range(P):
        o['points'].append((u32(d, q), fx(d, q+4))); q += 16
    for i in range(E):
        o['edges'].append((u32(d, q+2), u32(d, q+6))); q += 18
    for i in range(S):
        head = d[q:q+20]; loops = u16(d, q+20); q += 22; ls = []
        if loops > 64: return None
        for k in range(loops):
            m = u16(d, q); q += 2
            if q + 8*m > len(d): return None
            ls.append([u32(d, q+8*j) for j in range(m)]); q += 8*m
        o['surfaces'].append(ls)
    seen = set()
    while q + 24 <= len(d):
        pad, typ, index, link, t = struct.unpack_from('<HHHHI', d, q)
        if pad or typ >= len(TYPES) or index in seen or not 0 < index <= 20000: break
        name_ = TYPES[typ]
        v = fx(d, q+12, NVAL.get(name_, 1))
        if name_ == 'visible': v = (u32(d, q+12) & 0xff,)
        o['attrs'].append((name_, t/65536, v, link)); q += 24; seen.add(index)
    if not o['attrs']: return None
    o['slots'] = A
    o['end'] = q
    return o

def parse(d):
    if d[:8] != b'Anmsa3D\0': raise ValueError('not an Animasia 3-D project')
    objs, p = [], 0x100
    while p < len(d) - 2:
        o = obj(d, p)
        if o: objs.append(o); p = o['end']
        else: p += 1
    return dict(time=u32(d, 0xa0)/65536, objects=objs)

def main():
    for path in sys.argv[1:]:
        d = open(path, 'rb').read()
        try: w = parse(d)
        except ValueError as e: print(path, e); continue
        print('%s: %d bytes, current time %.2f s, %d objects' % (path, len(d), w['time'], len(w['objects'])))
        names = [o['name'] for o in w['objects']]
        for o in w['objects']:
            parent = o['links'][1]
            print(' "%s" id %d flags %08x look %04x inherit %x group %d%s: %d points (first is the centre), %d edges, %d surfaces, %d key records' % (o['name'], o['id'], o['flags'], o['look'], o['inherit'], o['links'][0],
                  ' child of "%s"' % names[parent-1] if parent else '', len(o['points']), len(o['edges']), len(o['surfaces']), len(o['attrs'])))
            if not re.match(r'(Ambient|Directional|Main|Front|Right|Top|Diagonal|Ground|Anchor)$', o['name']) or o['name'] == 'Main':
                for f, x in o['points'][:6]: print('   point (%.3f, %.3f, %.3f) flag %08x' % (x + (f,)))
                if o['edges']: print('   edges', o['edges'][:8])
                if o['surfaces']: print('   surfaces', o['surfaces'][:4])
            for a, t, v, link in o['attrs']:
                print('   %-11s t=%.2f %s link %d' % (a, t, ' '.join('%.4g' % x for x in v), link))
if __name__ == '__main__': main()
