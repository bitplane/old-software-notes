# Campus CAD 1.2a files (.CAD, .PLT, .PLO, .SYM)

Framing as Campus Draft (`programs/campus-draft-atari/new/notes/format.md`), checked here on the drawings in `../testdata/fine/`; `tools/read_cad.py` reads all their .CAD, .PLT and .SYM files. Big-endian. Reals are Motorola fast floating point, 4 bytes: 24-bit mantissa, sign bit, 7-bit exponent biased by 64. Millimetres, y up, angles in degrees counterclockwise. Text is in the Atari ST character set.

## .CAD

**File header, 24 bytes**

| Offset | Size | What |
|---|---|---|
| 0 | 8 | `00 00 00 00 00 00 00 10` in all files |
| 8 | 2 | 120 (`0078`). Campus Draft writes 101 |
| 10 | 2 | 0 |
| 12 | 4 | real: sheet scale (1, 0.1 for 1:10, 2 for 2:1) |
| 16 | 4 | real: sheet width in mm (210 for A5 landscape) |
| 20 | 4 | real: sheet height |

Coordinates are millimetres **on paper**: at 1:10 a line typed (20,30)-(100,30) is stored (2,3)-(10,3), at 2:1 as (40,60)-(200,60). The unit chosen for typing (Centimetro) changes nothing in the file.

**Then one block per layer**: a 40-byte header and its records.

| Offset | Size | What |
|---|---|---|
| 0 | 1 | 30 |
| 1 | 1 | 0 hidden, 1 visible, 2 active |
| 2 | 1 | 40 (header length) |
| 3 | 1 | 0, 1 or 2; meaning not known |
| 4 | 4 | u32: bytes of records that follow |
| 8 | 4 | u32: layer number |
| 12 | 28 | not understood; zeros and what looks like left-over copies of the file header's values |

A deleted layer leaves neither header nor records (LAYDEL); a new, still empty layer has a header with 0 bytes. Blocks are not in order of layer number. A saved drawing always has at least one element: the program saves nothing when the drawing is empty.

**Records** start with: type, sub, length of this record (even), attribute = pen * 8 + line style. Styles: 1 solid (Ocup), 2 long dashes (M_larg), 3 dotted (Punto), 4 dash-dot (M_P), 5 short dashes (M_cort), 6 dash-dot-dot (S_2_P). Pens 1-8. Sub is 1 everywhere except fixed symbols (2).

| Type | Length | After the 4-byte start |
|---|---|---|
| 2 line | 20 | x1, y1, x2, y2 |
| 3 arc, circle | 32 | +4 centre x y, +12 start point x y, +20 two zero words, +28 sweep (positive counterclockwise; circle = 360) |
| 10 hatch | 24 | attribute 0. +4 u32: bytes of stroke records that follow (ordinary type 2), +8 box x1 y1 x2 y2 |
| 12 text | even | +4 x y, +12 angle, +16 height, +20 u16 slant (90 upright, 75 Cursiva), +22 u16 underline 0/1, +24 NUL-terminated string |
| 13 dimension along a line | even | see below, 6 points |
| 14 angle dimension | 84 | 6 points, then one real: the angle |
| 15 second angle form | 52 | 2 points, then the angle |
| 16 inner/outer circle dimension | 72 | 5 points |
| 17 two-point dimension (points, diameter, radius, arrow) | even | 2 points |
| 20 symbol | 38 | +4 u32: bytes of member records that follow, +8 box x1 y1 x2 y2, +24 NUL-terminated name; the rest is left-over bytes |

**Dimension records (13-17)**: +4 text x y, +12 text angle, +16 text height (3.5), +20 u16 slant (90), +22 u16 number of tolerance strings (0 or 2), +24 u8 first end, +25 u8 second end (0 nothing, 1 arrow, 2 dot, 3 tick, 255 in the variants drawn with arrows from outside), +26 the points (x y reals), then the figure as a NUL-terminated string. With tolerances two more strings follow (upper, lower), each starting on an even offset. Padding bytes are left-overs. The figure is stored as text: it is not recomputed, and may be anything (`ABC`). Byte 1f in it is the diameter sign.

For type 13 along (20,30)-(100,30) the six points are: first extension line (20,30)-(20,18.256), second (100,30)-(100,18.256), dimension line (20,20.256)-(100,20.256).

The arrow with a note (type 17) runs from the first point towards the second clicked, with a length that follows the text (17.5 mm for `NOTE`).

**Order.** Records are appended. A record changed by a Modi or move tool is written again at the end of its layer. An erased record is gone, and UNDO brings it back. Mirroring and copying add ordinary records.

**Symbols in a drawing** are a type 20 header and then its members as ordinary records with their placed coordinates: there is no reference to the library, and no stored angle or factor. A scaled or turned copy is just other coordinates. A symbol framed inside a new fixed symbol is not nested in it (SYMNEST). The attribute byte of a symbol header is 0 or that of the drawing; it does not affect the members.

**Hatching** keeps the copied contour as **layer 0, hidden**, ahead of the other layers; the hatch header and its strokes go into the active layer.

Other things: rectangle, triangle, polyline, parallel, perpendicular, tangent and chamfer are plain lines; a fillet is an arc plus shortened lines; justification is not stored (centred and right-justified text has a shifted start point); a height never chosen is stored as 2.0 although the menu shows 2.5; points clicked with the mouse are not rounded.

## .SYM (symbol library)

No file header: one entry per symbol, one after another.

| Offset | Size | What |
|---|---|---|
| 0 | 1 | 1 normal (scalable), 2 fixed |
| 1 | 1 | 64 (header length) |
| 2 | 4 | real 1.0 (probably a scale) |
| 6 | 4 | u32: bytes of member records that follow |
| 10 | 16 | box x1 y1 x2 y2 of the frame drawn at definition |
| 26 | 16 | the two reference points x y x y |
| 42 | 8 | zeros |
| 50 | 14 | name, NUL-padded |
| 64 | | member records, as in a drawing |

An empty library is an empty or near-empty file.

## .PLT and .PLO

`.PLT` (Ficha > Plotdatei): the 24-byte header with word 99 at offset 8, then the records of the visible layers without layer headers, **symbol headers or hatch headers**: symbol members and hatch strokes stay as ordinary records. Apart from that the records match the .CAD (checked on all the pairs in `../testdata/fine/`). `.PLO` is plain HP-GL written from a .PLT by the `HPGL Spooler` desk accessory (40 units per mm).

## Not understood

Layer header byte 3 and bytes 12-39; left-over bytes in symbol headers and dimension padding.
