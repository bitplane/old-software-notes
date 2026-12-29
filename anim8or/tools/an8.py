#!/usr/bin/env python3
"""Read an Anim8or .an8 file into a tree.   python3 -I an8.py FILE...
A chunk is  name { arguments... children... }.  Arguments are numbers, "strings", L"wide strings"
or ( tuples ).  /* comments */ are dropped."""
import re, sys
TOK = re.compile(r'\s+|/\*.*?\*/|//[^\n]*|(L?"(?:\\.|[^"\\])*"|[{}()]|[^\s{}()"]+)', re.S)
def tokens(s):
    for m in TOK.finditer(s):
        if m.group(1): yield m.group(1)
def atom(t):
    if t.startswith(('"', 'L"')): return re.sub(r'\\(.)', r'\1', t[t.index('"') + 1:-1])
    for f in (int, float):
        try: return f(t)
        except ValueError: pass
    return t
def body(it, end):
    """items up to `end`: ('name', [items]) for chunks, list for ( ), atoms otherwise"""
    out = []
    for t in it:
        if t == end: return out
        if t == '{': name = out.pop(); out.append((name, body(it, '}')))
        elif t == '(': out.append(body(it, ')'))
        elif t in '})': raise ValueError('unbalanced ' + t)
        else: out.append(atom(t))
    if end: raise ValueError('file ends inside a chunk')
    return out
def parse(path):
    return body(iter(tokens(open(path, encoding='latin-1').read())), None)
def chunks(items, name=None):
    return [c for c in items if isinstance(c, tuple) and (name is None or c[0] == name)]
def summary(items):
    """one line: the objects, figures, sequences and scenes with what is in them"""
    def walk(c):
        name, inner = c
        if name in ('object', 'figure', 'sequence', 'scene', 'group', 'bone', 'modifier'):
            label = next((a for a in inner if isinstance(a, str)), '')
            kids = [walk(k) for k in chunks(inner) if k[0] not in ('name', 'base', 'material', 'method')]
            return '%s %s[%s]' % (name, label, ', '.join(kids))
        if name == 'mesh':
            n = lambda k: len(chunks(inner, k)[0][1]) if chunks(inner, k) else 0
            faces = chunks(inner, 'faces')
            nf = 0
            if faces:   # each face: corners, flags, material, normal-ish, ( corner tuples )
                nf = sum(1 for a in faces[0][1] if isinstance(a, list))
            return 'mesh(%d points, %d faces)' % (n('points'), nf)
        return name
    return '; '.join(walk(c) for c in chunks(items) if c[0] not in ('header', 'environment'))
if __name__ == '__main__':
    for p in sys.argv[1:]:
        print('%s: %s' % (p.rsplit('/', 1)[-1], summary(parse(p))))
