#!/usr/bin/env python3
"""check_fine.py FINEDIR - reads every .DWG with read_fcadd and compares it (1) with its Save ASCII .TXT and
(2) with the numbers typed in the program, listed in EXPECT below."""
import contextlib, io, os, sys
sys.argv, args = sys.argv[:1], sys.argv[1:]
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()):
    import read_fcadd

WORD = {'PO': 'point', 'LI': 'line', 'RE': 'rectangle', 'RP': 'polygon', 'C2': 'circle', 'A3': 'arc', 'EP': 'ellipse',
        'CV': 'curve', 'TD': 'glyph-def', 'TE': 'glyph-end', 'TP': 'char', 'CD': 'component-def',
        'CE': 'component-end', 'CP': 'component-place'}
ATTR = {'SL': 'layer', 'C#': 'member', 'T#': 't', 'LK': 'colour', 'LT': 'linetype'}

def from_txt(path):
    state, out, cur = dict.fromkeys(ATTR.values(), 0), [], None
    data = open(path, 'rb').read().replace(b'\n\0', b'\n').decode('latin-1')
    pending = None                                      # an attribute tag whose value is on the next line
    for line in data.split('\n'):
        line = line.rstrip('\r')
        if pending:
            state[pending] = int(line); pending = None; continue
        tag = line[:2]
        if line in ATTR:
            pending = ATTR[line]; continue
        if tag in WORD:
            cur = [WORD[tag], dict(state), []]; out.append(cur); continue
        if cur and len(line) == 24:                    # two 12-character columns, which can touch
            try: cur[2].append((float(line[:12]), float(line[12:])))
            except ValueError: pass
    return out

def near(a, b, tol=2e-5):
    return len(a) == len(b) and all(abs(p - q) <= tol * max(1, abs(p)) for u, v in zip(a, b) for p, q in zip(u, v))

def compare_txt(recs, txt, extra):
    # Save ASCII also writes definitions that nothing places any more; the .DWG drops them. Note them in extra.
    i, kept, have = 0, [], sum(r[0] in ('glyph-def', 'component-def') for r in recs)
    ndef = sum(t[0] in ('glyph-def', 'component-def') for t in txt)
    skip = ndef - have
    while i < len(txt):
        if skip > 0 and txt[i][0] in ('glyph-def', 'component-def'):
            j = i
            while txt[j][0] not in ('glyph-end', 'component-end'): j += 1
            at = len(kept)
            if at >= len(recs) or recs[at][:2] != tuple(txt[i][:2]) or recs[at + 1][2] != txt[i + 1][2]:
                extra.append(txt[i][0]); skip -= 1; i = j + 1; continue
        kept.append(txt[i]); i += 1
    # The .DWG writes all definitions first; the .TXT has each where it was first used. Compare the two parts apart.
    def split(seq):
        d, e, depth = [], [], 0
        for r in seq:
            if r[0] in ('glyph-def', 'component-def'): depth += 1
            (d if depth else e).append(r)
            if r[0] in ('glyph-end', 'component-end'): depth -= 1
        return d + e
    recs, txt = split(recs), split(kept)
    if len(recs) != len(txt):
        return 'count %d in DWG, %d in TXT' % (len(recs), len(txt))
    for i, ((k, a, p, _), (k2, a2, p2)) in enumerate(zip(recs, txt)):
        if k == 'ellipse': p = p[:3]                       # Save ASCII drops the fourth point
        if k in ('glyph-def', 'component-def'): p2 = []    # their (0,0) point is not listed by the reader
        if 'mm' in extra: p2 = [(x / 25.4, y / 25.4) for x, y in p2]
        if k != k2 or a != a2 or not near(p, p2):
            return 'record %d: DWG %s %s %s / TXT %s %s %s' % (i, k, a, p, k2, a2, p2)

