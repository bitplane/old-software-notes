# AutoSketch 2.0 (Acorn) drawing format: first notes

Files: `.SKD` folder, RISC OS filetype &DE9 (`name,de9` on a host disc). Little-endian, floats are IEEE single.
Checked on the 39 drawings in `../testdata/skd` against the program's own DXF export. Reader: `tools/read_skd.py`.

**Compared with the Windows AutoSketch 5.01** (`programs/autosketch/new/format.md`): nothing in common. 5.01's SKF has tagged sections and doubles; this is a flat header then records, floats.

## Header
- 0x00 `AutoSketch drawing database\r\n\x1a\0\0`
- 0x40 limits min x,y; 0x48 limits max x,y (`limits24`: 24,18)
- 0x30, 0x38: 0,0 and 12,9 even in `limits24`; meaning open
- 0x18c u32 units: 0 decimal, 1 architectural; 0x190 u32 decimal digits; 0x194 u32 architectural precision (2 = 1/4", 3 = 1/8"; counted from 1/1"); 0x198 decimal suffix, NUL-ended (`units_dec`, `units_arc`)
- 0x50 line type scale (0.5); 0x54 current layer (u16); 0x58 current colour; 0x5c current line type
- Much of 0x60-0x2a9 is not decoded. It holds what look like leftover memory addresses, and differs between files that hold the same objects. Four bytes at 0x2a6 change with the current layer.
- Entities start at **0x2aa**. No entity count was looked for; records run to the end of the file. They are not in the order the objects were drawn (`plate`: box, dimension, circle, circle, text, dimension, circle, circle). Grid on/off and its spacing are kept in the file (`plate` reopens with a 0.5 grid), at a place not yet located.

## Common start of every entity (offsets from the record)
| off | what |
|---|---|
| 0 | u16 type |
| 4 | bounding box: minx, miny, maxx, maxy (4 floats) |
| 20 | u16 layer (1-10) |
| 24 | u16 colour (7 black, 1 red; DXF group 62 agrees) |
| 28 | u16 line type (0 solid, 1 dashed) |
| 30-37 | not decoded |

Every record ends with 4 bytes that change with its content (a check value, algorithm unknown).

## By type
| type | what | geometry from offset 38 | record length |
|---|---|---|---|
| 1 | point | x, y | 50 |
| 2 | line | x1, y1, x2, y2 | 58 |
| 8 | circle | cx, cy, r | 54 |
| 9 | arc | cx, cy, r, start, end (**radians**; DXF has degrees) | 62 |
| 4 | box, polygon, curve | u16 at 36: 1 polygon/box (closed), 2 curve; float at 42 length/perimeter (box 4x3 gives 14); u32 count at 46; 4 bytes junk; points from 54 (curve: control points only) | 58+8n |
| 17 | filled region | byte at 51: number of points; points from 74 (only triangles seen) | 78+8n |
| 7 | text | 38 insert x, y; 46 end of the base line x, y; 54 height; 58 angle (radians); 62 width factor; 66 obliquing angle (radians); 86 font name, NUL-ended (`txt` standard, `romans`); u32 length at 154, characters at 158 (no NUL) | 162+n |
| 6 | dimension (all four kinds) | see below | 354 |
| 10 | group begin | not decoded | 50 |
| 5 | group end | not decoded | 42 |

- An inserted **part** is stored as copies of its entities (our one-line part is a plain line record), not as a reference.
- A group's members are the records between type 10 and type 5.
- In the angle-dimension file the order is line, dimension, line, although both lines were drawn first.
- Curve: the DXF export is a POLYLINE with flag 4 holding the control points (vertex flag 16) and 9 fitted points (flag 8), 8 segments being the Curve setting.

## Dimension record (offsets from the record; floats)
Found by comparing `dim_horiz`, `dim_vert`, `dim_align`, `dim_angle` and the two dimensions of `plate`.

| off | linear (horizontal, vertical, aligned) |
|---|---|
| 38, 46 | the two measured points (x, y each) |
| 54 | point clicked for the dimension line |
| 66, 82 | the two extension lines (x1, y1, x2, y2 each) |
| 98 | dimension line (x1, y1, x2, y2) |
| 114 | four arrow-barb end points |
| 146 | text position |
| 154 | text angle, radians (0, 1.5708 vertical, 0.6435 aligned over 4 by 3) |
| 158 | text height |
| 166 | the shown string, ASCII, NUL-ended, as shown: suffix (`5.0mm`) or inch mark (`5"`) included |

Angular dimension: 154, 158 and 166 as above; 146 text position; 98-142 look like arc ends and arrow barbs; 230 = 4.123 looks like the arc radius; 258 = the angle in radians (0.7854). 38-46 are zero. Offsets 30-37 and 162-165 and 170-353 are not decoded.

The `plate` drawing also holds: box, four circles r 0.5, the two dimensions, text `PLATE`.

## Other outputs
- DXF (&DEA): ASCII, HEADER and ENTITIES ($LTSCALE, $LIMMIN, $LIMMAX ...). No `$ACADVER` was checked. Fill is a SOLID, box and polygon a closed POLYLINE.
- Slide (&DEC): starts `AutoCAD Slide`.
- Sprite (&FF9): RISC OS sprite of the screen.
- Plot to file (&DEB): HP-GL text (`.(;IN;SC;PU;VS35;PU;SP1;PA...`) with the HP 7475 configured.
