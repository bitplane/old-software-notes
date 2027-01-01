#!/usr/bin/env python3
"""Reader for hamaPatch 2.9 .hmp files: objects (points and spline curves), lights,
view B's camera, material names and first colour, material assignment.
usage: python3 -I hmp.py FILE.hmp...        See ../format.md for the layout."""
import struct, sys

class R:
    def __init__(s, d, p=0): s.d, s.p = d, p
    def take(s, n):
        if s.p + n > len(s.d): raise ValueError('file ends early at %d' % s.p)
        b = s.d[s.p:s.p+n]; s.p += n; return b
    def u8(s): return s.take(1)[0]
    def u32(s): return struct.unpack('<I', s.take(4))[0]
    def f32(s): return struct.unpack('<f', s.take(4))[0]
    def cs(s):                                   # MFC CString: u8 length (0xff: u16 follows)
        n = s.u8()
        if n == 255: n = struct.unpack('<H', s.take(2))[0]
        b = s.take(n)
        try: return b.decode('cp932')            # Japanese Windows
        except UnicodeDecodeError: return b.decode('cp1252', 'replace')

# the seven u32 after an object's colour
HEAD = ('no_shadow', 'export', 'unknown2', 'editable', 'show', 'unknown5', 'unknown6')
LIGHTS = ('point', 'spot', 'cylinder', 'area')

def read(data):
    r = R(data)
    if r.cs() != 'object_info': raise ValueError('not a hamaPatch file')
    objs = []
    for _ in range(r.u32()):
        o = dict(name=r.cs(), colour=tuple(r.take(4)[:3]))
        o['head'] = [r.u32() for _ in range(7)]
        o['flags'] = dict(zip(HEAD, o['head']))
        o['head_byte'] = r.u8(); o['head_32'] = r.u32(); o['head_byte2'] = r.u8()
        o['points'] = []
        for _ in range(r.u32()):
            x, y, z = r.f32(), r.f32(), r.f32(); o['points'].append((x, y, z, r.u32()))
        o['curves'] = []
        for _ in range(r.u32()):
            closed, extra, n = r.u32(), r.u32(), r.u32()
            o['curves'].append(dict(closed=closed, extra=extra,
                               verts=[(r.u32(), r.f32(), r.u32()) for _ in range(n)]))
        o['uses'] = [[(r.u32(), r.u32()) for _ in range(r.u32())] for _ in range(r.u32())]
        objs.append(o)
    return objs, r.p

def section(data, name, start=0):
    i = data.find(bytes([len(name)]) + name.encode(), start)
    if i < 0: raise ValueError('no section ' + name)
    return i + 1 + len(name)

def read_all(data):
    objs, end = read(data)
    out = dict(objects=objs, end=end, lights=[], materials=[])
    r = R(data, section(data, 'light_info', end))
    for _ in range(r.u32()):
        name = r.cs(); rec = r.take(140)
        u = lambda i: struct.unpack_from('<I', rec, i)[0]
        out['lights'].append(dict(name=name, position=struct.unpack_from('<3f', rec, 0),
            look_at=struct.unpack_from('<3f', rec, 12), type=u(24), colour=tuple(rec[28:31]),
            radius=struct.unpack_from('<f', rec, 32)[0], falloff=struct.unpack_from('<f', rec, 36)[0],
            shadowless=u(92)))
    r = R(data, section(data, 'material_info', r.p))
    n = r.u32(); wnd = section(data, 'wnd_info', r.p)
    p = r.p
    for _ in range(n):                           # record length not decoded: find each by name
        p = data.find(b'material_', p, wnd) - 1
        if p < 0: break
        q = p + 1 + data[p]
        m = dict(name=data[p+1:q].decode('cp932', 'replace'),
                 use_finish=struct.unpack_from('<I', data, q + 17)[0],
                 colour=tuple(data[q+26:q+29]),
                 filter=struct.unpack_from('<f', data, q + 30)[0],
                 transmit=struct.unpack_from('<f', data, q + 34)[0],
                 pigment=struct.unpack_from('<I', data, q + 451)[0])
        out['materials'].append(m); p = q + 500
    v = struct.unpack_from('<7f', data, wnd + 36)
    out['camera_b'] = dict(location=v[0:3], look_at=v[3:6], angle=v[6])
    r = R(data, section(data, 'material_axis', wnd))
    for i in range(r.u32()):                     # per object: name, used, 203 bytes of placing
        name, used = r.cs(), r.u8(); r.take(203)
        if i < len(objs): objs[i]['material'] = name if used else None
    return out

def v3(v): return ','.join('%g' % round(c, 3) for c in v)

def main():
    for f in sys.argv[1:]:
        data = open(f, 'rb').read()
        try:
            a = read_all(data)
        except (ValueError, struct.error) as e:
            print(f, 'ERROR', e); continue
        print('%s: %d bytes, %d object(s)' % (f, len(data), len(a['objects'])))
        for o in a['objects']:
            p = o['points']
            box = ['%g..%g' % (round(min(v[i] for v in p), 3), round(max(v[i] for v in p), 3)) for i in range(3)] if p else []
            print('  %r colour=%s show=%d export=%d editable=%d no_shadow=%d material=%s points=%d curves=%d (%d closed) extent=%s' % (
                  o['name'], o['colour'], o['flags']['show'], o['flags']['export'], o['flags']['editable'], o['flags']['no_shadow'],
                  o.get('material'), len(p), len(o['curves']), sum(c['closed'] for c in o['curves']), ' '.join(box)))
        for l in a['lights']:
            print('  light %r %s at %s look_at %s colour=%s shadowless=%d' % (l['name'], LIGHTS[l['type']] if l['type'] < 4 else l['type'],
                  v3(l['position']), v3(l['look_at']), l['colour'], l['shadowless']))
        for m in a['materials']:
            print('  material %r colour=%s filter=%.3f transmit=%.3f pigment=%d use_finish=%d' % (
                  m['name'], m['colour'], m['filter'], m['transmit'], m['pigment'], m['use_finish']))
        c = a['camera_b']
        print('  camera B: at %s look_at %s angle %g' % (v3(c['location']), v3(c['look_at']), c['angle']))

if __name__ == '__main__': main()
