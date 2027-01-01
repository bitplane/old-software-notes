# specs.py - what each object is: 'run' types it; P, E, F = expected points, edges, faces (typed numbers)
import math
from g import *
S = {}
def spec(n, out, P, E, F, run=None, **kw):
    S[n] = dict(out=out, P=P, E=E.split(), F=F.split(), **kw)
    if run is None:
        def run(P=P, E=E.split(), F=F.split()):
            if P: pts(*P)
            if F: faces(*F)
            if E and not F: edges(*E)
            toobj()
    S[n]['run'] = run
def P(s):                       # "a:0,0,0 b:1,0,0"
    r = []
    for w in s.split():
        n, c = w.split(':'); x, y, z = c.split(','); r.append((n, x, y, z))
    return r
SQ = P('a:0,0,0 b:1,0,0 c:1,1,0 d:0,1,0')
TET = P('a:0,0,0 b:2,0,0 c:0,3,0 d:0,0,4'); TF = 'acb abd adc bcd'; TE = 'ac cb ba bd da dc'
spec('EMPTY', 'empty', [], '', '')
spec('POINT', 'point', P('a:1,2,3'), '', '')
spec('POINTS2', 'points-two', P('a:0,0,0 b:1,0,0'), '', '')
spec('LINE', 'line', P('a:0,0,0 b:1,0,0'), 'ab', '')
spec('LINEBA', 'line-reversed', P('a:0,0,0 b:1,0,0'), 'ba', '')
spec('LINEY', 'line-y', P('a:0,0,0 b:0,1,0'), 'ab', '')
spec('LINEZ', 'line-z', P('a:0,0,0 b:0,0,1'), 'ab', '')
spec('OPEN', 'polyline-open', SQ, 'ab bc cd', '')
spec('CLOSED', 'polyline-closed', SQ, 'ab bc cd da', '')
spec('SQUARE', 'face-square', SQ, 'ab bc cd da', 'abcd')
spec('SQREV', 'face-square-reversed', SQ, 'ad dc cb ba', 'adcb')
spec('TRIANGLE', 'face-triangle', P('a:0,0,0 b:1,0,0 c:0,1,0'), 'ab bc ca', 'abc')
spec('OCTAGON', 'face-octagon', P('a:1,0,0 b:2,0,0 c:3,1,0 d:3,2,0 e:2,3,0 f:1,3,0 g:0,2,0 h:0,1,0'), 'ab bc cd de ef fg gh ha', 'abcdefgh')
HP = SQ + P('e:0.5,1.5,0')
spec('TWOFACE', 'faces-two', HP, 'ab bc cd da ce ed', 'abcd dce')
def r_facedel(): pts(*HP); faces('abcd','dce'); delete(0, 1); toobj()
spec('FACEDEL', 'faces-one-deleted', HP, 'ab bc cd da ce ed', 'dce', r_facedel)
def r_edgedel(): pts(*SQ); edges('ab','bc','cd','da'); delete(1, 'cd'); toobj()
spec('EDGEDEL', 'edge-deleted', SQ, 'ab bc da', '', r_edgedel)
P3 = P('a:0,0,0 b:1,0,0 c:2,0,0')
spec('THREE', 'point-delete-before', P3, 'ac', '')
def r_ptdel(): pts(*P3); edges('ac'); delete(2, 'b'); toobj()
spec('PTDEL', 'point-deleted', [P3[0], P3[2]], 'ac', '', r_ptdel)
spec('NAMES', 'point-names', P('a:0,0,0 A:1,0,0 1:0,1,0 9:0,0,1'), 'aA a1 a9', '')
spec('NEGATIVE', 'numbers-negative', P('a:-1,-2,-3 b:1,2,3 c:-10,0.5,-0.25'), 'ab bc', '')
spec('LARGE', 'numbers-large', P('a:1000000,0,0 b:0,123456789,0 c:0,0,-987654321'), 'ab bc ca', '')
FR = P('a:0.001,0.000001,0.00000001 b:0.333333333,3.14159265,-0.1')
spec('FRACT', 'numbers-fraction', FR, 'ab', '')
spec('EXPON', 'numbers-exponent', P('a:1e20,0,0 b:0,1.5e-20,0 c:0,0,-2.5e10'), 'ab bc', '')
def r_dec9(): pts(*FR); edges('ab'); dec(9); toobj()
spec('DEC9', 'numbers-fraction-dec9', FR, 'ab', '', r_dec9)
spec('TETRA', 'solid-tetrahedron', TET, TE, TF)
spec('PYRAMID', 'solid-pyramid', P('a:0,0,0 b:2,0,0 c:2,2,0 d:0,2,0 e:1,1,2'), '', 'adcb abe bce cde dae')
HEX = P('a:2,0,0 b:1,2,0 c:-1,2,0 d:-2,0,0 e:-1,-2,0 f:1,-2,0 g:2,0,3 h:1,2,3 i:-1,2,3 j:-2,0,3 k:-1,-2,3 l:1,-2,3')
spec('HEXPRISM', 'solid-hexagonal-prism', HEX, '', 'fedcba ghijkl abhg bcih cdji dekj eflk fagl')
spec('FRAME', 'shape-with-hole', P('a:0,0,0 b:4,0,0 c:4,4,0 d:0,4,0 e:1,1,0 f:3,1,0 g:3,3,0 h:1,3,0'), '', 'abfe bcgf cdhg daeh')
def r_mid(): pts(*P('a:0,0,0 b:2,4,7')); mid(('m','ab')); edges('am'); toobj()
spec('MIDPT', 'point-midpoint', P('a:0,0,0 b:2,4,7 m:1,2,3.5'), 'am', '', r_mid)
def r_itra(): pts(*P('a:1,0,0')); images('t', (0,2,3), [('b','a')]); edges('ab'); toobj()
spec('IMGTRA', 'point-image-translation', P('a:1,0,0 b:1,2,3'), 'ab', '', r_itra)
def r_ihom(): pts(*P('o:0,0,0 a:1,2,3')); images('h', ('o',None,2.5), [('b','a')]); edges('ab'); toobj()
spec('IMGHOM', 'point-image-homothety', P('o:0,0,0 a:1,2,3 b:2.5,5,7.5'), 'ab', '', r_ihom)
def r_irot(): pts(*P('a:1,0,0')); images('r', ('z',30), [('b','a')]); edges('ab'); toobj()
spec('IMGROT', 'point-image-rotation', [('a',1,0,0),('b',math.cos(math.pi/6),0.5,0)], 'ab', '', r_irot)
def r_iaff(): pts(*P('a:1,2,3')); images('a', ('x',-2), [('b','a')]); edges('ab'); toobj()
spec('IMGAFF', 'point-image-affinity', P('a:1,2,3 b:-2,2,3'), 'ab', '', r_iaff)
def tet(): pts(*TET); faces(*TF.split()); toobj()
def T(f): return [(n,)+tuple(f(float(x),float(y),float(z))) for n,x,y,z in TET]
def r_tra(): tet(); op('t', -1.25, 2.5, 10)
spec('OPTRA', 'tetrahedron-translated', T(lambda x,y,z:(x-1.25,y+2.5,z+10)), TE, TF, r_tra)
def r_rotx(): tet(); op('r', 'x', 90)
spec('OPROTX', 'tetrahedron-rotated-x90', T(lambda x,y,z:(x,-z,y)), TE, TF, r_rotx)
def r_roty(): tet(); op('r', 'y', 45)
c = math.sqrt(.5)
spec('OPROTY', 'tetrahedron-rotated-y45', T(lambda x,y,z:(x*c+z*c,y,z*c-x*c)), TE, TF, r_roty)
def r_mir(): tet(); op('a', 'z', -1)
spec('OPMIRZ', 'tetrahedron-mirrored-z', T(lambda x,y,z:(x,y,-z)), TE, TF, r_mir)
def r_flat(): tet(); op('a', 'x', 0.5)
spec('OPHALFX', 'tetrahedron-half-width-x', T(lambda x,y,z:(x*0.5,y,z)), TE, TF, r_flat)
spec('MAXES', 'line-other-maxima', P('a:0,0,0 b:1,0,0'), 'ab', '', max=(25,50,36,6))
NM = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
GP = [(NM[i*7+j], str(i), str(j), '0') for i in range(7) for j in range(7)]
GF = [NM[i*7+j]+NM[(i+1)*7+j]+NM[(i+1)*7+j+1]+NM[i*7+j+1] for i in range(6) for j in range(6)]
spec('GRID', 'grid-49-points', GP, '', ' '.join(GF), max=(36,84,49,4))
HS = P('a:0,0,0 b:4,0,0 c:4,6,0 d:0,6,0 e:0,0,3 f:4,0,3 g:4,6,3 h:0,6,3 i:2,0,5 j:2,6,5 k:4,2,0 l:4,3,0 m:4,3,2 n:4,2,2')
spec('HOUSE', 'everything-house', HS + P('p:6,3,0 q:5,3,0'), '', 'adcb abfie cghjd bcgf daeh efi gjh fgji ijhe klmn', None)
S['HOUSE']['F'] = 'adcb abfie dhjgc bcgf daeh fgji ijhe klmn'.split()
S['HOUSE']['E'] = []
def r_house():
    pts(*(HS + P('p:6,3,0'))); faces(*S['HOUSE']['F']); mid(('q','kp')); edges('lp','pq'); toobj()
S['HOUSE']['run'] = r_house
S['HOUSE']['P'] = HS + P('p:6,3,0 q:5,2.5,0')
def r_centred():
    tet(); sel(217); ent(1); load(); shot('centred-box')
spec('CORNER', 'corner-open', P('a:0,0,0 b:3,0,0 c:3,2,0 d:3,2,1'), 'ab bc cd', '')
def r_bak():
    pts(*P('a:0,0,0 b:1,0,0')); edges('ab'); toobj(); save('BAKPAIR'); toedit(); pts(*P('c:1,1,0')); edges('bc'); toobj()
spec('BAKPAIR', 'save-twice', P('a:0,0,0 b:1,0,0 c:1,1,0'), 'ab bc', '', r_bak)
