# check.py DIR - the reader over every drawing, against the numbers that were typed
import sys, os, re, math
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import minos
D = sys.argv[1]
def P(*pts): return ' '.join('(%s)' % ', '.join('%g' % round(v, 4) for v in p) for p in pts)
A = [(-20,-30,0),(10,30,0)]; B = [(10,-30,0),(-20,30,0)]
def pl(pts, extra=''): return 'polyline%s %s' % (extra, P(*pts))
def look(c, w=0, s='solid'): return ', colour %d, width %d, %s' % (c, w, s)
def arc(c, st, sw, r): return 'circle round (%s), from %g over %g degrees, radius %g' % (P(c)[1:-1], st, sw, r)
def txt(w, place, h=10, step=10, up='middle', across='centre', flat=False):
    return 'text "%s" at %s, height %g, step %g, font 1, point at %s %s%s' % (w, P(place), h, step, up, across, ', 2D element' if flat else '')
SQ = [(-20,-20,0),(10,-20,0),(10,20,0),(-20,20,0)]
def sh(pts): return 'shape ' + P(*pts)
def hat(of, a=30, st=2): return 'hatch of a %s, angle %g, step %g, pattern 0' % (of, a, st)
N = ''.join('N%02d456789.' % i for i in range(1, 31))[:63]
E = {
 'line-base': [pl(A)], 'line-black': [pl(A, look(8))], 'line-red': [pl(A, look(3))],
 'line-black-dashed': [pl(A, look(8, 0, 'dashed'))], 'line-black-dashdot': [pl(A, look(8, 0, 'dash and dot'))],
 'line-black-width-02': [pl(A, look(8, 1))], 'line-black-width-08': [pl(A, look(8, 7))], 'line-named': [pl(A, ' "WALL_A"')],
 'line-moved': [pl([(-20,-50,0),(10,10,0)]), 'matrix (1, 0, 0) (0, 1, 0) (0, 0, 1) (0, -20, 0)'],
 'line-two': [pl(A), pl(B)], 'line-two-reversed': [pl(B), pl(A)], 'line-two-deleted': [pl(A)],
 'point-one': ['point (-5, 0, 0)'], 'rect-command': [sh([(-20,-30,0),(-20,30,0),(10,30,0),(10,-30,0)])],
 'polyline-63': [pl([(-31+i, -8+i%2*16, 0) for i in range(63)])],
 'circle-one': [arc((0,0,0), 0, 360, 15)], 'arc-ccw': [arc((0,0,0), 0, 180, 20)], 'arc-cw': [arc((0,0,0), 0, 180, 20)],
 'arc-across-zero': [arc((0,0,0), 0, 90, math.dist((0,0,0), (14,14,0)))], 'arc-over-half': [arc((0,0,0), 0, 270, 20)],
 'curve-12-points': ['curve of degree 9: ' + P((-20,-40,0),(0,-35,0),(-20,-28,0),(10,-20,0),(-30,-12,0),(0,-5,0),(-10,5,0),(20,10,0),(-30,18,0),(0,25,0))],
 'curve-through-10': ['curve of degree 9'],
 'coords-huge': [pl([(-1000000.5,-2000000.25,0),(1000000.5,2000000.25,0)])],
 'coords-fine': [pl([(-12.345678,-23.456789,0.000012),(0.000034,0,-0.001),(12.345678,23.456789,99999.5)])],
 'units-inch': [pl(A)], 'units-metre': [pl(A)],
 'text-plate': [txt('PLATE', (5,-25,0))], 'text-height-20': [txt('PLATE', (10,-25,0), h=20)], 'text-spacing-6': [txt('PLATE', (5,-15,0), step=6)],
 'text-top': [txt('PLATE', (10,-25,0), up='top')], 'text-bottom': [txt('PLATE', (0,-25,0), up='bottom')],
 'text-right': [txt('PLATE', (5,-50,0), across='right')], 'text-left': [txt('PLATE', (5,0,0), across='left')],
 'text-2d-element': [txt('PLATE', (5,-25,0), flat=True)], 'text-symbols': [txt('AB 12 é-à-ç !?&()+%', (5,-38,0), step=4)],
 'text-long': [txt(N, (2,-31.5,0), h=4, step=1)],
 'hatch-square': [sh(SQ), hat('shape')], 'hatch-angle-75': [sh(SQ), hat('shape', 75)], 'hatch-step-5': [sh(SQ), hat('shape', 30, 5)],
 'hatch-hole': [sh(SQ), sh([(-12,-8,0),(2,-8,0),(2,8,0),(-12,8,0)]), 'face with holes', hat('face with holes')],
 'plane-level': ['plane'], 'plane-sloped': ['plane'],
 'solid-sphere': [arc((0,0,0), 0, 180, 15), 'turned from circle, polyline, 360 degrees'],
 'solid-torus': [arc((20,0,0), 0, 360, 5), 'turned from circle, polyline, 360 degrees'],
 'solid-extrude-circle': [arc((0,0,0), 0, 360, 10), 'extruded from circle, polyline'],
 'solid-extrude-string': [pl([(-10,20,0),(-10,0,0),(10,0,0),(10,20,0)]), arc((0,20,0), 0, 180, 10), 'line string of 2', 'extruded from line string'],
 'surface-extrude-curve': ['curve of degree 3', 'extruded from curve, polyline'],
 'solid-pipe-round': [arc((0,0,0), 0, 360, 3), pl([(0,0,0),(20,0,0),(20,30,0)]), 'pipe from polyline, circle'],
}
def clean(s): return s.replace('(-0,', '(0,').replace(' -0,', ' 0,').replace(' -0)', ' 0)')
bad = 0
names = sorted(f[:-4] for f in os.listdir(D) if f.endswith('.ids'))
for n in names:
    f = minos.File(os.path.join(D, n + '.ids')); tops = f.cells[0].tops()
    got = [clean(minos.say(e)) for e in tops if e.kind not in (0x12, 0x11)]
    if f.complaints: bad += 1; print(n, 'NOT UNDERSTOOD', f.complaints[:2])
    if n == 'lines-300-drawn':
        L = [e for e in tops if e.kind == 0x82]
        ok = all(abs(e.data[0][1] - (-40 + i * .25)) < 1e-9 for i, e in enumerate(L)); print(n, 'lines in file', len(L), 'typed 300, in order', ok); continue
    if n == 'lines-in-sets':
        sets = [e for e in tops if e.kind == 0x0c]; print(n, 'sets', len(sets), [len(e.parts) for e in sets], 'loose lines', sum(e.kind == 0x82 for e in tops)); continue
    if n == 'everything':
        print(n, [g.split(',')[0][:24] for g in got]); continue
    if n not in E: print(n, 'no expectation'); bad += 1; continue
    miss = [w for w in E[n] if not any(g.startswith(clean(w)) for g in got)]
    if miss or len(got) != len(E[n]): bad += 1; print(n, 'DIFFERS: want', [m[:90] for m in miss], 'got', len(got), [g[:90] for g in got][:3])
    if n.startswith('units'): print(n, 'unit mm', f.cells[0].unit)
    if n == 'curve-through-10':
        e = [x for x in tops if x.kind == 0x84][0]
        pts = [minos.bezier(e.data, i / 20000) for i in range(20001)]
        typed = [(-20,-40,0),(0,-31,0),(-20,-22,0),(10,-13,0),(-30,-4,0),(0,5,0),(-10,14,0),(20,23,0),(-30,32,0),(0,40,0)]
        print(n, 'worst miss of a typed point %.3f' % max(min(math.dist(p, q) for q in pts) for p in typed))
    if n.startswith('plane'):
        e = [x for x in tops if x.kind == 6][0]; (a, b, c), (d, y, z) = e.parts[0].data; p = e.parts[1].data
        print(n, 'plane residual', [round(a*q[0]+b*q[1]+c*q[2]+d, 9) for q in p], 'leftovers', (y, z), 'point 2', p[1][1:])
    if n.startswith('solid'):
        s = [x for x in tops if x.kind in minos.SOLIDS][0]; v, ar = minos.measure(s); print(n, 'volume %.1f' % v)
print(len(names), 'drawings,', bad, 'differ or not understood')