def L(y=6, x0=10, x1=20, **a): return ('line', [(x0, y), (x1, y)], a)
def S(*pts, kind='line', **a): return (kind, list(pts), a)
def C(x, y, s=(1, 1), r=0, **a): return ('char', [(x, y), s, (r, 0)], a)
def P(x, y, s=(1, 1), r=0, **a): return ('component-place', [(x, y), s, (r, 0)], a)
CH = dict(layer=5, colour=3, linetype=2)
THREE = [L(6), L(8), L(10)]
# Expected top-level entities (glyph and component definitions are left out), in file order.
EXPECT = {
 'EMPTY': [], 'CPUNUSED': [], 'CPERASE': [],
 'NEG': [S((-5, -3), (5, 3))], 'FRAC': [S((0, 0), (.5, .015625))], 'BIG': [S((.1, 100), (1000.5, 12345))],
 'LAY255': [L(layer=255)], 'COL3': [L(colour=3)], 'COL15': [L(colour=15)], 'LTYPE1': [L(linetype=1)], 'LTYPE5': [L(linetype=5)],
 'MMLINE': [L()], 'LIMITS': [L()], 'CPREMOVE': [L()], 'LLAST': [L()], 'LCHANGE': [L(**CH)], 'ORIGIN': [L(0, 0, 10)],
 'LCOPY': [L(6), L(8), L(10), L(12)], 'LAYERS2': [L(6), L(8, layer=5)], 'LAYHID': [L(6), L(8, layer=5)],
 'LINES3': THREE, 'ERASE1': THREE[1:], 'WERASE': THREE[1:], 'MOVE1': [L(12), L(8), L(10)], 'BREAK': [L(6, 13, 10), L(6, 17, 20)],
 'WCHANGE': [L(6, **CH), L(8, **CH), L(10)],
 'MPOINT': [S((4, 4), (12, 4), (14, 12), (4, 10), kind='rectangle')],
 'WSTRETCH': [S((4, 4), (12, 4), (12, 10), (4, 10), kind='rectangle'), L(12, 4, 14)],
 'WCOPY': [e for d in (0, 6, 12) for e in (L(4, 4 + d, 6 + d), S((5 + d, 5), (5.5 + d, 5), kind='circle'))],
 'MANY': [L(1 + .2 * i, 1 + .2 * i, 2 + .2 * i) for i in range(101)]
         + [S((8 + .2 * i, 1.5 + .2 * i), (8.3 + .2 * i, 1.5 + .2 * i), kind='circle') for i in range(101)]
         + [S((15 + .2 * i, 1 + .2 * i), (15.5 + .2 * i, 1 + .2 * i), (15.5 + .2 * i, 1.4 + .2 * i), (15 + .2 * i, 1.4 + .2 * i), kind='rectangle') for i in range(101)],
 'ARC0X': [S((14, 7), (15, 10), (14, 13), kind='arc')], 'ARC3REV': [S((10, 14), (14, 10), (10, 10), kind='arc')],
 'POLY3': [S((10, 10), (14, 10), kind='polygon', t=3)], 'POLY6UP': [S((10, 10), (10, 14), kind='polygon', t=6)],
 'ELLTILT': [S((6, 6), (14, 14), (12, 8), (8, 12), kind='ellipse')], 'ELLSKEW': [S((6, 10), (18, 10), (10, 7), (14, 13), kind='ellipse')],
 'CURVECL': [S((4, 4), (8, 10), (12, 4), (16, 10), (4, 4), kind='curve')],
 'ALLKINDS': [S((2, 2), kind='point'), L(2, 4, 10), S((12, 2), (18, 2), (18, 6), (12, 6), kind='rectangle'),
              S((6, 8), (8, 8), kind='polygon', t=5), S((12, 9), (14, 9), kind='circle'), S((16, 9), (18, 11), (20, 9), kind='arc'),
              S((22, 4), (30, 4), (26, 2), (26, 6), kind='ellipse'), S((4, 14), (8, 18), (12, 14), (16, 18), kind='curve'),
              P(26, 12), C(20, 14, (2, 2)), C(22, 14, (2, 2)), C(24, 14, (2, 2))],
 'CPL1': [P(10, 10)], 'CPSX2': [P(10, 10, (2, 1))], 'CPSY2': [P(10, 10, (1, 2))], 'CPMIRR': [P(10, 10, (-1, 1))],
 'CPR90': [P(10, 10, r=90)], 'CPLAY5': [P(10, 10, layer=5)], 'CPLG': [P(10, 10, **CH)],
 'NESTED': [P(16, 10)], 'NEST3': [P(10, 10)], 'MEMATTR': [P(10, 10)], 'CPTEXT': [P(14, 10)],
 'MEMSRC': [S((4, 4), (6, 4), layer=5, colour=2, linetype=5), S((4, 4), (4, 5))],
 'TXA': [C(4, 10)], 'TXSIZE2': [C(4, 10, (2, 2))], 'TXAA': [C(4, 10), C(5, 10)], 'TXSPACE': None, 'TXLOWER': [C(4, 10)],
 'TXROT90': [C(4, 10, r=90)], 'TXCOL3': [C(4, 10, colour=3)], 'TXLAY5': [C(4, 10, layer=5)], 'TXOURS': [C(4, 10)],
 'TXERASE': [C(5, 10)], 'TXMOVE': [C(4, 6)],
 'TXLINES': None, 'TXLONG': None, 'TXSYMB': None,
}
TEXT = {'TXLINES': ('ABCD', 1), 'TXLONG': ('THE QUICK BROWN FOX 0123456789', .5), 'TXSYMB': ('!"#$%&()*+-./:?@', 1), 'TXSPACE': ('A B', 1)}

