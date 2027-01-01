#!/usr/bin/env python3
"""varkon.py [--svg OUT.svg] [--view x,y,z] [--json] FILE... - read jobs of Varkon 1.15 (Linux, i386): .RES, .MBO, .JOB
Every byte is accounted for: known field, padding, filler, or a complaint. No other modules needed."""
import sys, struct, math, json, os

class Bad(Exception): pass

# ---------- records as a C compiler of 1997 lays them out: 2-byte short, 4-byte int, 8-byte double on a 4-byte border
SZ = {'b':1,'B':1,'h':2,'i':4,'I':4,'d':8}; AL = {'b':1,'B':1,'h':2,'i':4,'I':4,'d':4}
class Rec:
    def __init__(s, name, spec):
        s.name, s.f, o, big = name, [], 0, 1
        for w in spec.split():
            n, t = w.split(':'); k = 1
            if t[0].isdigit(): k = int(t.rstrip('bBhiIdcs')); 
            c = t[-1]
            if c == 's': al, sz = 1, k
            else: al, sz = AL[c], SZ[c]*k
            o = (o+al-1)//al*al; big = max(big, al); s.f.append((n, o, k, c)); o += sz
        s.end = o; s.size = (o+big-1)//big*big
        used = set()
        for n,o,k,c in s.f: used.update(range(o, o+(k if c == 's' else SZ[c]*k)))
        s.pad = [i for i in range(s.size) if i not in used]
    def read(s, b, at):
        if at < 0 or at+s.size > len(b): raise Bad(f'{s.name} at {at:#x} runs out of the file')
        r = {}
        for n,o,k,c in s.f:
            if c == 's': r[n] = cstr(b[at+o:at+o+k])
            else:
                v = struct.unpack_from('<%d%s' % (k, c), b, at+o); r[n] = v[0] if k == 1 else v
        return r
def cstr(b): return bytes(b).split(b'\0')[0].decode('latin1')

HED = 'type:h p_ptr:i n_ptr:i seq:h ord:h vers:h g_ptr:3i blank:b hit:b pen:h level:h _:0h '
def E(name, spec):   # an entity: the common head is a structure of its own, 40 bytes long
    r = Rec(name, spec); h = Rec('head', HED)
    r2 = Rec(name, ''); r2.f = h.f[:-1] + [(n, o+40, k, c) for n,o,k,c in r.f]; r2.size = 40+(r.size+3)//4*4
    used = set()
    for n,o,k,c in r2.f: used.update(range(o, o+(k if c == 's' else SZ[c]*k)))
    r2.pad = [i for i in range(r2.size) if i not in used]; return r2
ENT = {
 0: E('transform', 'mat:16d csys:i'),
 1: E('point', 'at:3d csys:i'),
 2: E('line', 'font:h dash:d p1:3d p2:3d csys:i'),
 4: E('arc', 'font:h dash:d x:d y:d r:d a1:d a2:d length:d nseg:h seg:i csys:i'),
 8: E('curve', 'font:h dash:d length:d nseg:h seg:i plane:i csys:i ngraph:h graph:i'),
 16: E('surface', 'kind:h font:h dash:d nu:h nv:h ngu:h ngv:h table:i csys:i nwire:6h wire:6i uorder:i vorder:i nku:i nkv:i ku:i kv:i cpts:i box:6d boxflag:h'),
 32: E('text', 'at:3d font:h height:d width:d slant:d angle:d n:h str:i csys:i'),
 64: E('hatch', 'font:h dash:d dist:d angle:d n:h lines:i csys:i'),
 128: E('ldim', 'p1:3d p2:3d p3:3d way:h arrow:d size:d digits:h auto:b csys:i'),
 256: E('cdim', 'p1:3d p2:3d p3:3d way:h arrow:d size:d digits:h auto:b csys:i'),
 512: E('rdim', 'p1:3d p2:3d p3:3d r:d arrow:d size:d digits:h auto:b csys:i'),
 1024: E('adim', 'at:3d r:d a1:d r1:d a2:d r2:d tdir:d arrow:d size:d digits:h auto:b csys:i'),
 4096: E('group', 'name:21s n:h members:i'),
 8192: E('csys', 'name:11s mat:16d csys:i'),
 16384: E('part', 'name:21s old:h dsize:h data:i idtab:i nid:h'),
 32768: E('bplane', 'p1:3d p2:3d p3:3d p4:3d csys:i'),
}
SEG = Rec('segment', 'c0:4d c1:4d c2:4d c3:4d next:i offset:d length:d kind:h sub:h surf:i surf2:i')
PDAT = Rec('part data', 'type:h attr:h csys:i npar:h types:i values:i vsize:h attrs:i asize:h')
MAT = Rec('matrix', 'm:16d')
SYS = Rec('system', 'serial:h ver:h rev:h level:1s year_c:h mon_c:h day_c:h hour_c:h min_c:h year_u:h mon_u:h day_u:h hour_u:h min_u:h sysname:9s dummy:5s opmode:h mpcode:h release:9s version:9s crypt:I')
META = Rec('meta', 'pagsiz:h logmax:h logusd:h fysmax:h fysusd:h pfsiz:i pfcnt:i wrcnt:i rdcnt:i ipgnum:h dpgnum:h datofs:h')
PATCH = Rec('patch', 'kind:h data:i cptr:i su:h sv:h iu:h iv:h us:d ue:d vs:d ve:d box:6d boxflag:h cone:4d coneflag:h')
CUBP = Rec('cubic patch', 'x:16d y:16d z:16d offset:d'); RATP = Rec('rational patch', 'x:16d y:16d z:16d w:16d offset:d')
ATTR = Rec('attributes', 'pen:i level:i lfont:i afont:i ldashl:d adashl:d tsize:d twidth:d tslant:d dtsize:d dasize:d dndig:i dauto:i xfont:i xdashl:d blank:i hit:i save:i cfont:i cdashl:d tfont:i sfont:i sdashl:d nulines:i nvlines:i')
VIEW = Rec('view', 'name:16s is3d:b bydir:b dir:3d mat:9d dist:d win:4d')
PAGE = 1024; FILL = 0x81
MTYPE = {1:'BASIC?', 2:'DRAWING', 3:'GEOMETRY'}

