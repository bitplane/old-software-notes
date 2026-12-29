"""tcw.py FILE [all|raw] - list a TurboCAD 3-7 drawing. tcw.py FILE FILE2 diff - what differs. Run with python3 -I
Every byte of the stream Contents is read; anything that doesn't fit stops it."""
import struct, sys, os
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
from ole import streams
NAME = {0x0C:'kind',0x0E:'flags',0x17:'id',1:'layer',2:'pen',3:'width',4:'line',5:'lscale',6:'brush',8:'fill',9:'fscale',0x0A:'ends',0x0B:'tool',0x0F:'text',0x10:'pk',0x0D:'space',0x19:'font',0x2C:'scale',0x14:'box',0x12:'data',0x20:'p20'}
KIND = {0:'none',1:'DRAWING',2:'circle',3:'k3',4:'viewport',5:'block',6:'text',7:'group',11:'path',14:'tooldata',16:'hatching',17:'insert'}
class R:
    def __init__(s, d, p=0): s.d, s.p, s.big = d, p, False
    def u(s, f):
        v = struct.unpack_from('<'+f, s.d, s.p); s.p += struct.calcsize('<'+f); return v[0] if len(v) == 1 else v
    def val(s, t):
        if t == 0: return None
        if t == 1: n = s.u('B'); s.p += n; return s.d[s.p-n:s.p].decode('cp1252', 'replace')
        if t == 0x19: n = s.u('H'); s.p += n; return s.d[s.p-n:s.p].decode('cp1252', 'replace')
        if t == 5: return s.u('B')
        if t in (6, 0x1B): return s.u('H')
        if t == 7: return s.u('i')
        if t in (3, 8): return s.u('f')
        if t == 0x0A: return s.u('d')
        if t == 0x0D: return s.u('4f')
        if t == 0x0E: return s.u('6f')
        if t == 0x10: return s.u('2d')
        if t in (0x11, 0x12): return s.u('3d')
        raise ValueError('type %#x at %#x: %s' % (t, s.p, s.d[max(0, s.p-24):s.p+24].hex(' ')))
    def prop(s): k = s.u('B'); t = s.u('B'); return k, t, s.val(t)
    def want(s, *ks):
        k, t, v = s.prop()
        if k not in ks: raise ValueError('property %#x at %#x' % (k, s.p))
        return k, t, v
def tooldata(b, kind=None):
    """settings of a tool: {number: value}, or raw bytes"""
    if len(b) == 48 and struct.unpack_from('<I', b)[0] != 48: return {'six': struct.unpack('<6d', b)}
    if b[-1:] == b'\0' and all(32 <= c < 127 for c in b[:-1]): return {'str': b[:-1].decode()}
    try:
        n0, n = struct.unpack_from('<II', b, 0); o = {}; p = 8
        if n0 != len(b): raise ValueError
        while p < len(b):
            i, off, vt = struct.unpack_from('<III', b, p); p += 8
            if off != p: raise ValueError
            p += 4
            if vt == 5: v, = struct.unpack_from('<d', b, p); p += 8
            elif vt in (2, 0x12, 0x0B): v, = struct.unpack_from('<H', b, p); p += 2
            elif vt in (3, 0x13): v, = struct.unpack_from('<I', b, p); p += 4
            elif vt == 8: l, = struct.unpack_from('<I', b, p); v = b[p+4:p+4+l]; p += 4+l
            else: return {'raw': b.hex(), 'vt': vt}
            o[i] = v
        return o if p == len(b) else {'raw': b.hex()}
    except (ValueError, struct.error): return {'raw': b.hex()}
def objects(r, st):
    """one object: its properties, then 15, what is inside, 16"""
    out = []
    pend = []
    while True:
        k = r.d[r.p]
        if k == 0x15:
            r.p += 1; o = {'p': dict(st), 'set': pend, 'in': [], 'pts': []}; pend = []
            r_inside(r, st, o); return o
        k, t, v = r.prop(); st[k] = v; pend.append((k, t, v))
        if k == 0x12: extra(r, st, pend, t, v)
        if k == 0x2C and r.d[r.p] == 6: r.p += 1; w = r.u('H'); st['2C+'] = w; pend.append(('2C+', 6, w))
