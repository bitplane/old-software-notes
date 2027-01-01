# FLASH! CAD .DGB drawing files

Seen on files made with 1.89 (`testdata/fine/`). Reader: `tools/readdgb.py` (`--svg DIR` for a sketch). All numbers are
little-endian. Checked by script against the program's DXF export of the same drawing: every line of all 104 drawings
is at the same place; dimension arrow heads are the one difference (below).

## Layout

| offset | content |
|---|---|
| 0 | `04 00 01 00 01 00 4E 00` |
| 8 | 78 bytes that look scrambled and differ between saves (not decoded) |
| 86 to end | records, each `u16 length` + that many bytes (lengths seen: 0, 2, 5, 6, 8, 12, 18, 24, 36, 40, and text) |

Records, by number from offset 86 (offsets are for an empty description and no fonts, as in `LINEBASE.DGB` with its
4-byte description taken into account):

| record | offset in LINEBASE | content |
|---|---|---|
| 0 | 86 | empty |
| 1 | 88 | u16, 9 in drawings without text, 10 with (not explained) |
| 2 | 92 | u16 1 |
| 3 | 96 | description typed at save (`test` here) |
| 4 | 102 | u16 1 |
| 5 | 106 | operator name (`ARCHI` is the program's default) |
| 6 | 113 | date and time, six u16: year, month, day, hour, minute, second |
| 7, 8 | 127, 134 | name and date again |
| 9 | 148 | 18 bytes: unit `I `, u16 7, resolution as text ` .62500000E-01` |
| 10 | 168 | u16 number of fonts used |
| 11.. | | one record per font: `FONT27` |
| P | 172 | header, 4 u16: 3, 1, number of groups, number of definition records |
| P+1 | 182 | 40 bytes: extents `i16 xmin, ymin, xmax, ymax`, `i16 x, y` (where the middle of the drawing is on the board), two numbers as text (0 in all files) |
| P+2.. | 224 | one record per placed group (24 bytes, or 36 with 3D settings) |
| then | 250 | the definition records: lines or text |

**Units.** A coordinate unit is the resolution, 1/16 inch, whatever unit the program was set to: a line typed as `100`
in `MILLI` is 63 units long, `10` in `FEETD` is 1920. The unit field still reads `I`, so the display unit is not in it.
The DXF export is written in the unit set at the time (mm, decimal feet).

## Placed group

| offset | content |
|---|---|
| 0 | u16, 0 for lines, font number x 256 for text |
| 2 | u16 index of its first definition record |
| 4 | two u16, 0 |
| 8 | i16 box `x0, y0, x1, y1` |
| 16 | i16 position `x, y`, from the middle of the drawing |
| 20 | u16 sine, u16 cosine of its angle: 15-bit signed, 8192 = 1.0. Bit 15 of the sine: mirrored left to right before turning |
| 24 | only in 36-byte records: u16 tag, i16 base, i16 height, 6 zero bytes |

Tag high byte 1: a view point (base = eye height, second number = vertical rotation in degrees). High byte 5: a 3D
block (base, height of extrusion; tag bit 0 = top face `XY@Z`, bit 1 = bottom face `XY`, bit 3 = see-through `TRANS`).
Heights are in units (1/16 inch). Each copy made with COPY SNG/RADIAL/LINEAR gets its own placed record; the lines can
be shared between them or repeated. An erased group leaves no trace (`TRIERASE` is as long as `TRIBASE0`).

Because positions count from the middle of the drawing, moving everything only changes the `x, y` of record P+1
(`TRIMOVE1` against `TRIBASE0`: +160, +80 for a move of 10, 5 inches). Text justification shows the same way
(`TEXTBASE`, `TEXTCENT`, `TEXTRGHT`).

## Definition of lines

| record | content |
|---|---|
| first | `u16 0, u16 level-1, u16 e1, u16 e2` |
| second | `u16 e3, e4, e5, e6` |
| then | one 8-byte record per line: `i16 x1, y1, x2, y2`, relative to the group's position |

Lines are stored in colour order (1 green, 2 red, 3 gold, 4 blue, 5 darkcyan, 6 magenta). `en` is the record number,
counting the first record as 0, where colour n ends; lines begin at 2. Circles, arcs, ellipses, curves, dashes and hatch
are all stored as these straight pieces. Nothing says what they once were.

## Definition of text

| record | content |
|---|---|
| first | `u16 font<<8, u16 level-1 (low byte), u16 width, u16 height` (units) |
| second | `u16 ?, u16 alignment (0x4000 left and right, 0x2000 centred), u16 info, u16 n`. info: high byte = number of characters, bits 5 to 7 = colour (`21` green, `41` red: `TEXTREDD` against `TEXTBASE`) |
| n-2 more | raw bytes; the characters start 4 bytes in, code page 437 |

The whole definition is n records. Character codes that are the program's own: 0x7F degree, 0x19 plus-minus, 0x1A the
vertical bar sign (`TEXTSYMB`). Dimensions are lines plus text groups; their arrow heads, slashes and dots are
characters 0x1A to 0x1F of the font, where the DXF export writes blocks `DL..` made of lines. That is why a reader sees
fewer lines than the DXF has, and extra one-character texts.

## Still open

The 78 scrambled bytes; record 1; the first u16 of the text's second record; the two text numbers in record P+1.
Text colour was tried only with green and red.
