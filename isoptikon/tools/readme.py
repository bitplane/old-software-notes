#!/usr/bin/python3 -I
# readme.py FINE - write README.md from the rows below; stops if a row and a file don't match
import sys,os,glob
F=sys.argv[1]
head='''# Isoptikon 2.0: fine test drawings

Isoptikon 2.0, University of Crete, August 1999, for Windows (run in Wine 11.0). We drew all of these ourselves, by mouse, in January 2027. **The `.iso` files are drawings, not CD images.** They add to the first set in `testdata/`.

For each name there is:

- `NAME.iso`, the program's own format;
- `NAME.emf`, the same drawing exported through an EMF frame from -7.2, 5.6 to 7.4, -5.9 (`sheet-size`: to 5.6, -5.9). Shapes outside the frame are still in the file, only hidden. A few characters of leftover memory stand after the title, often pieces of our own file names;
- `pictures/NAME.png`, the program's own screen after the `.iso` was opened again in a new session.

`mixed`, `seg-w1-dotted` and `text` also have a `.bmp` of the same frame.

Numbers are x, y in drawing units; the sheet is 760 by 1000 dots with 50 dots a unit and 0, 0 in the middle, unless said. Unless said, lines are navy (#000080), 2 dots wide and solid, nothing is filled, and nothing is selected. A mouse position is a whole dot, so a typed number can be off by 0.02.
'''
G=[('Segments and lines',[
('seg','Segment -4, -1 to 4, 2. The base','',),
('seg-active','The same, saved while selected','seg: the active flag'),
('seg-red','Red','seg: colour'),
('seg-w1','1 dot wide','seg: width'),
('seg-w1-dotted','1 dot wide, dotted','seg-w1: line style'),
('seg-w6','6 dots wide','seg: width'),
('seg-reversed','Drawn from 4, 2 to -4, -1. Same picture as seg','seg: order of the ends'),
('seg-moved','Dragged by 1, 1: -3, 0 to 5, 3','seg: moved'),
('seg-deleted','seg and a segment -4, -3 to 4, -3; then seg deleted. Only the second is left','seg: a deleted object'),
('line','Endless line through -4, -1 and 4, 2. Stored where it meets the sheet edges','seg: kind'),
('seg-perpendicular','Segment -5, -3 to 5, -1, and one at right angles to it ending at 1, 3',''),
('seg-parallel','The same base, and a parallel segment -2, 1 to 3, 2','seg-perpendicular'),
('seg-midline','Segment -4, -1 to 4, 1 and the endless line at right angles through its middle',''),
('divide-segment','Segment -5, 0 to 5, 0 divided in 5: points at -3, -1, 1, 3',''),
('intersection','Circle r 3 at 0, 0, endless line through -5, -1 and 5, 2, and the two crossing points',''),
]),('Shapes',[
('rect','Upright rectangle -3, -2 to 3, 2',''),
('rect-fill','The same, filled yellow','rect: fill'),
('rect-noframe','Filled yellow, no outline','rect-fill: outline'),
('triangle','-3, -2; 3, -2; 0, 3',''),
('parallelogram','-4, -2; 1, -2; 3, 2; -2, 2',''),
('rhombus','"Equilateral": corners -4, -2 and -2, 2, sides 4.47','parallelogram: kind'),
('trapezium','-4, -2; 3, -2; 1, 2; -2, 2','parallelogram: kind'),
('angle','Ends 3, -2 and 0, 3, corner -3, -2',''),
('angle-viewing','"Viewing angle" of the segment -2, -1 to 2, -1 from 0, 2.4: saved as an angle, the segment isn\'t kept',''),
('angle-divided','Angle with corner -3, -2, and the two segments that cut it in three',''),
('polygon3','Regular polygon, 3 sides, radius 3 round 0, 0, first corner at 3, 0',''),
('polygon12','12 sides','polygon3: number of sides'),
('polygon-many','100 sides, radius 4','polygon3: number of sides'),
('point','One point at 2, 1 (the default mark, a circle of radius 0.08)',''),
]),('Circles and arcs',[
('circle','Centre 0, 0, radius 2. Base for the sheet drawings',''),
('circle-negative','Centre -5, -3, radius 2','circle: place'),
('circle-small','Centre 1, 1, radius 0.4',''),
('circle-zero','Radius 0: dragged 3 dots, and the end jumped back to the centre (points closer than 0.3 are joined). Only the centre cross shows','circle-small: radius'),
('arc-ccw','Radius 3 round 0, 0 from 3, 0 to 0, 3; sweep +90 degrees',''),
('arc-cw','From 3, 0 to 0, -3; sweep -90','arc-ccw: direction'),
('arc-across0','From 2, -2 to 2, 2, across angle 0; sweep +90, radius 2.828',''),
('arc-half','"Arc 180" from 3, 0 to -3, 0',''),
('hyperbolic-line','"Arc-H-Line" through -2, 1 and 3, 3: half circle with centre 1.3, 0 (a line of the hyperbolic half-plane)',''),
('hyperbolic-segment','"Arc-H-Segment": only the part from -2, 1 to 3, 3','hyperbolic-line'),
('divide-circle','Circle radius 3, divided in 6 from 0, 3',''),
('tangents-point','Circle radius 2 round -2, 0 and the two tangents from 3, 2',''),
('circle-inverted','Circle radius 3 round 0, 0; circle radius 1 round 4, 2; its inverse in the first, radius 0.474',''),
('order-drawn','Red circle r 2 round -1, 0, then blue r 2 round 1, 0',''),
('order-front','The same, then the red one brought to the front: it is now last in the file','order-drawn: order'),
]),('Triangle constructions (triangle -4, -3; 4, -3; -1, 3)',[
('tri-medians','Three medians',''),('tri-heights','Three heights',''),('tri-bisectors','Three bisectors',''),
('tri-incircle','"Inscribed": the inner circle and the three outer ones',''),
('tri-circumcircle','"Enclosing": centre 0, -1.25, radius 4.366',''),
('tri-euler-circle','Nine-point circle: centre -0.5, -0.875, radius 2.183',''),
('tri-euler-line','Euler line',''),
]),('Copies (triangle 1, 0; 4, 0; 2, 2)',[
('tri-base','The triangle alone',''),
('tri-rotated','And a copy turned 30 degrees round 0, 0','tri-base'),
('tri-homothety','And a copy 1.5 times as large from 0, 0','tri-base'),
('tri-duplicate','And a duplicate moved by 0.5, -0.3','tri-base'),
('tri-pasted','Copy and paste: a second triangle exactly on the first. Same picture as tri-base','tri-base: a second object'),
('tri-mirrored','And its mirror image in the segment 0, -4 to 0, 4','tri-base'),
]),('Isoptic curves (the points that see two segments under equal or supplementary angles)',[
('isoptic-cubic','Segments -3, 2 to -1, 2.5 and 1, -1 to 1.5, 1: a cubic',''),
('isoptic-parallel','Segments -2, 1 to -1, 2 and 1, 0.5 to 2, 1.5: a conic, two pieces','isoptic-axes: without the lines'),
('isoptic-conic','Segments -2, 0 to -1, 0 and 1, 2 to 2, 2: a conic',''),
('isoptic-singular','"Singular": sides -2, 2 to -1, 0 and -1, 0 to 2, 1, which share a corner',''),
('isoptic-axes','isoptic-parallel with "Canonical axes", "Asymptotic", "Middle line" and "Flexes" added: four endless lines','isoptic-parallel'),
]),('Text (box -6, 3 to 1, 1, Courier New 12, black, unless said)',[
('text','`Oak lid 12`. The base',''),
('text-bold','Bold','text'),('text-italic','Italic','text'),('text-underline','Underlined','text'),('text-strike','Struck out','text'),
('text-centre','Centred','text: alignment'),('text-right','Right','text: alignment'),('text-size20','Size 20','text: size'),('text-red','Red','text: colour'),
('text-font','Font Tahoma (from Wine)','text: font'),
('text-accents','`Café Müller, 25° ± ½, ærø` in Windows-1252','text: characters'),
('text-lines','Three lines, box down to 0: `Oak lid`, `turn it once`, `oil it twice`',''),
('text-long','One line of 314 characters (five sentences), box -6, 4 to 6, -3; longer than a 1-byte length','text: long string'),
('text-empty','Box drawn, nothing typed: the file holds `<Enter text here.>`','text'),
('text-cleared','One letter typed and erased: an empty string. Nothing shows','text-empty'),
]),('Sheet (the same circle dragged, each in a new session)',[
('sheet-units-10','10 dots a unit: radius 10','circle: units'),
('sheet-units-10000','10000 dots a unit: radius 0.01. "Identify points" was lowered to 0.00001 for this','circle: units'),
('sheet-origin','Origin at dot 280, 400: the centre is 2, -2','circle: origin'),
('sheet-size','Sheet 900 by 600 dots, origin 450, 300; circle at 0, 0','circle: sheet size'),
('sheet-marks','1 label a unit across, 5 up','circle: marks'),
('axes-red','Red axes','circle: axes colour'),
]),('Larger',[
('points-many','Segment and circle divided in 150: 299 point marks',''),
('mixed','Circle, rectangle, yellow triangle, red dashed segment, arc, point, hexagon and the text `Everything`',''),
])]
names=[r[0] for _,rows in G for r in rows]; have=sorted(os.path.basename(f)[:-4] for f in glob.glob(F+'/*.iso'))
assert sorted(names)==have,(set(names)^set(have))
out=head
for t,rows in G:
    out+='\n## %s\n\n| File | What is in it | Pair of, what differs | Picture | Opened again |\n|---|---|---|---|---|\n'%t
    for n,w,p in rows:
        assert os.path.exists('%s/pictures/%s.png'%(F,n))
        out+='| `%s.iso` | %s | %s | pictures/%s.png | yes |\n'%(n,w,p,n)
out+='''
## Checks

The reader in `new/notes/isoptikon.py` reads all %d to the last byte. `new/notes/tools/check.py` compares every drawing with the typed numbers, or what follows from them by geometry: no differences. The curve points of the isoptics satisfy the equal-angle rule to 0.00003 radians.

## Not here

- Already in `testdata/`: empty sheet, all line styles, widths, fills, point marks, turned rectangle, no axes, no numbers, common tangents, circles touching three things, circle through three points, formula curves and graphs, locus script results, pictures on the sheet.
- "Radical axis" drew nothing when we tried it.
- Not tried: hyperbolic "Next" and "Orthogonal", orthogonal circles, Apollonian circle, circles tangent with a centre or through points, the group, involution and animation commands for cubics, "Through constants" variants.
- The program has no layers, dimensions, hatching, groups, symbols or other save formats. Text can't be turned.
'''%len(have)
open(F+'/README.md','w').write(out)
print(len(have),'rows')