class Res:
    def __init__(s, b):
        s.b, s.says, s.junk = b, [], 0
        if len(b) < 4: raise Bad('empty .RES: the program had not saved it yet')
        s.pf = struct.unpack_from('<i', b)[0]
        if s.pf < 4 or (s.pf-4) % PAGE or s.pf+SYS.size > len(b): raise Bad(f'not a .RES: the first number, {s.pf:#x}, is no page border')
        s.sys = SYS.read(b, s.pf); at = s.pf+SYS.size; s.meta = META.read(b, at); at += META.size
        s.dpg, s.dofs, s.ipg, s.nid, s.root = struct.unpack_from('<hhhhi', b, at); at += 12
        n = s.meta['logmax']; s.tab = {}
        if at+8*n != len(b): s.says.append(f'{len(b)-at-8*n} bytes too many or too few after {n} pages in the page table')
        for i in range(n):
            p, a = struct.unpack_from('<ib', b, at+8*i)
            if a:
                if -p < 4 or -p+PAGE > s.pf: raise Bad(f'page {i} points outside the file')
                s.tab[i] = -p
            elif p != -999999: s.says.append(f'page {i} was freed')
        if len(s.tab) != (s.pf-4)//PAGE: s.says.append(f'{(s.pf-4)//PAGE} pages in the file, {len(s.tab)} in the table')
        s.use = {i: bytearray(PAGE) for i in s.tab}; s.kinds = {}; s.erased = 0; s.items = []
        s.top = s.part(s.root, True); s.items = s.ids(0, s.nid+1, 'main'); s.leftovers()
    def raw(s, la, n, what):
        "n bytes at logical address la; they may run over pages that follow each other"
        out = b''
        while n:
            pg, o = divmod(la, PAGE); k = min(n, PAGE-o)
            if pg not in s.tab: raise Bad(f'{what} at {la:#x}: no such page')
            u = s.use[pg]
            for i in range(o, o+k):
                if u[i] and what not in SHARE: s.says.append(f'{what} at {la:#x} lies over another record'); break
            u[o:o+k] = b'\1'*k; out += s.b[s.tab[pg]+o:s.tab[pg]+o+k]; la += k; n -= k
        return out
    def rec(s, r, la): return r.read(s.raw(la, r.size, r.name), 0)
    def chain(s, la, n, what):
        "n bytes kept in whole pages: each begins with the address of the next one, the last with 0"
        out = b''
        while la:
            if la % PAGE: raise Bad(f'{what} at {la:#x}: does not begin on a page')
            nx = struct.unpack('<i', s.raw(la, 4, what))[0]; k = min(n-len(out), PAGE-4); out += s.raw(la+4, k, what); la = nx
        if len(out) != n: raise Bad(f'{what}: {len(out)} bytes instead of {n}')
        return out
    def big(s, la, n, what, limit): return s.raw(la, n, what) if n < limit else s.chain(la, n, what)
    def part(s, la, root=False):
        d = s.rec(ENT[16384], la)
        return d
    def ids(s, tab, n, where):
        out = []
        t = struct.unpack('<%di' % n, s.raw(tab, 4*n, 'id table')) if n > 0 else ()
        for i, la in enumerate(t):
            if la == -1: continue
            if la == -2: s.erased += 1; continue
            chain = []
            while la:
                e = s.entity(la); 
                if e['seq'] != i: s.says.append(f'{where}: object {e["seq"]} stands in place {i}')
                chain.append(e); la = e['n_ptr']
            out += reversed(chain)
        return out
    def entity(s, la):
        t = struct.unpack('<H', s.b[s.pos(la):s.pos(la)+2])[0]
        if t not in ENT: raise Bad(f'unknown kind of object {t} at {la:#x}')
        d = s.rec(ENT[t], la); d['la'] = la; d['kind_'] = ENT[t].name; k = d['kind_']; s.kinds[k] = s.kinds.get(k, 0)+1
        if k in ('line','arc','curve','text','hatch') and d['font'] not in (0,1,2) and k != 'text': s.says.append(f'{k} {d["seq"]}: line style {d["font"]}')
        if k == 'arc': d['segs'] = s.segs(d['seg'], d['nseg'])
        elif k == 'curve':
            d['segs'] = s.segs(d['seg'], d['nseg']); d['graph_segs'] = d['segs'] if d['graph'] == d['seg'] else s.segs(d['graph'], d['ngraph'])
            if d['plane']: d['plane_mat'] = s.rec(MAT, d['plane'])['m']
        elif k == 'text': d['text'] = s.raw(d['str'], d['n'], 'string').decode('latin1').removesuffix('\0') if d['n'] else ''  # n counts the 0 at the end
        elif k == 'hatch':
            f = struct.unpack('<%dd' % (4*d['n']), s.chain(d['lines'], 32*d['n'], 'hatch lines')); d['strokes'] = [f[i:i+4] for i in range(0, len(f), 4)]
        elif k == 'group': d['refs'] = struct.unpack('<%di' % d['n'], s.raw(d['members'], 4*d['n'], 'members'))
        elif k == 'part': s.partdata(d)
        elif k == 'surface': s.surface(d)
        return d
    def pos(s, la):
        pg, o = divmod(la, PAGE)
        if pg not in s.tab: raise Bad(f'no page for {la:#x}')
        return s.tab[pg]+o
    def segs(s, la, n):
        out = []
        while la: q = s.rec(SEG, la); out.append(q); la = q['next']
        if len(out) != n: s.says.append(f'{len(out)} segments instead of {n}')
        return out
    def partdata(s, d):
        p = s.rec(PDAT, d['data']); d['pdat'] = p
        if d['dsize'] != PDAT.size: s.says.append(f'part {d["name"]}: size of data {d["dsize"]}')
        d['pars'] = []
        if p['npar']:
            v = s.raw(p['values'], p['vsize'], 'values'); t = s.raw(p['types'], 8*p['npar'], 'types')
            for i in range(p['npar']): 
                k, o = struct.unpack_from('<bxxxi', t, 8*i)
                d['pars'].append(('INT', struct.unpack_from('<i', v, o)[0]) if k == 1 else ('FLOAT', struct.unpack_from('<d', v, o)[0]) if k == 2 else ('STRING', cstr(v[o:])) if k == 3 else ('VECTOR', struct.unpack_from('<3d', v, o)) if k == 4 else ('REF', v[o:o+80].hex()) if k == 5 else ('?%d' % k, None))
        if p['attrs']: d['attrs'] = ATTR.read(s.raw(p['attrs'], p['asize'], 'attributes'), 0)
        d['items'] = s.ids(d['idtab'], d['nid'], 'part '+d['name']) if d['idtab'] else []
    def surface(s, d):
        n = d['nu']*d['nv']; d['patches'] = []
        for la in struct.unpack('<%di' % n, s.big(d['table'], 4*n, 'patch table', PAGE+1)):
            if not la: d['patches'].append(None); continue
            p = s.rec(PATCH, la); k = p['kind']; q = None
            if k == 1: q = s.rec(CUBP, p['data'])
            elif k == 2: q = s.rec(RATP, p['data'])
            elif k == 3: q = LFTP.read(s.chain(p['data'], LFTP.size, 'lofted patch'), 0)
            elif k == 4: q = s.rec(FACP, p['data'])
            elif k == 5: pass                       # shares the data of patch su, sv
            elif k == 14: q = s.nurbs(p['data'])
            else: s.says.append(f'surface {d["seq"]}: patch kind {k} is not known here')
            p['geo'] = q; d['patches'].append(p)
        d['wires'] = [s.segs(la, k) for la, k in zip(d['wire'], d['nwire'])]
        if d['uorder']:
            d['ku_'] = s.floats(d['ku'], d['nku'], 'knots'); d['kv_'] = s.floats(d['kv'], d['nkv'], 'knots')
            nc = (d['nku']-d['uorder'])*(d['nkv']-d['vorder'])*3; d['cp_'] = s.floats(d['cpts'], nc, 'control points')
    def floats(s, la, n, what): return struct.unpack('<%df' % n, s.big(la, 4*n, what, PAGE))
    def nurbs(s, la):
        h = s.rec(NURB, la); return h
    def leftovers(s):
        s.old = 0
        for pg, u in sorted(s.use.items()):
            f = s.tab[pg]; i = 0
            fill = 0 if pg*PAGE < s.root and pg <= s.nid*4//PAGE else FILL   # the pages of the main table are cleared to 0
            while i < PAGE:
                if u[i] or s.b[f+i] == fill: i += 1; continue
                j = i
                while j < PAGE and not u[j] and s.b[f+j] != fill: j += 1
                if fill == 0: s.old += j-i; i = j; continue      # what an earlier drawing left in this block of memory
                s.says.append(f'page {pg}, {i:#x} to {j:#x}: {j-i} bytes that belong to nothing: {s.b[f+i:f+min(j,i+16)].hex()}'); i = j
