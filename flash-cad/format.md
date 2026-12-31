# FLASH! CAD .DGB drawing files

Written by release 1.89. Little-endian. Worked out from our own files; `tools/readdgb.py` reads all of them to the last byte and draws what the
program shows.

Offset 0: `04 00 01 00 01 00 4E 00`, then 78 bytes that look scrambled and change with every save (not decoded). From offset 86 the whole file is a
list of records, each a `u16` length and that many bytes:

| Record | Length | Content |
|---|---|---|
| 0 | 0 | empty |
| 1, 2 | 2 | 9 or 10 (one more when there is text), 1 |
| 3 | any | description typed at the save |
| 4, 5 | 2, any | 1, operator name |
| 6 | 12 | date and time: year, month, day, hour, minute, second as `u16` |
| 7, 8 | | name, date and time again |
| 9 | 18 | `I ` for inches, `u16` 7, resolution as text (` .62500000E-01`) |
| 10 | 2 | number of fonts, then one record with each font's name (`FONT27`) |
| next | 8 | `u16` 3, 1, number of placed groups, number of definition records |
| next | 40 | `int16` xmin, ymin, xmax, ymax, x, y; two numbers as text |
| next | 24 or 36 | one per placed group |
| rest | 8 | the definition records |

Coordinates are whole steps of the resolution, y upwards.

## Placed groups

| Offset | Type | Meaning |
|---|---|---|
| 0 | u16 | font number * 256 for text, else 0 |
| 2 | u16 | the definition record it starts at, counted from 0. A copy points at the same one as the original |
| 4 | u16 | 0 in the short form; in the long form 1, 3, 5 and so on, one number for each kind of block, the same for all its copies and for all parts of a dimension |
| 8 | 4 int16 | xmin, ymin, xmax, ymax in the drawing |
| 16 | 2 int16 | position |
| 20 | u32 | rotation: 0x20000000 is none, 0x80000000 more is a full turn (seen: none and 180 degrees) |
| 24 | 12 bytes | only in the long form. A 3D block has `80 05`, then `int16` base and height in steps (500 = 31.25 inches). A view point has `80 01`, then its height and its vertical rotation in degrees. The parts of a dimension have `23 51` and spaces |

## Definitions

**Lines.** The first record is `u16` 0, level - 1, e1, e2 and the second e3, e4, e5, e6. Each line is one more record: `int16` x1, y1, x2, y2,
relative to the group's position. The lines are sorted by colour: en is where colour n (green, red, yellow, blue, cyan, magenta) stops, counted in
records from the start of the definition, so the first line is record 2. Circles, curves and dashes are plain short lines.

**Text.** First record: `u16` font number * 256, `u8` level - 1, `u8` 0x40, `u16` width, `u16` height. Second: `u16` 0, `u16` 0x4000 when the position is the
lower left corner or 0x2000 when it is the middle, `u8` not decoded, `u8` number of characters, `u16` number of records in this definition. From
the third on: `u16` half the width (letter spacing), `u16` 0, and the characters, padded with spaces to 8 bytes.

A dimension is three line groups, one text and four texts of one character, 0x1C and 0x1D, for the marks at the ends.

## DXF export

BLOCK (LINE, colour 62), TEXT and INSERT, in inches, measured from the drawing's centre.

Open: the 78 bytes, the colour of text, slopes and profiles in 3D, scaled drawings, other units.
