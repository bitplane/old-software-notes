# fp.py - read the outer layer of a .bmf: version text, saved views, and the body (unpacked if it's packed)
import struct, zlib
U = struct.unpack_from
def load(fn):
    d = open(fn, 'rb').read(); v = U('<I', d)[0]; p = 4; ver = ''
    if v >= 8: n = U('<I', d, p)[0]; ver = d[p+4:p+4+n].decode('latin1'); p += 4+n
    return d, v, ver, p
def body(fn):
    d, v, ver, p = load(fn); i = d.find(b'\x78\xda', p)
    while i > 0:
        try:
            z = zlib.decompressobj(); b = z.decompress(d[i:])
            if len(b) > 100: return d, i, b, z.unused_data
        except zlib.error: pass
        i = d.find(b'\x78\xda', i+1)
    return d, None, None, None
def dump(b, a=0, e=None, base=0):
    last = None; e = len(b) if e is None else e
    for i in range(a, e, 16):
        r = b[i:min(i+16, e)]
        if r == last and len(r) == 16:
            if not dots: print('   ...'); dots = True
            continue
        dots = False; last = r
        print('%05x %-36s %s' % (i+base, r.hex(' ', 4), ''.join(chr(c) if 32 <= c < 127 else '.' for c in r)))
