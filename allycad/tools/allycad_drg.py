#!/usr/bin/env python3
"""allycad_drg.py FILE.DRG|FILE.GEO... - list what is in an AllyCAD 3.6 drawing, in the drawing's own units (see ../format.md).
allycad_drg.py --check DRG_FOLDER DUMP_FOLDER - compare every NAME.DRG with the program's own Dump Data listing NAME.txt.
From Python: read(bytes) gives {'settings', 'layers', 'blocks', 'objects'}; read_geo(bytes) the construction lines and circles."""
import math, os, re, struct, sys
U = lambda f, r, at: struct.unpack_from('<' + f, r, at)
one = lambda f, r, at: U(f, r, at)[0]
END, OBJECT, BLOCK = 0xFFFE, 2, 39

def records(d):
    i = 0
    while i < len(d):
        size, typ = U('IH', d, i) if i + 6 <= len(d) else (0, 0)
        if size < 6 or i + size > len(d): raise ValueError(f'bad record at {i} of {len(d)}')
        yield typ, d[i:i + size]
        i += size

def cstr(b, at, n=None):
    return b[at:at + n if n else None].split(b'\0')[0].decode('cp1252', 'replace')

def style(r):  # record 20, text style; also inside a text
    f = one('H', r, 80)
    return dict(pen=one('I', r, 12), origin=r[16], angle=one('i', r, 17) / 10, height=one('f', r, 21), width=one('f', r, 25), spacing=one('f', r, 45),
        font=cstr(r, 49, 31), italic=bool(f & 0x100), bold=bool(f & 0x200), underline=bool(f & 0x400), strikeout=bool(f & 0x800),
        justify=('left', 'centre', 'right', '?')[f >> 12 & 3], bubble=bool(f & 0x8000))

def entity(t, r, P):
    pts = lambda *at: [P(*U('2d', r, a)) for a in at]
    if t == 3: e = dict(kind='line', p=pts(12, 28), pen=one('I', r, 48), type=one('H', r, 52), width=one('f', r, 54))
    elif t == 4: e = dict(kind='arc', p=pts(12, 28, 44), cw=bool(r[60] & 1), pen=one('I', r, 64), type=one('H', r, 68), width=one('f', r, 70), aspect=one('f', r, 74), angle=one('f', r, 78))
    elif t == 6: n = one('I', r, 60); e = dict(kind='text', p=pts(12), text=cstr(r, 60 + n), **style(r[60:60 + n]))
    elif t == 7: e = dict(kind='dim', p=pts(12, 28, 44), pen=one('H', r, 94), angle=one('H', r, 98) / 10, text=cstr(r, 106))
    elif t == 8: e = dict(kind='adim', p=pts(12, 28, 44), textpos=pts(98)[0], pen=one('H', r, 94), arclength=bool(r[117]), text=cstr(r, 120))
    elif t == 9: e = dict(kind='rdim', p=pts(12, 28, 44), pen=one('H', r, 94), text=cstr(r, 104))
    elif t == 10: e = dict(kind='arrow', p=pts(12, 28), pen=one('H', r, 54), head=U('2f', r, 58), shape=('arrow', 'blob', 'slash')[r[66]])
    elif t == 12: e = dict(kind='data', p=pts(12), flags=one('H', r, 28), text=cstr(r, 34))
    elif t == 36:
        v = [52 + 30 * k for k in range(one('H', r, 50))]
        e = dict(kind='polyline', p=pts(*v), centre=[one('H', r, a + 28) == 2 for a in v], closed=bool(r[12] & 16), spline=(r[12] >> 1) & 3,
            pen=one('I', r, 32), type=one('H', r, 48), width=one('f', r, 22), fill=fill(one('I', r, 36)), fillpen=one('I', r, 40), fillscale=one('f', r, 44))
    elif t == 40: e = dict(kind='insert', block=cstr(r, 78), index=one('H', r, 12), p=pts(14), scale=U('2d', r, 38), angle=one('d', r, 62), pen=one('I', r, 70), type=one('H', r, 74))
    elif t == 48: e = dict(kind='bitmap', p=pts(12), pixels=U('2H', r, 28), pixelsize=pts(34)[0], file=cstr(r, 52))
    else: e = dict(kind=f'record {t}', p=[], raw=r[6:].hex())
    e['selected'] = bool(r[10] & 1) if t != 12 else False
    return e