SHARE = {'matrix'}
def struct_of(name, parts):
    "a record made of other records, one after the other"
    r = Rec(name, ''); r.f, o, r.sub = [], 0, []
    for n, x in parts:
        if isinstance(x, Rec): o = (o+3)//4*4; r.sub.append((n, o, x)); o += x.size
        else:
            o = (o+AL[x[-1]]-1)//AL[x[-1]]*AL[x[-1]]; k = int(x[:-1] or 1); r.f.append((n, o, k, x[-1])); o += SZ[x[-1]]*k
    r.size = (o+3)//4*4
    def read(b, at, r=r):
        d = Rec.read(r, b, at)
        for n, o, x in r.sub: d[n] = x.read(b, at+o)
        return d
    r.read = read; return r
LFTP = struct_of('lofted patch', [(n, SEG) for n in 'spine lim1 lim2 tan1 tan2 mid pval'.split()] + [('flag','h'), ('vs', ENT[2]), ('ve', ENT[2]), ('offset','d')])
FACP = Rec('facet', 'p1:3d p2:3d p3:3d p4:3d uv:8d triangles:i defined:i attrs:i')
NURB = Rec('nurbs', 'uorder:i vorder:i nku:i nkv:i c1:i c2:i c3:i ku:i kv:i cpts:i offset:d')

def date(d, k): return '%d-%02d-%02d %02d:%02d' % (1900+d['year_'+k], d['mon_'+k], d['day_'+k], d['hour_'+k], d['min_'+k]) if d['mon_'+k] else 'none'
def sysline(d): return 'Varkon %d.%d%s, serial %d, made %s, changed %s, on "%s" "%s" "%s"' % (d['ver'], d['rev'], d['level'], d['serial'], date(d,'c'), date(d,'u'), d['sysname'], d['release'], d['version'])

