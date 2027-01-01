# CadStd drawing (.cad)

Worked out from our own drawings, made with CadStd Lite 3.7.9 and compared with its DXF
output and its settings windows. The reader `cadread.py` here (an earlier one was `tools/cadread.py`, which also reads the 18 sample
drawings that come with 3.6.4 and 3.7.9 to the last byte, with nothing left over). Nobody took
the program apart. Checked again on 1 January 2027 with the 79 drawings in `../testdata/fine`: the
new reader agrees with all the typed numbers and the program's own DXF. The 18 samples were not run through the new reader.

The page we had said: magic `CADSTD` 1A, extension `.cad`, Lite and Pro, DXF export. All of
that is right. Everything below is new.

## Checked

### Overall

- Little-endian. A header of 1980 bytes, then records of 11 bytes to the end of the file.
  There is no count, no index and no checksum.
- Length = 7BC hex (1980) + 11 x records.
- Byte 7 is the file version: 6 from 3.7.9, 5 from 3.6.4, both checked with our own drawings. The
  layout is the same in both. 3.6.4 refuses version 6 ("File created by newer version of CadStd.
  Fileversion=6").
- Lengths are in 0.0001 inch, as int32 or double. Y goes up. The numbers are real sizes, not
  paper sizes: a 1:2 drawing holds the real length.
- The file has no place for an author, title or date that we could find. Our files hold no
  user name or path.

### First record

The first record, at 7B1, is never part of the drawing. **Skip it always; the drawing starts at
7BC (1980).** Three forms, checked in all 24 of our drawings and 18 samples:

- 00 09 `EndOfHead`: all of our drawings from both versions, and the samples where byte 8 is 0.
- 00 00 09 `EndOfHea`: the same, one byte later, so the last letter is cut off. Samples where
  byte 8 is 1.
- F7 01 00 F2 A7 09 00 E4 00 06 00: three samples where byte 8 is 1 (basic_entities,
  entertainment_center, lifting_jack). It is the same in each. Read as a point, it is
  632818, 393444, and gives a long stray line on the first object. An earlier version of this
  page said to keep it, and that was wrong.

### Records

| Byte | Holds |
|---|---|
| 0 | rubbish, ignore |
| 1 | kind |
| 2 | number of letters, for kind 4. Else 0 |
| 3-10 | data |

An object is one or more data records, then one end record that says what they were.

| Data kind | Holds |
|---|---|
| 01 | point: int32 x, int32 y |
| 02 | angle: double, degrees, anticlockwise from the right |
| 03 | radius: double |
| 04 | up to 8 letters. The bytes after the last letter are rubbish. Longer text uses more of these records |

| End kind | Object | Data before it |
|---|---|---|
| 05 | arrow (leader), head at the first point | 2 or more points |
| 06 | arc, anticlockwise | centre, start angle, end angle, radius |
| 07 | line, polyline or rectangle. Closed when the last point repeats the first | 2 or more points |
| 08 | dimension | first point, second point, place for the figure |
| 09 | text | place, angle, letters |
| 13 | circle | centre, radius |
| 15 | cubic B-spline | control points. The curve starts and ends on the outer two and misses the others |
| 17 | radius or diameter dimension (Pro only, seen in two samples) | centre, point on the circle, place for the figure |
| 19 | angular dimension (Pro only, seen in one sample) | 4 points |

Two samples (masterbath_remodel, basic_entities) have an end record 07 with no points before it. Skip those.

End record:

| Byte | Holds |
|---|---|
| 3 | rubbish |
| 4 | line type 1 to 11. For text, size 1 to 5. For dimensions, 1 horizontal, 2 vertical, 0 diagonal |
| 5 | layer 0 to 15 |
| 6 | rubbish for text and curves |
| 7-8 | undo step: 1 to 4 for the last four edits, else 0. No meaning for the drawing |
| 9-10 | int16 line width, 0.0001 inch. **Real only for line type 11** (see below). 0 for dimensions and arrows, rubbish for text |

- **The width of types 1 to 10 is in the header** (164 hex: 240 for thick, 90 for thin and so on), not in the record.
  An earlier version of this page had 240 thick and 90 thin in bytes 9-10. In fact `line-thick` has 90 and `v5-line-thin`
  has 240, and the program draws each by its type: `line-thin` (record 90) and `v5-line-thin` (record 240) come out
  2 pixels wide when zoomed in alike, and `line-thick` (record 90) 5 pixels. The record seems to keep the width of the
  type that was current when the program started (guess).
- **Deleted and undone objects leave nothing**: `shape-deleted.cad` and `shape-undone.cad` are the same as `shape.cad`
  byte for byte.
- A dimension drawn with "Automatically simplify dimensions" on (65F = 1) is stored as polylines and a text.
- In 3.6.4, starting the B-Spline tool changes the line type to 11, so its splines are usually type 11.
- Include File turns the copied points; nothing says where they came from.
- **B-splines** are plain uniform cubic B-splines with the first and last points used three times
  each. Checked on three curves: it runs through every DXF point to 0.005 mm (0.04 in a fourth, with a coarser test).
- **Ellipses are not kept as ellipses.** The program writes a polyline of 97 points.
- **A dimension keeps no figure.** The program works it out from the points, units and
  accuracy, so a reader has to do the same.
- **Colour is the layer.** There is no colour field, and the 16 layer colours are fixed: 0 white (black
  on paper), 1 yellow, 2 cyan, 3 green, 4 grey, 5 blue, 6 magenta, 7 red, 8 gold, 9 orange,
  10 teal, 11 dark green, 12 light grey, 13 navy, 14 purple, 15 brown.
- Letters are Windows letters: degree B0, plus-minus B1. The diameter sign is 1F.
- "Include File" copies the objects in. The file keeps no link and no group.

### Header

Offsets in hex. Found by changing one setting at a time and comparing.

| Offset | Type | Holds |
|---|---|---|
| 0C | double | 0.0001, the unit in inches |
| 1C | byte | current line type |
| 1D | byte | current text size. The fourth choice writes 5 and the fifth writes 4 |
| 164 | 11 x 36 | line types: int32 length of the pattern, int32 width, int16 count, then int32 positions where dashes end and start |
| 2D0 | int32 | width of line type 11, "user defined" |
| 5C0 | 5 x int32 | heights of the five text sizes, in real units |
| 5D4 | byte | current layer |
| 5E8 | 4 x int32 | paper edges x1, y1, x2, y2, in real units |
| 5F8 | byte | slanted text, for the whole drawing |
| 5F9 | byte | units: 0 feet and inches, 1 inches, 2 mm, 3 cm, 4 m, 5 km, 6 inches with fractions, 7 feet with decimals |
| 5FA | byte | accuracy of dimensions. Choosing cm, m or km also set it to 2 |
| 5FC | double | scale, paper / real |
| 604 | byte | paper: 1 A (11 x 8.5 in), 5 E, 6 A4, 7 A3, 10 (decimal) A0, 11 custom |
| 605 | byte | dimension text: 0 across, 1 along the line, 2 above the line |
| 606, 60A | int32 | paper origin x, y |
| 60E | byte | 5A (90) for upright paper, 0 for sideways |
| 60F | byte | slash through zero |
| 612, 61A | double | grid x, y |
| 622, 62A | double | grid start x, y |
| 632 | byte | dimension arrows 0 to 3 |
| 633 | byte | leader arrows 0 to 2 |
| 634 | 32 bytes | visible layers, one bit each. Clear means hidden |
| 654 | 2 x int32 | paper short and long side |
| 65C, 65D | byte | accuracy of radius and angle |
| 65E | byte | angles: 1 decimal, 0 minutes and seconds |
| 65F | byte | turn dimensions into lines at once |
| 660, 664 | int32 | scale as two numbers, 10000 and 20000 for 1:2 |
| 668 | byte | Windows character set (BA = Baltic) |

Hidden layers' objects are still in the file.

## Guesses

- 8 is 1 in some samples of both versions, and 0 in ours. The files with 1 are exactly the ones
  whose first record is shifted or strange, so another build of the program wrote them. Which
  one is not known.
- 1E and 1F hold the grid and snap choices: 03 01 grid on with grid snap, 00 00 grid off
  with angle snap, 06 01 grid on with no snap.
- 20 and 24, int32 5000 and 5000: unknown.
- 30: 17 saved views of 16 bytes: a double for the size, int32 centre x, int32 minus centre y.
- 604: 2, 3, 4 are probably B, C, D, and 8, 9 A2 and A1.
- Byte 6 of a 17 record is 1 in both samples. One of them shows a diameter sign, so it may
  tell diameter from radius.

## Other files it writes

| File | What we saw |
|---|---|
| DXF | release 12 (AC1009). Real units. Settings kept in 999 comment lines that start `CadStd_`. Layers and colours stay. Dimensions and arrows become lines and text, and splines and ellipses become polylines. Dashed lines stay whole and name a line type, `LINETYPE_1` to `LINETYPE_11`, unless "Simplify" is ticked. Widths are in a comment, `CadStd_LW` |
| HPGL | plain `PU` and `PD` moves, one pen per layer, curves and text as short lines |
| PDF, PostScript, SVG | PostScript names the folder and file it came from. All: paper size, with a grey line of text at the bottom that says it is the free version. The comment inside says "CadStd Pro" although this is Lite |
| DAE | COLLADA 1.4.1, flat, unit inch |

Opening our DXF again gives 39 objects for 12: the two dimensions and the arrow came back
as lines and text, and the spline and ellipse as polylines. Line types, layers and places stayed.

## Compared with the format page

The page agrees with all of this. Small differences:

- Two of the samples have an 07 record without points, not one: masterbath_remodel and basic_entities.
- 08 records: byte 4 is 1 for horizontal, 2 for vertical and 0 for along the points, as the page says.
- 3.7.9 Lite does write HPGL and SVG, so those are not only for Pro. In 3.6.4 SVG is Pro only and HPGL is not.
- More header fields are in the table above: grid, paper size and direction, saved scale, current layer.

## For the shared model

- A colour that belongs to the layer only, never to the object.
- Dimensions held as points without a figure, with one look for the whole drawing.
- B-splines by control points.
- A line width kept on every object as well as in its line type.
- An arrow as an object of its own: a polyline with a head at its first point.
