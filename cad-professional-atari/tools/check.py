#!/usr/bin/env python3
"""check.py refuse|limit|open NAME... - on the drawing screen with a file open in quadrant 1.
refuse: what the demo refuses; limit: copy up to the object limit; open: open each NAME.CAD into quadrant 1 and take o-NAME.png"""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import make,drive
do=make.do
if sys.argv[1]=='refuse':
    make.clear(); make.line(20,30,80,30)
    do('c:233,9,3 w:5 s:r-slot k:Return w:3')          # T10 Tasche/Nut
    do('c:629,45 w:5 s:r-calc k:Return w:3')           # R1 calc
    do('c:11,172,3 w:5 s:r-transform k:Return w:3')    # L8 transformieren
    do('c:11,63 w:5 s:r-dim k:Return w:3 s:r-dim2 k:Return w:2')  # L2 Bemassung
elif sys.argv[1]=='limit':
    make.clear(); make.line(20,30,80,30)
    for i in range(1,12):
        make.tool('all'); make.tool('copy'); do(f'w:{3+i//2} s:n-{i:02d}')
    do('k:Return w:3 c:31,9 w:4 s:n-info k:Return w:2')
else:
    for n in sys.argv[2:]:
        make.clear(); do('c:11,263 w:4 c:415,320 w:1 k:Escape'); drive.typ(n)
        do(f'w:0.5 c:285,292 w:4 s:p-{n} c:85,355 w:4 s:o-{n}')