# ---------- .MBO: the compiled program, a tree of small records; a pointer counts from byte 4 of the file
OPS = {1:'>',2:'>=',3:'=',4:'<>',5:'<',6:'<=',7:'NOT ',8:' AND ',9:' OR ',10:'+',11:'-',12:'/',13:'*',14:'**'}
PREC = {9:1, 8:2, 7:3, 1:4,2:4,3:4,4:4,5:4,6:4, 10:5,11:5, 12:6,13:6, 14:7}
ATTRS = 'PEN LEVEL LFONT AFONT LDASHL ADASHL TSIZE TWIDTH TSLANT DTSIZE DASIZE DNDIG DAUTO XFONT XDASHL BLANK HIT SAVE CFONT CDASHL TFONT SFONT SDASHL NULINES NVLINES'.split()
ATTRIB = {1:'LOCAL',2:'GLOBAL',3:'BASIC',4:'MACRO'}
MODN = Rec('module', 'cls:b name:i type:b attr:b system:i pars:i symbols:i statements:i idmax:h datasize:i')
SYMN = Rec('symbol', 'name:i more:i less:i next:i')
class Mbo:
    def __init__(s, b, names=None):
        s.b, s.says, s.names = b, [], names or NAMES
        if len(b) < 0x6c: raise Bad('too short for a .MBO')
        s.size = struct.unpack_from('<i', b)[0]
        if s.size+4 != len(b): s.says.append(f'the first number says {s.size} bytes, the file has {len(b)-4}')
        s.m = b[4:]; s.u = bytearray(len(s.m)); s.unknown = {}; s.stat_list = []
        s.top = s.rec(MODN, 0); s.sys = SYS.read(s.m, 0x24); s.u[0x24:0x24+SYS.size] = b'\1'*SYS.size
        if s.top['cls'] != 1: raise Bad('not a .MBO: no module record at the start')
        s.name = s.str(s.top['name']); s.syms = {}; s.types = {}
        s.table(s.top['symbols'])
        s.pars = [s.param(p) for p in s.list(s.top['pars'])]
        s.text = s.source(); s.leftovers()
    def mark(s, o, n):
        if o < 0 or o+n > len(s.m): raise Bad(f'pointer {o:#x} leaves the module')
        s.u[o:o+n] = b'\1'*n
    def rec(s, r, o): s.mark(o, r.size); return r.read(s.m, o)
    def get(s, o, f):
        n = struct.calcsize('<'+f); s.mark(o, n); return struct.unpack_from('<'+f, s.m, o)
    def str(s, o):
        n = s.m.index(0, o); s.mark(o, n+1-o); return s.m[o:n].decode('latin1')
    def table(s, o):
        name, more, less, first, kind = s.get(o, 'iiiib'); s.syms[o] = (s.str(name), 'module')
        if kind != 6: s.says.append(f'the first symbol is of kind {kind}, not a module')
        s.mark(o+16, 24)
        while first:
            o = first; name, more, less, first, kind = s.get(o, 'iiiib'); s.mark(o+16, 4)
            if kind == 1:
                ty, ad, cl, de = s.get(o+20, 'iib3xi'); s.mark(o+28, 4); s.syms[o] = (s.str(name), 'var', ty, cl, de, ad)
            elif kind == 2:
                ty, val = s.get(o+20, 'ii'); s.syms[o] = (s.str(name), 'const', ty, val)
            elif kind == 3:
                x = s.get(o+20, 'iiii'); s.syms[o] = (s.str(name), 'label')
            else: raise Bad(f'symbol kind {kind} at {o:#x}')
    def list(s, o):
        if not o: return []
        c, h, t = s.get(o, 'b3xii'); s.mark(o, 4)
        if c != 8: raise Bad(f'no list at {o:#x} (class {c})')
        out = []
        while h:
            c, v, n = s.get(h, 'b3xii'); s.mark(h, 4)
            if c != 6: raise Bad(f'no list item at {h:#x} (class {c})')
            out.append(v); h = n
        return out
    def type(s, o):
        if o < 0:
            n = TYPES.get(o)
            if not n: s.unknown[o] = 'type'; n = 'TYPE%d' % o
            return n, ''
        size, kind, arr = s.get(o, 'ib3xi'); s.mark(o+4, 4)
        if kind == 3: return 'STRING', '*%d' % (size-1)
        if kind == 8:
            lo, up, base = s.get(arr, 'hhi'); t, l = s.type(base)
            return t, (l[:-1]+',' if l.startswith('(') else '(')+str(up if lo == 1 else '%d:%d' % (lo, up))+')' + ('' if l.startswith('(') or not l else l)
        raise Bad(f'type of kind {kind} at {o:#x}')
    def param(s, o):
        c, sy, de, pr = s.get(o, 'b3xiii'); s.mark(o, 4)
        if c != 2: raise Bad(f'no parameter at {o:#x}')
        n = s.syms[sy]; t, l = s.type(n[2]); x = f'{t} {n[0]}{l}'
        de = de or n[4]
        if de: x += ':=' + s.expr(de)
        if pr: x += ' > ' + q(s.str(pr))
        return x
    def system(s, o, what):
        n = s.names.get(o)
        if not n: s.unknown[o] = what; n = f'{what}{o}'
        return n
    def expr(s, o, p=0):
        c, k = s.get(o, 'bb2x'); s.mark(o, 4)
        if c != 4: raise Bad(f'no expression at {o:#x} (class {c})')
        d = o+4
        if k == 1:
            l, r, op = s.get(d, 'iib'); s.mark(d, 12); z = PREC[op]; x = s.expr(l, z)+OPS[op]+s.expr(r, z+1); return f'({x})' if z < p else x
        if k == 2:
            l, op = s.get(d, 'ib'); s.mark(d, 8); x = OPS[op]+s.expr(l, 7); return f'({x})' if p > 5 else x
        if k == 3:
            t = s.get(d, 'b3x')[0]; s.mark(d, 4); d += 4
            if t == 1: return str(s.get(d, 'i')[0])
            if t == 2: return num(s.get(d, 'd')[0])
            if t == 3: return q(s.str(s.get(d, 'i')[0]))
            if t == 4: return 'vec('+','.join(map(num, s.get(s.get(d, 'i')[0], '3d')))+')'
            if t == 5:
                x = ''; 
                while True:
                    a, b_, n = s.get(d, 'hhi'); x += '#%d' % a + ('.%d' % b_ if b_ != 1 else '')
                    if not n: return x
                    d = n
            raise Bad(f'constant of type {t}')
        if k == 4: return s.id(s.get(d, 'i')[0])
        if k == 5: v, l = s.get(d, 'ii'); return s.id(v)+'('+','.join(s.arg(i) for i in s.list(l))+')'
        if k == 6: v, f = s.get(d, 'ib'); s.mark(d, 8); return s.expr(v, 9)+'.'+'?XYZ'[f]
        if k == 7: v, l = s.get(d, 'ii'); return s.system(v, 'FUNC')+'('+','.join(s.arg(i) for i in s.list(l))+')'
        raise Bad(f'expression kind {k}')
    def arg(s, o):
        if o and s.m[o] == 5: return s.attr(o)
        return s.expr(o) if o else ''
    def attr(s, o):
        c, i, v = s.get(o, 'bb2xi'); s.mark(o, 4)
        if c != 5: raise Bad(f'no attribute at {o:#x}')
        return (ATTRS[i-1] if 0 < i <= len(ATTRS) else f'ATTR{i}')+'='+s.expr(v)
    def id(s, o): return s.system(o, 'NAME') if o < 0 else s.syms[o][0]
    def named(s, l):
        out = [s.attr(o) for o in s.list(l)]
        return ':'+','.join(out) if out else ''
    def stats(s, l, d):
        for o in s.list(l): s.stat(o, d)
    def stat(s, o, d, lead=''):
        if not o: return
        c, k = s.get(o, 'bb2x'); s.mark(o, 4); w = '  '*d+lead; a = o+4; put = s.out.append
        if c != 3: raise Bad(f'no statement at {o:#x} (class {c})')
        if k == 1: l, r = s.get(a, 'ii'); put(f'{w}{s.expr(l)}:={s.expr(r)};')
        elif k == 2:
            l, e = s.get(a, 'ii'); first = True
            for co in s.list(l):
                c, x, y = s.get(co, 'b3xii'); s.mark(co, 4)
                put(f'{w if first else "  "*d}{"if" if first else "elif"} {s.expr(x)} then'); s.stats(y, d+1); first = False
            if e: put('  '*d+'else'); s.stats(e, d+1)
            put('  '*d+'endif;')
        elif k == 3:
            v, f, t, st, do = s.get(a, 'iiiii'); put(f'{w}for {s.id(v)}:={s.expr(f)} to {s.expr(t)}'+(f' step {s.expr(st)}' if st else '')+' do'); s.stats(do, d+1); put('  '*d+'endfor;')
        elif k == 4: put(f'{w}goto {s.id(s.get(a, "i")[0])};')
        elif k == 5: n, l = s.get(a, 'ii'); put(f'{w}{s.system(n, "PROC")}('+','.join(s.arg(i) for i in s.list(l))+');')
        elif k == 6:
            i, n, p, pp, na = s.get(a, 'h2xiiii'); s.mark(a, 4); x = ','.join([f'#{i}', s.str(n)+'('+','.join(s.arg(j) for j in s.list(p))+')']+[s.arg(j) for j in s.list(pp)])
            put(f'{w}part({x}{s.named(na)});')
        elif k == 7:
            i, n, p, na = s.get(a, 'h2xiii'); s.mark(a, 4); nm = s.system(n, 'GEO'); s.stat_list.append((i, nm)); x = ','.join([f'#{i}']+[s.arg(j) for j in s.list(p)])
            put(f'{w}{nm}({x}{s.named(na)});')
        elif k == 8: put(f'{w};')
        elif k == 9: la, st = s.get(a, 'ii'); s.stat(st, d, s.id(la)+': ') if st else put(f'{w}{s.id(la)}: ;')
        else: raise Bad(f'statement kind {k}')
    def source(s):
        t = s.top; s.out = []
        s.out.append(f'{ATTRIB.get(t["attr"], t["attr"])} {MTYPE.get(t["type"], t["type"])} MODULE {s.name}('+(('\n  '+';\n  '.join(s.pars)) if s.pars else '')+');')
        for v in s.syms.values():
            if v[1] == 'var' and v[3] == 1:
                a, l = s.type(v[2]); s.out.append(f'  {a} {v[0]}{l};')
            elif v[1] == 'const': x = s.expr(v[3]); s.out.append(f'  CONSTANT {s.type(v[2])[0]} {v[0]}={x};')
            elif v[1] == 'var' and v[3] not in (2,3): s.says.append(f'variable {v[0]} of class {v[3]}')
        s.out.append('BEGINMODULE'); s.stats(t['statements'], 1); s.out.append('ENDMODULE'); return '\n'.join(s.out)+'\n'
    def orphan(s, o):
        old = bytes(s.u); c = s.m[o]
        try:
            if c == 3:
                keep, s.out = s.out, []; n = len(s.stat_list)
                try: s.stat(o, 1); s.dropped += s.out
                finally: s.out = keep; del s.stat_list[n:]
                return True
            if c == 4: s.expr(o)
            elif c == 8: [s.expr(x) for x in s.list(o) if x]
            else:
                c, v, nx = s.get(o, 'b3xii'); s.mark(o, 4); s.expr(v) if s.m[v] == 4 else None
            return True
        except (Bad, struct.error, IndexError, KeyError, ValueError): s.u[:] = old; return False
    def leftovers(s):
        i, n = 0, len(s.m); s.orphans = 0; s.dropped = []
        for i in range(0, n, 4):    # whole statements that were deleted by hand but never taken out of the file
            if not s.u[i] and s.m[i] == 3 and 0 < s.m[i+1] < 10 and s.m[i+2:i+4] == b'\0\0' and s.orphan(i): s.orphans += 1
        i = 0
        while i < n:                # nodes the compiler made and dropped again, such as an INT that it turned into a FLOAT
            if not s.u[i] and s.m[i] and i%8 == 0 and s.m[i] in (4,6,8) and s.orphan(i): s.orphans += 1
            i += 1
        i = 0
        while i < n:
            if s.u[i] or not s.m[i]: i += 1; continue
            j = i
            while j < n and not s.u[j] and s.m[j]: j += 1
            s.says.append(f'{i:#x}: {j-i} bytes that belong to nothing: {s.m[i:min(j,i+16)].hex()}'); i = j
        for o, w in s.unknown.items(): s.says.append(f'{w} number {o} has no name here yet')
