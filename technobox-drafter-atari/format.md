# Technobox Drafter `.TDR`

Worked out from drawings made with Drafter light 2.0; reader `tools/tdr.py`. Big-endian. Numbers are **Motorola Fast Floating Point**, 4 bytes: 24-bit mantissa (0.5 to 1), then 1 sign bit and 7 bits of exponent, excess 64. `a0 00 00 45` = 0.625 x 2^5 = 20; all zero = 0. Lengths are mm, origin bottom left of the sheet, y up.

## File
| at | size | what |
|--|--|--|
|0|12| `00000000 00000010 00c80000` in every file seen; meaning unknown |
|12|4| scale (1.0) |
|16|8| sheet width, height (A3 420 297, A5 210 148, ANSI A 279.4 215.9) |
|24|40| layer block, then its records. Further layer blocks follow (seen: hatching adds one) |

Layer block: `1e 02 28 00` (type 30, length 0x28), u32 bytes of records that follow, u32 (1 in the first block; layer number is likely), zeros, sheet width, height, scale as floats. An empty drawing is 64 bytes.

`HATCH.TDR` has two blocks: at 24, `1e 00 28 00` with 80 bytes, number 0, sheet size zero (4 lines, the rectangle's outline); at 144, `1e 02 28 00` with 80 bytes, number 1 (4 identical lines), followed by the hatch record and 7 hatch lines, which the 80 does not count. Which block is the contour copy is not established; so read records to the end of the file and do not rely on the count.

## Records
Head: type, `01`, length including head, attribute. Attribute = pen x 8 + line style (1 solid, 2 long dash, 3 dotted, 4 dash-dot, 5 short dash, 6 dash-two-dot). `0x19` = pen 3, solid.

| type | length | body |
|--|--|--|
|2| 20 | line: x1 y1 x2 y2. Rectangles, triangles, polygons and hatch lines are plain lines |
|3| 32 | circle or arc: centre x y, start point x y, 0, 0, sweep in degrees (360 full, positive anticlockwise, negative clockwise). An ellipse is 20 arcs |
|10| 24 | hatch: five numbers; for a 60x40 box at 20,20: -0.0, 20, 20, 80, 60 (the last four are the box around it) |
|12| varies | text: x, y, angle, height, 0, then the characters, NUL-terminated and padded to an even length |
|13| 80 for `100.0` | linear dimension: text x, y, angle, height; 6 bytes `00 5a 00 00 01 01` (arrow codes likely); six points: the two feet and ends of the extension lines, then the ends of the dimension line; then the text, NUL-terminated |

## Layers (more)
The second byte of a layer block: `02` active layer, `01` another layer (`LAYER2`: block for layer 1 with `01`, then layer 2 with `02`; saved while both were shown), `00` the hatch contour copy (layer number 0). The u32 byte count is often stale (20 in a drawing first saved after `Neu`): read to the end of the file.

## Group records
Both have type, then a second byte, length, attribute, then u32 = **bytes of the records that follow and belong to the group**, then a box x1 y1 x2 y2.

| type | second byte | length | notes |
|--|--|--|--|
|10| 01 | 24 | hatch: the u32 is the bytes of hatch lines (760 = 38 lines). (The "-0.0" of the first table is this u32 read as a float.) |
|20| 1f | 38 | symbol, defined or placed: u32 = 80 for four lines, the box, then 14 bytes that repeat the start of the box. No name in the drawing; the members are ordinary lines with absolute coordinates |

## Dimensions
x, y, angle, height, `00 5a 00 00`, two arrow bytes, floats, NUL-terminated text.

| type | length | kind | floats |
|--|--|--|--|
|13| 80 | linear | 6 points (above). Arrow bytes `01 01` with tool 10-1, `ff ff` with 10-2 (arrows from outside) |
|14| 84 | angle | 13: points of the extension lines and arc, the last is the angle (90.0) |
|17| 48 | diameter `60.0`, radius `R30.0` | 2 points: the ends of the dimension line. Arrow bytes `01 01` diameter, `01 00` radius |

Dimensions were written with pen 2 although pen 3 was set.

## Diameter with the number outside (type 16)
Tools 12-1 and 12-2: x, y, angle, height, `00 5a`, u16, two arrow bytes (`01 01` 12-1, `ff ff` 12-2), 10 floats (5 points), then the value NUL-terminated and padded to even. After `Bemaßungstext ändern` with tolerances the u16 was 3 and upper and lower tolerance followed as two NUL-terminated strings (`60.0`, `123`, empty). The leader tool (10-5) writes type 17, arrows `01 00`, 4 floats (tip, end), then the typed text.

## Text flags
The four bytes after the height are two u16: the slant of the characters in degrees (`005a` = 90 upright, `004b` = 75 italic) and style bits (1 = underline). Seen: `005a0000` plain, `005a0001` underlined, `004b0000` italic. Alignment is not stored: x, y is the start of the text already shifted.

## `.TSY` library (one symbol, `MYLIB.TSY`, 144 bytes)
`1f 40` (8000, meaning unknown), scale float, u32 element bytes (80), box (4 floats), fixpoints x1 y1 x2 y2, 8 zero bytes, name from offset 50 (NUL padded to 64), then the element records as in a drawing, with the coordinates they had when defined.

## Open
Header words at 0-11; the 14 bytes at the end of a symbol record; the `00 5a`; libraries with several symbols; polygon, ellipse etc. have no group record.
