"""Where known numbers stand in an ArCon project: python3 -I find.py FILE VALUE... (tries f32 and f64, the value as given and /100)"""
import struct, sys
sys.path.insert(0, sys.argv[0].rsplit('/', 1)[0])
from acp import rd, table
b = rd(sys.argv[1]); T = [(o, l, k, a, i) for i, a, k, o, l, s in table(b) if o]
def where(p):
    for o, l, k, a, i in T:
        if o <= p < o+l: return 'kind %d/%d +%d' % (k, a, p-o)
    e = max([o+l for o, l, *_ in T if o+l <= p] or [0]); return 'gap %d +%d' % (e, p-e)
for v in sys.argv[2:]:
    for x in (float(v), float(v)/100):
        for f in 'fd':
            pat = struct.pack('<'+f, x); p = -1; out = []
            while (p := b.find(pat, p+1)) >= 0: out.append(where(p))
            if out and x: print(v, 'as', x, 'f32' if f == 'f' else 'f64', len(out), out[:14])
