# ARCADE 1.2 file formats (worked out from our test files)

All numbers big-endian. Units: 500 per cm (0.02 mm). y grows downwards. Reader: `tools/read_arcade.py`
(run over every file in testdata; it also reads the sample layer HAUS_B1.BID).

## .BID (one layer)
| Offset | Size | Meaning |
|---|---|---|
| 0 | 4 | file length in 16-bit words |
| 4 | 2 | 12 (probably the header length in words) |
| 6 | 8 | `ACB 2.0\0` |
| 14 | 4 | varies between files, unknown |
| 18 | 6 | zero |
| 24 | | records |

Record, in words: `n` (length of the whole record), bbox x1 y1 x2 y2, type, attributes and geometry, `n` again.

Types: 1 line / polyline, 2 rectangle, 3 arc / ellipse, 4 polygon, 5 text. (10 appears in the sample HAUS_B1: probably a
group, with the objects that follow flagged by 1 in word 6.)

Types 1-4, record words: 6 = group flag? (0), 7 = fill pattern, 8 = line style (1 solid, 2 dashed), 9 = width,
10 = 0, 11 = 3, 12 = 1, 13 = 0, 14 = 0; geometry from word 15:
- 1, 4: x y pairs (a polygon repeats its first point). The line tool stores each segment as a record of its own.
- 2: x1 y1 x2 y2
- 3: cx cy rx ry start end (angles in tenths of a degree; full circle 0, 3600; 180 = left, 270 = down on screen)

Text (5): word 7,8 = x y (left end of the baseline), word 11 = height (100 = 2 mm), then more words (slant, angle,
thickness not identified), and from byte 38 of the record the string, NUL padded.

## .ZNG (drawing)
800 bytes: ten entries of 80 bytes = folder (60 bytes, NUL padded, e.g. `C:\ARCADE\T\`) + file name (20 bytes).
Entries 1-6 are layers B1-B6; the rest are presumably the symbol files. No geometry.

## Open
Header bytes 14-17; meaning of attribute words 10-14; text slant/angle/thickness words; .SMD symbol files.
