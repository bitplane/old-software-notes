#!/usr/bin/env python3
"""freecad1.py FILE.asm [...] - read an assembly of freeCAD 1 (September 2000; not today's FreeCAD).

The file is a stream of Smalltalk objects as VisualWorks saves them ("BOSS 7"). The stream says the names of its own classes
and of their variables, so every object can be read, known or not.
  -l  list all objects      -t  tree of the assembly (default)      -s  summary      -c  only check the files, one line each
As a module: read(path) gives a Boss; boss.root is the assembly. Variables of an object: o['name'] or o.v
"""
import math, struct, sys

class Bad(Exception): pass

class Sym(str): pass                                  # a Smalltalk symbol; plain str is a ByteString

class Cls:
    def __init__(s, i): s.i, s.name, s.vars, s.fmt = i, None, (), 0
    def __repr__(s): return 'class ' + str(s.name)

class Obj:
    def __init__(s, i, cls): s.i, s.cls, s.v, s.x = i, cls, {}, []   # v: variables by name, x: numbered items
    @property
    def name(s): return s.cls.name if isinstance(s.cls, Cls) else s.cls
    def __getitem__(s, k): return s.v[k] if isinstance(k, str) else s.x[k]
    def __repr__(s): return '%s#%d' % (s.name, s.i)

# classes that the stream takes as known: their place in the first list of 14
KNOWN = {1: 'Symbol', 4: 'Send', 5: 'Double', 8: 'Class'}

