# DESI-III drawing files: what we know

Worked out from files only, by saving drawings of known content from version 6.03, and one from 5.72. We compared the binary export (`.DIN`) with the text export (`.ASC`), with what was typed in, and with the program's own plot files (HPGL, 40 units to the mm). The program wasn't taken apart. The reader is `tools/desi_din.py`, and the drawings are in `drawings/`.

The page `formats/d/desi-iii-drawing.md` has the general layout. All of it was right for our drawings, except where the section "Differences" says otherwise. This file gives the whole layout again, with the additions.

Numbers are little-endian. Angles are radians, anticlockwise.

**Positions are millimetres on the paper, from the bottom left corner of the sheet.** They aren't drawing units. A typed position is stored as origin + typed x unit x scale. UNITS shows it: the unit is 1 cm, the scale 1/2 and the origin 50,25, and the typed point 20,10 is stored as 150,75. The program's plot of it has the line in the same place. The samples all have scale 1, unit 1 and origin 0,0, so nothing shows there.

To go back to real sizes: (stored - origin) / (unit x scale) in drawing units, or (stored - origin) / scale in millimetres.

## Checked

### File

Records of 180 bytes, or 170 in V03. Versions seen are V03, V05, V07 (saved by 5.72) and V08 (saved by 6.03). The first and last hold `DESI-III-BIN-Vnn`, and so does one in front of each drawing. Then come 12 header records and one record per object.

An export "with all symbols" puts each drawing that is used as a symbol in the file too, in front of or behind the one that uses it. A symbol's name includes its project, as in `mpt=Part`.

### Header, V05, V07 and V08

| Offset | Type | Meaning | Checked by |
|---|---|---|---|
| 10 | text | name. 16 bytes in V05 and V07. In V08 `project code=name`, up to 20 | all files |
| 34 | 2 i32 | first and last record | |
| 42 | i32 | objects, with those inside its symbols | our drawings, and 68 of the 74 samples. The other six hold symbols |
| 46, 50 | 2 f32 | origin, in mm on the paper | UNITS |
| 54, 58 | 2 f32 | scale, and the length of a unit in mm | UNITS: 0.5 and 10 |
| 62 | 2 f32 | grid, across and up | |
| 70 | 2 f32 | sheet size | |
| 78 | u32 | active layer | LAYERS |
| 82 | u32 | detectable layers | LAYERS |
| 86 | u32 | visible, but not detectable | LAYERS |
| 90 | u32 | layers with objects on them. One that is here and in neither of the two above is invisible | LAYERS, 73 of 74 samples |
| 102 | 4 f32 | box | |
| 118, 122 | 2 i32 | date and time made. The year counts from 1900, so 2026 is 126 and the date 1261224 | our drawings |
| 126 to 142 | 5 i32 | dates of the last five changes | our drawings |
| 146 to 162 | 5 i32 | times of the same | our drawings |
| 184 | i32 | seconds spent in the drawing | text form |
| 188 | i16 | 10, the number of line patterns | |
| 190 | 32 x 16 bytes | layer names | |
| 702 | 10 x 16 bytes | pattern names | |
| 862 | 10 x 80 bytes | patterns | |
| 1662 | u16, then points | handles | |
| 1728 | u16, then points | fence | |
| 2138 | text | name of the project, V08. Empty in V07 | our drawings |

### Header, V03

The header is 2,040 bytes. It differs after the scale:

| Offset | Type | Meaning |
|---|---|---|
| 10 | 16 bytes | name |
| 34, 38, 42 | 3 i32 | first, last, count |
| 54, 58 | 2 f32 | scale, unit |
| 62 | f32 | grid, one number |
| 66 | 2 f32 | sheet size |
| 74 | 8 f32, 8 f32 | handles: eight x, then eight y |
| 138 | 8 f32, 8 f32 | fence corners in the same way (guess: only seen on four symbols) |
| 204 | u32 | active layer |
| 208 | u32 | detectable layers |
| 212 | u32 | not detectable layers |
| 216 | u32 | layers with objects on them. Agrees with the objects in 17 of 17 drawings |
| 294, 298 | 2 i32 | date and time made |
| 310 | i32 | seconds spent (guess) |
| 314 | 32 x 16 bytes | layer names |
| 828 | 10 x 16 bytes | pattern names |
| 988 | 10 x 80 bytes | patterns |

The object records of V03 are laid out like the others, without the last ten bytes. The reader lists all 17 drawings of the sample, and the kinds, layers and texts look right.

### Object record

| Offset | Type | Meaning |
|---|---|---|
| 0 | i32 | 1 |
| 4, 8 | 2 i32 | record before, record after |
| 12 | u32 | layer, as a bit |
| 16 | i16 | kind |
| 18 | i16 | line width 1 to 10, which is also the colour |
| 20 | i16 | pattern 1 to 16: 7 to 16 are the ten special ones |
| 22 | i16 | colour of the text |
| 24 | i16 | size of the text, 1 to 10: 1.8 2.5 3.5 5 7 10 14 20 25 30 mm |
| 26 | i16 | place of the text, see below |
| 28 | f32 | **turn of a text** |
| 32 | i16 | **font: 0 roman, 1 oblique** |
| 34 | i16 | hatching: angle + 1000 x mode |
| 36 | i16 | width of the hatching lines, 0 or less for no hatching |
| 38 | f32 | distance of the hatching lines. **"Full", a solid fill, is stored as the width of the line less 0.05 mm**: 0.2 with 0.25 mm, 0.3 with 0.35, 0.45 with 0.5, 0.65 with 0.7 and 1.35 with 1.4. Seen with those five widths |
| 42 | | depends on the kind |
| 110 | f32 | **shift of the hatching** in a hatched shape, as a part of the distance |
| 110, 118, 126 | 3 points | P1 to P3 |
| 138 | 4 f32 | I to L. A pattern that asks for a number keeps the answer here |
| 154 | 4 f32 | box |

