# KCF / LIB format of Key CAD Complete 6.0 (worked out from our own saves; reader: tools/kcf.py)

Little-endian. Turbo Pascal types: strings have a length byte, numbers are 6-byte **Real48**
(exponent byte with bias 129, 39-bit mantissa, sign in the top bit). **Lengths are stored in metres**
(1 ft = 0.3048), whatever the drawing units.

## File
`0F "KeyCad Drawing" 1A`, 4 bytes `00 00 C9 00`, then records from offset 0x14: `u16 type, u16 length,
length bytes`, ended by type 1, length 0. A .LIB has the same header and records (symbol only).

| type | what |
|---|---|
| 2 (48 bytes), 3, 12 (x8, "View-1".."View-8"), 13, 14, 15 | settings; not decoded (some bytes differ between saves of the same drawing) |
| 11 | layer: pstring name (12), then 4 bytes; byte +15 looks like the colour number |
| 6 | symbol definition: 2 bytes, u8, pstring name; its elements follow |
| 17 line, 19 circle, 20 text, 23 arc, 30 path | decoded, below |
| 22 Bezier: x, y, end dx dy, control dx dy (from the start). 24 polygon: cx, cy, then vertex data. 34 coordinate, 35 angle, 38 leader | reals (tools/kcf.py shows them) |
| 25 symbol placement (52 bytes) | common start (sub 1), x, y, scale x, scale y (raw 1.0, not lengths), angle, one more real, u16 symbol number |
| 33 spline, 40 tape | layout not decoded |
| 28 dimension (also radius, diameter) | followed by LINE records for the arrowheads/centre mark |

## Element records
Common start: u16 line style (0 solid, 1 dashed), u8 thickness (0 slim, 1 thick), u8 sub-kind
(path: 4 box, 3 freehand, 2 generated curve), u16 fill/hatch, u16 layer (1-based), Real48 dash space
(0.125 ft). In dimensions the style/thickness bytes mean something else (6, 3 or 19).
- fill: 0 none, 3 = bitmap "Box"; 69 (0x45) = hatch "Grid" (hatches look like 64 + number).
- line: x, y, dx, dy
- circle: cx, cy, r, further reals (not used by a full circle)
- arc: cx, cy, r, aspect (1.0), start, end (radians, not scaled; drawn counter-clockwise from start?
  our clockwise arc from 0 deg to 90 deg is stored as 0 -> 4.712, the ccw one as 4.712 -> 0, so the
  angles seem to run clockwise)
- text: x, y, character width, height, aspect (1.0), angle, pstring
- path: x, y, u16 closed-flag (freehand had 1), u16 n, then n pairs dx, dy (each from the previous point)
- Edit > Join gives a path with sub-kind 2 and flag 1, like a generated curve.
- Hatches: 68 = "Cross", 69 = "Grid".
- diameter dimension: record 28, then start (x, y), delta (dx, dy), text height and width, u16 1; in our
  file no LINE records follow it.
- The sheet outline is saved as the first element: a path 10 x 7.5 ft with space 0.0012.

## Open
Records 22, 24, 28, 33-40 field by field; tape (type 40) does not walk cleanly: its length 54 is followed
by bytes that are not a record. KCF header records.

## Other exports (testdata/ALL.*)
DXF: AutoCAD text, metres. PLT: HPGL text (from Plot to file), 1016 units per foot-on-paper inch.
PCX: Z-Soft bitmap of the screen. SCR: the "BIN: Basic BSAVE" export takes the extension .SCR.
PIC: Lotus-style vector. WPG: WordPerfect graphics. KEYCAD.LIN / KEYCAD.PAT: plain text
(AutoCAD .lin / .pat style) with every byte +1.