# every class seen so far: its kind (named variables, and whether numbered items may follow) and the names of its variables. StMSum is only in the maker's samples
CLASSES = {
    'Array': (0x5000, ''),
    'ByteString': (0x1000, ''),
    'GEOAnimationData': (0x4006, 'nframe icurrent istart iend isForward framesPerSecond'),
    'GEOAssembly': (0x4006, 'eventTable container refFrame markers anyParts constraintSets'),
    'GEOBoundingBox': (0x4002, 'minCorner maxCorner'),
    'GEOCartesianFrame2': (0x4008, 'eventTable refFrame rFfF aAFf rOfO aAOf dependentFrames body'),
    'GEOCylindricalJoint': (0x4005, 'eventTable container constraints markerI markerJ'),
    'GEOEllipse': (0x4005, 'eventTable container refFrame xRadius yRadius'),
    'GEOExtrudedFeature': (0x4006, 'eventTable container isCut sketch zStart zEnd'),
    'GEOFeatureOrder': (0x4003, 'eventTable container features'),
    'GEOFixedJoint': (0x4005, 'eventTable container constraints markerI markerJ'),
    'GEOForceTorqueData': (0x4002, 'aFIO aTIO'),
    'GEOGeneralForce': (0x4006, 'eventTable container markerI markerJ markerK aFIeKe'),
    'GEOGeneralTorque': (0x4006, 'eventTable container markerI markerJ markerK aTIeKe'),
    'GEOGravity': (0x4003, 'eventTable container gXYZ'),
    'GEOKineIJ': (0x4005, 'eventTable container constraints markerI markerJ'),
    'GEOMarker': (0x4004, 'eventTable container refFrame guideFrame'),
    'GEOMassMarker': (0x4009, 'eventTable container refFrame guideFrame mass aJppx aJppy aJppz density'),
    'GEOMomentsOfVolume': (0x400e, 'm1 mX mY mZ mXX mYY mZZ mXY mXZ mYZ rPcP aJPP aJpp aAPp'),
    'GEONotDoneFeature': (0x4003, 'eventTable container feature'),
    'GEOPart': (0x4006, 'eventTable container refFrame markers featureOrder solidModel'),
    'GEOPlanarJoint': (0x4005, 'eventTable container constraints markerI markerJ'),
    'GEOPlane': (0x4003, 'eventTable container refFrame'),
    'GEOPolyline': (0x4004, 'eventTable container refFrame points'),
    'GEOPosVelAccData': (0x4006, 'rOfO aAOf vOfO omeOfO aOfO alpOfO'),
    'GEORectangle': (0x4005, 'eventTable container refFrame xLength yLength'),
    'GEORevoluteJoint': (0x4005, 'eventTable container constraints markerI markerJ'),
    'GEORotationalMotion': (0x400b, 'eventTable container constraints markerI markerJ xIJ yIJ zIJ phiIJ theIJ psiIJ'),
    'GEOSimulationData': (0x4011, 'errorTolPosKine errorTolAccKine iterMaxPosKine iterMaxAccKine tstart hmin hmax tend hout corAbsTol corRelTol intAbsTol intRelTol iterMaxDyn orderMax translationLimit rotationLimit'),
    'GEOSketch': (0x4004, 'eventTable container refFrame graphics'),
    'GEOSketchedFeature': (0x4004, 'eventTable container isCut sketch'),
    'GEOSolidModel': (0x4007, 'eventTable container vertexs edges faces boundingBox momentsOfVolume'),
    'GEOSphericalJoint': (0x4005, 'eventTable container constraints markerI markerJ'),
    'GEOSpringDamperForce': (0x4009, 'eventTable container markerI markerJ tensionFunc setLength setForce stiffness damping'),
    'GEOSpringDamperTorque': (0x400a, 'eventTable container markerI markerJ markerK aTIeKe setAngle setTorque stiffness damping'),
    'GEOTime': (0x4005, 'value dependents x expression container'),
    'GEOTranslationalJoint': (0x4005, 'eventTable container constraints markerI markerJ'),
    'GEOTranslationalMotion': (0x400b, 'eventTable container constraints markerI markerJ xIJ yIJ zIJ phiIJ theIJ psiIJ'),
    'GEOUniversalJoint': (0x4005, 'eventTable container constraints markerI markerJ'),
    'GEOWEFace': (0x4004, 'eventTable container edge polyline'),
    'GEOWEVertex': (0x4004, 'eventTable container point edge'),
    'GEOWingedEdge': (0x400a, 'eventTable container vertex1 vertex2 face12 face21 edge11 edge12 edge21 edge22'),
    'IdentityDictionary': (0x5002, 'tally valueArray'),
    'IdentitySet': (0x5001, 'tally'),
    'Interval': (0x4003, 'start stop step'),
    'MbDConstantGravity': (0x4002, 'name gXYZ'),
    'MbDTime': (0x4004, 'value dependents x name'),
    'MbDUnits': (0x500b, 'name mass length time aJ velocity omega acceleration alpha force torque'),
    'MessageSend': (0x4003, 'selector args receiver'),
    'OrderedCollection': (0x5002, 'firstIndex lastIndex'),
    'StMArray': (0x5000, ''),
    'StMCompositeFunctionX': (0x4004, 'value dependents x expression'),
    'StMConstant': (0x4001, 'value'),
    'StMDiagonalMatrix': (0x5000, ''),
    'StMFullColumn': (0x5000, ''),
    'StMFullMatrix': (0x5000, ''),
    'StMFullRow': (0x5000, ''),
    'StMPolynomial': (0x4004, 'value dependents x coeffs'),
    'StMProduct': (0x4003, 'value dependents terms'),
    'StMSum': (0x4003, 'value dependents terms'),
}

def text(b):
    """Text is one byte a letter, Windows code page 1252 (the five bytes that it leaves free are read as Latin-1)."""
    return ''.join(chr(c) if c in (0x81, 0x8d, 0x8f, 0x90, 0x9d) else bytes([c]).decode('cp1252') for c in b)