def top_level(recs):
    depth, out = 0, []
    for k, a, p, raw in recs:
        if k in ('glyph-def', 'component-def'): depth += 1
        elif k in ('glyph-end', 'component-end'): depth -= 1
        elif not depth: out.append((k, a, p, raw))
    return out

def compare_typed(name, recs):
    top = top_level(recs)
    want = EXPECT[name]
    if name in TEXT:
        word, size = TEXT[name]
        got = ''.join(chr(a['t']) for k, a, p, _ in top if k == 'char')
        if got != word or any(not near([p[1]], [(size, size)]) for k, a, p, _ in top): return 'text %r' % got
        return None
    if len(top) != len(want): return '%d entities, %d expected' % (len(top), len(want))
    for i, ((k, a, p, _), (k2, p2, a2)) in enumerate(zip(top, want)):
        full = dict(layer=0, colour=1, linetype=0, **{}); full.update(a2)
        t = full.pop('t', None)
        # typed points come back within 0.0006; the .DWG member byte and a character's code are not compared here
        if k != k2 or not near(p, p2, 1e-4 if name != 'MMLINE' else 1e-4) or any(a[x] != full[x] for x in full) or (t and a['t'] != t):
            return 'entity %d: got %s %s %s, expected %s %s %s' % (i, k, p, a, k2, p2, full)

bad = 0
files = sorted(f for f in os.listdir(args[0]) if f.endswith('.DWG'))
for f in files:
    name = f[:-4]
    path = os.path.join(args[0], f)
    recs = list(read_fcadd.records(open(path, 'rb').read()))
    extra = ['mm'] if name == 'MMLINE' else []
    t = compare_txt(recs, from_txt(path[:-4] + '.TXT'), extra)
    if [x for x in extra if x != 'mm']: print(name, '| note: only in the .TXT:', ', '.join(x for x in extra if x != 'mm'))
    e = compare_typed(name, recs) if name in EXPECT else 'no expectation'
    if t or e:
        bad += 1; print(name, '| TXT:', (t or 'ok')[:300], '| typed:', (e or 'ok')[:300])
print(len(files), 'drawings,', bad, 'with a difference')
