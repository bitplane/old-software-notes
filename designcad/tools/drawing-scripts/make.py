#!/usr/bin/env python3
"""make.py - writes the BasicCAD programs that draw our plain test drawings, into this folder."""
import os
HERE = os.path.dirname(os.path.abspath(__file__)); out = []
def cmd(name, pts=(), **p):
    out.append('>' + name); out.append('{')
    for k, v in p.items():
        k = k.rstrip('_')
        if isinstance(v, str): v = '"%s"' % v
        elif isinstance(v, (tuple, list)): v = ', '.join(str(x) for x in v)
        out.append('<%s %s' % (k, v))
    for q in pts: out.append('<pointxyz %s, %s, %s' % (*q, *(0,) * (3 - len(q))))
    out.append('}')
def raw(*s): out.extend(s)
def start():
    out.clear(); raw('sys(300) = 0', 'sys(301) = 0', 'sys(302) = 0', 'sys(3) = 1', 'sys(12) = 2')
def end(name): open(os.path.join(HERE, name + '.bsc'), 'w').write('\n'.join(out) + '\n')
K = (0, 0, 0); R = (255, 0, 0); G = (0, 128, 0); B = (0, 0, 255); S = (0, 1, 0)

start(); end('empty')
out.clear(); cmd('2DMode'); end('mode')
# lines: two-point, joined-up, closed, then the 13 plain line types, then widths
start()
cmd('Line', [(5, 5), (25, 5)], color=K, layer=1, linestyle=(0, 16, 0))
cmd('Line', [(30, 5), (40, 12), (50, 5), (60, 12)], color=K)
cmd('Line', [(65, 5), (80, 5), (80, 12), (65, 12), (65, 5)], color=K)
for i in range(13): cmd('Line', [(5, 18 + 4 * i), (45, 18 + 4 * i)], color=K, linestyle=(i, 16, 0))
for i, w in enumerate((.1, .5, 1, 2)): cmd('Line', [(55, 20 + 6 * i), (75, 20 + 6 * i), (85, 24 + 6 * i)], color=K, linestyle=(0, 16, w))
cmd('Line', [(55, 50), (85, 50)], color=B, linestyle=(1, 8, 0)); cmd('Line', [(55, 55), (85, 55)], color=B, linestyle=(1, 32, 0))
cmd('Line', [(55, 60), (85, 60)], color=B, linestyle=(6, 16, 1))
end('lines')
# colours: upright lines
start()
for i, c in enumerate([(255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 0), (0, 255, 255), (255, 0, 255), (128, 128, 128), (18, 52, 86), (255, 255, 255), (0, 0, 0)]):
    cmd('Line', [(10 + 8 * i, 10), (10 + 8 * i, 60)], color=c, layer=1, linestyle=(0, 16, 0))
