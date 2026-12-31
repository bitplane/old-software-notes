# QCad 1.4.7 files

ASCII DXF, its own drawing format. No `$ACADVER` (R12-like), LF line ends, sections HEADER, TABLES, BLOCKS (empty),
ENTITIES. Samples: ../testdata and ../testdata/fine. Reader: tools/qcaddxf.py (DXF and CXF); it was run over all the
fine set and matched the typed numbers. These are text files of code/value line pairs, so there are no byte offsets.

## Header
- `$LIMMIN/$LIMMAX`, `$EXTMIN/$EXTMAX`: extents of the drawing. An empty drawing has LIMMIN -20,-20, LIMMAX 300,200.
- `$INSUNITS` 4 mm, 1 inch, 5 cm, 6 m. `$DIMALT` is the same number (the dimension unit, not AutoCAD's meaning).
- `$PLIMMIN/$PLIMMAX`: the page, **in the drawing unit** (A4: 210x297 mm, 21x29.7 cm, 0.21x0.297 m). Landscape swaps
  the two; "Page origin" 50,40 gives 50,40 - 260,337; "Move zero point" to 10,10 gives -10,-10 - 200,287.
- `$PSVPSCALE`: drawing scale (2.0 for "2 mm = 1").
- `$DIMTXT`, `$DIMASZ`: dimension text height and arrow size (mm defaults 5 and 3; inch 0.2 and 0.125). Also
  `$DIMLUNIT` (2 decimal; 5 seen for inch), `$DIMRND`, `$DIMEXE`, `$DIMEXO`, `$DIMAUNIT`, `$DIMADEC`, `$GRIDUNIT`,
  `$ANGBASE`, `$ANGDIR`.
- Coordinates have six decimals (10.123456789 is written 10.123457); 2000000 and negative values are written plainly.

## Tables
LTYPE lists only CONTINUOUS (description "Ausgez"), although entities use DASH, DOT, DASHDOT, DASHDOTDOT.
LAYER: 2 name, 70=64, 62 colour, 6 style. No layer width. Visibility is not saved. Layers are listed once something
made them; a drawing never drawn in has none. Names keep spaces and Latin-1 letters.

## Every entity
8 layer, 6 line style, 39 line width (0..8, stored as DXF "thickness"), 62 colour. Attributes are written on each
entity. **62 is not the AutoCAD colour index.** It is the position in QCad's own list: 0 black, 9 blue, 10 green,
12 red, 14 yellow (checked); the rest looks like Qt's: 1 dark blue, 2 dark green, 3 dark cyan, 4 dark red,
5 dark magenta, 6 dark yellow, 7 light grey, 8 dark grey, 11 cyan, 13 magenta, 15 white (inferred). White is written 0.

## Entities
- POINT, LINE (10/20, 11/21), CIRCLE (10/20, 40).
- ARC 10/20, 40, 50, 51: always counter-clockwise; a clockwise arc is written with its ends swapped.
- A rectangle is 4 LINEs. Deleted objects are not written. Move, copy, rotate, scale, mirror, trim, divide, bevel
  leave plain LINEs; Round adds an ARC. A trimmed line moves to the end of the file.
- TEXT: 10/20 position, 40 height, 50 angle, 72 0 left / 1 centre / 2 right, 1 the text in Latin-1 (256 characters
  seen in one line). 7 is not a style name: `Font#letterspacing#wordspacing` (Normal#2.000000#6.000000);
  `Font_ri#radius#ls#ws` arched upward, `Font_ro#radius#ls#ws` arched downward, `_fix` after that for fixed width
  (`Romans_fix#..`, `Normal_ro_fix#40.000000#..`). "Proportional" is not stored; with it ticked the spacings follow
  the height (height 20 gave word spacing 12). Line distance is not stored: each line is its own TEXT.
- DIMENSION: no block and no text geometry. 1 is `label;upper;lower` (";;" measured value, "ø;;" with the diameter
  sign, "L1;;", ";+0.1;-0.2"). 70: 0 linear (50 = 0 horizontal, 90 vertical; 13/23 and 14/24 the measured points,
  10/20 on the dimension line), 1 aligned (also the diameter dimension), 2 angle (13,14,10,15 the two lines'
  points, 16 position), 4 radius, 7 the Arrow tool (13/23 tail, 14/24 head): not a standard DXF type.
- HATCH: 8, 6, 1 (two spaces), 2 pattern name (file in /usr/share/qcad/hatches), 70=0, 91=1, then the edges, then
  75=0, 76=1, 52 angle (0), 91=1, 41 factor, 77=0, 39, 62. Edge: 72=1 line: 10/20, 11/21. 72=2 circle or arc: 10/20
  centre, 40 radius, 50 start, 51 end, 73=0 (a full circle has 50=0, 51=0). **There is one flat edge list: no 92/93
  loop headers, and 91 stays 1 with an island or two separate shapes.** Chain the edges by their ends.
- No INSERT: library parts are pasted as LINEs on their own layers. The Factor box scales the part, not its Length.

## CXF (Save As "Font")
Text. Six `#` header lines (Format "CAM Expert Font", Creator, Version, Name = file name, Dimensions), then per
character `[c] n` and n strokes `L x1,y1,x2,y2` or `A cx,cy,r,start,end` (a full circle is written 0,0), ending
`#EOF`. A font-editing drawing has layers "Border" and "Letters"; character code c sits at x = 30*c.
QCad opens a .cxf by **file name** among its installed fonts (else Courier), not the file chosen.

## Exports
EPS: black, solid lines only; BoundingBox can clip dimension text. PostScript (Print to file): A4, colour, dashes.
