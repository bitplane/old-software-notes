# Perspektive 1.1 files

## PER (model, ASCII)
Read as a stream of blank/newline separated numbers (line breaks don't matter: a file with everything on one line loads).
3 triples: viewpoint (Standort), target (Blickpunkt), picture centre (Mittelpunkt). Then records `no x y z`, ended by `9999 0. 0. 0.`.
Then faces `object-no p1 p2 ... pn p1`, ended by `9999`. The program writes CRLF, two points to a line, `%5d %f  %f   %f`, faces as `obj  p1 ... p1`, points sorted by number (seen after merging).
A missing last 9999, a face that doesn't return to its first point, a word in the file or a decimal comma: the program hangs, then `Panic: Bus Error`.
Zoom, pan, flags and hidden mode are not stored.

## CAD ("Save Campus"), big-endian
64-byte header; long at 0x1C = bytes of records. Records of 20 bytes from 0x40: `02 01 14 09`, then x1 y1 x2 y2 as Motorola FFP floats (24-bit mantissa, sign, 7-bit exponent excess 64). Millimetres, y upwards: x ≈ screen x / 2, y ≈ 210 - screen y / 2.
Header bytes are the same in all our files apart from the length.

## AOB ("Save Arabesque"), big-endian
18-byte header: `tC`, word 0x0064, long 9, long = length of the records in words, long 0x000002D0 split as `0000 0380 02D0` (896, 720; meaning unknown).
Records of 13 words: `0001 0000 0006 0241`, x1 y1 x2 y2, the same four again, `000D`. Units: screen pixels x 22.5, y downwards.

## Exports in general
Lines only, as drawn on the screen (the 2D projection): no 3D, no faces. A shared edge is written once for each face. With Hidden on, only the visible pieces. No horizon or markers in our exports' line counts (LINE gives 1 line, SQUARE 4).
