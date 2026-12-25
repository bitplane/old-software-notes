"""imports.py DLL - list what a DLL needs, by library;  imports.py DLL LIB - which of it the file LIB does not offer"""
import sys, struct
class PE:
    def __init__(s, p):
        s.d = d = open(p, 'rb').read(); pe = struct.unpack_from('<I', d, 60)[0]; n = struct.unpack_from('<H', d, pe+6)[0]; o = struct.unpack_from('<H', d, pe+20)[0]
        s.s = [struct.unpack_from('<8sIIII', d, pe+24+o+40*i) for i in range(n)]; s.dir = [struct.unpack_from('<I', d, pe+24+96+8*i)[0] for i in range(3)]
    def off(s, r):
        for x in s.s:
            if x[2] <= r < x[2]+max(x[1], x[3]): return r-x[2]+x[4]
    def z(s, r): p = s.off(r); return s.d[p:s.d.index(b'\0', p)].decode('latin1')
    def imports(s):
        i = s.off(s.dir[1]); o = {}
        while True:
            e = struct.unpack_from('<5I', s.d, i); i += 20
            if not e[3]: return o
            t = s.off(e[0] or e[4]); l = []
            while True:
                v, = struct.unpack_from('<I', s.d, t); t += 4
                if not v: break
                l.append('#%d' % (v & 0xFFFF) if v >> 31 else s.z(v+2))
            o[s.z(e[3]).lower()] = l
    def exports(s):
        i = s.off(s.dir[0]); e = struct.unpack_from('<10I', s.d, i+0); n = e[6]; base = e[4]; f = e[5]
        return {s.z(struct.unpack_from('<I', s.d, s.off(e[8])+4*k)[0]) for k in range(n)} | {'#%d' % (base+k) for k in range(f)}
a = PE(sys.argv[1]).imports()
if len(sys.argv) == 2:
    for k, v in a.items(): print(k, len(v))
else:
    n = sys.argv[2].split('/')[-1].lower(); x = PE(sys.argv[2]).exports(); print(sys.argv[1].split('/')[-1], n, [v for v in a.get(n, []) if v not in x])