Other kinds of object carry old values in the fields that they don't use. Lines drawn after a hatched rectangle have its hatching settings, for example. Use the hatching of kinds 4 to 12, 23 and 25 only.

Hatching modes, in the order of the menu: 0 one direction, 1 crossed, 2 double lines, 3 double lines crossed, 4 triple, 5 triple crossed.

**Place of a text.** 1 to 9 are the corners, sides and middle of the text at its point: 3 has the point at the start of the baseline side, 5 in the middle, 9 at the far end. 11 to 19 are the same with a gap of 1 mm. The program stores 21 where 11 was chosen.

**Polygon.** P3 is the first corner. The centre is P3 - r (cos a, sin a).

**Curve.** Kind 23 holds points 1 to 8 at 42. Kind 24 goes on with up to nine: the first of them is at **106** and the rest from 42. It was so in 33 of 33 long curves.

**Hatched area.** Kind 25, then copies of the lines round it, then kind 26. The program makes the copies itself, so the lines of the outline are in the file twice. The width at 18 of the kinds 25 and 26 is not used.

### Dimension settings, the i32 at 106

Checked on our 21 dimensions, and against the text form of 415 in the samples.

| Bits | Meaning |
|---|---|
| 0 to 2 | V08: 0 none, 1 filled arrow, 2 hollow arrow, 3 open arrow, 4 point, 5 tick. V05: 0 none, 1 arrow, 2 circle, 3 tick |
| 6 to 8 | rounding. 4 is whole numbers, and 6 whole degrees |
| 16 to 18 | gap in front of the extension lines: 0 to 7 stand for 0 1 2 3 5 10 15 20 mm |
| 19, 20 | place of the text: 0 middle, 1 outside or at the end, 2 on our diameter and angle |
| 21 | 1 when the text is inside the line, 0 above it |
| 22 | size of the text: 0 is 2.5/1.8, 1 is 3.5/2.5 |
| 24, 25 | direction: 1 level, 2 upright, 3 along the points |
| 26, 27 | extension lines: 1 left, 2 right, 3 both |
| 28 to 31 | level with its sign |

Kinds in V08: 14 linear and diameter, 15 coordinate, 16 arrow and radius, 17 angle. A diameter has its two ends on the circle, and its text starts with `φ`. An angle has its corner in the reference point.

**Where the line is drawn.** For level n, the dimension line is this far from the reference point:

    gap + 10 + step x (|n| - 1)      step = 7 mm with text of 2.5/1.8, 10 mm with 3.5/2.5

Level lines go down for a negative n and up for a positive one. An upright one with level -3 went to the right. The extension lines start at the gap and end 1 mm past the dimension line. It fits all 17 linear and coordinate dimensions that we plotted. A filled arrow is 3 mm long and 1 mm wide.

**Size of a text.** The letters are strokes. The height that the size gives is measured over the outside of the strokes, and the strokes are a tenth of it wide. So the middle of a stroke runs from h/20 to 19h/20 above the baseline. Measured on seven sizes in the plot of TEXTS.

### Chains and fillets

A chain is kind 27, copies of its objects, then kind 28. The originals stay in the drawing, unless the command was one "with deletion". The text form has the copies, but leaves 27 and 28 out. A fillet has no kind of its own: the two lines are cut short, and an arc is added.

### How well it fits

`tools/check_plot.py` compares what the reader finds with the program's plot of the same drawing. Lines, rectangles, polygons, circles, arcs and the points of curves in SHAPES, CURVES, CHAIN, HATCH and WHEEL2 are within 0.03 mm. Ellipses are within 0.13 mm, as the plot draws them in short straight pieces. In UNITS, the plot is turned by 90 degrees because the sheet stands upright, and the positions fit.

The reader reads every drawing in the samples of V03 (17) and V05 (74) and our own in V07 and V08.

Not explained: of the sample `SPECIAL_LINES`, 25 dimensions have a text that isn't their length in any unit we tried.

## Guesses

- Header 2132: i32, the number of the active layer. 2 in UNITS, and 1 elsewhere.
- Header 166: i16, how many times the drawing was changed. Header 168, 172: last opened. 176, 180: last plotted.
- Dimension bit 9 is always 1 in V08, and may be the font. Bit 23 is set on the second dimension of a coordinate series.
- A layer mask of 0 may mark a deleted record. No record in any of our files or the samples has it, so this is only an idea, and an earlier version of this page was wrong to call it checked.
- The last ten bytes of the record.

## Differences from the format page

- The page treats positions as drawing units. They are millimetres on the paper, see above.
- V07 isn't on the page. It has the layout of V08 with the short name of V05.
- The page calls the box in the header unreliable. It was right in all our drawings.
- The text export of 5.72 is `DESI-III-ASC-V06`, and that of 6.03 is `DESI-III-ASC-V08`.
- Text angle and font, hatching shift and solid fill are missing there.
- Arrow types: the page has the four of the manual. V08 has six.
- The V03 header can be filled in from the table above.
- In the text form, version 6.03 writes the sector of an ellipse, kind 10, as number 11 with the name `ESEG`.
- Dates have a year since 1900, so three digits from 2000. The text form shows them as `******`.

## Found while writing files

- DESI-III 6.03 stops importing a `.din` at the second drawing in it, with "INVALID CLASS NAME !". It does so with its own files too.
- A plot only has the active layer.
