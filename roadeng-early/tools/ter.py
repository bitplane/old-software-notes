#!/usr/bin/env python3
"""ter.py FILE.TER ...  - list the features and points in a Softree Terrain 3.138 file (partial reader)."""
import struct, sys, re
def features(d):
    """Feature headers are 64-byte records, one after another; the point lists of all features follow the last record."""
    for m in re.finditer(rb'[\x20-\x7e]{1,31}\0', d):
        for p in range(m.start(), m.end() - 1):      # the name may follow printable id bytes
            recs, q = [], p
            while q >= 8 and q + 56 <= len(d):
                n = struct.unpack_from('<I', d, q - 8)[0]
                name = d[q:q + 25].split(b'\0')[0]
                if not (1 <= n <= 100000 and name and all(32 <= c < 127 for c in name)): break
                recs.append((q, name.decode('latin1'), struct.unpack_from('<f', d, q + 25)[0],
                             struct.unpack_from('<6f', d, q + 29), n))
                q += 64
            out, at = [], p + 56 + 64 * (len(recs) - 1)
            for q, name, length, box, n in recs:
                if at + 32 * n > len(d): break
                pts = [struct.unpack_from('<3f', d, at + 32 * i) for i in range(n)]
                want = [f(v[a] for v in pts) for a in range(3) for f in (min, max)]
                if not (any(box) and all(abs(a - b) < 1e-3 for a, b in zip(box, want))): break
                out.append((q, name, length, pts)); at += 32 * n
            if recs and len(out) == len(recs):
                return out
    return []
for f in sys.argv[1:]:
    print(f)
    for p, name, length, pts in features(open(f, 'rb').read()):
        print(f'  {name!r} at {p:#x}: {len(pts)} points, length {length:g}:', [tuple(round(v, 2) for v in q) for q in pts][:12])
