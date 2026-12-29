# PC-Draft-CAD 3.06g: additions to ../../notes/format.md

## Gaps before this pass (written first)

Open in format.md:
1. Fill: is the pattern laid from the area's first corner, or from the pattern object's origin?
2. Arcs: only 90 and 270 degrees, one way round. Which way A stores an arc that goes the other way; other angles.
3. Joined line / smooth curve: is the point count one byte or two? How many points can there be?
4. Dimension: where the figure stands for other lengths than 7 letters.

Kinds of object / cases with no drawing:
5. Mirrored arc, double line, bent curve, joined line, fill, dimension (only lines, arc+text once in `objects`).
6. Stretched object (F3 T) with circle, arc, ellipse.
7. Elements drawn the other way round (upright double line drawn upward; box, fill, dimension from right to left).
8. One object placed on two layers.
9. Odd gap of a double line.

Settings with no drawing:
10. Scales other than 0.0625 and 0.125.
11. Colour (claimed not in the file: no pair shows it).
12. Line style and width on double line, ellipse, curve, dimension, text.
13. Extents of a drawing with one line. Coordinates far from the middle. Large text sizes, negative turn/size of objects.

## What the new drawings settle

Files are in `../testdata/`. All have the reader `../../notes/tools/dwg.py` read to the last byte.
Offsets: in a drawing with one layer and one placement, the layer record is at 187, the placement at 202, the object record at 214 and the first element at 235 (type +0, x1 +2, y1 +4, x2 +6, y2 +8, extra +10, style +14, width +16).

### Arcs (ARC*.DWG; angle = float at element +10, offset 245)
- The angle is always positive, clockwise on the screen. There is no direction flag.
- `A` (below half a turn) and `Alt-A` (above) don't store "centre, first end": whichever of the two ends makes a clockwise arc of the wanted size becomes the start, and it may be the end clicked **second**.

| File | Key | First end, second end (from the centre) | Stored start | Angle |
|---|---|---|---|---|
| ARCADN | A | 160,0; 0,160 | 160,0 | pi/2 |
| ARCAUP | A | 160,0; 0,-160 | **0,-160** | pi/2 |
| ARCBUP | Alt-A | 160,0; 0,-160 | 160,0 | 3pi/2 |
| ARCBDN | Alt-A | 160,0; 0,160 | **0,160** | 3pi/2 |
| ARC45DN | A | 160,0; 100,100 | 160,0 | pi/4 |
| ARC45UP | A | 160,0; 100,-100 | **100,-100** | pi/4 |
| ARCA180 | A | 160,0; -160,0 | **-160,0** | pi |

The second end only gives a direction: in ARC45UP/DN it is at 141 units from the centre, and the stored start is then that point itself, so **the radius of the stored start can differ from the radius clicked first** (ARC45UP keeps 100,-100, radius 141; ARC45DN keeps 160,0, radius 160).

### Order of points (ORDFWD/ORDREV, DLDOWN/DLUP)
- Line, box, ellipse keep the two points as drawn (ORDREV: negative numbers, origin at the first point clicked).
- A fill does **not**: an area dragged from bottom right to top left is stored top left, bottom right (FILLORIG, second fill: 500,0 900,320).
- An upright double line drawn upward is stored top to bottom, codes unchanged: DLUP and DLDOWN are the same (element +10: `20 00 04 00`).

### Double line gap (GAP64/65/67)
The half gap (u16, element +10) is the gap in units divided by 2, rounded down: 4" -> 32, 4 1/16" (65 units) -> 32, 4 3/16" (67) -> 33. GAP65 can't be told from GAP64.

### Joined-up line: the count (ZIG20, ZIG70)
**At most 64 points.** 70 points typed by a recorded-keys file gave two elements, of 64 and 6 points (element +11 = 0x40 and 0x06; the second starts at offset 509). The 65th point starts the new one, so **the stretch from point 64 to 65 is not drawn**. One byte is all the count ever needs; +12 stayed 0.

### Mirrored objects (MIRBASE, MIRLR = F3 X, MIRTB = F3 Y)
The numbers are negated about the origin, x for F3 X, y for F3 Y, element by element, and not evenly:

