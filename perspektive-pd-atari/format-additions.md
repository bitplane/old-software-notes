# Perspektive 1.1 files

## PER (model, ASCII)
Read as a stream of blank/newline separated numbers (line breaks don't matter: a file with everything on one line loads).
3 triples: viewpoint (Standort), target (Blickpunkt), picture centre (Mittelpunkt). Then records `no x y z`, ended by `9999 0. 0. 0.`.
Then faces `object-no p1 p2 ... pn p1`, ended by `9999`. Object and point numbers are signed 16-bit: object numbers 40000 and 100000 typed in were saved as -25536 and -31072 (`OBJODD`); negative point numbers load and save (`PNONEG`). The program writes CRLF, two points to a line, `%5d %f  %f   %f`, faces as `obj  p1 ... p1`, points sorted by number (seen after merging; `PNOGAP`). Coordinates are written with 6 decimals (`FRAC`), large ones in full (`FAR`, 2000000.000000). A file with no points and no faces loads and saves (`EMPTY`: 106 bytes). Points that no face uses are saved, but not drawn (`DOTS`).

Duplicate point numbers (Zuladen without Nº-Offset) are saved as they are, and the file then does not say which of the two a face means: `JOINBAD` re-opened gives another picture than the one on screen when it was saved.

Size limit: 400 points and 300 faces work (`GRID50`); 800 points and 600 faces crashed the program to the desktop (tried twice).

## Transformations (what Transformationen does to the stored points)
Rotation about the Mittelpunkt in the order α, then β, then δ, then the shift is added (α: +X to +Y; β: +X to +Z; δ: +Y to +Z). Eight files with typed values (`TR*`) agree with this to the last decimal.

## Projection (screen and exports)
Pinhole camera at the Standort looking at the Blickpunkt, Z up; straight down, X is right and Y up. With u = right/forward and v = up/forward of a point seen from the Standort, and (um, vm) the same for the Mittelpunkt, in CAD millimetres:

    x = 160 + k (u - um)      y = 105.25 + k (v - vm)      k = 100 * sqrt(3) = 173.205

Screen pixel: (2x, 2(210 - y)). The Blickpunkt distance doesn't change the scale. All 58 wire-frame exports in `testdata/fine` match this to 0.01 mm (`tools/read.py`, `project`).
`<` multiplies k (and offsets from (160, 105.25)) by 1.2, `>` divides; one press of the left arrow added 319 mm to every x.
A missing last 9999, a face that doesn't return to its first point, a word in the file or a decimal comma: the program hangs, then `Panic: Bus Error`.
Zoom, pan, flags and hidden mode are not stored.

## CAD ("Save Campus"), big-endian
64-byte header; long at 0x1C = bytes of records. Records of 20 bytes from 0x40: `02 01 14 09`, then x1 y1 x2 y2 as Motorola FFP floats (24-bit mantissa, sign, 7-bit exponent excess 64). Millimetres, y upwards: x ≈ screen x / 2, y ≈ 210 - screen y / 2.
Header bytes are the same in all our files apart from the length (also with zoom and panning, and in the empty export, which is the 64-byte header alone). Coordinates can be negative or beyond 320 x 200: lines are not cut at the screen edge (`ZOOMOFF`, `PANLEFT`).

## AOB ("Save Arabesque"), big-endian
18-byte header: `tC`, word 0x0064, long 9, long = length of the records in words, long 0x000002D0 split as `0000 0380 02D0` (896, 720; meaning unknown).
Records of 13 words: `0001 0000 0006 0241`, x1 y1 x2 y2, the same four again, `000D`. Coordinates are **signed** 16-bit (off-screen lines go negative), y downwards: x = CAD x × 44.94, y = (210 - CAD y) × 44.94, truncated (about 22.47 per screen pixel; fitted on 6800 values, within 0.022 mm). An empty export is the 18-byte header alone.

## Exports in general
Lines only, as drawn on the screen (the 2D projection): no 3D, no faces. A shared edge is written once for each face, and a 2-point face is two lines (there and back); faces come last first, each face's edges backwards. With Hidden on, only the visible pieces, and a 2-point face is one line. A line with one end behind the viewer is left out altogether, not cut (`NEAR`, one case). With the Punkt flag on, the export still writes the lines (`PENTAP`). No horizon or markers in our exports' line counts (SEGH gives 1 line, SEG 2).
