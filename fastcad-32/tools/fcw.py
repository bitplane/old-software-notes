#!/usr/bin/python3 -I
# fcw.py FILE [all|diff FILE2] - list a FastCAD 32 drawing block by block; "all" lists the settings tables too, "diff" shows blocks that differ
import sys, struct, os
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
def U(f, b, o): return struct.unpack_from('<' + f, b, o)
def load(fn):
    a = open(fn, 'rb').read()
    if a[48]:
        import blast
        f = [getattr(blast, n) for n in dir(blast) if n in ('blast', 'decompress', 'explode', 'unblast')][0]; b = f(a[128:]); a = a[:128] + bytes(b[0] if isinstance(b, tuple) else b)
    return a
def blocks(a):
    p = 128
    while p + 5 <= len(a):
        n = U('I', a, p)[0]
        if n < 5 or p + n > len(a): print('BROKEN CHAIN at', p, n); return
        yield p, a[p:p+n]; p += n
    if p != len(a): print('left over', len(a) - p)
def hx(b): return b.hex(' ', -4) if len(b) <= 400 else b[:400].hex(' ', -4) + ' ...'
def fl(b, o=0): return ' '.join('%.7g' % x for x in U('%df' % ((len(b) - o) // 4), b, o))
def zs(b): return b.split(b'\0')[0].decode('cp1252')
def show(p, b):
    k = b[4]
    if len(b) == 5: return f'{p:6} {"{" if k == 0 else "}" if k == 1 else "?%d" % k}'
    if k == 0: return f'{p:6} table {b[5]} len {len(b)}: {hx(b[6:])}'
    H = 24   # length of the object header in files of 5.06 to 5.16
    h = f'{p:6} kind {k:3} len {len(b):4} flags {b[5]:02x} col {b[6]} b7={b[7]} lay {U("H",b,8)[0]} ls {U("H",b,10)[0]} grp {U("H",b,12)[0]} fs {U("H",b,14)[0]} w {U("f",b,16)[0]:.6g} tag {U("I",b,20)[0]}'
    r = body(k, b)
    if r: return h + '\n         ' + r
    return h + '\n         f32: ' + fl(b[H:] if len(b) < 600 else b[H:600]) + '\n         hex: ' + hx(b[H:])
def body(k, b, H=24):
    if k in (1, 2, 6, 7, 8, 9): return {1: 'point', 2: 'line', 6: 'circle', 7: 'arc', 8: 'ellipse', 9: 'elliptic arc'}[k] + ' ' + fl(b[H:])
    if k == 3:
        t, st, a, e, n, f, g = U('BBffHBB', b, H); q = U('%df' % (2*n), b, H + 14); rest = b[H+14+8*n:]
        return f'path type {t} steps {st} from {a:.6g} to {e:.6g} n {n} flags {f:02x},{g:02x} ' + ' '.join('%.6g,%.6g' % (q[2*i], q[2*i+1]) for i in range(n)) + (f' + {len(rest)} more bytes {rest.hex()}' if rest else '')
    if k == 5:
        return f'text {b[H:H+2].hex()} at {fl(b[H+2:H+10])} h {fl(b[H+10:H+14])} stretch {fl(b[H+14:H+18])} angle {fl(b[H+18:H+22])} next {b[H+22:H+32].hex(" ")} text {b[H+32:]!r}'
    def kids(o, r):
        while o + 4 <= len(b):
            n = U('I', b, o)[0]
            if n < 5: r.append('end' + ('' if b[o:] == b'\4\0\0\0' else ' ' + b[o:].hex())); break
            r.append(show(o, b[o:o+n]).replace('\n', '\n      ')); o += n
        return '\n         '.join(r)
    if k == 28: return kids(H + 60, [f'symbol {zs(b[H+28:H+60])!r} box {fl(b[H:H+24])} u32 {U("I",b,H+24)[0]} spare {b[H+28+len(zs(b[H+28:H+60])):H+60].strip(bytes(1))!r}'])
    if k == 29: return kids(H + 108, [f'placed {zs(b[H+24:H+56])!r} box {fl(b[H:H+24])} u32 {b[H+56:H+60].hex()} matrix {fl(b[H+60:H+76])} | {fl(b[H+76:H+92])} | {fl(b[H+92:H+108])}'])
    if 20 <= k <= 23:
        d = b[H:]; f, ah, fl4 = U('HHH', d, 0); t = d[72:]
        r = f"dimension font {f} arrow {ah} flags {fl4:04x} height {fl(d[6:10])} arrow {fl(d[10:14])} offset {fl(d[14:18])} past {fl(d[18:22])} arrow-h {fl(d[22:26])} tol {fl(d[26:34])} base {fl(d[34:38])} places {U('B',d,38)[0]} prefix {zs(d[39:72])!r} suffix {zs(d[40+len(zs(d[39:72])):72])!r}\n         "
        if k == 20: return r + f"kind {t[0]:02x}{t[1]:02x} points {fl(t[2:34])} sep {t[34:42].hex()} fixed {fl(t[42:46])}"
        return r + f"rest {t.hex(' ', 4)}"
    if k == 30: a, p2, v, z = U('IIII', b, H + 0 if 0 else H - 0 + 2 - 2) if 0 else U('IIII', b, H + 2 - 0) if 0 else (U('H', b, H+2)[0], U('H', b, H+6)[0], U('H', b, H+10)[0], b[H:H+16].hex(' ', 2)); return f"attribute {z} at,h,stretch,angle,spacing {fl(b[H+16:H+40])} flags {b[H+40:H+46].hex(' ', 2)} tag {zs(b[a:])!r} prompt {zs(b[p2:])!r} value {zs(b[v:])!r}"
    if k == 129: return f'note {zs(b[H+2:H+34])!r} text {zs(b[H+34:])!r}'
    if k == 14: return 'line3 ' + fl(b[H:])
    if k == 15: t, st, a, e, n, f, g = U('BBffHBB', b, H); return f'path3 type {t} steps {st} from {a:.6g} to {e:.6g} n {n} flags {f:02x},{g:02x} {fl(b[H+14:])}'
    if k == 17 and len(b) > H + 4 or k == 18:
        o = H + (2 if k == 17 else 0); r = [b[H:o].hex()]
        while o + 4 <= len(b):
            n = U('I', b, o)[0]
            if n < 5: r.append('end ' + b[o:].hex()); break
            r.append(show(o, b[o:o+n]).replace('\n', '\n      ')); o += n
        return 'holds ' + '\n         '.join(r)
if __name__ == '__main__':
    a = load(sys.argv[1]); m = sys.argv[2:] or ['']
    if m[0] == 'diff':
        c = load(m[1]); x = [q for _, q in blocks(a)]; y = [q for _, q in blocks(c)]
        if a[:128] != c[:128]: print('header', a[:128].hex(), '\n      ', c[:128].hex())
        import difflib
        for op, i, j, k, l in difflib.SequenceMatcher(None, x, y, False).get_opcodes():
            if op == 'equal': continue
            for z in range(max(j - i, l - k)):
                u = x[i+z] if i + z < j else None; v = y[k+z] if k + z < l else None
                if u and v and len(u) == len(v) and u[4] == v[4]: print(f'block {i+z} kind {u[4]} table {u[5] if u[4]==0 else ""} len {len(u)}: ' + ', '.join(f'@{o}:{u[o]:02x}>{v[o]:02x}' for o in range(len(u)) if u[o] != v[o])[:1500])
                else:
                    if u: print('-', show(0, u))
                    if v: print('+', show(0, v))
    else:
        print('header', a[:128].hex(' ', -4)); print(repr(a[:48]), len(a))
        for p, b in blocks(a):
            if b[4] == 0 and len(b) > 5 and m[0] != 'all': print(f'{p:6} table {b[5]} len {len(b)}')
            else: print(show(p, b))