| Element | F3 X | F3 Y |
|---|---|---|
| box, ellipse, bent curve (all three points) | negated | negated |
| double line | ends negated, **codes unchanged**; a level one is then stored **right to left** | ends negated, codes unchanged; an upright one is then stored **bottom to top** |
| arc | centre and start negated, **angle unchanged**: not a true mirror image | same rule (this arc's centre and start have y=0, so nothing changed) |
| joined-up line | **not mirrored at all** | **not mirrored at all** |
| text | place negated, angle unchanged | same |
| dimension | both places negated; **place of the line unchanged** | same |
| object record box (x1,y1,x2,y2 at +13) | x1 > x2 | y1 > y2 |

So a reader should draw exactly what is stored: don't assume double lines run left to right or top to bottom, or that an object's box is the right way round.

### Stretch (STRBASE, STRTALL = F3 T to twice the height)
Every point's y is multiplied: box and ellipse get taller; a circle's and an arc's centre and point move, **radius and angle stay** (a circle never becomes an ellipse). The object's box follows.

### Line style and width (STYLE1, STYLE3)
Double line, ellipse and bent curve take them (+14, +16: 3 and 8). **Dimensions don't**: there +14 is the text size (1000) and +16 the place of the line, and the two files' dimensions are identical. Text takes the width (last byte of the header: 1, 8) but has no style.

### Not in the file
- Screen colour: COLOUR1 and COLOUR2 are byte for byte the same.
- Scale only changes the float at 15: SC0625, SC1, SC12 (0.0625, 1, 12). Coordinates stay.

### Extents (offset 179)
- A new drawing's extents are the point 16000,13823; every element grows them from there (ARCA180: 15840..16000, 13400..13823).
- With text in the drawing, x2 is far too big (30720 to 31600 seen, in the old `text.dwg` and `layers.dwg` too). Don't use it.

### Text (TEXTBIG)
- Size is u16 = size x 1000 **and wraps**: size 70 was stored as 4464 (70000 - 65536), and the program then draws it at 4.464.
- Turn: -90 is 65446. 400 typed gave 0.

### Layers and names (LAYONE, LAYTWO, LAYSAME)
- One object placed twice on a layer: layer record count 2, two 12-byte placements, one object (LAYTWO).
- **Object names are not unique.** Giving Alt-N the name of an existing object for the new layer's first object made a second object `disc` (LAYSAME). Placements refer to objects by number.
- F3 P changes to the layer that holds the object, so no drawing here has one object on two layers.

### Far coordinates (FAR)
A box from 100,100 to 32000,32000: plain i16, relative numbers up to 31900.

### Where a pattern is laid (FILLORIG, FILLMOVE)
**Neither from the area's corner nor from the pattern object's place.** The copies' origins sit on a fixed grid: multiples of the pattern's box width and height, counted, as far as these files show, from the drawing's 0,0. The pattern `tile` is 80x80 (box -40,-40..40,40). In both areas of FILLORIG (first corners x 15000 and 15500) the copy origins are at x = 0 mod 80 and y = 0 mod 80 (15040, 15120, ...; 13200, 13280, ...), so the two areas are cut differently. FILLMOVE differs only in where `tile` itself is placed (moved by 20,28), and the fills look the same, pixel for pixel by eye. Tried with one pattern size only; a grid counted from another multiple of 80 isn't ruled out. This replaces "from the first corner (or from the object's origin)".

The area of a fill is stored as top left, bottom right, whichever way it was dragged.

### Dimension figures (DIMLEN, `printed/dimlen.plt`)
Level dimensions, text size 1, four decimals. The first letter's middle, measured from the middle of the dimension line: about 26 units left for `1.0000`, 67 for `10.0000`, 92 for `100.0000`. **The figure is not centred**: it sits well to the right of the middle (compare `screen/dimlen.png`). The steps aren't 40 a letter, so no formula is claimed. The base line was 119 units above the dimension line in this plot, not the 96 of format.md (measured from one plot; y in it is off by a constant 23 units, which a difference of heights doesn't feel). +16 is the line's y relative to the object's origin (-50, 250, 550).

### CAVE and libraries
`.lib`: u16 count (1) and the object, read with nothing left over. `.cav`: written by the program, not read back this time. `zig70.cav` again has no points for the joined lines, only the first and a memory address.

## Still open
- Does the program read the CAVE files back? (format.md says joined lines are lost.)
- One object placed on two layers.
- The pattern grid with a second pattern size.
- A formula for the place of a dimension figure; upright dimensions of other lengths.
- Types 12 and the extra bytes of older versions.