def fill(v):
    if not v: return None
    if v >> 24 == 0x0F: return dict(hatch=v & 0xFFFF, own_pen=bool(v & 0x10000))
    return dict(solid=(v & 255, v >> 8 & 255, v >> 16 & 255))

def read(d):
    s, layers, styles, blocks, objects, head, cur, block = {}, [], {}, [], [], True, None, None
    P = None
    for t, r in records(d):
        if head:
            if t == 1: s.update(title=cstr(r, 28, 32), description=cstr(r, 60, 80), draughtsman=cstr(r, 140, 20), department=cstr(r, 160, 20), date=cstr(r, 180, 9))
            elif t == 24:
                s.update(paper=one('H', r, 12), scale=one('d', r, 14), cartesian=bool(r[22]), northing_first=bool(r[24]), southern=bool(r[50]), units=r[52],
                    symbol=cstr(r, 226, 12), isometric=bool(r[184]), unit=one('d', r, 238), paper_size=[round((one('d', r, k + 16) - one('d', r, k)) / 40, 3) for k in (192, 200)])
                k = s['scale'] / s['unit']
                if not s['cartesian'] and s['southern']: k = -k
                P = lambda x, y, k=k: (x * k + 0.0, y * k + 0.0)
            elif t == 30: layers.append(dict(name=cstr(r, 30, 32), visible=bool(r[10] & 1), locked=bool(r[10] & 4), mag=one('f', r, 12), type=one('I', r, 20), pen=one('I', r, 24)))
            elif t == 46: styles[len(styles) + 1] = cstr(r, 48, 32)
            elif t == END: head = False
        elif t == BLOCK: block = dict(name=cstr(r, 54, 32), base=P(*U('2d', r, 10)), objects=[]); blocks.append(block)
        elif t == 0: block = None
        elif t == OBJECT:
            mags = {l['name']: l['mag'] for l in layers}
            f = r[10]
            cur = dict(name=cstr(r, 36, 16), parent=cstr(r, 20, 16), hook=P(*U('2d', r, 52)), layer=layers[one('H', r, 116)]['name'], id=one('I', r, 16), grouped=bool(f & 8),
                symbol=bool(f & 16), rotation=one('f', r, 108), fill=fill(one('I', r, 118)), fillscale=one('f', r, 100), length=one('I', r, 12), items=[])
            (block['objects'] if block else objects).append(cur)
        else:
            m = mags[cur['layer']]
            cur['items'].append(entity(t, r, P if m == 1 else lambda x, y: tuple(v / m for v in P(x, y))))
    return dict(settings=s, layers=layers, blocks=blocks, objects=objects)

def read_geo(d, k=1):
    out = []
    for t, r in records(d):
        if t == 52: a, b, c = U('3d', r, 12); out.append(('line', a, b, c * k))      # a x + b y = c
        elif t == 53: out.append(('circle', *(v * k for v in U('3d', r, 12))))       # centre, radius
        elif t != 51: out.append((f'record {t}', r[6:].hex()))
    return out

NUM = r'-?\d+(?:\.\d+)?(?:e[-+]?\d+)?'
def dump(txt):  # the program's listing, as (kind, numbers, text)
    out, prev = [], ''
    L = txt.split('\n')
    for i, l in enumerate(L):
        n = lambda s: [float(x) for x in re.findall(NUM, s)]
        w = l.split(' ')[0]
        if w in ('line', 'arc', 'dim', 'adim', 'rdim', 'arrow') and len(n(l)) > 3: out.append([w, n(l), ''])
        elif l.startswith('  radius'): v = n(l); out[-1][1] += v[2:5]; out[-1][1] += v[-2:] + [v[1]]
        elif l.startswith('pen ') : out[-1][1].append(n(l)[0])
        elif 'text :' in l:
            v = '\n'.join(L[i:]).split('text :', 1)[1]; out[-1][2] = v[:v.index(':\n')]
        elif l.startswith('text  item'): out.append(['text', n(l.split("font")[0]) + n(re.sub(r'\(10th \w+\)', '', L[i + 1])), L[i + 3][2:]])
        elif l.startswith('data  item'): out.append(['data', n(l)[:2], L[i + 1][2:]])
        elif l.startswith('INSERT'): v = n(l.split('[')[1]); out.append(['insert', v, re.findall('"(.*?)"', l)[0]])
        elif l.startswith('polyline'): v = n(re.sub(r'\w+=', ' ', l)); out.append(['polyline', [v[0], v[1], v[5], v[8]], ''])
        elif l.startswith('vertex'): out[-1][1] += n(l)[:2]
        elif l.startswith('bitmap:'): out.append(['bitmap', n(l.split('position')[1]), re.findall('"(.*?)"', l)[0]])
    return out