def xdata(r, n):
    """AutoCAD's extended data, kept from a DXF or DWG: n times a group code and a text, or a code, 0 and a typed value"""
    o = []
    for _ in range(n):
        assert r.u('B') == 6; c = r.u('H'); assert r.u('B') == 6; l = r.u('H')
        if l: r.p += l; o.append((c, r.d[r.p-l:r.p-1].decode('cp1252')))
        else: o.append((c, r.val(r.u('B'))))
    return o
def extra(r, st, pend, t, v):
    if t == 7 and v > 0 and r.d[r.p:r.p+4] == b'\x06\xe9\x03\x06': pend[-1] = ('xdata', 7, xdata(r, v)); return
    if t == 7 and v >= 0:
        b = r.d[r.p:r.p+v]; r.p += v; st[0x12] = b; pend[-1] = (0x12, 7, b)
    elif t == 1 and r.d[r.p] == 5: r.p += 1; w = r.u('B'); st['12+'] = w; pend.append(('12+', 5, w))
def r_inside(r, st, o):
    loose = []; start = r.p
    while True:
        k = r.d[r.p]
        if k == 0x16: r.p += 1; o['tail'] = loose; return
        if k == 0x15:
            r.p += 1; c = {'p': dict(st), 'set': loose, 'in': [], 'pts': []}; loose = []; o['in'].append(c); r_inside(r, st, c); continue
        k, t, v = r.prop()
        if k == 0x13: o['pts'].append((st.get(0x10), v)); 
        elif k == 0x14: o['box'] = v
        else:
            st[k] = v; loose.append((k, t, v))
            if k == 0x12: extra(r, st, loose, t, v)
            if k == 0x2C and r.d[r.p] == 6: r.p += 1; w = r.u('H'); st['2C+'] = w; loose.append(('2C+', 6, w))
def read(data):
    ss = streams(data); d = ss['Contents']; r = R(d); f = {'streams': ss, 'order': []}
    while True:
        s = r.u('B')
        if s == 0xFF: break
        n = r.u('I'); f['order'].append((s, n)); L = f.setdefault(s, [])
        if s == 2:
            for _ in range(n): k, t, v = r.prop(); L.append((k, v))
        elif s in (1, 0x0D, 0x0F, 0x08, 0x10):
            for _ in range(n): L.append((r.want(1)[2], r.want(2)[2]))
        elif s == 5:
            for _ in range(n):
                a = r.want(1)[2]; m = r.want(2)[2]; l = []
                for _ in range(m): assert r.u('B') == 0x0A; l.append(r.u('d'))
                L.append((a, l))
        elif s == 0x11:
            for _ in range(n):
                a = r.want(1)[2]; k = r.want(2)[2]; g = lambda: r.val(r.u('B'))
                if k == 2: L.append((a, k, g()))
                elif k == 3:
                    fam = []
                    while True:
                        h = [g() for _ in range(5)]; h.append([g() for _ in range(g())]); fam.append(h)
                        if not g(): break
                    L.append((a, k, fam))
                else: raise ValueError('hatch kind %d %s' % (k, a))
        elif s == 4:
            for _ in range(n):
                l = {}
                while True:
                    k, t, v = r.prop(); l[k] = v
                    if k == 1: break
                L.append(l)
        elif s == 0x0B:
            for _ in range(n): L.append((r.want(1)[2], r.want(2)[2]))
        elif s == 0x0C:
            for _ in range(n): a = r.want(1)[2]; L.append((a, objects(r, {})))
        elif s == 9:
            for _ in range(n): a = r.want(1)[2]; L.append((a, objects(r, {})))
        elif s in (0x0A, 7):
            o = objects(r, {}); L.append(o)
            if len(o['in']) != n: o['count'] = n
        else: raise ValueError('section %#x with %d at %#x: %s' % (s, n, r.p, d[r.p:r.p+60].hex(' ')))
    f['end'] = d[r.p:]; f[0xFFFF] = r.p; return f