end('colours')
# circles and ellipses
start()
cmd('Circle', [(15, 15), (25, 15)], type=0, color=K, layer=1, linestyle=(0, 16, 0))
cmd('Circle', [(45, 15), (45, 23)], type=0, color=R)
cmd('Circle2', [(60, 15), (80, 15)], type=0, color=K)
cmd('Circle3', [(90, 5), (100, 15), (90, 25)], type=0, color=K)
cmd('Circle4', [(15, 45)], type=0, radius=7.5, color=K)
cmd('Ellipse', [(40, 45), (55, 45), (40, 53)], type=0, color=K)
cmd('Ellipse', [(75, 45), (85, 55), (70, 50)], type=0, color=B)
cmd('Circle', [(15, 65), (20, 65)], type=1, color=G)
cmd('Circle', [(30, 65), (35, 65)], type=2, color=G)
cmd('Ellipse', [(50, 65), (60, 65), (50, 70)], type=2, color=G)
end('circles')
# arcs, one for each way of drawing them, in rows
start()
cmd('Arc', [(15, 10), (25, 10)], type=0, angle=90, color=K, layer=1, linestyle=(0, 16, 0))
cmd('Arc', [(45, 10), (45, 20)], type=0, angle=200, color=K)
cmd('Arc2', [(70, 10), (90, 10)], type=0, radius=12, color=K)
cmd('Arc3', [(10, 35), (20, 45), (30, 35)], type=0, color=R)
cmd('Arc3', [(60, 35), (50, 45), (40, 35)], type=0, color=R)
cmd('Arc4', [(80, 35), (90, 35), (80, 45)], type=0, color=G)
cmd('Arc5', [(10, 60), (30, 60), (20, 55)], type=0, color=B)
cmd('QuarterCircle', [(40, 60), (50, 70)], type=0, color=K)
cmd('SemiCircle', [(60, 60), (75, 60)], type=0, color=K)
end('arcs')
start()
cmd('EllipticalArc', [(20, 15), (35, 15), (20, 23)], type=0, color=K, layer=1, linestyle=(0, 16, 0))
cmd('EllipticalArc', [(65, 15), (65, 23), (50, 15)], type=0, color=R)
cmd('EllipticalArc2', [(20, 45), (35, 45), (20, 53), (35, 45), (20, 53)], type=0, color=G)
cmd('EllipticalArc2', [(60, 45), (75, 45), (60, 53), (60, 53), (60, 37)], type=0, color=B)
cmd('EllipticalArc2', [(85, 45), (90, 55), (80, 47.5), (90, 55), (85, 30)], type=0, color=K)
end('elliptical')
# curves
start()
cmd('Curve', [(5, 10), (15, 25), (25, 10), (35, 25), (45, 10)], type=0, color=K, layer=1, linestyle=(0, 16, 0))
cmd('Curve', [(60, 10), (75, 25), (90, 10), (75, 5), (60, 10)], type=0, color=R)
cmd('BezierCurve', [(5, 40), (15, 60), (35, 60), (45, 40)], color=B)
cmd('BezierCurve', [(55, 40), (60, 55), (70, 55), (75, 40), (80, 25), (90, 25), (95, 40)], color=B)
cmd('Curve', [(5, 65), (25, 72), (45, 65)], type=1, color=G)
end('curves')

# text: the same twice, 'text' with True Type Font chosen in the text box and 'text-vector' with Vector Font (the macro can't choose)
A = 'Arial'
for v in ('', '-vector'):
    start()
    cmd('Text2D', [(5, 5)], style=0, justification=0, size=2, font=A, text='Plain', type=0, color=K, layer=1, linestyle=(0, 16, 0))
    cmd('Text2D', [(5, 10)], style=1, justification=0, size=3, font=A, text='Bold red', type=0, color=R)
    cmd('Text2D', [(5, 16)], style=2, justification=0, size=3, font=A, text='Italic', type=0, color=K)
    cmd('Text2D', [(5, 22)], style=3, justification=0, size=3, font='Times New Roman', text='Bold italic Times', type=0, color=B)
    cmd('Text2D', [(5, 28)], style=0, justification=0, size=3, font='Simplex_Win', text='Vector font', type=0, color=K)
    cmd('Text2D', [(5, 34)], style=0, justification=0, size=3, font=A, text='Turned into lines', type=1, color=K)
    for i, w in enumerate(('Left', 'Centre', 'Right')):
        cmd('Line', [(60, 4 + 6 * i), (60, 9 + 6 * i)], color=R)
        cmd('Text2D', [(60, 5 + 6 * i)], style=0, justification=i, size=3, font=A, text=w, type=0, color=K)
    cmd('Text2D', [(60, 25)], style=0, justification=0, size=3, angle=30, font=A, text='Angle 30', type=0, color=K)
    cmd('Text2D', [(85, 25)], style=0, justification=0, size=3, angle=90, font=A, text='Angle 90', type=0, color=K)
    cmd('Text2D', [(5, 42), (30, 42)], style=0, justification=0, size=3, angle=0, font=A, text='Two points', type=0, color=K)
    cmd('Text2D', [(40, 42), (55, 52)], style=0, justification=0, size=3, angle=0, font=A, text='Slope', type=0, color=K)
    raw('>TextBlock', '{', '<pointxyz 5, 62, 0', '<style 0', '<justification 0', '<angle 0', '<font "Arial"', '<size 2.5', '<distance 0.5', '<textbegin', '<text "First line"', '<blankline', '<text "Third line"', '}')
    cmd('Attribute', [(40, 65)], style=0, justification=0, size=2, font=A, text='Attribute', color=G)
    end('text' + v)
    start()
    cmd('Line', [(65, 60), (80, 50), (95, 60)], color=R, layer=1, linestyle=(0, 16, 0))
    cmd('TextArc', [(65, 60), (80, 50), (95, 60)], style=0, font=A, text='Text on an arc', scale=1, type=0, color=B)
    end('text-arc' + v)
