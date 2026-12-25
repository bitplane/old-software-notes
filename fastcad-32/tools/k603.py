# k603.py FILE... - count the kinds of block in unpacked files and show the first group, shape and symbol
import sys, struct, collections
for p in sys.argv[1:]:
    b = open(p, 'rb').read(); ver = b[26:30], b[47], b[48]
    H = 28 if b[47] >= 24 else 24; C = collections.Counter(); ex = {}; depth = 0; o = 128
    while o + 5 <= len(b):
        n = struct.unpack_from('<I', b, o)[0]
        if n < 5: C[f'end{n}'] += 1; o += max(n, 4); continue
        k = b[o+4]
        if k in (17, 18, 28, 29, 10) and k not in ex: ex[k] = (o, n, b[o:o+min(n, 150)].hex(' ', -4), b[o+n:o+n+12].hex(' '))
        C[k] += 1; o += n
    print(p.split('/')[-1], ver, dict(C))
    for k, v in ex.items(): print('   ', k, v)
