"""List what is in an ArCon project (.acp): python3 -I acp.py FILE [-x KIND] [-w]"""
import struct, sys
def rd(p): return open(p, 'rb').read()
def table(b):
    n = struct.unpack_from('<I', b, 28)[0]
    for i in range(n):
        a, k, o, l, s = struct.unpack_from('<HHIII', b, 36+16*i)
        yield i, a, k, o, l, s
def hexd(b, base=0, w=32):
    for i in range(0, len(b), w):
        r = b[i:i+w]
        print('%6d  %-*s %s' % (base+i, w*3, ' '.join('%02x' % c for c in r), ''.join(chr(c) if 32 <= c < 127 else '.' for c in r)))
if __name__ == '__main__':
    b = rd(sys.argv[1])
    print(b[:18], 'u16@18', struct.unpack_from('<H', b, 18)[0], 'len', len(b), 'head', struct.unpack_from('<IIII', b, 20))
    T = list(table(b)); n = len(T); used = [(0, 36+16*n)]
    for i, a, k, o, l, s in T:
        if o:
            ok = sum(b[o:o+l]) & 0xffffffff == s
            used.append((o, o+l))
            print('place %3d bld %3d kind %3d at %7d len %7d sum %s' % (i, a, k, o, l, 'ok' if ok else 'BAD'), b[o:o+12].hex() if l > 12 else '')
    used.sort(); e = 0
    for o, x in used:
        if o > e: print('gap', e, o, o-e)
        e = max(e, x)
    if e < len(b): print('gap', e, len(b), len(b)-e)
