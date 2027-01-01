#!/usr/bin/env python3
"""readproj.py NAME.ipf ... : read Inquire Design 2 projects (NAME.ipf + folder .NAME/).
.ipf = milestones file: "a CURRENT", then "id 1 child 0" lines. .NAME/Projects/CURRENT.proj = the tree, one record per node:
header "ID [children] 0" (an item's header is just "ID"), lines "TAG value", then "0".
Children: project and model set list ids; model and group list TAG ID pairs (5 = item, 6 = group).
Tags: 9 = 4x3 matrix, 10 = type (id in .NAME/types), 11 = name (cp1252), 12 = fitness, 13 = date, 14 = polygon total.
.NAME/Graphics/ID.iv = Open Inventor 2.1 binary, one per item."""
import sys, os, struct, re

def records(path):
    L = open(path, 'rb').read().decode('cp1252').split('\n')
    i = 0
    while i < len(L):
        if not L[i].strip():
            i += 1; continue
        head = [int(x) for x in L[i].split()]; i += 1
        attr = {}
        while i < len(L) and L[i] != '0':
            if L[i]:
                tag, _, val = L[i].partition(' '); attr[int(tag)] = val
            i += 1
        i += 1
        yield head, attr

def tree(path):
    rec = list(records(path))
    byid = {h[0]: (h[1:], a) for h, a in rec}
    def node(i, kind):
        ch, a = byid.get(i, ([], {}))
        ch = ch[:-1] if ch and ch[-1] == 0 else ch
        n = {'id': i, 'kind': kind}
        if 11 in a: n['name'] = a[11]
        if 10 in a: n['type'] = int(a[10])
        if 12 in a: n['fitness'] = float(a[12])
        if 13 in a: n['date'] = a[13]
        if 14 in a: n['polygons'] = int(a[14])
        if 9 in a: n['matrix'] = [float(x) for x in a[9].split()]
        if kind == 'project': n['children'] = [node(c, 'modelset') for c in ch]
        elif kind == 'modelset': n['children'] = [node(c, 'model') for c in ch]
        elif kind in ('model', 'group'):
            n['children'] = [node(c, {5: 'item', 6: 'group'}.get(t, 'tag%d' % t)) for t, c in zip(ch[::2], ch[1::2])]
        return n
    return node(rec[0][0][0], 'project')

def field(d, name, size, fmt):
    key = struct.pack('>I', len(name)) + name.encode() + b'\0' * (-len(name) % 4)
    for m in re.finditer(re.escape(key), d):
        p = m.end(); n = struct.unpack_from('>I', d, p)[0]
        yield [struct.unpack_from(fmt, d, p + 4 + size * k) for k in range(n)]

def mesh(path):
    d = open(path, 'rb').read()
    pts = [p for f in field(d, 'point', 12, '>3f') for p in f]
    idx = [i[0] for f in field(d, 'coordIndex', 4, '>i') for i in f]
    m = {k: next(field(d, k + 'Color', 12, '>3f'), [None])[0] for k in ('ambient', 'diffuse', 'specular', 'emissive')}
    for k in ('shininess', 'transparency'):
        v = next(field(d, k, 4, '>f'), None); m[k] = v[0][0] if v else None
    return {'points': pts, 'faces': idx.count(-1), 'material': m,
            'box': [(min(c), max(c)) for c in zip(*pts)]}

def read(ipf):
    folder, base = os.path.split(os.path.abspath(ipf))
    root = os.path.join(folder, '.' + base[:-4])
    L = open(ipf).read().split('\n')
    current = int(L[1].split()[1])
    p = {'current': current, 'milestones': [int(l.split()[0]) for l in L[2:] if l], 'tree': tree(os.path.join(root, 'Projects', '%d.proj' % current))}
    types = os.path.join(root, 'types')
    p['types'] = dict((int(a), b) for a, _, b in (l.partition(' ') for l in open(types, encoding='cp1252').read().split('\n')[1:] if l))
    g = os.path.join(root, 'Graphics')
    p['meshes'] = {int(f[:-3]): mesh(os.path.join(g, f)) for f in os.listdir(g) if f.endswith('.iv')} if os.path.isdir(g) else {}
    return p

def show(n, p, depth=0):
    s = '  ' * depth + '%s %d' % (n['kind'], n['id'])
    for k in ('name', 'polygons', 'fitness'):
        if k in n: s += ' %s=%r' % (k, n[k])
    if 'type' in n: s += ' type=%r' % p['types'].get(n['type'], n['type'])
    m = p['meshes'].get(n['id'])
    if n['kind'] == 'item' and m:
        s += ' | %d points %d faces box %s' % (len(m['points']), m['faces'], ' '.join('%g..%g' % (round(a, 4), round(b, 4)) for a, b in m['box']))
        s += ' diffuse %s' % (tuple(round(c, 3) for c in m['material']['diffuse']),)
    print(s)
    for c in n.get('children', []): show(c, p, depth + 1)

if __name__ == '__main__':
    for f in sys.argv[1:]:
        p = read(f)
        print('==', os.path.basename(f), 'current', p['current'], 'milestones', p['milestones'], 'meshes', sorted(p['meshes'])[:8])
        show(p['tree'], p)
