#!/usr/bin/env python3
"""The drawings: what is typed. `spec.py lua` writes draw/NAME.lua."""
import sys, math

SQ = [(-30,30),(30,30),(30,-30),(-30,-30)]
def T(z=0, f=0, a=0, b=0, g=0, x=0, y=0): return [f,a,b,g,x,y,z]
def obj(outline=SQ, planes=None, z=(40,-40)):
    return {'outline':outline, 'planes':planes or [{'t':T(v)} for v in z]}
def two(second, outline=SQ, first=None):           # base cube with something else for the second plane
    return obj(outline, [{'t':first or T(40)}, {'t':second}])
def D(name, what, *objs, save=None, extra='', pre=''):
    return dict(name=name, what=what, objs=list(objs) or [obj()], save=save or [name,'01/01/86','12.00','CAD'], pre=pre, extra=extra)

def arc(h, a=(-30,0), b=(30,0)): return [a, (b[0], b[1], h), (30,-40), (-30,-40)]
HEX = [(-20,35),(20,35),(40,0),(20,-35),(-20,-35),(-40,0)]
STAR = [(0,50),(12,16),(48,16),(19,-6),(29,-40),(0,-20),(-29,-40),(-19,-6),(-48,16),(-12,16)]
LIST = [
 D('CUBE',  'base: square (-30,30) (30,30) (30,-30) (-30,-30); plane 0 INCZ 40, plane 1 INCZ -40'),
 D('ZDEEP', 'CUBE with plane 1 at INCZ -80', obj(z=(40,-80))),
 D('ZBACK', 'CUBE with the two planes in the other order: -40 then 40', obj(z=(-40,40))),
 D('ZNEG',  'both planes at negative depth: -40 and -120', obj(z=(-40,-120))),
 D('ZZERO', 'both planes at INCZ 0 (two planes on top of each other)', obj(z=(0,0))),
 D('INCX',  'CUBE, plane 1 also INCX 25', two(T(-40,x=25))),
 D('INCY',  'CUBE, plane 1 also INCY 25', two(T(-40,y=25))),
 D('ALFA30','CUBE, plane 1 also ALFA 30', two(T(-40,a=30))),
 D('ALFAM30','CUBE, plane 1 also ALFA -30', two(T(-40,a=-30))),
 D('BETA30','CUBE, plane 1 also BETA 30', two(T(-40,b=30))),
 D('GAMMA30','CUBE, plane 1 also GAMMA 30', two(T(-40,g=30))),
 D('FACUP', 'CUBE, plane 1 also FACTOR .5', two(T(-40,f=.5))),
 D('FACTWO','CUBE, plane 1 also FACTOR 1', two(T(-40,f=1))),
 D('FACMIR','CUBE, plane 1 also FACTOR -2 (turned through the centre)', two(T(-40,f=-2))),
 D('TIP',   'pyramid: plane 1 FACTOR -1, so all its points are one point', two(T(-40,f=-1))),
 D('ORDER', 'plane 1 with all seven answers: FACTOR .5 ALFA 30 BETA 20 GAMMA 10 INCX 15 INCY -12 INCZ -40', two(T(-40,f=.5,a=30,b=20,g=10,x=15,y=-12))),
 D('FRAC',  'fractions: plane 0 INCX .1 INCY .25 INCZ 33.3; plane 1 INCX -.25 INCY -.15 INCZ -.05', obj(planes=[{'t':T(33.3,x=.1,y=.25)},{'t':T(-.05,x=-.25,y=-.15)}])),
 D('ZBIG',  'large depth: INCZ 3000 and -3000', obj(z=(3000,-3000))),
 D('TRI',   'triangle (0,30) (30,-20) (-30,-20)', obj([(0,30),(30,-20),(-30,-20)])),
 D('HEXAGON','six-cornered outline', obj(HEX)),
 D('STAR',  'ten-cornered star', obj(STAR)),
 D('BOWTIE','outline that crosses itself', obj([(-30,30),(30,-30),(30,30),(-30,-30)])),
 D('DUPPT', 'CUBE with U pressed twice at the second corner (a point stored twice)', obj([(-30,30),(30,30),(30,30),(30,-30),(-30,-30)])),
 D('TINY',  'square 1 by 1, planes at INCZ .5 and -.5', obj([(0,1),(1,1),(1,0),(0,0)], z=(.5,-.5))),
 D('WIDE',  'corners outside the drawing window: (-150,100) (150,100) (150,-100) (-150,-100)', obj([(-150,100),(150,100),(150,-100),(-150,-100)])),
 D('ARCUP', 'arc from (-30,0) to (30,0), height 30, then (30,-40) (-30,-40)', obj(arc(30))),
 D('ARCDOWN','ARCUP with height -30', obj(arc(-30))),
 D('ARCFLAT','ARCUP with height 0', obj(arc(0))),
 D('ARCBACK','arc drawn right to left: (30,0) to (-30,0) height 30, then (-30,-40) (30,-40)', obj([(30,0),(-30,0,30),(-30,-40),(30,-40)])),
 D('ARCTILT','arc on a sloping chord from (-30,-30) to (30,30), height 20, then (30,-30)', obj([(-30,-30),(30,30,20),(30,-30)])),
 D('CIRCLE','two arcs: (-30,0) to (30,0) height 30, then back to (-30,0) height -30', obj([(-30,0),(30,0,30),(-30,0,-30)])),
 D('PLANES3','three planes, INCZ 40, 0, -40', obj(z=(40,0,-40))),
 D('PLANES8','eight planes, INCZ 70 down to -70 in steps of 20', obj(z=(70,50,30,10,-10,-30,-50,-70))),
 D('NEWSHAPE','CUBE, but on the new plane the second corner is moved to (50,50) before placing it',
   obj(planes=[{'t':T(40)},{'t':T(-40),'moves':{1:(50,50)}}])),
 D('NEWCLOS','CUBE, but on the new plane the closing corner (first = last point) is moved to (-50,50)',
   obj(planes=[{'t':T(40)},{'t':T(-40),'moves':{4:(-50,50)}}])),
 D('RECTIFY','CUBE, then Rectif on object 0 plane 0: its second corner moved to (50,50), placed at INCZ 40 again',
   pre="rectify_old(0,0,{0,0,0,0,0,0,-40},{[1]={50,50}},4,{0,0,0,0,0,0,40})"),
 D('TWOSAME','two identical cubes, one object on top of the other', obj(), obj()),
 D('OBJ3',  'three objects: a square (2 planes), a triangle (3 planes, INCZ 20 0 -20), a pentagon (2 planes, INCZ 60 and 50)',
   obj([(-60,30),(-20,30),(-20,-10),(-60,-10)]), obj([(10,40),(50,40),(30,70)], z=(20,0,-20)), obj([(0,-10),(40,-10),(50,-40),(20,-60),(-10,-40)], z=(60,50))),
 D('TURNED','CUBE, turned in Proyec (BETA 20 GAMMA 30) and moved with Desp before saving', pre="turn_and_move()"),
 D('NAMES', 'CUBE saved with a 7-letter name and 12-letter date, time and password', save=['ABCDEFG','ABCDEFGHIJKL','123456789012','MNOPQRSTUVWX']),
 D('BLANKS','CUBE saved with date, time and password left empty', save=['BLANKS','','','']),
 D('LONGNAM','CUBE saved with name LONGNAMEXYZ (file LONGNAM) and 15 letters typed for date and password', save=['LONGNAMEXYZ','ABCDEFGHIJKLMNO','12.00','ABCDEFGHIJKLMNO']),
]
# 20 objects: the most the program takes
LIST.append(D('OBJ20', '20 objects, the most allowed: 8 by 8 squares on a 5 by 4 grid, x -60.. step 30, y 45.. step -30, INCZ 10 and -10',
  *[obj([(x,y),(x+8,y),(x+8,y-8),(x,y-8)], z=(10,-10)) for y in (45,15,-15,-45) for x in (-60,-30,0,30,60)]))