def q(x): return '"'+x.replace('"', '""')+'"'
def num(v):
    x = repr(v); return x[:-2] if x.endswith('.0') and 0 else x
TYPES = {-0xde8:'FLOAT', -0xdd8:'INT', -0xdf8:'VECTOR', -0xe08:'REF', -0xe28:'STRING'}
# numbers of the built-in names in 1.15: learnt by compiling small programs, not from the program itself
NAMES = {-8:'poi_free', -64:'poi_proj', -120:'lin_free', -176:'lin_proj', -232:'lin_ang', -280:'lin_offs', -336:'lin_tan1', -392:'lin_tan2', -448:'arc_1pos',
 -504:'arc_2pos', -560:'arc_3pos', -616:'arc_offs', -672:'arc_fil', -880:'xhatch', -976:'text', -1024:'csys_3p', -1072:'group', -1120:'ldim',
 -1168:'cdim', -1216:'rdim', -1264:'adim', -1312:'arccos', -1360:'arcsin', -1408:'arctan', -1456:'cos', -1504:'sin', -1552:'tan', -1600:'ln',
 -1648:'log', -1696:'sqrt', -1744:'abs', -1792:'frac', -1840:'round', -1888:'trunc', -1936:'arcl', -1984:'intersect', -2040:'on', -2088:'vec',
 -2328:'mode_local', -2384:'mode_global', -2440:'set', -2488:'ascii', -2536:'str', -2584:'chr', -2632:'val', -2680:'length', -2728:'substr',
 -3752:'tang', -3800:'centre', -5024:'symb', -5120:'del', -5224:'blank', -5272:'unblank', -5464:'blank_lev', -5520:'unblank_lev', -5624:'act_lev',
 -5840:'act_view', -6472:'lst_exi', -6520:'lst_lin', -6624:'act_vnam', -6680:'act_pen', -6728:'act_scl', -7168:'act_jobnam', -7728:'act_tsize',
 -8120:'cur_comp', -8232:'finds', -8280:'vecl', -8328:'vecn', -8872:'vprod', -8920:'lin_perp', -9680:'b_plane', -9776:'csys_1p', -10248:'exit',
 -10296:'exestat', -10440:'set_basic', -10496:'cur_conic', -10608:'cur_spline', -10664:'cur_offs', -10720:'inv_on', -10768:'cur_trim', -10880:'curv',
 -10984:'inv_arcl', -11200:'n_intersect', -11368:'sur_exdef', -11424:'cur_sil', -11472:'cur_int', -11520:'cur_iso', -11568:'norm',
 -11616:'tform_move', -11728:'tform_rotl', -11784:'tform_mirr', -11896:'tform_usrdef', -11952:'tcopy', -12848:'sur_conic', -12904:'sur_offs', -13272:'mode_basic',
 -13328:'sur_splarr', -13440:'sur_approx', -13496:'sur_comp', -13552:'sur_trim', -13752:'cur_splarr', -13808:'cur_conarr', -13976:'cur_approx',
 -14416:'random', -15736:'sur_rot', -15840:'endp', -15888:'startp', -16544:'sur_usrdef', -16600:'sur_cyl', -16704:'sur_sweep', -16760:'sur_ruled'}

