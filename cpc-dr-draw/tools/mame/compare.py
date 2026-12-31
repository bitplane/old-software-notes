# compare.py TESTDIR : the reader over every drawing, against the numbers that were picked
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/..'); from readpix import elements
T = sys.argv[1]; bad = 0; n = 0
L = [(1,7),(4,9)]
def E(f): return list(elements(open(os.path.join(T, f), 'rb').read()))
def pts(e): return [(round(x,3), round(y,3)) for x,y in e['points']]
def chk(name, want):
    'want: list of (type, style, index, colour, points-or-None)'
    global bad, n
    got = E(name + ('.bak' if name.endswith('-bak') else '.pix')); n += 1
    g = [(e['type'], e['style'], e['index'], e['colour'], pts(e) if w[4] is not None else None) for e, w in zip(got, want + [(None,)*5]*99)]
    w = [(t, s, i, c, None if p is None else [(round(x,3), round(y,3)) for x,y in p]) for t,s,i,c,p in want]
    if len(got) != len(want) or g != w: bad += 1; print('DIFF', name, len(got), 'want', len(w), '\n  got ', str(g)[:200], '\n  want', str(w)[:200])
def ln(p=L, s=1, c=1): return ('line', s, 1, c, p)
chk('line-base', [ln()])
for nm, s in (('dots',3),('dashdot',4),('dash2',5)): chk('line-'+nm, [ln(s=s)])
for c in (0,3,7): chk('line-colour%d' % c, [ln(c=c)])
M = [(3,6),(6,8)]
chk('line-moved', [ln(M)]); chk('line-copied', [ln(), ln(M)])
chk('line-3points', [ln([(1,7),(3,9),(5,7)])]); chk('line-closed', [ln([(1,7),(3,9),(5,7),(1,7)])])
def zig(n, x0, a=8.0, b=9.0): return [(x0 + .25*i, b if i % 2 else a) for i in range(n)]
def drop(p): return [q for i, q in enumerate(p) if i % 21 != 20]      # the program loses every 21st point
chk('line-25points', [ln(drop(zig(25, .75)))])
chk('line-45points', [ln(drop([(.5 + .25*(i % 23), (9 if i % 2 else 8) - 1.5*(i//23)) for i in range(45)]))])
a, b = [(1,9),(4,9)], [(1,7),(4,7)]
chk('lines-two', [ln(a), ln(b)]); chk('lines-two-deleted', [ln(b)]); chk('lines-two-undeleted', [ln(b), ln(a)])
chk('lines-two-one-red', [ln(a, c=2), ln(b)]); chk('line-beyond-page', [ln(), ln([(-2,11.5),(10.75,4.5)])])
def bar(s=1, i=1, c=1): return ('bar', s, i, c, [])
for nm, s, i in (('base',1,1),('fill-hollow',0,1),('fill-vertical',3,1),('fill-horizontal',3,2),('fill-diagonal-up',3,3),('fill-diagonal-down',3,4),('fill-grid',3,5),('fill-diagonal-grid',3,6)) + tuple(('fill-dots%d' % k, 2, k) for k in range(1,7)):
    chk('bar-' + nm, [bar(s, i)])
for nm in ('bar-scaled-uniform','bar-scaled-nonuniform'): chk(nm, [bar()])
chk('bars-two', [bar(), bar(c=2)]); chk('bars-two-put-to-back', [bar(c=2), bar()])
def poly(p): return ('polygon', 1, 1, 1, p)
chk('poly-l-shape', [poly([(2,7),(5,7),(5,8),(3,8),(3,10),(2,10)])]); chk('poly-bowtie', [poly([(2,7),(5,9),(5,7),(2,9)])])
chk('poly-26corners', [poly(drop(zig(24, .75) + [(6.5,6.5),(.75,6.5)]))])
for nm in ('circle-open','circle-fill','circle-r2-open','circle-scaled-ellipse'): chk(nm, [('circle',1,1,1,None)])
for nm in ('arc-across-0','arc-270','arc-45','arc-270-fill'): chk(nm, [('arc',1,1,1,None)])
for nm, s in (('base',3),('dot',1),('plus',2),('o',4),('x',5)): chk('marker-'+nm, [('markers', s, 1, 1, [(3,8)])])
chk('markers-3', [('markers',3,1,1,[(2,8),(4,9),(6,8)])])
chk('markers-25', [('markers',3,1,1,drop(zig(25, .5, 9.0, 8.0)))])
for nm, s, c in (('base',1,1),('simplex',2,1),('complex',3,1),('italic',4,1),('simplex-big',2,1),('red',1,2),('moved',1,1),('long',1,1)): chk('text-'+nm, [('text',s,1,c,[])])
chk('text-punctuation', [('text',1,1,1,[])]*3)
chk('line-offgrid', [('line',1,1,1,None)])
for nm in ('grid-off','grid-double','grid-half','grid-snap-off','layout-landscape','layout-full','view-zoom-in','view-zoom-out','view-pan','layout-portrait'): chk(nm, [ln()])
chk('resaved', [ln(a), ln(b)]); chk('resaved-bak', [ln(a)])
chk('many-96-lines', [ln([(.25+c, 10-.25*r), (.75+c, 10-.25*r)]) for r in range(12) for c in range(8)])
C = lambda e: (e['derived']['centre'], e['derived']['radius'], e['derived']['start'], e['derived']['end'], e['shape'])
for nm in ('arc-across-0','arc-270','arc-45','arc-270-fill'): e = E(nm+'.pix')[0]; print(nm, C(e))
for nm in ('circle-open','circle-fill','circle-r2-open','circle-scaled-ellipse','bar-base','bar-scaled-uniform','bar-scaled-nonuniform','bars-two-put-to-back','mixed'):
    for e in E(nm+'.pix'):
        if e['type'] in ('circle','bar'): print(nm, e['type'], {k: v for k, v in e['box'].items()})
for f in sorted(os.listdir(T)):
    if f.startswith('text') and f.endswith('.pix'):
        for e in E(f): print(f[:-4], e['at'], e['height'], repr(e['text']))
e = E('line-offgrid.pix')[0]; print('offgrid', pts(e))
def num(name, got, want):
    global bad
    if any(abs(g - w) > .02 for g, w in zip(got, want)): bad += 1; print('DIFF', name, got, want)
for name, start, end in (('arc-across-0',270,90), ('arc-270',90,360), ('arc-45',0,45), ('arc-270-fill',90,360)):
    d = E(name + '.pix')[0]['derived']; num(name, (*d['centre'], d['radius'], d['start'], d['end']), (4, 8, 1.5, start, end))
for name, box in (('circle-open',(9,7,5,3)), ('circle-fill',(9,7,5,3)), ('circle-r2-open',(10,6,6,2)), ('circle-scaled-ellipse',(8.75,7.25,7,1)),
                  ('bar-base',(9,7,5,2)), ('bar-scaled-uniform',(10,6,7,1)), ('bar-scaled-nonuniform',(8.5,7.5,7,1))):
    num(name, tuple(E(name + '.pix')[0]['box'].values()), box)
for name, at, text in (('base',(2,8),'Abc 123'), ('simplex',(2,8),'Abc 123'), ('complex',(2,8),'Abc 123'), ('italic',(2,8),'Abc 123'), ('red',(2,8),'Abc 123'),
                       ('moved',(3,7),'Abc 123'), ('long',(.25,8),'The quick brown fox jumps over 9876')):
    e = E('text-%s.pix' % name)[0]; num(name, e['at'], at)
    if e['text'] != text: bad += 1; print('DIFF', name, e['text'])
if [e['text'] for e in E('text-punctuation.pix')] != ['"#$%&\'()*+,-./', ':;<=>?@', '[\\]^_{|}~']: bad += 1; print('DIFF punctuation')
print(n, 'compared,', bad, 'differ;', 'mixed has', [e['type'] for e in E('mixed.pix')])
