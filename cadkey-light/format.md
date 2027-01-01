# CADKEY Light 7: what our own files say about .prt and .ptn

Our test parts were drawn in CADKEY Light 7.0.2 with known sizes, listed with `prt.py` (beside this file; `check.py` compares it with the typed numbers over `../testdata/fine/`), and compared with the page `formats/c/cadkey.md` and with the DXF that the program writes of the same part.

Offsets count from the start of a record's data, as on the page. "Checked" means that we drew it and the bytes agree. "Guess" is marked.

## Where the page is wrong

1. **Level.** It's the u16 at 48. The page says 52, and lists 48 as unknown. Checked with levels 1, 2, 5 and 200. Level 256 is stored as 0, and CADKEY itself then loses the object: it's gone from the screen and from the DXF. In `ckmenu7l.prt`, the names of levels 1 to 5 fit offset 48 too. The u16 at 52 was 0 in everything that we drew and 1 in the copies that X-FORM made. Larger numbers are in the samples. It may count changes (guess).
2. **Ellipses.** The three numbers of a set go from the highest power down, au² + bu + c, and u is t - 1 for t from 1 to 2 and t - 2 for t from 2 to 3. The page has a + bu + cu² and u = 2(t - 1). Both give a correct whole ellipse, so it doesn't show there. For a part of an ellipse only this one is right. Checked with 0 to 90 degrees and with 45 to 200 degrees, both ends against the program's DXF.
3. **Splines.** The page says 12 numbers a piece. That's right for 3D splines. A 2D spline has 8 a piece, x and y only, flat in its view, with its depth at 120.
4. **IGES.** The page says that version 7 has it in its menus. Light has DXF and DWG only.

## Open questions of the page, answered

- **Unit.** It's the u16 at 6 of the settings record (1,200): 0 inches, 1 millimetres, 2 feet, 3 centimetres, 4 yards, 5 metres. All six checked, each with a part begun under that `units` line of `config.dat` (`unit-*`). Coordinates are in that unit: the same line typed 1,1 to 3,2 has the same numbers in all six. The settings record also has f64 values from offset 144 that differ with the unit (not looked into).
- **u16 at 52 of an object** is the number of X-FORM commands that made or moved it: 0 as drawn, 1 in a moved, turned or copied object, 2 in the copies of copies in `many`.
- **Deleted objects** aren't kept in the file. The numbers of the others stay as they were (`two-del`).
- **16 and 18** are line width (1, 3, 5 to 15) and pen (1 to 8). Checked.
- **Line type** at 14: 1 solid, 2 dashed, 3 centre, 4 phantom. Checked. In texts it's the font, 0 BOX and 1 BOLD.
- **40 to 47** were always FF. **50** is 1 on some objects in two samples, and we never made one.
- **The last f64 of a text** is the line spacing, 0.6 unless changed. Checked with 1.5.
- **Sheets** (2,193 and 2,197): no answer. Light has no command for them.

## Settings record 1,200

| Offset | Type | Meaning | |
|---|---|---|---|
| 4 | u16 | active level | checked |
| 6 | u16 | unit | checked for 0 and 1 |
| 10 | 32 bytes | levels shown, one bit each, level 1 the lowest bit of the first byte. DISPLAY LEVELS REMOVE clears the bit (`two-lv`, `lvl-off`) | checked with 1, 2, 5, 200, 256 |
| 138 | u8 | colour of the last filled polygon (1 until then) | seen in `pgon-fil` |
| 250 | 9 bytes each | names of the groups, group 1 first | checked with `PAIR`, and `plate` and `second` in one part |
| 5665 | u8 | how many X-FORM commands were run in the part | checked: 1 in `move`, `copy3`, `box3d`, 2 in `many` |

## Objects that the page doesn't have

- **2,7 polyline.** From 64: byte 1 if closed, 0, 0, 4, u32 number of points, f64 0.01, then x, y, z of each, in space. A closed one repeats its first point. Rectangles and polygons that were made as polylines are these.
- **4,12 radius dimension, 4,14 angular dimension, 4,16 label, 4,18 witness line.** See below.

## Smaller things

- Polygon, the 6 bytes from 64: byte 1 if filled, byte 4, u16 0, u16 fill colour. Checked with 1, 4 and 200.
- Spline at 112: byte 1 if closed, byte 1 if 3D, u16 how many numbers are stored in all, u16 1, u16 number of pieces, f64 depth, f64 0, f64 1. The pieces begin at 144. The first four numbers of a piece are x from u³ down.
- u16 at 4 of an object: 1, but 2 in ellipses, and 1, 2, 3 for horizontal, vertical and parallel dimensions, 17 for arrows and 18 for witness lines. So it's a subtype.
- Views 1 to 8 have the matrices that the page describes. Circles and arcs that were drawn in all eight views come out right in the program's own DXF, and the same matrix also gives the ends of our 2D splines in views 2 and 7.
- A view that we made from three points (OWNVIEW) is number 9, with the name "System View". Its matrix is as the page says.
- 3D splines and polylines have view 1 and their coordinates in space. Lines, points and polygons have view 0.
- 2,19 hatching and 2,150: see below.
- Pattern: the same records with fewer settings. A placed pattern is ordinary objects in a group.