# hatches: 5 across, one for each named kind of pattern in the list. The number in the comment list is the hatch type
start()
n = 0
for r in range(6):
    for c in range(8):
        x, y = 3 + 13 * c, 3 + 12 * r
        if n < 48: cmd('Hatch', [(x, y), (x + 11, y), (x + 11, y + 10), (x, y + 10)], type=n, scale=1, angle=0, color=K, layer=1, linestyle=(0, 16, 0))
        n += 1
end('hatches')
start()
cmd('Line', [(5, 5), (30, 5), (30, 25), (5, 25), (5, 5)], color=K, layer=1, linestyle=(0, 16, 0))
cmd('HatchLine', [(15, 5)], type=1, scale=1, angle=0, color=R)
cmd('Circle', [(50, 15), (60, 15)], type=0, color=K)
cmd('HatchLine', [(60, 15)], type=1, scale=2, angle=0, color=B)
cmd('Line', [(70, 5), (100, 5), (100, 25), (70, 25), (70, 5)], color=K); cmd('Circle', [(85, 15), (90, 15)], type=0, color=K)
cmd('HatchLine', [(70, 15), (90, 15)], type=1, scale=1, angle=45, color=G)
cmd('Hatch', [(5, 40), (30, 40), (17, 65)], type=11, scale=2, angle=30, color=B)
cmd('Hatch', [(40, 40), (65, 40), (65, 65), (40, 65), (40, 40), (47, 47), (58, 47), (58, 58), (47, 58), (47, 47)], type=1, scale=1, angle=0, color=K)
end('hatch-ways')
# arrows, point marks and tick marks
start()
for i in range(12): cmd('Arrow', [(5, 5 + 5 * i), (20, 5 + 5 * i)], type=i + 1, size=1, color=K, layer=1, linestyle=(0, 16, 0))
cmd('Arrow', [(30, 5), (40, 15), (50, 5)], type=1, size=2, color=R)
for i in range(4): cmd('PointMark', [(30 + 10 * i, 30)], type=i + 1, size=2, color=K)
cmd('PointMark', [(40, 40)], type=0, size=5, color=B)
cmd('Line', [(30, 55), (80, 55)], color=K); cmd('TickMark', [(31, 55), (31, 60)], segment=5, division=5, largemark=3, smallmark=1.5, type=0, color=R)
cmd('Circle', [(80, 20), (90, 20)], type=0, color=K); cmd('TickMark', [(90, 20), (95, 20)], segment=12, division=1, largemark=2, smallmark=1, type=0, color=R)
end('marks')
# dimensions, one of each kind
D = dict(font=A, size=2, arrowhead=1, arrowsize=1, color=K, tolerancetype=0, orientation=0, location=0, prefix='0', suffix='0')
start()
cmd('Line', [(5, 10), (30, 10), (30, 20)], color=G, layer=1, linestyle=(0, 16, 0))
cmd('Dimension', [(5, 10), (30, 10), (17, 5)], axis=2, precision=3, format=0, type=0, **D)
cmd('Dimension', [(30, 10), (30, 20), (35, 15)], axis=3, precision=3, format=0, type=0, **D)
cmd('Dimension', [(5, 10), (30, 20), (13, 22)], axis=1, precision=3, format=0, type=0, **D)
cmd('DimAngle', [(5, 30), (25, 30), (20, 45), (18, 38)], precision=1, format=0, type=0, **D)
cmd('Line', [(25, 30), (5, 30), (20, 45)], color=G)
cmd('Circle', [(60, 15), (70, 15)], type=0, color=G)
cmd('DimDiameter', [(70, 15), (63, 20)], precision=2, format=0, type=0, axis=0, **D)
cmd('Circle', [(85, 15), (93, 15)], type=0, color=G)
cmd('DimRadius', [(93, 15), (102, 25)], precision=2, format=0, type=0, axis=1, **D)
cmd('Arc4', [(50, 35), (62, 35), (50, 47)], type=0, color=G)
cmd('DimArc', [(58.485, 43.485), (62, 48)], precision=3, format=0, type=0, **D)
cmd('Line', [(72, 40), (75, 40), (80, 35), (80, 32)], color=G)
cmd('DimChamfer', [(77.5, 37.5), (82, 42), (88, 42)], precision=2, format=0, type=0, axis=1, **D)
cmd('DimCoordinate', [(5, 50), (25, 55), (25, 65)], precision=2, format=0, type=0, **D)
cmd('DimensionDistanceOnly', [(85, 35), (100, 35), (92, 38)], precision=2, format=0, axis=2, type=0, **D)
end('dimensions')
start()
cmd('DimBase', [(5, 5), (15, 5), (30, 5), (30, 12)], axis=1, precision=2, format=0, type=0, layer=1, linestyle=(0, 16, 0), **D)
cmd('DimExtend', [(45, 5), (55, 5), (70, 5), (70, 12)], axis=1, precision=2, format=0, type=0, **D)
cmd('DimProgress', [(5, 35), (15, 35), (30, 35), (30, 42)], axis=1, precision=2, format=0, type=0, **D)
cmd('DimRadProgress', [(60, 40), (68, 40), (75, 40), (75, 48)], precision=2, format=0, type=0, **D)
cmd('Pullout', [(10, 60), (15, 65), (25, 65)], orientation=0, location=0, font=A, text='Pullout', size=2, arrowhead=1, arrowsize=1, color=B)
cmd('Balloon', [(45, 60), (55, 68)], font=A, text='7', size=3, arrowhead=1, arrowsize=1, color=B)
cmd('Dimension', [(70, 60), (95, 60), (82, 66)], axis=2, precision=2, format=0, type=1, **D)
end('dimensions-2')
start()
for i, k in enumerate([dict(precision=0), dict(precision=2, format=1), dict(precision=2, format=2), dict(precision=2, format=3), dict(format=0, tolerancetype=1, tolerance=.05, precision=2),
    dict(format=0, tolerancetype=2, tolerancelow='"-0.02"', tolerancehigh='"+0.05"', tolerancesize=.5, precision=2)]):
    k = {a: (v.strip('"') if isinstance(v, str) else v) for a, v in k.items()}
    cmd('Dimension', [(5, 5 + 11 * i), (40.5, 5 + 11 * i), (22, 10 + 11 * i)], axis=2, type=0, **{**dict(format=0), **D, **k})
