# MiniDraft .DBD and .BLK files
Big-endian. Reader: `tools/dbdread.py` (reads all 30 example files of the distribution and all of testdata).

## .DBD header, 64 bytes (manual, section "Save as"; checked against testdata/fine)

| offset | size | field |
|---|---|---|
| 0 | 36 | text ending CR LF: `MiniDraft v1.10 Aug 1992 J. Taylor`; older releases `MINIDRAF v0.30 Nov 1990 Jim Taylor` (also 0.40, 0.41, 1.00, 1.01, 1.10) |
| 36 | 2+2 | origin X, Y (reference marker); default 1100, 1100 |
| 40 | 2+2 | screen offset X, Y; default 1000, 1000 |
| 44 | 1 | printer: 39 = 24 pin, 5 = 9 pin |
| 45 | 1 | 2 in every file, whatever the print ratio (the manual calls it print ratio) |
| 46 | 2 | columns (graphics lines) per page; a printout has this many, or one fewer |
| 48 | 2 | dots per graphics line |
| 50 | 2 | 1 landscape, 0 portrait |
| 52 | 2 | grid size in pixels (10) |
| 54 | 2+2 | sheet width, height in mm (80 column: 202 or 203 x 279; A3 297 x 420; A4 210 x 297) |
| 58 | 2 | printer pins per screen pixel: 24 pin 1:3 = 1, 1:2 = 2; 9 pin with 1:1 chosen = 1 |
| 60 | 1 | drawing size code: 8 = "80", 4 = A3, 5 = A4 |
| 61 | 3 | 01 01 01 in every file (one page printed; the unregistered version allows no more) |

The printer fields are written when something is printed; Cancel in the Hardcopy box drops them. Older files fill unused bytes with '.'. A .BLK has no header, only records. Coordinates are relative to the block's reference point: for a block made by marking, the screen point where the Mark drag began (top left, so y is usually negative); for a library symbol its lower left corner.

## Records
First byte 1 = guide, second byte type. Coordinates are signed words, y up. Angles are tenths of a degree, anticlockwise from east.

| type | object | after the type word |
|---|---|---|
| 0 | line | x1 y1 x2 y2, line attr(6) |
| 1 | circle | x y r, fill attr(6) |
| 2 | arc | x y r start end, line attr(6) |
| 3 | system text | x y, attr(6), length byte, text, pad to even |
| 4 | box | x y (lower left) width height, fill attr(6) |
| 5 | polygon | fill attr(5), count byte, count points |
| 6 | ellipse | x y rx ry, fill attr(6) |
| 7 | elliptical arc | x y rx ry start end, line attr(6) |
| 8 | polyline | line attr(6), count word, count points |
| 9 | vector text | x y angle size%, attr(6), length byte, text, pad to even |

The attributes are the GEM VDI's numbers.

- line attr (6 bytes): width, colour (1 black, 0 white), line type (1 solid, 2 long dash, 3 dot, 4 dash-dot, 5 dash, 6 dash-dot-dot), start end style, end end style (0 square, 1 arrow, 2 round), write mode (1 Rep, 2 transparent, 3 Xor, 4 reverse transparent).
- fill attr (6 bytes): interior (0 empty, 1 solid colour, 2 pattern, 3 hatch), colour, style index (pattern 8 = solid black, 9 = bricks; the white "WH" square is interior 3, colour 0, style 12), perimeter (1 on), write mode, 0. A polygon has the first 5 of these.
- system text attr (6 bytes): angle word (tenths of a degree: 0, 900, 1800, 2700), height in pixels (4, 6, 13, 26; doubled by Scale 2:1), style bits (01 bold, 02 light, 04 slanted, 08 underlined, 10 outlined, 40 and 80 the two mirror buttons, which do not change system text on screen), colour (1 black, 0 white), write mode.
- vector text attr (6 bytes): style (20 always set; 01 bold, 40 mirrored left to right, 80 mirrored top to bottom), fill interior, colour, style index, font (1 filled, 3 line), write mode. No perimeter flag.
- The Guide button sets the guide byte on lines, arcs, circles, boxes, ellipses, elliptical arcs, polygons and polylines, not on either kind of text.
- Library symbols and regular shapes are saved as ordinary records, not as references. A regular polyline repeats its first point at the end.
- Records are in drawing order; an undone object is not in the file, and a drawing whose only object was undone is the bare 64 byte header. A full circle drawn as an arc keeps its end angle 3600.
- Circle radius up to 2000 and coordinates above 30000 are stored as typed.
- System text holds up to 59 characters. The text bytes are padded with one byte to an even length.
