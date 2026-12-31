# Micro CADAM 1.3C drawing files (reader: tools/read_mc.py)

`<drive>:\MCADAM\<GROUP>\` holds `MC0nnnnn.XXX`, one file for each drawing, and `<USER>00.XXX` / `<USER>11.XXX`, the user's directory. Little-endian, IEEE single floats, in the drawing's own unit.

## Directory (DEMO00.XXX, DEMO11.XXX)
32-byte header (u16 values, then "CT"), then 32-byte entries: u16, u16, name (16, space padded), extension (4), file number "010022" (6), "N1" or "P1" (2). So `SAVETEST`, `1`, `010022N1` is `MC010022.XXX`.

## Drawing
Header to 0x100: user directory name (`DEMO00`) at 0x02, drawing name at 0x18, extension at 0x28, file number, date as text `26363` (year, day of the year) and `2204`, `2205` (perhaps the time), 1.0 at 0xC2.

At 0x100: u16 S, the size of the element table in 4-byte words; u16 size of the data in words; u16 number of the next free table place; u16 number of elements made so far. The table starts at 0x108 and the data base is B = 0x100 + 4S.

### Element table: 24 bytes each
The first entry is element 1, the next 7, then 13: numbers go up by 6, the number of 4-byte words in an entry.

| offset | size | meaning |
|---|---|---|
| 0 | u16 | flags. 0x2000: shown. Bits 8 to 10: part of a dimension (1 and 6 the halves of the dimension line, 2 and 3 the extension lines, 3 also its text) |
| 2 | u16 | kind, below. In a free place, the number of the next free one |
| 4 | u8 | line style: 0 solid, 1 the light solid of dimensions, 4 dash, 5 light centre line. On a ditto: 2 hatched at 45, 3 at 135 |
| 5 | u8 | colour (3 red) |
| 8 | u16 | the view or detail it belongs to (25 in a drawing with one view) |
| 12 | u16 | order of making |
| 14 | u16 | where its record is: B + 4 × this. 0 in a free place |
| 16 | u16 | where the arrowhead or value record is, 0 if none |
| 20 | 2×u16 | previous and next element of the same kind |

### Records
u16 length in 4-byte words, u16 element number, then:

| kind | what | contents |
|---|---|---|
| 1 | point | x, y |
| 2 | line | a, b, c, t1, t2. (a,b) is a unit normal and ax+by=c; the point at t is (ac+bt, bc-at) |
| 3 | circle, arc | cx, cy, r, start and end angle in radians |
| 15 | spline, ellipse | 1, 0, number of pieces n, 1; then point, slope, two weight pairs, and for each further point: slope, point, slope, two weight pairs. The last has only slope and point. Weights are (1,0) in a spline. An ellipse is four pieces between the ends of its axes, with weights (1.1716, ∓0.6863), which is a true conic |
| 1000 | note, dimension text | height, u32, x, y, character width, angle, two spacings, u32, then text from byte 36, padded with spaces. (x,y) is the CENTRE of the first character. Special signs are bytes outside ASCII |
| 2000 | origin | x, y, cos, sin, scale |
| 2001 | ditto (placed detail) | x, y, cos, sin, scale, u16, u16 number of the detail |
| 3001 | program | version text `MICRO CADAM 1.3C EDU ( 06-01-90 )` |
| 3002 | list of views | for each: two letters, then u16 number of the view |
| 3005 | view | first and last element of each kind |
| 3006 | view matrix | 3 × 3, then the offset |
| 3007 | detail | as a view |
| 3009 | dimension value | the measured number, 0, from, to |
| 3016 | dimension | u16 count, then the numbers of its value, lines and text |
| 3100 | table for the whole drawing | not decoded |

A circle's centre, and each end of a line drawn between points, is also a point in the file.

## Pairs that show one thing
- TLINE,1 and TLINE,4: only the style byte differs (dash).
- TLINE,1 and TLINE,3: only the colour byte differs.
- TNOTE,1 and TNOTE,2: height, spacings and the position of the first character.

## Checked against the program's DXF export
Lines, circles, arcs and notes of TGRP, PLATE, TLINE, TCIRC, TARC, TNOTE and the imported OURS agree to 0.002. The spline goes through the points of the exported polyline. Points are not exported by the program.

## Not decoded
Arrowheads, plot data, hatch pattern of dittos beyond the slope, symbols, sets and attributes, electrical data.