for i, k in enumerate([dict(orientation=1), dict(orientation=2), dict(location=1), dict(arrowhead=3), dict(prefix='1'), dict(suffix='1')]):
    cmd('Dimension', [(60, 5 + 11 * i), (95, 5 + 11 * i), (77, 10 + 11 * i)], axis=2, type=0, **{**dict(precision=2, format=0), **D, **k})
end('dimension-styles')
# planes and polygons
start()
cmd('Plane', [(5, 5), (30, 5), (35, 20), (10, 25)], color=R, layer=1, linestyle=(0, 16, 0))
cmd('2DBox', [(45, 5), (65, 20)], type=1, orientation=0, color=B)
cmd('2DBox', [(75, 5), (95, 20)], type=0, orientation=0, color=B)
cmd('2DBox', [(45, 30), (60, 35), (56, 47)], type=0, orientation=1, color=K)
cmd('PolygonEdge', [(5, 35), (15, 35)], nside=6, type=0, color=K)
cmd('PolygonCenter', [(35, 45), (43, 45)], nside=5, type=2, orientation=0, color=G)
cmd('PolygonCenter', [(80, 45), (90, 45)], nside=8, type=0, orientation=1, color=G)
end('planes')

def js(name, s): open(os.path.join(HERE, name + '.js'), 'w').write(s)
T3 = 'var three = 1;'  # draw in 3-D mode
L0 = dict(layer=1, linestyle=(0, 16, 0))
# layers: a line on each of layers 1 to 6, then a line that takes the layer's own colour and line type
start()
for i in range(1, 7): cmd('Line', [(10, 10 * i), (60, 10 * i)], color=[K, R, G, B, (255, 0, 255), (0, 160, 160)][i - 1], layer=i, linestyle=(0, 16, 0))
cmd('Circle', [(85, 40), (95, 40)], type=0, color=K, layer=999)
end('layers')
js('layers', """function pre(x) { x.Layers(1).Name = "Outline"; x.Layers(2).Name = "Hidden from view"; x.Layers(3).Name = "Locked"; x.Layers(4).Name = "Red dashes";
  x.Layers(4).DefaultColorActive = true; x.Layers(4).DefaultColor = 255; x.Layers(4).DefaultLineStyleActive = true; x.Layers(4).DefaultLineType = 1; }
function post(x) { T("hide", function(){ x.Layers(2).Visible = false; return "ok" }); T("lock", function(){ x.Layers(3).Editable = false; return "ok" }); }""")
# groups: two groups and one loose line
start()
cmd('Line', [(10, 10), (30, 10), (30, 25), (10, 25), (10, 10)], color=K, **L0); cmd('Circle', [(20, 17), (25, 17)], type=0, color=R)
cmd('SelectAll'); cmd('GroupDefine')
cmd('Line', [(50, 10), (70, 10)], color=B); cmd('Line', [(50, 20), (70, 20)], color=B)
end('groups')
# solids, one of each kind
start()
Z = -5
cmd('Box', [(5, 5, 0), (15, 15, -10)], color=K, **L0)
cmd('RoundBox', [(25, 5, 0), (37, 17, -10)], nface=4, radius=2, color=R)
cmd('Sphere', [(52, 11, Z), (59, 11, Z)], orientation=0, latitude=12, longitude=8, color=G)
cmd('Hemisphere', [(72, 5, Z), (79, 5, Z), (72, 12, Z)], orientation=0, latitude=12, longitude=4, color=B)
cmd('Cylinder', [(92, 5, Z), (98, 5, Z), (92, 17, Z)], nface=12, orientation=0, color=K)
cmd('Cone', [(10, 28, Z), (16, 28, Z), (10, 42, Z)], nface=12, orientation=0, color=K)
cmd('TruncatedCone', [(31, 28, Z), (38, 28, Z), (31, 40, Z), (34, 40, Z)], nface=12, orientation=0, color=R)
cmd('Torus', [(52, 34, Z), (58, 34, Z), (60, 34, Z)], orientation=0, longitude=12, latitude=8, color=G)
cmd('Tube', [(72, 28, Z), (78, 28, Z), (72, 40, Z), (75, 28, Z)], orientation=0, nface=12, color=B)
cmd('Pyramid', [(92, 28, Z), (99, 28, Z), (92, 40, Z)], orientation=0, nface=4, color=K)
cmd('FitToAllWindow'); end('solids'); js('solids', T3)
def pick(*p): cmd('PointSelect', p, type=0)
# solid operations: added, subtracted, intersected, and a box left as it was with a hole drawn beside it
start()
for x, op in ((5, 'SolidAdd'), (40, 'SolidSubtract'), (75, 'SolidIntersect')):
    cmd('Box', [(x, 5, 0), (x + 16, 17, -12)], color=K, **L0); cmd('Box', [(x + 8, 10, 4), (x + 24, 24, -6)], color=R)
    cmd(op, [(x + 24, 24, 4), (x, 5, 0)] if op == 'SolidSubtract' else [(x, 5, 0), (x + 24, 24, 4)])
