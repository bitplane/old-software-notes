# MiniCad+ 1.0 drawing file (from our test drawings; reader: tools/read_mcad.py)
Type `CAD+`, creator `CADP`. Data fork = the drawing; resource fork 5310 bytes in ours = 36 `ppat` patterns. All numbers big-endian.

**The easy way in: File > Export > Text** writes the whole drawing as a MiniPascal program (see `testdata/plate-export.txt`): units, grid, snaps, layer scale and colours, then `Rect(left,top,right,bottom)`, `Oval(...)`, `MoveTo/LineTo`, `TextOrigin ... 'string'`, with `NameClass`, `PenSize`, `PenPat`, `FillPat`, `FillFore/Back`, `PenFore/Back`. The order is (x1,y1,x2,y2), Y up.

## Data fork
- Starts `00 00 08 18 00 00 00 00` in all ours and in the program's Sample A. About 2000 bytes of settings, unit names (`Ft & Inch`, `sq in.`, `cubic ft`), a `Symbol Layer`, layer `Untitled`, class names (`None`, `Dimension`, `NoObj`). It holds raw Mac heap addresses (`00 E2 xx xx`), so two saves of one drawing differ.
- Reals are 80-bit Mac extended (`3FFF 8000 ...` = 1.0).
- Records follow one another to the end of the file. The first is a layer called `Symbol Layer`, which holds the symbol definitions (offset 2208 in most of ours; loose copies of the name can come earlier). Then comes one layer record for each layer, followed by its objects. A 22-byte record of type 0 ends each list.
- Offset 460: extended real, units per inch (1.0 inches, 25.4 mm).

## Object record
| offset | size | meaning |
|---|---|---|
| 0 | u32 | record length, counting these 4 bytes |
| 4 | u32 | `05 79 2C A4` in most of ours; 0 in dimension text. Meaning unknown |
| 8 | u32 | 0, or a heap address |
| 12 | u16 | type: 2 line, 3 rectangle, 4 oval, 7 dimension text, 10 text, 12 quarter arc, 13 round rectangle |
| 14 | u16 | 0 |
| 16 | u16 | 0, 1 or 0x100 (perhaps selected / part of dimension) |
| 18 | u8 | pen pattern (2) |
| 19 | u8 | pen weight: 1 default, 70 for the heavy line we picked |
| 20 | 2×u16 | `FF00 FF00` in all ours (colours?) |
| 24 | u16 | fill pattern: 1 white, 13 hatch, 0 on lines |
| 26 | 4×i32 | top, left, bottom, right (Y up). Line: y1, x1, y2, x2. In steps: 4096 to the inch in feet and inches, 10000 to the millimetre in `classes`; the layer record gives the number |

Extra after that: round rectangle 2×i32 corner height and width (1/4096"); quarter arc ends `0C00 0001`; line `0C00`.
Text (7, 10): u16 at offset 46 = string length; the MacRoman string follows the record, padded to an even length (not counted in the record length).
A horizontal dimension is stored as separate objects: the dimension line (type 2), the dimension text (type 7) and two extension lines.

## Second round: more record types (same 26-byte start unless said)
| type | what | after offset 24 |
|---|---|---|
| 3, 4 | rect, oval | as above |
| 5 | polygon (polyline) | bbox 4×i32, u16 (1 in a closed one of ours), u16 vertex count at 44, then count × (y,x) i32 pairs from 46 |
| 8 | freehand | as 5; u16 at 42 was 48 = bytes of vertex data |
| 11 | group | bbox of the group; its members follow as ordinary records |
| 15 | symbol placed (98 bytes) | bbox, pointers, a matrix (0x40000000 = 1.0), insertion x at 86, y at 90 |
| 16 | symbol definition (308 bytes) | bbox; name (`BOLT`) as a length byte and text at 56; its objects follow |
| 18 | worksheet | bbox; u16 columns at 46, rows at 48; then a table of u32 offsets from 50 to the first cell, three rows of headings and then one entry a cell, row by row: where that cell ends in the record. An empty cell ends where the one before does. In a cell: byte 28 is 1 for a formula, 2 for a number; byte 30 is not 0 if the formula failed; extended real value at 32. The formula itself is stored as tokens, not decoded |
| 24 | extrusion (132 bytes) | bbox of the profile; half width, half height, depth (i32, 1/4096") at 50, 54, 58; depth again at 128; the profile rect follows as its own record |
| 31 | layer (196 bytes), before its objects | name at 54 (length byte and text); u16 at 76: 0 visible, 0xFFFF invisible (the only difference between `layers` and `layers-hidden`); extended reals: scale at 104 (2.0 for 1:2), stored steps per printed point at 146. Steps per inch = that number × 72 / scale |
| 33 | class list | names (`None`, `Dimension`) |
| 34 | sweep (166 bytes) | bbox; extended reals: segment angle at 136 (10), start angle at 146 (0), arc angle at 156 (360). The profile follows as its own record, then a mesh |
| 42 | mesh made by a sweep | u16 rows and columns at 28 and 30 (4 and 38 in ours), then points; not decoded |

Open: header fields, classes on objects, worksheet formulas, sweep meshes, colours, grey layers.
