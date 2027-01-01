# The `.iso` file of Isoptikon 2.0 (August 1999)

**This `.iso` isn't a CD image.** It has nothing to do with ISO 9660. It's a drawing of plane geometry, saved by a Windows program of the University of Crete. Go by the first bytes, not by the ending.

Marks: **checked** = our own drawings show it, named in brackets. *Seen* = it's so in the files, but we didn't change it on purpose. *Guess* = the most likely meaning.

`tools/isoptikon.py` reads all of this. It reads our drawings and the maker's 35 samples and tutorials to the last byte, and complains about anything that isn't on this page. Laid beside the program's screen, its picture is the same for SHAPES, STYLES, CURVES, GRAPHS and CUBICS, and for TEXTS except that it doesn't wrap long lines. That was compared by eye, not counted.

## Where the program is from

`isoptik2.zip`, 866,412 bytes, sha256 `da0a93f5449bd6dc33d1b6065ee60df8811f7b089f1fbce2af5fa3e99679db35`, from [CICA 32 for Windows, October 1999, disc 4](https://discmaster.textfiles.com/browse/10270), folder `disc4/cad`. In it: `Isoptikon.exe` (843,776 bytes, 23 August 1999), a help file, a readme, 14 samples and 21 tutorials. The readme is still headed 1.2.3, but its list ends with "2.0 (13-8-99)", and the program calls itself 2.0.

## In short

**Every shape is stored finished.** No rule is in the file: not that a line is a tangent, not that a point is a crossing, not which tool made it. A circle through three points is a centre and a radius, and the three points are lost. The two exceptions keep how they were made beside the finished points: curves from a formula, and the cubics.

## The stream

Low byte first. Decimal numbers are doubles (f64), 8 bytes. It's an object archive as Microsoft's MFC library writes them (`CArchive`), without a header.

| Place | Size | What |
|---|---|---|
| 0 | 2 | number of objects |
| 2 | | the objects, one after the other |

The file ends right after the last object. **Checked** (EMPTY is 103 bytes, one object). There's no date, name or path in it.

**Each object starts with a tag** of 2 bytes:

- `FF FF`: a class that's new in this file. Then its version (2 bytes), the length of its name (2 bytes), and the name.
- high bit set: a class that was named before. The other 15 bits are its number.

Numbers are given out from 1: one to each new class, then one to each object, also to the `Compo` pieces inside others.

The first object is always `CAxes`, and there's only one. The rest are in the order they're drawn, so the last lies on top. **Checked** (ZBACK).

So a file starts with `nn nn FF FF 01 00 05 00 "CAxes"`. That's how to recognise it.

**All versions are 1, except `CGraphObj`, which is 2.** Version 1 of `CGraphObj` is the old kind of graph, see below.

**A string** has its length in 1 byte. 255 there means that the length follows in 2 bytes. Texts are in the Windows code page of the machine, and the file doesn't say which. The maker's are in 1253, Greek *(seen)*; ours are in 1252 (**checked**, `text-accents`: é is `E9`, æ `E6`). The long form is **checked** (`text-long`, 314 bytes: `FF 3A 01`). A text box that nothing was typed into holds `<Enter text here.>` (`text-empty`); typed and erased, it holds an empty string (`text-cleared`).

## Units, axes, angles

Places are in the drawing's own units, x to the right and y up, from the origin of the axes. The program calls the unit "cm", but it's only a number of screen dots, 50 at first. Line widths are in dots. Angles are in radians, counter-clockwise.

x and y can have different units. A circle is then still stored as a circle, and shown as an oval. **Checked** (SHEET).

## Start of every object

| Size | What |
|---|---|
| 4 × f64 | the box around it: left, top, right, bottom. Top is the larger. An arc has the box of its whole circle |
| 2 | 1 if it was active when saved (**checked**, STYLES and ZBACK). No use to a reader |

The box can be left alone, except for texts and pictures, which have no other place. It's always in order, also for a segment drawn from right to left or upwards. Two segments of the maker's have a box that's too wide *(seen)*.

## `CAxes`, the sheet

| Size | What |
|---|---|
| f64 | 1.0, never anything else |
| 2 × i32 | origin, in dots from the left and the top of the sheet |
| 2 × i32 | dots for a unit, x and y |
| 2 × i32 | width and height of the sheet in dots |
| 2 × f64 | marks for a unit, x and y |
| i32 | 0 no axes, 1 axes without numbers, 2 with numbers |
| 4 | colour of the axes |

**Checked** (SHEET, AXNONE, AXNOLAB, EMPTY). A new sheet is 760 by 1000 with the origin at 380, 500, 50 dots a unit and grey axes.

**A colour** is red, green, blue and 0, a byte each.

## Look of a shape

After the start, all shapes, curves and cubics have:

| Size | What |
|---|---|
| 2 | 1 = the outline is drawn |
| i32 | line style: 0 solid, 1 dashed, 2 dotted, 3 dash dot, 4 dash dot dot |
| i32 | width in dots |
| i32 | 2 in all our files. The unused half of a Windows pen |
| 4 | colour |
| 2 | 1 = it's filled |
| i32 | 0, solid |
| 4 | fill colour |
| i32 | 0, the hatch |

**Checked** (STYLES, CIRC, CIRCRED, CIRCFILL, CIRCWID5). Styles other than solid only show at a width of 1. Arcs, angles and segments can have the fill switched on, but nothing is filled.

## Shapes

After the look: i32 number of points, then the points, x and y each an f64. Then what the table says.

| Class | Points | After them |
|---|---|---|
| `CSegmentObj` | both ends | |
| `CLine` | where the endless line meets the edges of the sheet. The two points that were clicked are lost | |
| `CCircleObj` | centre, a point on it | f64 radius |
| `CArcObj` | centre, start, end, middle of the arc | f64 radius, f64 angle from start to end. Minus is clockwise |
| `CPointObj` | centre, a point on its edge | f64 radius of the mark, i32 mark: 0 circle and cross, 1 cross, 2 circle |
| `CAngle` | end of one side, corner, end of the other | |
| `CTriangle` | three corners | |
| `CRectObj` | four corners | i32 kind: 10000 parallelogram, 10010 upright rectangle, 10030 turned rectangle, 10050 rhombus, 301 trapezium. 0 is the frame that "Logo and Frame" draws |
| `CPolyObj` | the corners | the centre |

**Checked** (SHAPES, POINTS, PARARECT).

A point's mark is in the drawing's units, so it grows with them. **Points can be infinite or not a number.** A script with a division by zero did that, and the program saved it. The box is then the same.

The small black crosses in the middle of circles, arcs and polygons are drawn on the screen, but aren't in the file.

## `CTextObj`

| Size | What |
|---|---|
| 2 | 0 |
| i32 | size in points. 96 dots an inch, so 12 is 16 dots |
| i32 | 0 left, 1 centred, 2 right |
| 4 × 1 | bold, italic, underlined, struck out |
| 4 | colour |
| string | name of the font |
| string | the text, lines end in CR LF |

**Checked** (TEXTS). The text starts at the top of its box and is wrapped at its right side. The breaks made by wrapping aren't stored. The box has no outline and no angle: text can't be turned.

## Curves: `CCurve` and `CGraphObj`

`CCurve` is a formula for x and y, `CGraphObj` one for y. After the look:

| Size | What |
|---|---|
| i32 | 0 |
| 2 | number of pieces |
| | the pieces, each an object `Compo`: 2 bytes 0, i32 number of points, the points |
| i32 | 1 for a curve, 0 for a graph |
| i32 | which formula of the text, from 0 (*seen* in GRAPHTWO, which isn't in the test data) |
| i32 | steps |
| f64, f64 | first and last value of t or x |
| f64 | angle it was turned by |
| f64 | scale |
| 2 × | a matrix: i32 3, i32 3, nine f64, row by row. First M1, then M2 |
| i32 | number of named values |
| | each: string name, i32 1, f64 value. It's 1 for Real and for Integer |
| string | the whole text of the formulas, as typed |

**Checked** (CURVE, CURVEN, CURVEROT, CURVEHOM, CURVEREF, CURVES, GRAPHS).

**The pieces are the finished picture**, already turned and moved. To draw it, join the points of each piece and ignore the rest. Nothing has to be worked out.

The formula is only needed to change it or to draw it finer:

    place = M1 · (scale · M2 · point of the formula)

M1 turns and moves. M2 is either nothing or a mirror, y becoming -y. We worked this out for every curve above, and all stored points are within 0.00000000001 of the result.

- N steps should give N + 1 points. The program adds the step up, so the last point is sometimes missing: CURVEN asks for 12 and has 12, and stays open.
- A graph is cut into pieces where two neighbours are too far apart (GRAPHS, 3 pieces). A piece of one point is dropped. The distance is in the program's window, but not in the file.
- Points outside the sheet are left out.
- The values can differ from the ones in the text. The list counts, the text is what was first typed.

**A graph of version 1** ends after the pieces with one string: the formula, a new line and five numbers. Two of the maker's files have it, with three graphs between them *(seen)*. The readme says that 2.0 brought a new format for graphs.

## The cubics: `CIsopticOne`, `CIsopticTwo`, `CIsopticConic`, `CIsopticSingular`

These are the curves the program was written for: all points from which two segments are seen at the same angle, or at angles that add up to 180 degrees. After the look and the pieces, as for a curve:

| Size | What |
|---|---|
| 4 points | the ends A, B, C, D of the two segments. The singular one has its corner twice |
| 6 × f64 | 0 |
| 4 × f64 | a turn, two rows |
| 2 × f64 | centre |
| 7 × f64 | four numbers, then a, b, c |
| i32 | -1 |

With (x, y) = turn · (place - centre), the curve is

    (x² + y²)(x - a) + b·x + c·y = 0

**Checked** by fitting it to the stored points of CUBICS and CUBICCONST. The four numbers are the x where the curve turns back, 0 where there are fewer. **Checked** with the equation: all 64 that aren't 0 fit, in our cubics and the maker's.

The conic is always a hyperbola with square axes: x² - y² = the fifth number. **Checked** with two drawings that aren't in the test data. The first two numbers there aren't understood.

As with curves, the pieces are enough to draw it.

## Pictures

- `CMetaObj`: i32 size, then a whole EMF file.
- `CPict`: i32 size of the head, the head (a `BITMAPINFOHEADER` of 40 bytes and the colours, 4 bytes each: mostly 256, but 20 in PICTURES, IMPORTED and three of the maker's), then the picture as in a BMP, bottom line first.

Both are stretched to the box. **Checked** (PICTURES, IMPORTED).

## What isn't in the file

- The locus script. "Set locus-pts" leaves ordinary points, `CPointObj`. The script only gets into a file if somebody types it into a text box, and then it's a text (LTEXT, LOCUS).
- Links between shapes, groups, layers, dimensions, names of objects.

## The EMF files it exports

Plain EMF, 96 dots an inch. The description is "Isoptikon EMF 1.2.3", and after it stand a few characters of leftover memory. In ours that was `hell\printto` and ` document?`, words of the program itself. The same is in a picture inside an `.iso`. Look there before you pass a file on.

**The frame doesn't cut anything off.** The EMF has every shape of the sheet, also those outside the frame, which a viewer only hides. WHEEL has its circles whole and in dots of the sheet. All 14 of ours are complete, record by record. Their size in millimetres comes out about 1% off, as the program and the screen don't agree on dots per millimetre.

## Not worked out

- The six zeros and the final -1 of the cubics, and the first two numbers of the conic.
- What the first double of the axes, 1.0, is for.
- Whether hatched fills or other pens can be in a file. The program has no way to choose them.

## Added with the fine test set (January 2027)

The reader is `isoptikon.py` beside this page. It now reads text as Windows-1252; give `-cp1253` first for the maker's Greek files. All 85 drawings in `testdata/fine/`, the first set and the maker's 35 are read to the last byte.

**Offsets inside a shape**, counted from the end of its tag (2 bytes, or 6 + name length for the first of a class): 0 box (4 f64), 32 active, 34 outline, 36 line style, 40 width, 44 the 2, 48 colour, 52 filled, 54 brush style, 58 fill colour, 62 hatch, 66 number of points, 70 points. A segment is 102 bytes after the tag. A text: 0 box, 32 active, 34 zero, 36 size, 40 alignment, 44 bold, italic, underlined, struck out, 48 colour, 52 font name, then the text.

**Checked** with the fine set:

- The points of a segment are in the order dragged; its box is left, top, right, bottom all the same (`seg`, `seg-reversed`).
- A deleted shape isn't in the file (`seg-deleted`). "Bring to front" moves the object to the end (`order-drawn`, `order-front`).
- An arc: centre, start, end, middle, radius, sweep. Plus is counter-clockwise (`arc-ccw`, `arc-cw`, `arc-across0`, `arc-half`).
- The hyperbolic "Arc-H-Line" and "Arc-H-Segment" are ordinary `CArcObj` with the centre on y = 0. A "viewing angle" is an ordinary `CAngle`.
- Points made by Set points or Divide have mark 2, width 1 and a red fill, whatever was chosen (`point`, `divide-segment`). The mark's radius is 0.08 at 50 dots a unit.
- `CAxes`: units 10 and 10000, size 900 by 600, labels 1 and 5, colour, origin (`sheet-*`, `axes-red`).
- All stored points of five isoptics see their two segments under equal or supplementary angles, within 0.00003 radians.
- A circle of radius 0 can be saved (`circle-zero`).

The EMF description's leftover characters are often pieces of the names of files that were open before.