# a few hundred points
ARCS = [(-60,40),(-20,40,20),(20,40,-20),(60,40,20),(60,-40),(20,-40,-20),(-20,-40,20),(-60,-40,-20)]
LIST.append(D('MANYPT','outline with six arcs (135 points a plane), four planes INCZ 45 15 -15 -45', obj(ARCS, z=(45,15,-15,-45))))
LIST.append(D('MIX','a bit of everything: a hexagon prism, a tent with an arc and a tip, a star turned by ALFA 18',
  obj([(-90,35),(-50,35),(-30,0),(-50,-35),(-90,-35),(-110,0)], z=(30,-30)),
  obj([(-20,0),(30,0,30),(30,-40),(-20,-40)], [{'t':T(30)},{'t':T(0,f=-.5)},{'t':T(-30,f=-1)}]),
  obj([(80,30),(87,10),(108,10),(91,-3),(97,-23),(80,-11),(63,-23),(69,-3),(52,10),(73,10)], [{'t':T(20)},{'t':T(-20,a=18)}])))

def num(v):
    s = ('%g' % v)
    if s.startswith('0.'): s = s[1:]
    if s.startswith('-0.'): s = '-' + s[2:]
    assert len(s) <= 5, s
    return s
def lua_pts(p): return '{' + ','.join('{%s}' % ','.join(str(c) for c in q) for q in p) + '}'
def lua_t(t): return '{' + ','.join('"%s"' % num(v) for v in t) + '}'
def lua(d):
    out = ['create()']
    for k, o in enumerate(d['objs']):
        if k: out.append('newobject()')
        out.append('plane(%s) say("tab", dumptab())' % lua_pts(o['outline']))
        for j, p in enumerate(o['planes']):
            if j:
                m = p.get('moves')
                if m: out.append('key("n",8) rectify({%s}, %d)' % (','.join('[%d]={%d,%d}' % (i,*q) for i,q in m.items()), max(m)))
                else: out.append('newplane()')
            out.append('treat(%s)' % lua_t(p['t']))
        out.append('say("obj", %d, "n", rb(0x8140), "end", rw(0x8418))' % k)
    if d['pre']: out.append(d['pre'])
    out.append('save(%s)' % ','.join('"%s"' % s for s in d['save']))
    return '\n'.join(out) + '\n'
if __name__ == '__main__':
    if sys.argv[1:] == ['lua']:
        for d in LIST: open('draw/%s.lua' % d['name'], 'w').write(lua(d))
        print(len(LIST), ' '.join(d['name'] for d in LIST))