## Hatching (2,19)

The lines are stored, not only the settings. Offsets from the start of the record's data. Checked with `hat-*`: every file is 140 + 34 x count long.

| Offset | Type | Meaning |
|---|---|---|
| 64 | u16 | material, its number in the box: 1 iron, 6 brass |
| 66 | u16 | 2 in all of ours |
| 68 | u16 | number of lines |
| 76 | 4 f64 | a first line, x1 y1 x2 y2 |
| 108 | 4 f64 | a last line |
| 140 | 34 bytes each | x1, y1, x2, y2 as f64, then u16 line type: 1 solid, 2 dashed (brass alternates) |

Angle and spacing aren't in this record. With a hole, the pieces of the cut lines are stored one by one (`hat-hole`: 21 pieces where `hat-base` has 16).

**2,150** follows it: u32 number of the hatching object at 64, f64 spacing at 68, u32 count at 76, then the u32 numbers of the outline objects. Its object header is mostly rubbish (colour, line type and level differ from file to file), so don't read it. The angle isn't stored here either.

## Text, bytes 120 to 130

| Offset | Meaning |
|---|---|
| 120 | 1 in dimensions |
| 124 | 1 if filled |
| 125 | 1 if underlined |
| 127 | anchor across: 0 left, 1 middle, 2 right |
| 128 | anchor up: 0 low, 1 middle, 2 high |
| 129 | 1 |
| 130 | slant in degrees plus 31. Checked with 0 and 15 |

**x, y is always the lower left corner of the (unturned) text, whatever the anchor.** The anchor bytes only say which point was given when the note was placed. A note "CADKEY 123", 8 high, aspect 0.5, placed at 60,50 with its anchor in the middle is stored at 40,46 (`txt-cc`). In `TEXTS.PRT` the nine notes are likewise off their points by half or all of their width and height. (An earlier version of these notes had this wrong.) A dimension figure is stored the same way.

The characters are CP437/850: Ä is 8E, ß is E1, the degree sign F8, plus-minus F1 (`txt-acc`). The stored string ends with a line feed and a zero.

## Dimensions

The 35 bytes after the text: the u16 at 10 is the number of decimals (3 and 0 checked). The one at 8 is always 1.

Last block, 107 bytes in linear dimensions and 99 in the others:

| Offset | Type | Meaning |
|---|---|---|
| 5 | u8 | unit of the figure: 0 inches, 1 millimetres, 3 centimetres. Checked |
| 6 | u8 | tolerance: 0 none, 1 plus and minus, 2 limits. Checked |
| 25 | f64 | what the measured length was multiplied by, 1/25.4 for inches in a part in millimetres. Checked |
| 57, 65 | f64 | tolerance up and down, 0.01 and -0.01 |
| 89 or 91 | f64 | the value. In linear dimensions at 89, with the angle at 97. In the others at 91 |

Kind of an arrow: 0 open, 1 filled, 2 slash, 3 filled dot. Checked with the program's picture.

**Radius and diameter (4,12 and 4,13).** After the 35 bytes: u16 1, u32 0, u32 number of dimension lines (2 for a radius, 3 for a diameter), then the circle as six f64 (centre x, y, z, radius, start, sweep), then the lines of 80 bytes as in linear ones, then 99 bytes that end with the value.

**Tolerance of an angle** is set apart from that of lengths. In the last 99 bytes: 1 at 6, up and down in degrees as f64 at 57 and 65 (`ang-tol`, 0.05). The figure's text holds the degree sign and F1.

**Angular (4,14).** 539 bytes after the 35 (more with a tolerance). At 10 are five points of three f64, the first four of them the two lines that were picked. Radius, start and sweep of the measured arc are at 130. At 264 are two arcs of 88 bytes: centre x, y, radius, start, sweep, 6 bytes, then an arrow (u32 kind, x, y, angle, size, 6 bytes). The last f64 is the angle in degrees. 154 to 263 looks like memory that wasn't cleared, so a reader should skip it (one dimension seen). The figure ends with byte F8, the degree sign.

**Label (4,16).** Begins like a text. After the text: u16 1, u16 1, then two lines of 38 bytes, then an arrow of 42.

**Arrow (4,17) and witness line (4,18).** From 64: x, y of both ends, 6 bytes, u32 kind, then x, y, angle, size of the arrow and its 6 bytes. In a witness line, the fifth of those 6 bytes is 0, so the arrow isn't drawn. An arrow through several points is stored as one record for each piece.

## Not looked at

Sheets. Parts of other versions. Hatching angle (no field found; it shows only in the stored lines). DWG files were written but not opened with anything else.
