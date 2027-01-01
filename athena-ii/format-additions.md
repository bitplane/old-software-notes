# Athena II 1.80 drawing files (.AII)

Big-endian (68000), doubles IEEE 754. Worked out from our own drawings (`../testdata/`); reader: `tools/aii.py`.

A list of entities, the word `0x0063` (99), then 304 bytes of settings. Each entity starts with a type word.

| type | size | entity | doubles from offset 12 |
|---|---|---|---|
| 1 | 72 | line (a rectangle is 4 of these) | x1, y1, x2, y2 |
| 2 | 72 | circle | cx, cy, rx, ry, begin angle 0, end angle 360 |
| 4 | 72 | point | x, y |
| 6 | 72 | arc | cx, cy, rx, ry, begin, end (degrees, counter-clockwise; 90 reads 89.99999999999999) |
| 8 | 72 | ellipse | cx, cy, x semi-axis, y semi-axis, 0, 360 |
| 3 | 72 + 16 x n | fill: n = word at +12, plus 1; +16 fill style (2 = pattern, 3 = hatch, as in GEM), +18 index (pattern 1..24, hatch 1..12), +20 word 1 = OPAQUE, +22 word 1 = BORDER; n corner points (x,y) from +72. The Fill Menu's 36 buttons, row by row, are patterns 1..24 then hatches 1..12. +14 holds left-over values |
| 5 | 72 | part marker: one record before the part's entities and one after them; doubles x, y at +12 = the insertion point |
| 10 | 72 + 16 x n | B-spline: n = word at **+14**, plus 1; n control points (x,y) from +72. The word at +12 is usually equal but not always: in TROUT.AII the second fin has 4 points, +14 = 3 and +12 = 4 |
| 9 | 72 | elliptical arc (from BREAK ITEM on an ellipse) | cx, cy, rx, ry, begin, end (degrees) |
| 7 | 72 + string + NUL | text (no padding, so later records may start at odd offsets) | see below |

Common header: +0 type, +2 word **layer** = row*16 + column of the cell in the Layer Menu (both A..P from 0; `AA` = 0; a line on
row C, column B (name `CB` on SCREEN INFORMATION) reads 0x21: PAIR1.AII and LAYER1.AII differ in that byte only), +4 word 0, +6 line style (1 solid, 2 dashed, 4 dash-dot),
+8 word line width 1, 2 or 3,
+10 word, usually 0 (0xFFFE seen on some rectangle lines; meaning unknown).

**Text (type 7):** +14 x, +22 y, +30 height (doubles; 0.25 default), +38 angle (double, 0 in all samples), +46 word string length,
+48 long memory address of the string (ignore), string and NUL at +72. Position is the digitized (snapped) point.

**Dimensions are not entities.** A dimension is saved exploded: ordinary lines (extension lines, the two halves of the dimension line,
each arrow head as 2 lines), one text record with the value (`4.500`, `1.000 R`, `2.000 DIA`), and for an angle two arcs (type 6).
A leader is 2 lines (+arrow) and a text. DIMA.AII and DIMB.AII. +68: in all but the last entity a memory address (next entity in memory), 0 in the last; ignore it.
Circle and ellipse also have 00 00 00 01 at +60, meaning unknown. In text the 72-byte part is followed directly by the string.
Coordinates are in drawing units (INCH here), Y up, 0,0 at the middle of the screen at start.

Entities are stored newest first. A file of n entities without text, fills or splines is 72*n + 306 bytes. The settings hold among other things the current line style and the unit name
near the end. No names or paths seen. The word at +10 was 1 on the one elliptical arc drawn with CENTER LINES ON and 0 with it off: probably the centre-line flag.
After SCALE COPY by 2 the copies of a circle had x radius 1, y radius 0.5 (XFORM/FINA test, not kept): use the x radius of a circle.


## Line styles and widths
Style 1 solid, 2 dashed, 3 dotted, 4 dash-dot, 5 long dash, 6 dash-dot-dot (testdata/fine/line-*.AII). Width 1..3 is separate.

## Parts inside a drawing
A placed part is not a reference to the .PRT: the drawing holds type 5 (x, y = where it was placed), then the part's
entities in drawing coordinates, then type 5 again (same x, y). No part name is stored. BREAK PART removes the two
type 5 records and leaves the entities (part-one-broken.AII). The other words of the type 5 records differ and are not decoded;
a part from the disk's library had style and width 0 in them.

## The 304 settings bytes (offsets from just after the end word)
| at | meaning |
|---|---|
| 0..69 | left-over memory: can hold bits of earlier text, typed file names and addresses. Ignore |
| 70 | word of flags: 0x10 DISPLAY TEXT on, 0x02 CENTER LINES ON; 0x0c set when grid display and snap were on |
| 74 | 16 words, rows A..P, bit 0 = column A: layers marked in the SELECTED grid (left click, or made current) |
| 106 | 16 words, the same layout: VISIBLE layers (all 0xffff at start; BA off gives 0xfffe in the second word) |
| 138 | current layer (row*16+column) |
| 140, 142 | current line style, current width |
| 148 | text height (double; 0.24999999999999997 until typed, then exact) |
| 156 | arrowhead size (double) |
| 164 | magnification (double, 0.9333 at start) |
| 172, 180 | screen X, Y offset (doubles, 0) |
| 188, 196 | grid X, Y spacing (doubles) |
| 284 | aspect ratio (double, 1.142857) |
| 292 | unit name, C string: INCH, MILLIMETER ... The unit is a label only: coordinates are not converted (units-mm.AII) |

## Plotter output (.PLT)
PLOT with ROLANDP.PLT writes DXY-style text, CR LF: `J1 H`, `L0` (solid; `L1`... other styles), `M x,y` move, `D x,y` draw.
Units 0.1 mm at DRAWING SCALE 1 (an 8 inch line spans 2032), with the lower left of the drawing at 126,126. Everything,
text and circles included, is drawn as short strokes. Fills are not plotted. A B-spline crashes the program
(`Panic: Illegal Instruction`) after the header.

**Parts (.PRT):** the same records and end word 99, then 70 bytes (not decoded) instead of 304. Coordinates are relative to the origin
digitized at CREATE PART (`../testdata/BOXPART.PRT`; `tools/aii.py` reads it). What a placed part looks like inside a .AII is not known.
