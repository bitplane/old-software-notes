#!/usr/bin/env python3
"""mkmac.py OUTDIR - write one AllyCAD macro that draws every test drawing and stores it as C:\\drawings\\tNN.DRG
with an Export Macro listing beside it. Run in AllyCAD from the command line: EXEC "C:\\drawings\\tests.mac" """
import sys, os
base = 'LINE [10,20] [60,45] [#]'
T = [
 ('line', [base]), ('line_pen3', ['LINETYPE 1 3', base]), ('line_type3', ['LINETYPE 3 1', base]),
 ('line_width', ['WIDTH 7', base]), ('line_layer', ['NEWLAYER "WALLS"', base]),
 ('circle', ['CIR [20,10] [35,10] [#]']), ('arc', ['ARC [10,0] [0,10] [-10,0] [#]']),
 ('rect', ['RECT [-30,-10] [20,25] [#]']), ('point', ['POINT [12,34] [#]']),
 ('ellipse', ['ELL [0,0] 40 0.5 30 [#]']),
 ('pline', ['PLINE [0,0] [30,0] [30,20] [50,20] [#]']), ('spline', ['SPLINE [0,0] [10,20] [30,-10] [50,10] [#]']),
 ('text', ['TEXT [10,20] "ABC 123" [#]']), ('text_two', ['TEXT [10,20] "ABC 124" [#]']),
 ('solid', ['STARTSOLID "fill" 0 0 255', 'RECT [0,0] [30,20] [#]', 'STARTPAT "after"', 'PLOTHAT']),
 ('hatch', ['STARTHATCHEX "hatched" 1 0 1 1.0', 'RECT [0,0] [30,20] [#]', 'STARTPAT "after"', 'PLOTHAT']),
 ('symbol', ['RECT [0,0] [10,10] [#]', 'LINE [0,0] [10,10] [#]', 'MAKESYM "BOX" [0,0] [0,0] [0,0] [-5,-5] [#15,15]']),
 ('geom', ['GLINEPP [0,0] [40,30] [#]', 'GCIR [0,0] [20,0] [#]']),
 ('hdim', ['LINE [0,0] [50,0] [#]', 'HDIM "F" [25,15] [0,0] [50,0] ! [#]']),
]
out = []
for n, (name, cmds) in enumerate(T, 1):
    if n < int(sys.argv[2] if len(sys.argv) > 2 else 1): continue
    s = f'C:\\drawings\\t{n:02d}_{name}'
    out += ['DELALL "YES"'] + cmds + [f'STORE "{s}.drg"', f'IMPORTEXP "M" "Y" "* *" "{s}.mac"']
open(os.path.join(sys.argv[1], 'tests.mac'), 'w', newline='\r\n').write('\n'.join(out) + '\n')
