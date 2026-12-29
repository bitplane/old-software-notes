#!/usr/bin/env python3
"""cadja_asc.py FILE.ASC ... - reads CADja's ASCII drawing format (Atari ST); prints header and elements.
read(path) -> (header, elements). See ../format.md."""
import sys

def pairs(line):
    return dict(p.split('=', 1) for p in line.split(','))

def read(path):
    # CR LF only: CADja itself does not accept LF. Atari byte 9E is sharp s.
    L = open(path, 'rb').read().decode('cp437').replace('\u20a7', '\u00df').split('\r\n')
    if L and L[-1] in ('', '\x1a'): L.pop()
    if len(L) < 3 or not (L[0].startswith('M,') and L[1].startswith('D,') and L[2].startswith('x0=')):
        raise ValueError('falsches Format: needs the lines M,a,b / D,n,Q|H / x0=..,y0=.. (CR LF)')
    _, a, b = L[0].split(',')
    _, din, side = L[1].split(',')
    head = dict(scale=(float(a), float(b)), din=int(din), orientation=side,
                **{k: float(v) for k, v in pairs(L[2]).items()})
    out, i, block = [], 3, None
    while i < len(L):
        f = L[i].split(','); kind = f[0]; i += 1
        if kind == 'BE': block = 'BE'; continue          # start of a dimension (writer only; reader skips it)
        if kind == 'BEE': block = None; continue
        if kind not in ('LI', 'KR', 'PU', 'TE', 'SC') or len(f) < 4: continue   # unknown lines are skipped
        e = dict(type=kind, layer=int(f[1]), pen=int(f[2]), style=f[3])
        if block: e['block'] = block
        if kind == 'SC':
            e['lines'] = []
            while i < len(L) and L[i] != 'SCE':
                e['lines'].append(tuple(float(v) for v in pairs(L[i]).values())); i += 1
            i += 1
        else:
            d = pairs(L[i]); i += 1
            if kind == 'KR': d.update(pairs(L[i])); i += 1
            e.update({k: float(v) for k, v in d.items()})
            if kind == 'TE': e['text'] = L[i]; i += 1
        out.append(e)
    return head, out

if __name__ == '__main__':
    for p in sys.argv[1:]:
        h, els = read(p)
        print(p, h, len(els), 'elements')
        for e in els: print('  ', e)
