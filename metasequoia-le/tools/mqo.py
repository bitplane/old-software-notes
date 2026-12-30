#!/usr/bin/env python3
"""Small reader for Metasequoia .mqo (Format Text Ver 1.0) as saved by Metasequoia LE 2.1a.

    mqo.py FILE...      one summary per file
    import mqo; d = mqo.read(path)

The file is text, CRLF, blocks in braces. Result: {'version', 'scene', 'materials', 'objects', 'blobs'}.
Only what the LE test drawings contain is understood; unknown lines are kept in 'other'.
"""
import re
import sys


def _num(s):
    try:
        return int(s)
    except ValueError:
        try:
            return float(s)
        except ValueError:
            return s


def _attrs(text):
    """name(v v v) name(v) ... -> {name: [values]}; "quoted" values keep their spaces."""
    out = {}
    for name, body in re.findall(r'(\w+)\(((?:"[^"]*"|[^()"])*)\)', text):
        out[name] = [_num(t.strip('"')) for t in re.findall(r'"[^"]*"|\S+', body)]
    return out


def read(path):
    raw = open(path, 'rb').read()
    lines = [l.strip() for l in raw.decode('cp932', 'replace').splitlines()]
    if not lines or lines[0] != 'Metasequoia Document':
        raise ValueError('not an .mqo file')
    doc = {'version': None, 'scene': {}, 'materials': [], 'objects': [], 'blobs': []}
    it = iter(lines[1:])

    def block():
        for l in it:
            if l == '}':
                return
            yield l
        raise ValueError('file ends inside a block')

    def props(d, l):
        k, *v = l.split()
        d[k] = [_num(t) for t in v] if len(v) != 1 else _num(v[0])

    for l in it:
        if l.startswith('Format'):
            doc['version'] = l.split()[-1]
        elif l.startswith('Scene'):
            for s in block():
                props(doc['scene'], s)
        elif l.startswith('Material'):
            for s in block():
                name = re.match(r'"([^"]*)"\s*(.*)', s)
                doc['materials'].append({'name': name.group(1), **_attrs(name.group(2))})
        elif l.startswith('Object'):
            o = {'name': l.split('"')[1], 'vertices': [], 'faces': [], 'other': []}
            for s in block():
                if s.startswith('vertex '):
                    o['vertices'] = [tuple(map(float, v.split())) for v in block()]
                elif s.startswith('face '):
                    for f in block():
                        n, rest = f.split(' ', 1)
                        o['faces'].append(_attrs(rest))
                        assert len(o['faces'][-1]['V']) == int(n)
                elif s.endswith('{'):
                    o['other'].append([s] + list(block()))
                else:
                    props(o, s)
            doc['objects'].append(o)
        elif l.startswith('Blob '):
            _, name, count = l.rstrip(' {').split()
            b = {'name': name, 'elements': []}
            for s in block():
                e = {'shape': s.split()[0]}
                for t in block():
                    props(e, t)
                b['elements'].append(e)
            assert len(b['elements']) == int(count)
            doc['blobs'].append(b)
        elif l == 'Eof':
            return doc
    raise ValueError('no Eof line')


if __name__ == '__main__':
    for p in sys.argv[1:]:
        d = read(p)
        print(p.split('/')[-1] + ':', len(d['materials']), 'materials;', '; '.join(
            '%s %dv %df %s' % (o['name'], len(o['vertices']), len(o['faces']),
                               ' '.join('%s=%s' % (k, o[k]) for k in ('patch', 'mirror', 'lathe') if k in o))
            for o in d['objects']), *('blob %s of %d' % (b['name'], len(b['elements'])) for b in d['blobs']))
