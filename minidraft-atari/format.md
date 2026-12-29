# MiniDraft .DBD and .BLK files
Big-endian. Reader: `tools/dbdread.py` (reads all 30 example files of the distribution and all of testdata).

## .DBD header, 64 bytes (manual, section "Save as", checked)
- 36: text ending CR LF: `MiniDraft v1.10 Aug 1992 J. Taylor`; older releases `MINIDRAF v0.30 Nov 1990 Jim Taylor` (also 0.40, 0.41, 1.00, 1.01, 1.10)
- words: origin X, Y (reference marker); screen offset X, Y
- byte printer (5 = 9 pin, 39 = 24 pin), byte print ratio
- words: columns/page, dots per graphics line, unused, grid size, width mm, height mm, unused
- bytes: drawing size code, land (1) or portrait (0), X pages, Y pages
Older files fill unused bytes with '.'. A .BLK has no header, only records, with coordinates relative to the block's reference point (may be negative).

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

- line attr: width, colour (1 black), line style (1 solid, 2 long dash), start end style, end end style (0 square, 1 arrow), write mode (1 = Rep).
- fill attr: fill type, colour, pattern index (9 bricks, 8 solid with type 2), perimeter (1 on), write mode, 0.
- system text attr: seen `00 00 04 00 01 01` at the smallest height (4).
- vector text attr: seen `20 02 01 08 01 01` (filled font) and `20 02 01 08 03 01` (line font).
- Library symbols and regular shapes are saved as ordinary records, not as references.
