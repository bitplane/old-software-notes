# FloorPlan Plus 2.0 `.FP2`

Reader: `tools/fp2read.py`. Check of the reader against typed numbers: `tools/check.py ../testdata/fine` (90 files,
98 checks, none differ). Evidence: the pairs in `../testdata/fine/`. Little-endian; f32 = IEEE float; lengths in
**inches** (also in metric mode), y up; angles in radians, anticlockwise.

## File
`FloorPlan Plus/3D Drawing File` NUL, then settings and default style tables, then objects, then `ff`.

| Offset | What |
|---|---|
| 0x6f85 | current style settings (colour, fill... as left in the style bar) |
| 0x7787 | f32 grid size (12 = 1'; `grid-2ft` has 24) |
| 0x778b | f32 maximum drawing size (3900 = 325') |
| 0x7b6f | first object record (same in every drawing of ours and in the maker's SAMPLE1.FP2; other default styles untried) |

Not saved: view scale, current building level (`two-levels` and `two-levels-saved-on-2` are identical), hidden layers
(`layer-text-off` differs from `layers-all-on` only in a leftover byte). Deleted objects are removed.

Objects are one list per building level: records of level 1, `00`, records of level 2, `00`, ... (19 zeros), `ff`.
Record order is drawing order (Send to back moves the record first). Numbers count 1, 2, 3... within a level.

## Shape (used alone as type 0b, and inside other records)
| Offset | Size | |
|---|---|---|
| 0 | 1 | type |
| 1 | 4 | u32 object number (0 for parts of a symbol, door or window) |
| 5 | 1 | colour index 0..15 (order of the Color list: 0 black, 9 bright blue, 12 red) |
| 6 | 1 | fill: 0 horizontal, 1 vertical, 2 and 3 diagonals, 4 grid, 5 crosshatch, 6 hollow, 7..10 dots to dark, 11 solid |
| 7 | 1 | line style 0..5 (order of the Line list: 0 solid) |
| 8 | 1 | 1 = closed |
| 9 | 2 | u16 point count n |
| 11 | 8 | leftover memory; differs between two saves of the same thing |
| 19 | 8n | f32 x, y |

Line, rectangle (4 points, from the first corner clicked: up, across, down), polygon (from the clicked radius point),
circle and ellipse (32 points), arc (first point twice; the shorter arc whichever end is clicked first), freehand, filled shape.

## Other records
| Type | Length | Contents (offsets from the type byte) |
|---|---|---|
| 01 wall | 213 | u32 number; 5 colour; 6 line; 8 fill; 9 f32 thickness; 14 f32 height; 0x16 style name; 0x40 part no.; 0x6a category; 0x9c the two ends; 0xac face 1 (same as ends); 0xbc face 2 (far end first); 0xcc f32 length |
| 02 door, 03 window | 623 + parts | u32 number; 5 f32 distance from the wall's first end to the opening; 9 u32 wall number; 56 colour, 58 line, 59 fill (ff = default); 60 f32 width; 64 f32 height; 68 f32 sill; 79 name; 121 part no.; 290 u16 part count; 623 parts (shapes). Follows its wall, which stays one record |
| 04 floor | 139 + shape | 1 colour; 4 fill; 0x0d style name; at 139 a shape with type byte 04 |
| 05 symbol | 338 + parts | u32 number; 5 u16 part count; 7 three f32 points: top left, top right, bottom left of the symbol's box (rotation, scale and mirroring show here and in the parts); 31 colour; 33 line; 34 fill; 35 f32 width, 39 f32 depth; 0x34 name; 0x5e part no.; 0x88 category; 338 the parts, shapes in drawing coordinates |
| 06 railing | 151 + shape | 1 f32 height; 5 handrail width; 9 thickness; 13 opening; 0x15 colour; 0x19 style name |
| 07 straight stairs | 313 | 1 number (u8); 2 name; 0x80 f32 width; 0x84 total rise; 0x88 total run; 0x8c steps; 0x12d f32 x, y of the start; 0x135 f32 direction |
| 08 spiral stairs | 333 | 1 number (u8); 0x80 f32 pole height; 0x84 pole diameter; 0x88 stair height; 0x8c stair diameter; 0x9c start angle; 0xa0 end angle; 0x13f f32 centre x, y |
| 09 wire/pipe | 129 + shape | 1 colour; 3 style name |
| 0a area | 130 + shape | 1 colour; 3 fill; 4 style name |
| 0c text | 313 | u32 number; 5 text, 255 bytes, cp1252; 0x104 font; 0x124 colour; 0x125 italic; 0x126 bold; 0x127 underline; 0x128 f32 height (24 = 2'); 0x12d f32 x, y; 0x135 f32 angle |
| 0d dimension | 30 | 1 number (u8); 2 the two measured points; 25 f32 text height. No text is stored: the label is worked out, in the units now set |

A dimension made with a wall is its own record after the wall. A broken symbol becomes plain shapes.

## Not worked out
Settings between the header and 0x7b6f; wall bytes 7, 13 and 0xd0..0xd4; dimension bytes 18..24 and 29; text byte
0x12c (font family?); railing and stair records with railings chosen; door/window bytes not listed.

## Symbol library `.LIB`
Starts `FPWIN/3D Symbol Library Version 1.0` NUL; description at 0x2c. Not decoded further.

## Other formats
- DXF: R12-style, `HEADER` with `$EXTMIN/$EXTMAX` and `ENTITIES`; `LINE`, `POLYLINE`, `TEXT`, `SOLID`. Entities have
  x >= 0, y <= 0 (top left of the drawing is 0,0) while the header says 0,0 to +w,+h. Holds one building level.
- 1992 `.FPW`: about 6,600 bytes for one object; not analysed. 2.0 reads it with File > Import.

## Found while writing files

- A symbol can hold texts as well as shapes.
- Byte 0xD0 of a wall says which side of its line the thickness is on.
- The program crashes on a shape with 80 points or more; 64 are fine.
