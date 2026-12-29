#!/usr/bin/env python3
# dfm.py PROGRAM.exe [FORM...] - dump captions, hints, shortcuts and lists of the Delphi forms (TPF0) in a program
import sys, struct, re
d = open(sys.argv[1], 'rb').read()
class R:
    def __init__(s, p): s.p = p
    def b(s): s.p += 1; return d[s.p-1]
    def n(s, k): s.p += k; return d[s.p-k:s.p]
    def ss(s): return s.n(s.b()).decode('latin1')
    def val(s):
        t = s.b()
        if t == 0: return None
        if t == 1:
            l = []
            while d[s.p]: l.append(s.val())
            s.p += 1; return l
        if t == 2: return struct.unpack('<b', s.n(1))[0]
        if t == 3: return struct.unpack('<h', s.n(2))[0]
        if t == 4: return struct.unpack('<i', s.n(4))[0]
        if t == 5: s.n(10); return 'float'
        if t in (6, 7): return s.ss()
        if t in (8, 9): return t == 9
        if t in (10, 12): return s.n(struct.unpack('<I', s.n(4))[0]).decode('latin1') if t == 12 else (s.n(struct.unpack('<I', s.n(4))[0]) and 'bin')
        if t == 11:
            l = []
            while True:
                x = s.ss()
                if not x: return l
                l.append(x)
        if t == 13: return 'nil'
        if t == 14:
            l = []
            while d[s.p]:
                if d[s.p] in (2, 3, 4): s.val()
                s.p += 1; it = {}
                while d[s.p]: k = s.ss(); it[k] = s.val()
                s.p += 1; l.append(it)
            s.p += 1; return l
        if t in (15, 16, 17): s.n({15: 4, 16: 8, 17: 8}[t]); return 'num'
        if t == 18: return s.n(2*struct.unpack('<I', s.n(4))[0]).decode('utf-16le')
        raise ValueError(t)
def obj(r, depth, out):
    if d[r.p] & 0xf0 == 0xf0:
        f = r.b()
        if f & 2: r.val()
    cls, name = r.ss(), r.ss(); props = {}
    while d[r.p]: k = r.ss(); props[k] = r.val()
    r.p += 1
    keep = []
    for k, v in props.items():
        short = k.split('.')[0]
        if k in ('Caption', 'Hint', 'ShortCut', 'Filter', 'DefaultExt', 'Title') or short in ('Items', 'Tabs', 'Lines') and v not in ([], None):
            if k == 'ShortCut':
                v = ('Ctrl+' if v & 0x4000 else '') + ('Shift+' if v & 0x2000 else '') + ('Alt+' if v & 0x8000 else '') + (chr(v & 255) if 32 < (v & 255) < 96 else 'vk%d' % (v & 255))
            if k.endswith('Data'): continue
            if v != '': keep.append('%s=%r' % (k, v))
    if props.get('Visible') is False: keep.append('hidden')
    if keep or depth == 0: out.append('  '*depth + '%s:%s %s' % (name, cls, ' '.join(keep)))
    while d[r.p]: obj(r, depth+1, out)
    r.p += 1
for m in re.finditer(b'TPF0', d):
    r = R(m.start()+4); out = []
    try: obj(r, 0, out)
    except Exception as e:
        if not out: continue
        out.append('!! parse stopped: %r' % e)
    name = out[0].split(':')[0]
    if len(sys.argv) < 3 or name in sys.argv[2:]: print('\n'.join(out))
