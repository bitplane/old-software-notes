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
| 3 | 72 + 16 x n | fill: n = word at +12, plus 1; word at +18 = pattern 1..36, row by row in the Fill Menu; n corner points (x,y) from +72 | 
| 10 | 72 + 16 x n | B-spline: n = word at **+14**, plus 1; n control points (x,y) from +72. The word at +12 is usually equal but not always: in TROUT.AII the second fin has 4 points, +14 = 3 and +12 = 4 |
| 9 | 72 | elliptical arc (from BREAK ITEM on an ellipse) | cx, cy, rx, ry, begin, end (degrees) |
| 7 | 72 + string + NUL | text (no padding, so later records may start at odd offsets) | see below |

Common header: +0 type, +2 word **layer** = row*16 + column of the cell in the Layer Menu (both A..P from 0; `AA` = 0; a line on
row C, column B (name `CB` on SCREEN INFORMATION) reads 0x21: PAIR1.AII and LAYER1.AII differ in that byte only), +4 word 0, +6 line style (1 solid, 2 dashed, 4 dash-dot),
+8 word 1 (line width), +10 word, usually 0 (0xFFFE seen on some rectangle lines; meaning unknown).

**Text (type 7):** +14 x, +22 y, +30 height (doubles; 0.25 default), +38 angle (double, 0 in all samples), +46 word string length,
+48 long memory address of the string (ignore), string and NUL at +72. Position is the digitized (snapped) point.

**Dimensions are not entities.** A dimension is saved exploded: ordinary lines (extension lines, the two halves of the dimension line,
each arrow head as 2 lines), one text record with the value (`4.500`, `1.000 R`, `2.000 DIA`), and for an angle two arcs (type 6).
A leader is 2 lines (+arrow) and a text. DIMA.AII and DIMB.AII. +68: in all but the last entity a memory address (next entity in memory), 0 in the last; ignore it.
Circle and ellipse also have 00 00 00 01 at +60, meaning unknown. In text the 72-byte part is followed directly by the string.
Coordinates are in drawing units (INCH here), Y up, 0,0 at the middle of the screen at start.

A file of n non-text entities is 72*n + 306 bytes. The settings hold among other things the current line style and the unit name
near the end. No names or paths seen. The word at +10 was 1 on the one elliptical arc drawn with CENTER LINES ON and 0 with it off: probably the centre-line flag.
After SCALE COPY by 2 the copies of a circle had x radius 1, y radius 0.5 (XFORM/FINA test, not kept): use the x radius of a circle.
Unknown: part, widths, widths, the fill's BORDER/OPAQUE flags (the word at +16 was 2 in both fills).

**Parts (.PRT):** the same records and end word 99, then 70 bytes (not decoded) instead of 304. Coordinates are relative to the origin
digitized at CREATE PART (`../testdata/BOXPART.PRT`; `tools/aii.py` reads it). What a placed part looks like inside a .AII is not known.