# ---------- .JOB: settings, one after the other
WIN = Rec('window', 'x:h y:h dx:h dy:h view:16s win:4d levels:250B'); WIN.size = 306
class Job:
    def __init__(s, b):
        s.b, s.says, s.at = b, [], 0
        s.sys = s.rec(SYS); s.type, s.attr, s.global_ref, s.csys_ptr = s.get('hhii'); s.csys = s.get('16d'); s.attrs = s.rec(ATTR)
        s.on = s.get('2000B'); s.names = {}
        s.unused = 0
        for i in range(100):
            n = s.get('h')[0]; raw = s.b[s.at:s.at+11]; s.at += 12
            if n > -1 and raw[0]: s.names[n] = cstr(raw)
        s.view = s.rec(VIEW); s.views = [v for v in (s.rec(VIEW) for i in range(20)) if v['name']]
        s.active = cstr(s.b[s.at:s.at+11]); s.at += 11
        s.grid = s.get('4d'); s.gridon = s.get('i')[0]; s.accuracy, s.scale = s.get('dd'); s.menu, s.stat, s.posmode = s.get('hhh')
        s.csys_la, n = s.get('ii'); s.windows = [s.rec(WIN) for i in range(n)]
        s.says += [f'{len(b)-s.at} bytes left at {s.at:#x}'] if s.at != len(b) else []
    def rec(s, r): d = r.read(s.b, s.at); s.at += r.size; return d
    def get(s, f): f = '<'+f; v = struct.unpack_from(f, s.b, s.at); s.at += struct.calcsize(f); return v
    def show(s):
        odd = {i: x for i, x in enumerate(s.on) if x}
        print('  module kind', MTYPE.get(s.type, s.type), ATTRIB.get(s.attr, s.attr), ' global_ref', s.global_ref, ' csys', s.csys_ptr, [round(x,3) for x in s.csys] if any(s.csys) else '-')
        print('  attributes', {k: v for k, v in s.attrs.items()}); print('  level marks', dict(list(odd.items())[:12]), ' names', s.names)
        for v in [s.view]+s.views: print('  view', v)
        print('  system', repr(s.active), ' grid', s.grid, s.gridon, ' accuracy', s.accuracy, ' scale', s.scale, ' menu', s.menu, s.stat, ' position', s.posmode, ' csys', s.csys_la)
        for w in s.windows: print('  window', {k: x for k, x in w.items() if k != 'levels'}, 'levels off', [i for i in range(2000) if not w['levels'][i//8]>>(i%8)&1][:12])

# ---------- shapes as points
def seg_at(q, t):
    c = [q['c0'][i]+t*(q['c1'][i]+t*(q['c2'][i]+t*q['c3'][i])) for i in range(4)]; w = c[3]; return [c[i]/w for i in range(3)]
def seg_pts(q, n=16):
    if q['offset']:
        out = []
        for i in range(n+1):
            t = i/n; p = seg_at(q, t); a, b = seg_at(q, max(0,t-1e-5)), seg_at(q, min(1,t+1e-5)); dx, dy = b[0]-a[0], b[1]-a[1]; l = math.hypot(dx, dy) or 1
            out.append([p[0]+q['offset']*dy/l, p[1]-q['offset']*dx/l, p[2]])
        return out
    return [seg_at(q, i/n) for i in range(n+1)]
def out(m, p): return [sum(p[i]*m[4*i+j] for i in range(3))+m[12+j] for j in range(3)]

def arclen(q, n=64):
    "running length of a segment at n+1 even steps"
    P = [seg_at(q, i/n) for i in range(n+1)]; L = [0.0]
    for a, b in zip(P, P[1:]): L.append(L[-1]+math.dist(a, b))
    return L
def cross(a, b): return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]
def unit(a): l = math.sqrt(sum(x*x for x in a)) or 1; return [x/l for x in a]
def on_plane(q, o, n):
    "where a segment goes through the plane at o with normal n"
    f = lambda t: sum((a-b)*c for a, b, c in zip(seg_at(q, t), o, n)); a = 0.0; k = 40
    for i in range(k):
        lo, hi = i/k, (i+1)/k
        if f(lo)*f(hi) <= 0 or abs(f(lo)) < 1e-9:
            for _ in range(60):
                m = (lo+hi)/2
                if f(lo)*f(m) <= 0: hi = m
                else: lo = m
            return seg_at(q, lo)
    return seg_at(q, 0 if abs(f(0)) < abs(f(1)) else 1)
def patch_at(p, u, v):
    "point of a patch at u, v from 0 to 1, without its offset; None for kinds that are not known"
    g, k = p['geo'], p['kind']
    if k in (1, 2):
        f = lambda a: sum(a[4*i+j]*u**i*v**j for i in range(4) for j in range(4)); w = f(g['w']) if k == 2 else 1; return [f(g[c])/w for c in 'xyz']
    if k == 4:
        a, b, c, d = g['p1'], g['p2'], g['p3'], g['p4']; return [(1-u)*(1-v)*a[i]+u*(1-v)*b[i]+u*v*c[i]+(1-u)*v*d[i] for i in range(3)]
    if k != 3: return None
    s = seg_at(g['lim1'], u) if g['flag'] in (3, 4) else None
    if g['flag'] == 4:                          # ruled: the same share of the arc length on both curves
        A, B = arclen(g['lim1']), arclen(g['lim2']); n = len(A)-1; x = u*n; i = min(int(x), n-1); r = (A[i]+(x-i)*(A[i+1]-A[i]))/(A[-1] or 1)*B[-1]
        j = 0
        while j < n-1 and B[j+1] < r: j += 1
        e = seg_at(g['lim2'], (j+(r-B[j])/((B[j+1]-B[j]) or 1))/n); return [(1-v)*a+v*b for a, b in zip(s, e)]
    if g['flag'] == 3:                          # turned: the angle goes evenly from the first curve to the last
        o, o2 = seg_at(g['spine'], 0), seg_at(g['spine'], 1); z = unit([b-a for a, b in zip(o, o2)])
        def split(q): h = sum((a-b)*c for a, b, c in zip(q, o, z)); return h, [a-b-h*c for a, b, c in zip(q, o, z)]
        m = max((i/8 for i in range(9)), key=lambda t: math.hypot(*split(seg_at(g['lim1'], t))[1])); x = unit(split(seg_at(g['lim1'], m))[1]); e = unit(split(seg_at(g['lim2'], m))[1])
        y = cross(z, x); full = math.atan2(sum(a*b for a, b in zip(e, y)), sum(a*b for a, b in zip(e, x))); full = full if full > 1e-9 or not p.get('turn') else full+2*math.pi
        h, r = split(s); c, w = math.cos(full*v), math.sin(full*v); q = cross(z, r); return [o[i]+h*z[i]+c*r[i]+w*q[i] for i in range(3)]
    if g['flag'] == 5:                          # swept: the section lies in a frame that goes along with the spine
        e = 1e-5; a = seg_at(g['spine'], max(0, u-e)); b = seg_at(g['spine'], min(1, u+e)); z = unit([y-x for x, y in zip(a, b)]); x = unit(cross(g['pval']['c0'][:3], z)); y = cross(z, x)
        o, q = seg_at(g['spine'], u), seg_at(g['lim1'], v); return [o[i]+q[0]*x[i]+q[1]*y[i]+q[2]*z[i] for i in range(3)]
    if g['flag'] in (1, 2):                     # conic: a conic section in the plane square to the spine
        e = 1e-5; a = seg_at(g['spine'], max(0, u-e)); b = seg_at(g['spine'], min(1, u+e)); n = unit([y-x for x, y in zip(a, b)]); o = seg_at(g['spine'], u)
        P, Q, T, S = (on_plane(g[c], o, n) for c in ('lim1', 'lim2', 'tan1', 'tan2')); d, f = [b-a for a, b in zip(P, T)], [b-a for a, b in zip(Q, S)]; w = [b-a for a, b in zip(P, Q)]
        c = cross(d, f); l = sum(x*x for x in c)
        if l < 1e-18: return None
        t = sum(a*b for a, b in zip(cross(w, f), c))/l; M = [a+t*b for a, b in zip(P, d)]
        pv = seg_at(g['pval'], u)[1] if g['flag'] == 1 else None
        if pv is None:
            m = on_plane(g['mid'], o, n); H = [(a+b)/2 for a, b in zip(P, Q)]; q = [b-a for a, b in zip(H, M)]; pv = sum((a-b)*c for a, b, c in zip(m, H, q))/sum(c*c for c in q)
        A, B, C = (1-pv)*(1-v)**2, 2*pv*v*(1-v), (1-pv)*v*v; return [(A*x+B*y+C*z)/(A+B+C) for x, y, z in zip(P, M, Q)]

def arc_pts(e, n=48):
    a, b = e['a1'], e['a2']; k = max(2, int(abs(b-a)/360*n)+1)
    return [[e['x']+e['r']*math.cos(math.radians(a+(b-a)*i/k)), e['y']+e['r']*math.sin(math.radians(a+(b-a)*i/k)), 0] for i in range(k+1)]
def text_box(x, y, a, h, w, n, turn=lambda p: p):
    "no letter shapes here: a text is its base line and a frame, n signs of h*w/60 each"
    l = n*h*w/60; c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    return [turn([x+u*c-v*s, y+u*s+v*c, 0]) for u, v in ((0,0),(l,0),(l,h),(0,h),(0,0))]
def straight_dim(e, sign):
    "linear and diameter dimensions: (strokes, text, x, y, angle)"
    x1, y1 = e['p1'][:2]; x4, y4 = e['p2'][:2]; x5, y5 = e['p3'][:2]; d = e['arrow']; q5 = d/5
    if (x1, y1) == (x4, y4): return [], '', 0, 0, 0
    sw = False
    if e['way'] == 0:
        fi = 180.0 if y5 > y1 and y5 > y4 else 0.0; sw = x4 > x1 if fi else x4 < x1
    elif e['way'] == 1:
        fi = 270.0 if x5 < x1 and x5 < x4 else 90.0; sw = y4 > y1 if fi == 270 else y4 < y1
    if sw: x1, y1, x4, y4 = x4, y4, x1, y1
    if e['way'] == 0: x2, y2, x3, y3 = x1, y5, x4, y5
    elif e['way'] == 1: x2, y2, x3, y3 = x5, y1, x5, y4
    else:
        dy, dx = x1-x4, y4-y1; l = math.hypot(dx, dy); dx /= l; dy /= l; pa = dx*(x5-x1)+dy*(y5-y1)
        if pa < 0: x1, y1, x4, y4 = x4, y4, x1, y1; dx, dy, pa = -dx, -dy, -pa
        x2, y2 = x1+pa*dx, y1+pa*dy; x3, y3 = x4+x2-x1, y4+y2-y1; fi = math.degrees(math.atan2(y3-y2, x3-x2)) % 360
    a, b, c = math.hypot(x3-x2, y3-y2), math.hypot(x5-x2, y5-y2), math.hypot(x5-x3, y5-y3)
    v1, v4 = math.hypot(x2-x1, y2-y1), math.hypot(x4-x3, y4-y3)
    if e['way'] == 0 and fi == 0: v1, v4 = -v1 if y1 < y5 else v1, -v4 if y4 < y5 else v4
    if e['way'] == 1 and fi == 90: v1, v4 = -v1 if x1 > x5 else v1, -v4 if x4 > x5 else v4
    txt = sign+'%.*f' % (e['digits'], a); tl = len(txt)*e['size']; under = 90 < fi <= 270
    if c > a and b < c: u2, u3, u7, u6 = b, c, c+2*d, -tl if under else 0
    elif b > a and c < b: u6, u2, u3, u7 = -(b+2*d), -b, -c, 0 if under else tl
    else: u3 = u7 = c; u2 = u6 = -b
    g = -d if u2*u3 > 0 else d
    st = [[(u2,v1),(u2,-q5)], [(u3,v4),(u3,-q5)], [(u6,0),(u7,0)], [(u2,0),(u2+g,q5),(u2+g,-q5),(u2,0)], [(u3,0),(u3-g,q5),(u3-g,-q5),(u3,0)]]
    k, s = math.cos(math.radians(fi)), math.sin(math.radians(fi)); f = lambda p: [x5+p[0]*k-p[1]*s, y5+p[0]*s+p[1]*k, 0]
    ta = (fi+180 if fi <= 180 else fi-180) if under else fi; o_ = f((0, -2*q5 if under else 2*q5))
    return [[f(p) for p in q] for q in st], txt if e['auto'] else '', o_[0], o_[1], ta
def radius_dim(e):
    x1, y1 = e['p1'][:2]; x2, y2 = e['p2'][:2]; x3, y3 = e['p3'][:2]; d = e['arrow']; q5 = d/5; out = []
    c = math.hypot(x1-x2, y1-y2); fi = math.atan2(y1-y2, x1-x2); g = math.atan2(y3-y2, x3-x2); l = math.hypot(x3-x2, y3-y2)
    f = lambda p, a: [x2+p[0]*math.cos(a)-p[1]*math.sin(a), y2+p[0]*math.sin(a)+p[1]*math.cos(a), 0]
    if c: out.append([f(p, fi) for p in ((0,0),(c,0),(c-d,q5),(c-d,-q5),(c,0))])
    else: out.append([f(p, g) for p in ((0,0),(d,q5),(d,-q5),(0,0))])
    out.append([f((0,0), g), f((l,0), g)]); txt = 'R%.*f' % (e['digits'], e['r']) if e['auto'] else ''; w = math.degrees(g) % 360
    under = 90 < w < 270; o_ = f((l, -q5) if under else (l-len(txt)*e['size'], q5), g)
    return out, txt, o_[0], o_[1], (180 if under else 0)+w
def angle_dim(e):
    x, y = e['at'][:2]; r = e['r']; d = e['arrow']; q5 = d/5; tv = e['tdir'] % 360; a, b = e['a1'] % 360, e['a2'] % 360
    if b <= a and e['a1'] != e['a2']: b += 360; tv += 360
    if tv > (a+b)/2+180: tv -= 360
    elif tv < (a+b)/2-180: tv += 360
    txt = '%.*f*' % (e['digits'], b-a) if e['auto'] else ''; l = max(0, len(txt)*e['size']-1); k = math.degrees(1/r)
    arc = lambda p, q: arc_pts({'x':x,'y':y,'r':r,'a1':p,'a2':q}); out = [arc(a, b)]
    if tv >= b: out += [arc(a-2*d*k, a), arc(b, tv if tv <= 180 else tv+l*k)]
    elif tv <= a: out += [arc(b, b+2*d*k), arc(tv-l*k if tv <= 180 else tv, a)]
    g = -d if tv <= a or tv >= b else d
    f = lambda p, w: [x+p[0]*math.cos(math.radians(w))-p[1]*math.sin(math.radians(w)), y+p[0]*math.sin(math.radians(w))+p[1]*math.cos(math.radians(w)), 0]
    out.append([f(p, a) for p in ((e['r1'],0),(r,0),(r+q5,g),(r-q5,g),(r,0),(r+q5,0))]); out.append([f(p, b) for p in ((e['r2'],0),(r,0),(r+q5,-g),(r-q5,-g),(r,0),(r+q5,0))])
    if not txt: return out, '', 0, 0, 0
    tv = tv-360 if tv >= 360 else tv; w = math.degrees(math.atan(l/2/r))
    if tv <= 180: ta, p, w = 270, (r+q5, l/2), tv-w
    else: ta, p, w = 90, (math.sqrt(max(0, r*r-l*l/4))-q5, -l/2), tv+w
    o_ = f(p, w); return out, txt, o_[0], o_[1], ta+w

def strokes(items, axis=10):
    "everything visible as (pen, level, style, dash, points, object); style 0 full, 1 dashed, 2 chain line, 9 text"
    for e in items:
        k = e['kind_']; st, da = e.get('font', 0), e.get('dash', 3)
        if k == 'part': yield from strokes(e['items'], axis); continue
        if e['blank'] or k in ('group', 'transform'): continue
        q = lambda pts, s=st: (e['pen'], e['level'], s, da, pts, e)
        if k == 'point':
            x, y, z = e['at']; a = axis*.05
            for s in (1, -1): yield q([[x-a, y-s*a, z], [x+a, y+s*a, z]], 0)
        elif k == 'line': yield q([e['p1'], e['p2']])
        elif k == 'arc': yield q([p for g in e['segs'] for p in seg_pts(g)] if e['segs'] else arc_pts(e))
        elif k == 'curve': yield q([p for g in e['graph_segs'] for p in seg_pts(g)])
        elif k == 'surface':
            for i, w in enumerate(e['wires']):
                if w: yield q([p for g in w for p in seg_pts(g)], 0 if i < 4 else 1)
        elif k == 'bplane':
            p = [e['p1'], e['p2'], e['p3'], e['p4']]; yield q(p+[p[0]], 0)
        elif k == 'hatch':
            for a in e['strokes']: yield q([[a[0], a[1], 0], [a[2], a[3], 0]])
        elif k == 'csys':
            m = e['mat']; org = [-sum(m[4*i+j]*m[4*i+3] for i in range(3)) for j in range(3)]
            for i in range(3): yield q([org, [org[j]+axis*m[4*i+j] for j in range(3)]], 0)
        elif k == 'text': yield q(text_box(*e['at'][:2], e['angle'], e['height'], e['width'], e['n']), 9)
        else:
            s, txt, x, y, a = straight_dim(e, '\x10' if k == 'cdim' else '') if k in ('ldim', 'cdim') else radius_dim(e) if k == 'rdim' else angle_dim(e)
            for p in s: yield q(p, 0)
            if txt: yield q(text_box(x, y, a, e['size'], 60, len(txt)), 9)
def looker(d):
    "the two screen axes for a view that looks from direction d"
    x, y, z = d
    if x*x+z*z < .001: r, u = (0,0,1), (1,0,0)
    else:
        r = (z, 0, -x); u = (0,1,0) if y*y < .001 else (y*r[2], z*r[0]-x*r[2], -y*r[0])
    n = lambda v: [c/math.sqrt(sum(a*a for a in v)) for c in v]; r, u = n(r), n(u)
    return lambda p: (sum(a*b for a, b in zip(p, r)), sum(a*b for a, b in zip(p, u)))
PENS = ['#fff','#000','#8b0000','#006400','#00008b','#f00','#90ee90','#add8e6','#a52a2a','#ff0','#ffa500','#bebebe']
def svg(res, view=(0,0,1)):
    look = looker(view); body, P = [], []
    for pen, lev, st, da, pts, e in strokes(res.items, 10):
        p = [look(a) for a in pts]; P += p
        dash = f' stroke-dasharray="{da:g} {da/4:g}"' if st == 1 else f' stroke-dasharray="{da:g} {da/4:g} 0 {da/4:g}"' if st == 2 else ' opacity=".4"' if st == 9 else ''
        body.append(f'<polyline class="l{lev}" stroke="{PENS[pen] if pen < len(PENS) else "#000"}"{dash} points="'+' '.join(f'{x:.4g},{-y:.4g}' for x, y in p)+'"/>')
        if e['kind_'] == 'text': x, y = look(e['at']); body.append(f'<text x="0" y="0" transform="translate({x:g} {-y:g}) rotate({-e["angle"]:g})" font-size="{e["height"]*1.3:g}" fill="{PENS[pen]}" stroke="none">'+e['text'].replace('&','&amp;').replace('<','&lt;')+'</text>')
    if not P: P = [(0,0),(1,1)]
    x0, x1, y0, y1 = min(p[0] for p in P), max(p[0] for p in P), min(-p[1] for p in P), max(-p[1] for p in P); m = max(x1-x0, y1-y0, 1)*.05
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0-m:.4g} {y0-m:.4g} {x1-x0+2*m:.4g} {y1-y0+2*m:.4g}" fill="none" stroke-width="{m/20:.3g}">\n'+'\n'.join(body)+'\n</svg>\n'

def main():
    import argparse
    a = argparse.ArgumentParser(description=__doc__); a.add_argument('files', nargs='+'); a.add_argument('--full', action='store_true', help='print every object, or the program'); a.add_argument('--svg', help='draw a .RES to this file'); a.add_argument('--view', default='0,0,1', help='look from this direction'); o = a.parse_args(); bad = 0
    for f in o.files:
        b = open(f, 'rb').read(); print('==', os.path.basename(f), len(b), 'bytes')
        try:
            if f.upper().endswith('.MBO'):
                m = Mbo(b); print('  '+sysline(m.sys)); print('  module', m.name, ' highest number', m.top['idmax'])
                if o.full: print(m.text)
                for x in m.dropped: print("  deleted, but still in the file:", x.strip())
                for x in m.says: print('  !!', x); bad += 1
                continue
            if f.upper().endswith('.JOB'):
                j = Job(b); print('  '+sysline(j.sys)); j.show()
                for x in j.says: print('  !!', x); bad += 1
                continue
            r = Res(b)
        except Bad as x: print('  CAN\'T READ:', x); bad += 1; continue
        print('  '+sysline(r.sys)); print('  module', r.top['name'], '  objects:', ', '.join(f'{v} {k}' for k, v in sorted(r.kinds.items())) or 'none', '  erased:', r.erased, *(['  leftover bytes behind the main table:', r.old] if r.old else []))
        if o.full: show(r.items, 1)
        if o.svg: open(o.svg, 'w').write(svg(r, tuple(float(x) for x in o.view.split(','))))
        for m in r.says: print('  !!', m); bad += 1
    sys.exit(bad > 0)
def show(items, d):
    for e in items:
        x = {k:v for k,v in e.items() if k not in ('la','p_ptr','n_ptr','type','items','segs','graph_segs','patches','wires','strokes','seq','ord','kind_','ku_','kv_','cp_','attrs','pdat')}
        print('  '*d+'#%d.%d %s ' % (e['seq'], e['ord'], e['kind_'])+' '.join(f'{k}={v:g}' if isinstance(v, float) else f'{k}={tuple(round(q,4) for q in v)}' if isinstance(v, tuple) and v and isinstance(v[0], float) else f'{k}={v}' for k,v in x.items()))
        if e['kind_'] == 'part': show(e['items'], d+1)
if __name__ == '__main__': main()
