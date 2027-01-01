# DraftChoice 2.15 drawing (.DCH)

Worked out from drawings made with typed numbers (`../testdata/fine/`); `dc_read.py` reads them. Little endian. Lengths are **metres**, angles radians.
A *real* is the Turbo Pascal 6-byte real: exponent (0 = zero, bias 129), 39-bit mantissa, sign in the top bit.

## File
| Offset | What |
|---|---|
| 0 | `12` "DRAFT CHOICE 2.15" `1A` (19 bytes) |
| 19 | `00 00` |
| 21 | u16 version, 2151 |
| 23 | records: u16 type, u16 length, body. Type 1 (length 0) ends the file |

A tape (type 40) has a length field 6 smaller than its body.
Order: 2, 3, 9, 256 layers (11), 8 named views (12), 13, 14, 15, symbol definitions (6 + their objects), objects, 1.

## Settings records
| Type | Bytes | Body |
|---|---|---|
| 2 | 48 | 8 reals: x, y of the window's lower left corner; 2151.0; screen pixels per metre; grid x, y; snap x, y |
| 3 | 2 | u16 current layer |
| 9 | 12 | 2 reals: pixels per metre that show the whole sheet |
| 11 | 17 | layer: Pascal string (12 characters), u8 visible, u8 protected, u8 colour (0-15), u8 0 |
| 12 | 33 | view: Pascal string (8), reals x, y, pixels per metre x, y |
| 13 | 150 | reals: @0 aspect, @18 grid x, y, @30 snap x, y, @42 character width, @48 line space, @86 text angle, @92 text height. The rest not worked out |
| 14 | 66 | u16s: [5] decimals (FIX), [6] unit (1 mm, 2 m, 4 inch), [15] reference mark 1-6, [27] sheet (1 A, 2 B, 4 D, 5 none) |
| 15 | 23 | one byte for each switch: [10] grid, [11] snap |

## Objects: a 14-byte head, then the data
| Offset | Head |
|---|---|
| 0 | u16 line style: 0 SOLID, 1 DASHED, HIDDEN, CENTER, PHANTOM, DOT, DASHDOT, BORDER, DIVIDE, CROSS, DBL-SLASH, SLASH, FENCE, 13 FENCE2 |
| 2 | u8 width: 0 slim, 1 thick, 2 fat, 255 none |
| 3 | u8: number of points of a polyline or spline; font of a text (0 = font 1, 1 = font 2) |
| 4 | u8 fill or hatch (one of the two): 0 none; 1-46 place in the pattern list of `DC.PAT` (2 SOLID, 16 BW50%, 22 BRICK), +128 see-through; 67-79 the 13 hatches, Horiz to Grid |
| 5 | u8, 0 (255 with width none) |
| 6 | u16 layer |
| 8 | real: dash spacing. 0.0031707 where none was typed; a typed 3 is held as 0.0029912, 8 as 0.0079865 |

Dimensions (28) and radius/diameter (42) use the first four bytes differently: u16 unit (1 mm, 4 inch, 6 feet, 9 none, in the Units window's order); u8 = decimals (low 4 bits) + kind (bits 4-5: parallel, ordinate, horizontal) + ends (bits 6-7, with the next byte: notch, delta, wire, half, slash, msg).

| Type | Object | Data (reals unless said) |
|---|---|---|
| 17 | line | x, y, dx, dy |
| 18 | arrow | tip x, y, length, width, 2 more |
| 19 | circle, ellipse | centre x, y, x radius, 0, x radius / y radius, 0 |
| 20 | text, one line | x, y of the left end (centred and right text are stored moved), character width, height, cos, sin of the angle, then at +36 a Pascal string, code page 437, at most 99 characters |
| 22 | Bezier, tangent arc | start, end - start, control - start |
| 23 | arc | centre, radius, ratio, start, end: **clockwise** from east, drawn clockwise |
| 24 | polygon | centre, radius, ratio, angle, number of sides |
| 25 | symbol in use | x, y, scale x, scale y, angle, 0; then u16 number of the symbol (from 1) and 14 bytes (the angle again, not all worked out) |
| 28, 42 | dimension; radius, diameter | x, y, dx, dy; then height, width (28) or width, height (42); then u16. The extension lines of a dimension follow as objects of their own, type 17 |
| 30 | polyline, box | x, y, u16, u16 count, then count (dx, dy) from point to point |
| 33 | spline | as 30 |
| 31 | mark | x, y |
| 34 | coordinate label | x, y, width, height, cos, sin |
| 38 | leader | tip x, y, dx, dy to the end, angle, arrow size, u16 kind |
| 40 | tape | x, y, u16, real width, u16 count, then count (dx, dy) |
| 29, 35 | picture, angle | not worked out beyond the first reals |

## Symbols
Record 6: u16 number of objects, Pascal string name. That many objects follow, with positions from the symbol's reference point. Nested symbols are written out as their parts.

## Making the drawings again
`testdata-scripts/` (d1-d5 draw, `final.py` opens and exports) runs on `../../notes/tools/studio.py`, with its folder set to `~/work/draftchoice` and its display to the one in use. Later definitions in a file replace earlier ones of the same name.