def show(v):
    if isinstance(v, list): return '[' + ', '.join(show(x) for x in v) + ']'
    if isinstance(v, float): return '%.7g' % v
    if isinstance(v, tuple): return '(' + ', '.join(show(x) for x in v) + ')'
    if isinstance(v, bytes): t = tooldata(v); return 'raw%d:%s' % (len(v), t['raw'][:400]) if 'raw' in t else '{' + ' '.join('%s=%s' % (k, show(x)) for k, x in t.items()) + '}'
    if isinstance(v, int) and not isinstance(v, bool) and abs(v) > 4095: return '%#x' % (v & 0xFFFFFFFF)
    return repr(v) if isinstance(v, str) else str(v)
SHORT = False
def lines(o, ind=0, out=None):
    out = [] if out is None else out
    if SHORT and o['p'].get(0x0B) == 'Internal' and ind > 2: return out
    nm = lambda k: NAME.get(k, k if isinstance(k, str) else '%02x' % k)
    out.append('  '*ind + KIND.get(o['p'].get(0x0C), str(o['p'].get(0x0C))) + ' ' + ' '.join('%s=%s' % (nm(k), show(v)) for k, t, v in o['set'] if k != 0x0C))
    if o['pts']: out.append('  '*ind + '   pts ' + ' '.join(('' if k is None else '%x' % k) + show(v) for k, v in o['pts']))
    if 'box' in o: out.append('  '*ind + '   box ' + show(o['box']))
    for c in o['in']: lines(c, ind+1, out)
    if [x for x in o.get('tail', ()) if x[0] != 0x10]: out.append('  '*ind + '   after: ' + ' '.join('%s=%s' % (nm(k), show(v)) for k, t, v in o['tail'] if k != 0x10))
    return out
def listing(f, all_=False):
    o = ['head ' + ' '.join('%d=%s' % (k, show(v)) for k, v in f.get(2, []))+'  sections ' + ' '.join('%02x:%d' % x for x in f['order']) + '  end ' + f['end'].hex()]
    if all_:
        o += ['var %s = %s' % (a, show(v)) for a, v in f.get(1, [])]
        o += ['linestyle %s %s' % (a, [round(x, 6) for x in l]) for a, l in f.get(5, [])] + ['pattern %s %s %s' % (h[0], h[1], h[2]) for h in f.get(0x11, [])]
        for a, ob in f.get(0x0C, []): o.append('style %r' % a); o += lines(ob, 1)
        for s in (0x0D, 0x0F, 8, 0x10): o += ['sec%02x %s = %s' % (s, a, b) for a, b in f.get(s, [])]
    o += ['layer ' + ' '.join('%s=%s' % (k, show(v)) for k, v in l.items()) for l in f.get(4, [])] + ['view %s %s' % (a, show(v)) for a, v in f.get(0x0B, [])]
    for a, ob in f.get(9, []): o.append('BLOCK %r' % a); o += lines(ob, 1)
    for s in (0x0A, 7):
        for ob in f.get(s, []): o.append('SECTION %02x' % s); o += lines(ob, 1)
    return o
if __name__ == '__main__':
    a = sys.argv[1:]
    if a[-1] == 'short': SHORT = True; a.pop()
    if a[-1] == 'diff':
        import difflib
        x, y = [listing(read(open(p, 'rb').read()), True) for p in a[:2]]
        print('\n'.join(l for l in difflib.unified_diff(x, y, lineterm='', n=0) if not l.startswith(('---', '+++', '@@'))))
    else:
        f = read(open(a[0], 'rb').read()); print('\n'.join(listing(f, len(a) > 1)))