cmd('FitToAllWindow'); end('solid-operations'); js('solid-operations', T3)
# extrusions: a closed outline, an open line and a circle pulled out along z; one along a bent path, getting smaller
start()
cmd('Line', [(5, 5, 0), (20, 5, 0), (20, 10, 0), (10, 10, 0), (10, 20, 0), (5, 20, 0), (5, 5, 0)], color=K, **L0); cmd('SelectAll')
cmd('Extrude', [(5, 5, 0), (5, 5, -10)], type=0);
cmd('Line', [(30, 5, 0), (40, 15, 0), (50, 5, 0)], color=R); pick((30, 5, 0)); cmd('Extrude', [(30, 5, 0), (30, 5, -15)], type=0)
cmd('Circle', [(65, 12, 0), (72, 12, 0)], type=0, color=G); pick((72, 12, 0)); cmd('Extrude', [(65, 12, 0), (65, 12, -20)], type=0)
cmd('2DBox', [(80, 5, 0), (90, 15, 0)], type=0, orientation=0, color=B); pick((80, 5, 0)); cmd('Extrude', [(80, 5, 0), (80, 5, -10), (90, 5, -20)], type=0, scale=(0, 1))
cmd('FitToAllWindow'); end('extrude'); js('extrude', T3)
# sweeps: a goblet outline turned right round, a square turned a quarter
start()
cmd('Line', [(20, 5, 0), (28, 5, 0), (22, 8, 0), (22, 16, 0), (30, 26, 0)], color=K, **L0); cmd('SelectAll')
cmd('Sweep', [(20, 5, 0)], axis=1, angle=360, ncopy=16, offset=0)
cmd('FitToAllWindow'); end('sweep'); js('sweep', T3)
# surfaces: two lines joined, and a patch between four curves
start()
cmd('Line', [(5, 5, 0), (30, 5, 0)], color=K, **L0); cmd('Curve', [(5, 20, -10), (17, 25, -10), (30, 20, -10)], color=K)
cmd('SurfaceConnect', [(5, 5, 0), (5, 20, -10)], nbreak=4, nsurf=8, type=0, color=R)
cmd('Curve', [(50, 5, 0), (62, 12, 0), (75, 5, 0)], color=K); cmd('Curve', [(75, 5, 0), (80, 10, -12), (75, 5, -25)], color=K)
cmd('Curve', [(75, 5, -25), (62, 12, -25), (50, 5, -25)], color=K); cmd('Curve', [(50, 5, -25), (45, 10, -12), (50, 5, 0)], color=K)
cmd('Patch', [(62, 12, 0), (80, 10, -12), (62, 12, -25), (45, 10, -12)], nplane=(6, 6), color=B)
cmd('FitToAllWindow'); end('surfaces'); js('surfaces', T3)
# lines, circles, curves, text and a dimension that are not in the front plane
start()
cmd('Line', [(5, 5, 0), (30, 5, -10), (30, 25, -20), (5, 25, 5)], color=K, **L0)
cmd('Circle', [(50, 15, -5), (60, 15, -5)], type=0, color=R)
cmd('Curve', [(70, 5, 0), (75, 10, -10), (80, 15, 0), (85, 20, 10), (90, 25, 0)], color=B)
cmd('Plane', [(5, 40, 0), (25, 40, 0), (25, 40, -20), (5, 40, -20)], color=G)
cmd('Wall', [(40, 35, 0), (60, 50, -15)], color=K)
cmd('Text2D', [(70, 40, -5)], style=0, justification=0, size=4, angle=0, font=A, text='Depth 5', type=0, color=K)
cmd('FitToAllWindow'); end('lines-3d'); js('lines-3d', T3)
# a symbol: a small drawing made first, then put in twice
start()
cmd('Line', [(0, 0), (6, 0), (3, 5), (0, 0)], color=R, **L0); cmd('Circle', [(3, 2), (4, 2)], type=0, color=B)
end('symbol-part')
start()
cmd('Line', [(5, 5), (60, 5)], color=K, **L0)
cmd('SymbolLoad', [(10, 10)], filename='c:\\d\\symbol-part.dcd', scale=0, type=0)
cmd('SymbolLoad', [(30, 10)], filename='c:\\d\\symbol-part.dcd', scale=0, type=0)
end('symbols')
# a bit of everything, for all versions of DXF and DWG
start()
cmd('Line', [(5, 5), (45, 5), (45, 30), (5, 30), (5, 5)], color=K, **L0); cmd('Circle', [(25, 17), (33, 17)], type=0, color=R, layer=2)
cmd('Arc4', [(60, 10), (75, 10), (60, 25)], type=0, color=G, layer=1); cmd('Ellipse', [(90, 15), (100, 15), (90, 20)], type=0, color=B)
cmd('Curve', [(5, 40), (15, 50), (25, 40), (35, 50)], color=B); cmd('Hatch', [(50, 40), (70, 40), (70, 55), (50, 55)], type=1, scale=1, angle=0, color=K)
cmd('Text2D', [(80, 45)], style=0, justification=0, size=3, angle=0, font=A, text='Mixed', type=0, color=K)
cmd('Dimension', [(5, 5), (45, 5), (25, 0)], axis=2, precision=2, format=0, type=0, **D)
end('mixed')
js('mixed', """function post(x) { var i; for (i = 0; i < 8; i++) (function(i){ T("dxf" + i, function(){ return x.File.ExportDXF("c:\\\\d\\\\mixed-v" + i + ".dxf", i, false) });
  T("dwg" + i, function(){ return x.File.ExportDWG("c:\\\\d\\\\mixed-v" + i + ".dwg", i) }); })(i); }""")
