#!/usr/bin/env python3
"""dwread.py FILE... [-v] - read a DesignWorkshop .dw text model strictly to its last line and list what is in it.
Written from the page formats/d/designworkshop-model.md and our own files."""
import sys

class R:
    def __init__(s, path):
        raw = open(path, 'rb').read()
        s.eol = 'CRLF' if b'\r\n' in raw else 'CR' if b'\r' in raw else 'LF'
        t = raw.decode('cp1252' if s.eol == 'CRLF' else 'mac_roman', 'replace').replace('\r\n', '\n').replace('\r', '\n')
        s.l = t.split('\n'); s.i = 0
    def skip(s):
        while s.i < len(s.l) and not s.l[s.i].strip(): s.i += 1
    def peek(s): s.skip(); return s.l[s.i] if s.i < len(s.l) else None
    def next(s): v = s.peek(); s.i += 1; return v
    def key(s, k):
        v = s.next()
        if v is None or not v.startswith(k): raise SystemExit(f'line {s.i}: wanted {k!r}, got {v!r}')
        return v[len(k):].strip()
    def verts(s, n): return [tuple(map(float, s.next().split())) for _ in range(n)]

KINDS = ('Cube:', 'Extrusion:', 'Polyhedron:', 'Polyline:')

def read(path):
    r = R(path); d = dict(version=r.next(), path=r.next(), head={}, phases=[], materials=[], objects=[], eol=r.eol)
    d['count'] = int(r.next().split(':')[1])
    while r.peek() is not None:
        v = r.next()
        if v.startswith('numPhases:'):
            for _ in range(int(v.split(':')[1])): d['phases'].append((r.key('Phase:'), r.next().split()))
        elif v.startswith('numMaterials:'):
            d['nummat'] = int(v.split(':')[1])
        elif v.startswith('Material:'):
            m = dict(name=v[9:].strip(), id=int(r.next()))
            while r.peek() and r.peek().split(':')[0] in ('MaterialType', 'PictureFile', 'Opacity', 'SpecularReflectivity', 'SmoothnessExponent', 'TextureWidthAndHeight', 'TextureUnitPref', 'DiffuseColor', 'SpecularColor', 'Brightness', 'Color', 'Attenuation', 'FallOff', 'HotAngle', 'OuterAngle', 'CastsShadows') or (r.peek() and d['materials'] is not None and not any(r.peek().startswith(k) for k in KINDS + ('Material:', 'Group:', 'CurrPhase')) and ':' in r.peek() and r.l[r.i-1].strip()):
                k, x = r.next().split(':', 1); m[k] = x.strip()
            d['materials'].append(m)
        elif v in KINDS or v.strip() in KINDS:
            o = dict(kind=v.strip()[:-1], line=r.i); extra = []
            while not r.peek().startswith('numVerts:'):
                k, _, x = r.next().partition(':'); o[k] = x.strip(); extra.append(k)
            o['verts'] = r.verts(int(r.key('numVerts:'))); n = int(r.key('numEdges:')); o['edges'] = [tuple(map(int, r.next().split())) for _ in range(n)]
            o['faces'] = [[int(r.next()) for _ in range(int(r.key('numVerts:')))] for _ in range(int(r.key('numFaces:')))]
            o['openings'] = []
            for _ in range(int(r.key('numOpenings:'))):
                q = {'kind': r.next().strip(': ')}
                while not r.peek().startswith('numVerts:'):
                    k, _, x = r.next().partition(':'); q[k] = x.strip()
                q['verts'] = r.verts(int(r.key('numVerts:'))); o['openings'].append(q)
            if r.peek() and r.peek().startswith('UVW:'):
                o['UVW'] = r.next()[4:].split()
                while r.peek() and len(o['UVW']) < 9: o['UVW'] += r.next().split()
            d['objects'].append(o)
        elif v.startswith('Group:'):
            g = dict(kind='Group', line=r.i, of=int(r.next().split()[1]), name=v[6:].strip())
            while r.peek() and r.peek().strip() not in KINDS and not r.peek().startswith('Group:'):
                g.setdefault('rest', []).append(r.next())
            d['objects'].append(g)
        else:
            k, _, x = v.partition(':'); d['head'][k] = x.strip()
    return d

if __name__ == '__main__':
    vb = '-v' in sys.argv
    for f in [a for a in sys.argv[1:] if a[0] != '-']:
        d = read(f); print(f"== {f}: version {d['version']}, {d['eol']}, count {d['count']}, {len(d['objects'])} objects, {len(d['phases'])} phases, {d.get('nummat')} materials said, {len(d['materials'])} there")
        if vb: print('  ', d['head'])
        for o in d['objects']:
            if o['kind'] == 'Group': print('  Group', o); continue
            lo = [min(v[i] for v in o['verts']) for i in range(3)]; hi = [max(v[i] for v in o['verts']) for i in range(3)]
            rest = {k: v for k, v in o.items() if k not in ('kind', 'line', 'verts', 'edges', 'faces', 'openings')}
            print(f"  {o['kind']} {len(o['verts'])}v {len(o['edges'])}e {len(o['faces'])}f {[round(x,4) for x in lo]} to {[round(x,4) for x in hi]} {rest}")
            if vb: print('     v', *[tuple(round(x, 4) for x in v[:3]) for v in o['verts']])
            for q in o['openings']: print('     opening', {k: v for k, v in q.items() if k != 'verts'}, *[tuple(round(x, 4) for x in v[:3]) for v in q['verts']])