def flat(e):
    k, p = e['kind'], [c for q in e['p'] for c in q]
    if k == 'line': return p + [e['type'], e['pen'], e['width']], ''
    if k == 'arc': return p + [e['type'], e['pen'], e['width'], e['aspect'], e['angle'], e['cw']], ''
    if k in ('dim', 'adim', 'rdim'): return p + [e['pen']], e['text']
    if k == 'arrow': return p + [*e['head'], e['pen']], ''
    if k == 'text': return p + [e['pen'], e['origin'], e['angle'] * 10, e['height'], e['width']], e['text']
    if k == 'insert': return p + [e['pen'], e['type'], *e['scale'], e['angle']], e['block']
    if k == 'polyline': return [e['type'], e['pen'], e['spline'], e['closed']] + p, ''
    if k == 'bitmap': return p, e['file']
    return p, e.get('text', '')

def check(a, b):
    good = bad = 0
    for f in sorted(os.listdir(a)):
        n = f[:-4]
        if not f.lower().endswith('.drg'): continue
        t = [x for x in os.listdir(b) if x.lower() == n.lower() + '.txt']
        try: d = read(open(os.path.join(a, f), 'rb').read())
        except Exception as x: print(n, 'NOT READ', repr(x)); bad += 1; continue
        if not t: print(n, 'no listing'); continue
        mine = []
        for q, obs in [(None, 0)] + [(b_, 1) for b_ in d['blocks']]:
            if q: mine += [([(v) for v in flat(e)[0]], flat(e)[1], e['kind'], q['base']) for o in q['objects'] for e in o['items']]
        mine += [(*flat(e), e['kind'], None) for o in d['objects'] for e in o['items']]
        his, err = dump(open(os.path.join(b, t[0]), encoding='cp1252', errors='replace').read()), []
        if len(mine) != len(his): err.append(f'{len(mine)} items, {len(his)} listed')
        for (v, s, k, base), (hk, hv, hs) in zip(mine, his):
            if base:  # the listing gives a block's contents from its base point
                m = {'line': 4, 'arc': 6, 'insert': 2}.get(k, 2); v = [x - base[i % 2] if i < m else x for i, x in enumerate(v)]
            if k != hk: err.append(f'{k} is listed as {hk}'); break
            x = [(round(p, 4), q) for p, q in zip(v, hv) if abs(p - q) > 0.0006 + 1e-4 * abs(q)]
            if x: err.append(f'{k}: {x}')
            if s.strip() != hs.strip() and not (len(hs) >= 99 and s.startswith(hs)):   # it cuts long texts
                err.append(f'{k}: {s!r} listed as {hs!r}')
        good += not err; bad += bool(err)
        if err: print(n, '; '.join(err[:4]))
    print(good, 'agree with the listing,', bad, 'do not')

if __name__ == '__main__':
    if len(sys.argv) > 3 and sys.argv[1] == '--check': check(sys.argv[2], sys.argv[3])
    else:
        if len(sys.argv) < 2: print(__doc__)
        for f in sys.argv[1:]:
            d = open(f, 'rb').read(); print('==', f)
            if f.lower().endswith('.geo'): [print('  ', *g) for g in read_geo(d)]; continue
            D = read(d); print('settings', D['settings']); [print('layer', l) for l in D['layers']]
            for title, group in [(f"block {b['name']} base {b['base']}", b['objects']) for b in D['blocks']] + [('drawing', D['objects'])]:
                print(title)
                for o in group: print('  object', {k: v for k, v in o.items() if k != 'items'}); [print('    ', {k: v for k, v in e.items() if v not in (None, False)}) for e in o['items']]