# the same with its preview picture kept in the file
end('preview'); js('preview', 'function post(x) { x.Option.SavePreview = true; }')
# two solids, then saved flat: as seen, and as seen with hidden lines left out
start()
cmd('Box', [(5, 5, 0), (25, 20, -15)], color=K, **L0); cmd('Cylinder', [(45, 5, -8), (53, 5, -8), (45, 25, -8)], nface=12, orientation=0, color=R)
cmd('FitToAllWindow'); end('flat')
js('flat', """var three = 1; function post(x) { T("flat", function(){ x.SaveAs("c:\\\\d\\\\flat-2d.dcd", 1, 0); return "ok" }); T("hidden", function(){ x.SaveAs("c:\\\\d\\\\flat-hidden.dcd", 3, 0); return "ok" }); }""")
# the same curves as curves and as lines, to show how the program works them out: two with uneven steps, open and closed
start()
for t, c in ((0, K), (1, R)):
    cmd('Curve', [(5, 10), (10, 25), (40, 20), (45, 5), (47, 15)], type=t, color=c, **L0)
    cmd('Curve', [(60, 10), (75, 25), (90, 10), (75, 5), (60, 10)], type=t, color=c)
    cmd('Curve', [(5, 40), (20, 60), (30, 40), (5, 40)], type=t, color=c)
    cmd('BezierCurve', [(60, 40), (65, 60), (85, 55), (95, 45)], color=B) if t == 0 else None
