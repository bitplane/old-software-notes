# TurboDraw .DRW (from our own drawings, EGA; reader: tools/drw.py)

Little-endian. A 16-byte header, then 16-byte records to the end of the file. `Write from sel` files are the same.
The manual refers to an Appendix B for the format; the supplied TBDRAW.DOC does not contain it.

## Header (eight u16)
| word | meaning |
|---|---|
| 0 | 0 |
| 1 | 0x000E in every file (unknown) |
| 2 | sheet code, as `PSIZE=` in READ.ME: 0 A, 1 B, 2 C, 3 D, 4 E, 5 W, 6 A', 7 B' ... (seen: 0, 1, 4, 6) |
| 3, 4 | 356, 457 in every file (unknown) |
| 5, 6 | 9, 7 (5, 4 on E): probably the screen pixels of a 1/8" step |
| 7 | 799 (A), 1049 (B, A'), 3199 (E): unknown |

## Records
`u16 link, u8 type, u8 style, 12 bytes data`. `link` is a memory segment (counts up by 1 per record, 0 in the
last): a leftover of the list in memory, no meaning on disk.

Style byte: bit 7 = first element of an object (a rectangle is 4 lines: 0x80, 0, 0, 0); bit 6 = a continuation
record follows; bits 3-5 = colour (0 white, 1 blue, 2 green, 3 cyan, 4 red, 5 magenta, 6 amber, 7 seen via the
colour toggle below); bits 0-2 = line type / font: 0 single/regular, 1 double/small, 2 triple/large, 3 dotted,
4 dashed.

| type | element | data (u16 x, y pairs) |
|---|---|---|
| 0 | continuation of the record before | 12 more bytes |
| 1 | line | x1 y1 x2 y2 |
| 2 | ellipse / circle | two corners of its bounding box |
| 4 | cubic Bezier | 4 points (8 words): spans two records |
| 5 | object name (Edit > edIt obj name) | 12 bytes of text |
| 6 | filled dot | centre |
| 7 | open circle (line end) | point |
| 8 | seen in library parts and DEMO.DRW; looks like the filled arrow head of the transistor (not checked) | 2 points |
| 10 | text | x y, then 8 characters; continuations hold 12 each; `\r` = new line, NUL ends |
| 13 | quarter (or half) ellipse, clockwise | start, end |

Unused data words hold **leftover memory** (e.g. 0xFEBD, or parts of earlier text): ignore them.

## Coordinates
1/400 inch, x to the right and y **down** from the top left of the printable area (A: 10.5" x 8"). On screen
(EGA, view 1:1): x = (px - 64) * 5.565, y = (py - 1) * 7.143. The status line shows X = x/400 and Y = 8 - y/400
on A. On E size the same screen points store twice the numbers.

## Compound drawings
Arrow = line + 2 short lines. Rounded rectangle = lines + Beziers. Circle from Draw = ellipse + 2 lines (the `+`).
Dimension = lines + a text record with the measured value: there is no dimension entity. Fill patterns leave
nothing in this copy.

## Other files
`.LBR` symbol libraries (manual: a small byte-code program), not decoded. `.PCX` 768x448 1 bit, `.TIF` 1664x1272 1 bit.