class Boss:
    def __init__(b, data):
        if data[:7] != b'BOSS 7 ': raise Bad('not a BOSS 7 file')
        b.ver, b.nknown, root, n, size = struct.unpack_from('<HIIII', data, 7)
        if b.ver != 1 or b.nknown != 14: raise Bad('unknown header %d %d' % (b.ver, b.nknown))
        p = 25 + 4 * n
        if p + size != len(data): raise Bad('size in the header %d, in the file %d' % (size, len(data) - p))
        recent = [KNOWN.get(i, 'known %d' % i) for i in range(1, 15)] + [None]
        raw = []
        def at(v):                                    # number of the object that a value points at, or None
            i = v >> 2 if v & 3 == 2 else (v >> 2) - 3 if v & 3 == 0 and v > 8 else None
            if i is not None and i >= n: raise Bad('points at %d of %d' % (i, n))
            return i
        b.at = at
        for i in range(n):
            kind, ln, h = struct.unpack_from('<BBH', data, 25 + 4 * i); w, f = (2, 'H') if kind & 0x80 else (4, 'I')
            if kind & 0x10: raise Bad('object %d: unknown kind %#x' % (i, kind))
            if h > 0x3fff: raise Bad('object %d: number %#x' % (i, h))
            if ln == 255: extra = True
            else: extra = False
            if kind & 15 == 0:
                c, = struct.unpack_from('<' + f, data, p); p += w
                if not kind & 0x40: recent.insert(0, c); recent.pop()
            else:
                c = recent[(kind & 15) - 1]
                if c is None: raise Bad('object %d: class %d places back' % (i, kind & 15))
                if kind & 0x40: raise Bad('object %d: kind %#x' % (i, kind))
            if extra: ln, = struct.unpack_from('<I', data, p); p += 4
            body = data[p:p + ln]; p += ln
            if len(body) != ln or (not kind & 0x20 and ln % w): raise Bad('object %d: length %d' % (i, ln))
            raw.append((kind, c, h, body if kind & 0x20 else struct.unpack('<%d%s' % (ln // w, f), body)))
        if p != len(data): raise Bad('%d bytes left over' % (len(data) - p))
        b.raw = raw; b.o = [None] * n; b.hash = [r[2] for r in raw]
        # 1. texts, numbers and classes
        def cname(c): return c if isinstance(c, str) else (b.o[at(c)] if at(c) is not None else KNOWN.get(c >> 2, 'known %d' % (c >> 2)))
        isclass = [r[1] == 'Class' or r[1] == 8 << 2 | 3 for r in raw]
        for i, r in enumerate(raw):
            if isclass[i]: b.o[i] = Cls(i)
        for i, r in enumerate(raw):
            if isclass[i]:
                nm, env, ver, fmt, iv = r[3]; c = b.o[i]
                c.name = Sym(raw[at(nm)][3].decode('latin1')); c.version = raw[at(ver)][3].decode('latin1') if ver else None
                c.fmt = fmt >> 2; c.vars = [raw[at(v)][3].decode('latin1') for v in raw[at(iv)][3]] if iv else []
                if fmt & 3 != 3 or env != 8 or len(c.vars) != c.fmt & 0x7f: raise Bad('class %d %s %r' % (i, c.name, (env, fmt, c.vars)))
        for i, (kind, c, h, body) in enumerate(raw):
            if isclass[i]: continue
            c = cname(c); nm = c.name if isinstance(c, Cls) else c
            if kind & 0x20:
                t = text(body)
                if nm == 'Double': b.o[i] = struct.unpack('<d', body)[0]
                elif nm == 'Symbol': b.o[i] = Sym(t)
                elif nm == 'ByteString': b.o[i] = t
                else: b.o[i] = Obj(i, c); b.o[i].x = body
            else: b.o[i] = Obj(i, c)
        b.strange = ['class %s %s %r' % (c.name, hex(c.fmt), c.vars) for c in b.o if isinstance(c, Cls) and CLASSES.get(c.name) != (c.fmt, ' '.join(c.vars))]
        b.strange += ['a class that the stream takes as known, %s' % r[1] for r in raw if isinstance(r[1], str) and r[1].startswith('known')]
        # 2. what points where
        for i, (kind, c, h, body) in enumerate(raw):
            o = b.o[i]
            if kind & 0x20 or isclass[i]: continue
            vals = [b.val(v) for v in body]
            if isinstance(o.cls, Cls):
                k = len(o.cls.vars); o.v = dict(zip(o.cls.vars, vals)); o.x = vals[k:]
                if len(vals) < k: raise Bad('object %d: %d values for %s' % (i, len(vals), o.cls.name))
                if o.x and not o.cls.fmt & 0x1000: raise Bad('object %d: numbered items in %s' % (i, o.cls.name))
            elif o.cls == 'Send':
                if len(vals) != 3: raise Bad('send %d' % i)
                o.v = dict(zip(('receiver', 'selector', 'args'), vals))
            else: o.x = vals
        b.root = b.val(root); seen = set(); todo = [at(root)]            # nothing may lie about that the assembly doesn't lead to
        while todo:
            i = todo.pop()
            if i is None or i in seen: continue
            seen.add(i); kind, c, h, body = raw[i]
            if not isinstance(c, str): todo.append(at(c))
            if not kind & 0x20: todo += [at(v) for v in body]
        if len(seen) < n: b.strange.append('%d objects that nothing leads to' % (n - len(seen)))
        for o in b.o:
            if isinstance(o, Obj) and o.name in ('Send', 'MessageSend') and o is simple(o): b.strange.append('a message %r' % o['selector'])
    def val(b, v):
        i = b.at(v)
        if i is not None: return b.o[i]
        if v & 3 == 3: return (v >> 2) - (1 << 30 if v >> 31 else 0)
        if v & 3 == 0: return (None, True, False)[v >> 2]
        return ('char', v >> 2)
    def all(b, name): return [o for o in b.o if isinstance(o, Obj) and o.name == name]

def simple(o):
    """Lists, vectors, matrices, sets and dictionaries as Python values; everything else as it is."""
    if not isinstance(o, Obj): return o
    n = o.name
    if n == 'MessageSend' and o['selector'] == 'yourself' and not (o['args'] and o['args'].x): return simple(o['receiver'])   # "answer yourself": a wrapped value
    if n in ('Array', 'StMArray', 'StMFullColumn', 'StMFullRow', 'StMFullMatrix', 'StMDiagonalMatrix'): return [simple(x) for x in o.x]
    if n == 'OrderedCollection': return [simple(x) for x in o.x[o['firstIndex'] - 1:o['lastIndex']]]
    if n == 'Send':
        r = o['receiver']; r = r.name if isinstance(r, Cls) else r
        a = [simple(x) for x in o['args'].x]
        if r in ('IdentitySet', 'Set', 'OrderedCollection') and o['selector'] == 'withAll:': return a      # a set, written out as its members
        if r == 'IdentityDictionary' and o['selector'] == 'withKeysAndValues:': return dict(zip(a[0::2], a[1::2]))
        return o
    return o

def read(path):
    with open(path, 'rb') as f: return Boss(f.read())

def short(o, d=0):
    o = simple(o)
    if isinstance(o, float): return '%.10g' % o
    if isinstance(o, dict): return '{%s}' % ', '.join('%s: %s' % (short(k, d + 1), short(v, d + 1)) for k, v in o.items())
    if isinstance(o, list): return '[%s]' % ' '.join(short(x, d + 1) for x in o[:60]) + ('...%d' % len(o) if len(o) > 60 else '')
    if isinstance(o, Obj) and o.name == 'MessageSend': return '<%s %s %s>' % (o['receiver'] if o['receiver'] is not None else '', o['selector'], short(o['args'], d + 1))
    if isinstance(o, Obj) and o.name in ('Send',): return 'send(%s %s %s)' % (o['receiver'], o['selector'], short(o['args'], d + 1))
    return repr(o)

def tree(o, deep=0, seen=None, label='', most=8, out=print):
    seen = set() if seen is None else seen; pad = '  ' * deep; s = simple(o)
    if isinstance(o, Obj) and isinstance(s, Obj) and o.name not in ('MessageSend', 'Send'):
        if o.i in seen or deep > 14: out(pad + label + repr(o) + ' (above)'); return
        seen.add(o.i); out(pad + label + repr(o))
        for k, v in o.v.items(): tree(v, deep + 1, seen, k + ' = ', most, out)
        for k, v in enumerate(o.x): tree(v, deep + 1, seen, '%d: ' % (k + 1), most, out)
    elif isinstance(s, dict):
        out(pad + label + '{dictionary}')
        for k, v in s.items(): tree(v, deep + 1, seen, short(k) + ' => ', most, out)
    elif isinstance(s, list) and any(isinstance(x, (Obj, dict)) and not (isinstance(x, Obj) and x.name == 'MessageSend') for x in s):
        out(pad + label + '[%d]' % len(s))
        for x in s[:most]: tree(x, deep + 1, seen, '- ', most, out)
        if len(s) > most: out(pad + '  ... %d more' % (len(s) - most))
    else: out(pad + label + short(o))

# ---- what the objects mean ----
def ev(o, key, default=None):
    """An extra that hangs on an object: name, mass, velocity, results. They sit in its eventTable."""
    t = simple(o['eventTable']) if o['eventTable'] is not None else {}
    for k, v in t.items():
        if k == key: return simple(v)
    return default
def name(o): return ev(o, 'getName')
def items(v):
    v = simple(v)
    return [] if v is None else v if isinstance(v, list) else [v]
def place(f):
    """A frame in the world: (origin, matrix as three rows). A point p of the frame is at origin + matrix * p."""
    r, a = simple(f['rFfF']), simple(f['aAFf'])
    if f['refFrame'] is None: return r, a
    R, A = place(f['refFrame'])
    return [R[i] + sum(A[i][k] * r[k] for k in range(3)) for i in range(3)], [[sum(A[i][k] * a[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
def put(fr, p): return [fr[0][i] + sum(fr[1][i][k] * p[k] for k in range(3)) for i in range(3)]
def solid(part):
    """The finished solid in the part's own coordinates: corners, edges (pairs of corners), faces (outlines, closed)."""
    m = part['solidModel']
    if m is None: return [], [], []
    V = items(m['vertexs']); no = {v.i: k for k, v in enumerate(V)}
    E = [(no[e['vertex1'].i], no[e['vertex2'].i]) for e in items(m['edges'])]
    F = []
    for f in items(m['faces']):
        pl = f['polyline']; fr = (simple(pl['refFrame']['rFfF']), simple(pl['refFrame']['aAFf'])); F.append([put(fr, p) for p in items(pl['points'])])
    return [simple(v['point']) for v in V], E, F
def series(o):
    """Results, one for each saved time: for a part, joint, motion or force. None if there was no simulation."""
    return ev(o, 'getDataSeries')
def times(root):
    t = ev(root, 'getTimeSeries')
    if t is None: return []
    return [t['start'] + t['step'] * k for k in range(int((t['stop'] - t['start']) / t['step'] + 1e-9) + 1)] if t.name == 'Interval' else t
def function(o, d=0):
    """A function of time as text."""
    if o is None: return '-'
    o = simple(o)
    if not isinstance(o, Obj): return short(o)
    if o.name == 'StMConstant': return '%.10g' % o['value']
    if o.name in ('GEOTime', 'MbDTime'): return 't'
    if d > 9: return '...'
    if o.name == 'StMPolynomial': return '(' + (' + '.join(function(c, d + 1) + ('' if k == 0 else '*%s' % function(o['x'], d + 1) if k == 1 else '*%s^%d' % (function(o['x'], d + 1), k)) for k, c in enumerate(items(o['coeffs']))) or '0') + ')'
    if o.name in ('StMSum', 'StMProduct'): return '(' + (' + ' if o.name == 'StMSum' else '*').join(function(c, d + 1) for c in items(o['terms'])) + ')'
    if o.name == 'StMCompositeFunctionX': return function(o['expression'], d + 1)
    return repr(o)
def summary(b, out=print):
    r = b.root; v = lambda x: '(' + ', '.join('%.6g' % (q + 0.0) for q in x) + ')'
    m = lambda a: ' '.join(v(x) for x in a)
    g = ev(r, 'getGravity'); out('assembly %r, gravity %s' % (name(r), v(simple(g['gXYZ'])) if g else 'not set'))
    def marker(k, d='  '):
        p = place(k['refFrame']); out('%smarker %r at %s in its part, %s in the world, turned %s' % (d, name(k), v(simple(k['refFrame']['rFfF'])), v(p[0]), m(p[1])))
    for p in items(r['anyParts']):
        q = place(p['refFrame']); out('part %r at %s turned %s' % (name(p), v(q[0]), m(q[1])))
        for k in ('getvOfO', 'getomeOfO'):
            x = ev(p['refFrame'], k)
            if x is not None: out('  %s %s' % ({'getvOfO': 'velocity', 'getomeOfO': 'angular velocity, rad/s,'}[k], v(x)))
        fo = p['featureOrder']
        for f in items(fo['features']) if fo else []:
            sk = f.v.get('sketch') or f.v.get('feature'); out('  %s %s' % (f.name, 'z %.6g to %.6g%s' % (f['zStart'], f['zEnd'], ', cut' if f['isCut'] else '') if 'zEnd' in f.v else ''))
            if sk is not None and 'graphics' in sk.v:
                k = place(sk['refFrame']); out('    sketch %r plane origin %s turned %s' % (name(sk), v(simple(sk['refFrame']['rFfF'])), m(simple(sk['refFrame']['aAFf']))))
                for s in items(sk['graphics']):
                    fr = s['refFrame']; out('    %s at %s x axis %s, %s' % (s.name, v(simple(fr['rFfF'])), v([a[0] for a in simple(fr['aAFf'])]), ', '.join('%s %.6g' % (a, s[a]) for a in s.v if isinstance(s[a], float))))
        V, E, F = solid(p); out('  solid: %d corners, %d edges, %d faces' % (len(V), len(E), len(F)))
        k = ev(p, 'getMassMarker')
        if k is not None: out('  mass %.6g, moments %s, density %s, centre %s' % (k['mass'], v((k['aJppx'], k['aJppy'], k['aJppz'])), short(k['density']), v(simple(k['refFrame']['rFfF']))))
        for x in items(p['markers']): marker(x)
        s = series(p)
        if s: out('  %d saved places, last at %s' % (len(s), v(simple(s[-1]['rOfO']))))
    for x in items(r['markers']): marker(x, '')
    for x in links(r):
        out('%s %r from %r to %r%s' % (x.name, name(x), name(x['markerI']), name(x['markerJ']), ''.join(', %s %s' % (k, function(x[k]) if not isinstance(simple(x[k]), list) else '(' + ', '.join(function(c) for c in simple(x[k])) + ')') for k in x.v if k not in ('eventTable', 'container', 'constraints', 'markerI', 'markerJ') and x[k] is not None)))
        s = series(x)
        if s: out('  %d saved forces and torques, last %s %s' % (len(s), v(simple(s[-1]['aFIO'])), v(simple(s[-1]['aTIO']))))
    t = times(r)
    if t: out('%d times, %.6g to %.6g' % (len(t), t[0], t[-1]))

VIEWS = {'xy': ((1, 0, 0), (0, 1, 0)), 'xz': ((1, 0, 0), (0, 0, -1)), 'yz': ((0, 0, -1), (0, 1, 0))}   # what points right and up: the three choices of the View menu
def outline(g):
    """A rectangle or an ellipse as corners in its sketch. An ellipse has 16."""
    fr = simple(g['refFrame']['rFfF']), simple(g['refFrame']['aAFf'])
    if g.name == 'GEORectangle': p = [(0, 0, 0), (g['xLength'], 0, 0), (g['xLength'], g['yLength'], 0), (0, g['yLength'], 0)]
    elif g.name == 'GEOEllipse': p = [(g['xRadius'] * math.cos(i * math.pi / 8), g['yRadius'] * math.sin(i * math.pi / 8), 0) for i in range(16)]
    else: raise Bad('unknown outline ' + g.name)
    return [put(fr, x) for x in p]
def links(r):
    """Joints, motions, forces and torques: everything that goes from one marker to another."""
    return items(r['constraintSets']) + (ev(r, 'getForcesTorques') or [])
def lines(b, k=None):
    """The picture as (colour, point, point) in the world. k is the number of a saved time; without it, the places that the file gives as the present ones."""
    out = []; r = b.root; ax = ((1, 0, 0), (0, 1, 0), (0, 0, 1)); col = ('red', 'lime', 'blue')
    def cross(fr, size, c=col):
        for i in range(3): out.append((c[i], put(fr, (0, 0, 0)), put(fr, [size * x for x in ax[i]])))
    cross(place(r['refFrame']), 1.0, ('black',) * 3)
    for m in items(r['markers']): cross(place(m['refFrame']), 0.2)
    for p in items(r['anyParts']):
        fr = place(p['refFrame'])
        if k is not None:
            s = series(p)
            if not s or not 0 <= k < len(s): raise Bad('no saved place number %d for %r' % (k, name(p)))
            fr = simple(s[k]['rOfO']), simple(s[k]['aAOf'])
        for f in items(p['featureOrder']['features']) if p['featureOrder'] else []:   # an outline that hasn't been given a height yet
            if f.name != 'GEONotDoneFeature': continue
            sk = f['feature']['sketch']; q = place(sk['refFrame'])
            for g in items(sk['graphics']):
                o = [put(q, x) for x in outline(g)]
                out += [('black', o[i], o[(i + 1) % len(o)]) for i in range(len(o))]
        V, E, F = solid(p)
        out += [('black', put(fr, V[i]), put(fr, V[j])) for i, j in E]
        for m in items(p['markers']) + [x for x in [ev(p, 'getMassMarker')] if x is not None]:
            q = (simple(m['refFrame']['rFfF']), simple(m['refFrame']['aAFf']))
            cross((put(fr, q[0]), [[sum(fr[1][i][n] * q[1][n][j] for n in range(3)) for j in range(3)] for i in range(3)]), 0.2)
    if k is None:
        for x in links(r):
            a, c = place(x['markerI']['refFrame'])[0], place(x['markerJ']['refFrame'])[0]
            out.append(('black', a, c))
    return out
def svg(b, view='xy', k=None, scale=80, size=(612, 422), origin=(306, 211)):
    """The picture as SVG, flat on to the view, laid out like the program's window at the first zoom."""
    R, U = VIEWS[view] if isinstance(view, str) else view; dot = lambda a, c: sum(x * y for x, y in zip(a, c)); o = []
    for c, p, q in lines(b, k):
        o.append('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s"/>' % (origin[0] + scale * dot(p, R), origin[1] - scale * dot(p, U), origin[0] + scale * dot(q, R), origin[1] - scale * dot(q, U), c))
    return '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d"><rect width="100%%" height="100%%" fill="white"/>\n%s\n</svg>\n' % (*size, '\n'.join(o))

if __name__ == '__main__':
    a = sys.argv[1:]; mode = 't'
    if a and a[0] in ('-l', '-t', '-c', '-s'): mode = a.pop(0)[1]
    if a and a[0] == '-p':   # -p VIEW FRAME FILE: a picture on standard output. FRAME is - for the present place
        sys.stdout.write(svg(read(a[3]), a[1], None if a[2] == '-' else int(a[2]))); a = []
    for path in a:
        try: b = read(path)
        except Bad as e: print(path, 'BAD', e); continue
        if mode == 'c':
            from collections import Counter
            print(path, len(b.o), 'objects, root', b.root, dict(Counter(o.name for o in b.o if isinstance(o, Obj)).most_common(200)), '; '.join('UNKNOWN ' + x for x in b.strange))
        elif mode == 'l':
            for i, o in enumerate(b.o): print(i, '%04x' % b.hash[i], (repr(o) + ' ' + ' '.join('%s=%r' % kv for kv in o.v.items()) + ' ' + ' '.join(repr(x) for x in (o.x if len(o.x) < 400 else list(o.x[:400])))) if isinstance(o, Obj) else ('%r %s %s' % (o, o.vars, hex(o.fmt)) if isinstance(o, Cls) else type(o).__name__ + ' ' + repr(o)))
        elif mode == 's': print(path); summary(b)
        else: tree(b.root)