end('curves-as-lines')

# double-lines: lines, a corner, circle, arc and curve drawn in Double Line Mode; one small program for each setting
start(); end('double-lines')
DL = [(0, 3, 1, 0), (1, 3, 1, 0), (2, 3, 1, 0), (0, 0, 1, 0), (0, 1, 1, 0), (0, 2, 1, 0), (0, 3, 0, 0), (0, 3, 0, 1)]  # align, cap, autotrim, filled
for i, _ in enumerate(DL):
    out.clear(); cmd('Line', [(5, 65 - 6 * i), (35, 65 - 6 * i)], color=K, **L0); end('double-lines-%d' % i)
out.clear(); cmd('Line', [(45, 65), (65, 65), (65, 50), (45, 50), (45, 58)], color=R, **L0); end('double-lines-8')
out.clear(); cmd('Circle', [(85, 57), (93, 57)], color=B, **L0); cmd('Arc', [(45, 30), (55, 40), (65, 30)], color=B, **L0)
cmd('Curve', [(72, 30), (80, 40), (90, 30), (98, 40)], color=B, **L0); end('double-lines-9')
out.clear(); cmd('Line', [(45, 15), (95, 15)], color=G, **L0); cmd('Line', [(60, 5), (60, 25)], color=G, **L0); cmd('Line', [(80, 5), (80, 15)], color=G, **L0); end('double-lines-10')
out.clear(); cmd('Line', [(5, 8), (35, 8)], color=G, layer=2, linestyle=(3, 16, 0)); end('double-lines-11')
js('double-lines', "function post(x) { var d = %s, s = x.DoubleLineStyle, i; x.DoubleLineMode = true; for (i = 0; i < 12; i++) { var q = i < 8 ? d[i] : i == 10 ? d[0] : d[6]; "
   "s.LineWidth = i == 11 ? 1.5 : 2; s.Alignment = q[0]; s.CapStyle = q[1]; s.AutoTrim = q[2] == 1; T('f', function(){ s.FilledLine = q[3] == 1; return s.FilledLine }); "
   "x.RunBasicCAD('c:\\\\work\\\\double-lines-' + i + '.bsc'); } x.DoubleLineMode = false; }" % str([list(t) for t in DL]))
