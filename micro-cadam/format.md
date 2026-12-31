# Micro CADAM 1.3C drawing files (reader: tools/read_mc.py)

`<drive>:\MCADAM\<GROUP>\` holds `MC0nnnnn.XXX`, one file for each drawing, and `<USER>00.XXX` / `<USER>11.XXX`, the user's directory. Little-endian, IEEE single floats, in the drawing's own unit.

## Directory (DEMO00.XXX, DEMO11.XXX)
32-byte header (u16 values, then "CT"), then 32-byte entries: u16, u16, name (16, space padded), extension (4), file number "010022" (6), "N1" or "P1" (2). So `SAVETEST`, `1`, `010022N1` is `MC010022.XXX`.

## Drawing
Header to 0x100: user directory name (`DEMO00`) at 0x02, drawing name at 0x18, extension at 0x28, file number, date as text `26363` (year, day of the year) and `2204`, `2205` (perhaps the time), the drawing's text from `/TEXT/` at 0x3C (60 characters). The two letters after the file number are `N1`, or `P1` if the drawing has plot data.

Plot data: u16 at 0xAA is 1 if there is any. Then floats: 0xAE angle in radians, 0xB2 and 0xB6 x and y of the lower RIGHT corner, 0xBA plot scale, 0xC2 note scale, 0xC6 height, 0xCA width. At 0xF0 the same frame as x max, y max, x min, y min. Without plot data all are 0, but the note scale is 1.

At 0x100: u16 S, the size of the element table in 4-byte words; u16 size of the data in words; u16 number of the next free table place; u16 number of elements made so far. The table starts at 0x108 and the data base is B = 0x100 + 4S.

### Element table: 24 bytes each
The first entry is element 1, the next 7, then 13: numbers go up by 6, the number of 4-byte words in an entry.

| offset | size | meaning |
|---|---|---|
| 0 | u16 | flags. 0x8000: shown. 0x2000: in the window when it was filed. Bits 8 to 11: which sort, see the kinds below. On lines, arcs and texts: part of a dimension (1 and 6 the halves of the dimension line, 2 and 3 the extension lines, 3 also its text) |
| 2 | u16 | kind, below. In a free place, the number of the next free one |
| 4 | u8 | line style: 0 solid (medium), 1 solid light (also dimensions and arrows), 2 solid heavy, 3 dash, 4 dash heavy, 5 centre line, 6 phantom, 7 NC, 8 break line. On a ditto or symbol: 1 filled, 2 hatched at 45, 3 at 135 |
| 5 | u8 | colour, as typed (1 green, 2 cyan, 3 red). 127 on a hidden part of a dimension |
| 6 | u8 | what stands at the END (t2, or the end angle) of a line or arc: 0 nothing, 1 arrowhead, 3 dot, 5 a gap of 0.1 (extension lines), 9 arrow of 45 degrees, 11 of 60 degrees, 13 slash with the line going on, 14 dot with the line going on |
| 7 | u8 | the same for the START |
| 8 | u16 | the view or detail it belongs to (25 in a drawing with one view) |
| 12 | u16 | order of making |
| 14 | u16 | where its record is: B + 4 × this. 0 in a free place |
| 16 | u16 | where the small record is that names the dimension, symbol or set it is part of, 0 if none: u16 length 2, u16 element, u16 1, u16 number of the kind 3016, 3015, 3018 or 3012 element |
| 18 | u16 | where its attribute record is, 0 if none |
| 20 | 2×u16 | previous and next element of the same kind |

### Records
u16 length in 4-byte words, u16 element number, then:

| kind | what | contents |
|---|---|---|
| 1 | point | x, y |
| 2 | line | a, b, c, t1, t2. (a,b) is a unit normal and ax+by=c; the point at t is (ac+bt, bc-at) |
| 3 | circle, arc | cx, cy, r, start and end angle in radians |
| 15 | spline, ellipse, conic, linear spline | the sort is in bits 8 to 11 of the flags: 0 spline, 1 ellipse, 3 linear spline (1, 0, n, 1, then only the points), 4 conic. The others: 1, 0, number of pieces n, 1; then point, slope, two weight pairs, and for each further point: slope, point, slope, two weight pairs. The last has only slope and point. Weights are (1,0) in a spline. An ellipse is four pieces between the ends of its axes, with weights (1.1716, ∓0.6863), which is a true conic |
| 1000 | note, dimension text | height; i16 angle in tenths of a degree; u16 how; x, y; character width; i16 slant in tenths of a degree, u16; gap between characters; gap between lines; u32; then text from byte 36, padded with spaces. See below |
| 21 | multiline | number of points, then x, y of each |
| 2000 | origin | x, y, cos, sin, scale |
| 2002 | symbol | the sort is in bits 8 to 11 of the flags, see below |
| 2004 | point grid | u32, u32, origin x, y, 0, 0, spacing x, y, zeros |
| 2001 | ditto (placed detail) | x, y, cos, sin, scale, u16, u16 number of the detail |
| 3001 | program | four u32, then a float: units to the inch (1, 25.4, 2.54, 0.0254, 1/12). This is the only place that has the unit. Then version text `MICRO CADAM 1.3C EDU ( 06-01-90 )` |
| 3002 | list of views | for each: two letters, then u16 number of the view |
| 3005 | view | first and last element of each kind |
| 3006 | view matrix | 3 × 3, then the offset |
| 3007 | detail | as a view |
| 3008 | attribute | u16 number, u16, text |
| 3009 | dimension value, name of a set | the measured number (negative: marked out of scale), 0, from, to. In a set: its name, 20 characters |
| 3012 | set | u16 count, then the element with its name, then its elements |
| 3016 | dimension | u16 count, then the numbers of its value, lines and text. Bits 8 to 11 of the flags: 1 horizontal, 2 vertical, 3 aligned, 5 radius, 6 diameter, 7 angle, 8 along a curve |
| 3015 | ISO dimension | the same |
| 3018 | arrow, balloon, delta | u16 count, then the numbers of its line or circle and text. Bits 8 to 11 of the flags: 1 arrow, 2 balloon, 3 delta |
| 3099 | symbol out of a table | as a detail: the elements of the symbol belong to it |
| 3100 | table for the whole drawing | not decoded |

### Text: where x, y is
High nibble of the low byte of "how": 0 left edge, 1 centre of the first character, 2 centre of the whole text. Low nibble: 0 the text stands a quarter of its height above y, 2 or 3 y is halfway up. Bits 8 to 10 of "how": 1 `/CTR/`, 2 `/RH/`, 3 `/FILL/`; bit 11 `/NO-SCL/`. These did not move a text of one line.

`!` is drawn as a degree sign. In a dimension 0xFF stands before and after the measured figure, `$` starts a second line (limits, second unit), and `[0.05$0.02]` is a tolerance at half the height. A second line is 1.5 heights lower.

### Symbols (2002), by bits 8 to 11 of the flags
| sort | what | contents |
|---|---|---|
| 0 | placed from a symbol table | x, y, cos, sin, scale, u16 1 if flipped in X, u16 which 3099 |
| 2 | delta | x, y, cos, sin, size |
| 3 | rivet | x, y, cos, sin, 8, 0 |
| 4 | triangle | x, y of the corner, cos, sin of the base, width, 0 |
| 5 | dot | as a circle |
| 6 | rectangle | 4, then five corners |
| 7 | section arrow | as a line |

A circle's centre, and each end of a line drawn between points, is also a point in the file.

## Pairs that show one thing
- TLINE,1 and TLINE,4: only the style byte differs (dash).
- TLINE,1 and TLINE,3: only the colour byte differs.
- TNOTE,1 and TNOTE,2: height, spacings and the position of the first character.

## Checked against the program's DXF export
All 169 drawings in `testdata/fine/` (`tools/cmpdxf.py`). Lines, circles, arcs, texts, placed details and the points of curves agree to 0.002. What differs is the export's doing: a break line is a polyline there, filled rectangles are solids, the line after an arrow with text is shorter, the text of a balloon is off by half its length less half a character (the screen agrees with this file), and the letter in a delta is missing.

## Not decoded
The table 3100, the first words of 3001, most of the point grid, the hatch pattern beyond its slope, which symbol of the table a 3099 came from, electrical data. First-angle projection leaves no trace in the file.
