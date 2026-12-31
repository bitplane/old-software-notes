# AutoSketch 2.0 (Acorn) drawing format: first notes

Files: `.SKD` folder, RISC OS filetype &DE9 (`name,de9` on a host disc). Little-endian, floats are IEEE single.
Checked on the 148 drawings in `../testdata/fine` and 38 older ones against the program's own DXF export (`tools/cmp_dxf.py`): every object, layer, colour, line type and text agrees. Reader: `tools/read_skd.py`. The drawings are in `../testdata/skd` and `../testdata/fine/skd`; the `s_...` ones differ from `line` in one setting each.

**Compared with the Windows AutoSketch 5.01** (`programs/autosketch/new/format.md`): nothing in common. 5.01's SKF has tagged sections and doubles; this is a flat header then records, floats.

## Header
Integers are 4 bytes apart but only the low half is sure to be right. **f8 is a double in the ARM's old order: the 4-byte half with sign and exponent comes first, each half little-endian.**

| at | type | what | seen in |
|---|---|---|---|
| 0x00 | text | `AutoSketch drawing database\r\n\x1a\0\0` | |
| 0x28 | u32 | number of objects; a group with all that is in it counts as one | `l_2layers`, `g_two` |
| 0x30, 0x38 | f4 x4 | an extent, min then max. Often out of date (12 by 9 in small drawings): don't use it | `circ_neg` |
| 0x40, 0x48 | f4 x4 | Limits, min x, y, max x, y | `s_limits` |
| 0x50 | f4 | line type scale (0.5) | `l_dash_s2` |
| 0x54, 0x58, 0x5c | u16 | current layer, colour, line type | `s_colour`, `s_ltype` |
| 0x64, 0x6c, 0x74, 0x7c | f8 | text angle (radians), height, width factor, obliquing angle | `s_text` |
| 0x90, 0x94, 0x98 | u16, f4, f4 | Snap on, x, y spacing | `s_snap` |
| 0xa0, 0xa4 | u16 | curve segments; Frame on. For the whole drawing, not per curve | `s_curve16`, `curve_fram` |
| 0xa8, 0xac | u16 | Attach on; kinds (all bits set, or 1 for End point only) | `s_attach`, `s_att_end` |
| 0xb0, 0xb4 | f4 | part base x, y | `s_base` |
| 0x174, 0x17c, 0x184 | f8 | fillet radius, two chamfer distances | `s_fillet`, `s_chamfer` |
| 0x18c, 0x190, 0x194 | u32 | units 0 decimal, 1 architectural; decimal digits; architectural precision (2 = 1/4", 3 = 1/8"; counted from 1/1") | `s_units` |
| 0x198 | text | decimal suffix, NUL-ended | `s_units` |
| 0x1a4, 0x1a8 | u16, f8 | Ring Array: items, included angle (degrees) | `s_ring` |
| 0x1b0, 0x1b4 | u16 | Ring Array: rotate items, clockwise (the order of these two is a guess: both were changed at once) | `s_ring` |
| 0x1b8, 0x1c0, 0x1c8 | f8, f8, u16 | Ring Array centre x, y; 0 once the centre is typed | `s_ring` |
| 0x1d0, 0x1d4, 0x1d8, 0x1e0, 0x1f0 | u16, u16, f8 x3 | Box Array: rows, columns, row distance, column distance, baseline angle (degrees). 0x1e8 and 0x1ec go to 0 once the distances are typed | `s_boxarr` |
| 0x200 | u16 | Property: bit 0 color, 1 dimension units, 2 font, 3 layer, 4 line type, 5 text | `s_prop` |
| 0x204 | text | current font, NUL-ended | `s_font` |
| 0x28e, 0x292, 0x296 | u16, f4, f4 | Grid on, x, y spacing | `s_grid` |
| 0x29a | u16 | Ortho on | `s_ortho` |
| 0x29e | u16 | visible layers: bit 1 is layer 1 ... bit 10 is layer 10. FFFF until the Layer dialog has been used | `l_2hidden` |
| 0x2a2 | u16 | Coords on | `s_coords` |
| 0x2a6 | u32 | check value of 0x24c-0x2a5 | |

- 0xe4-0x123, 0x19c and 0x210-0x24b differ between files with the same drawing: old memory. The pick interval is not in the file (`s_pick`).
- Entities start at **0x2aa** and run to the end of the file. The order in which the objects were drawn is **lost**: `o_fill_cir` and `o_cir_fill` were drawn in opposite orders and have the same order in the file. In the second the fill hid the circle until it was saved; opened again, the circle is on top. How the program orders them is not known.
- Erased and undone objects leave nothing behind (`e_erased`, `e_undone`).

## Check value
Every record ends with one, over all of the record before it; the header has one too. In C: `c = 0xBEAD; for each byte b: c = ((c << 1) | ((c >> 15) & 1)) ^ b;` in 32 bits. Right for every record of all the files. We did not try whether the program refuses a wrong one.

## Common start of every entity (offsets from the record)
| off | what |
|---|---|
| 0 | u16 type |
| 4 | bounding box: minx, miny, maxx, maxy (4 floats) |
| 20 | u16 layer (1-10) |
| 24 | u16 colour (7 black, 1 red; DXF group 62 agrees) |
| 28 | u16 line type (0 solid, 1 dashed) |
| 32 | u16 flags: 1 always (0 in a group end), 4 inside a group, 8 plot or clip box |
| 36 | u16, depends on the type (below); junk in lines and points |
| 30, 34 | 0 |

In a group end only the type counts: its layer and colour are whatever was current.

## By type
| type | what | geometry from offset 38 | record length |
|---|---|---|---|
| 1 | point | x, y | 50 |
| 2 | line | x1, y1, x2, y2 | 58 |
| 8 | circle | cx, cy, r | 54 |
| 9 | arc | cx, cy, r, start, end (**radians**; DXF has degrees) | 62 |
| 4 | box, polygon, polyline, curve | u16 at 36: 0 open polyline (`e_brk_box`, `x_open`), 1 polygon/box (closed), 2 curve, 3 closed curve (`curve_shut`); float at 42 length/perimeter (box 4x3 gives 14); u32 count at 46; 4 bytes junk; points from 54 (curve: control points only; of a curve through 3 points the middle one is there twice) | 58+8n |
| 17 | filled region | byte at 51: number of points; points from 74, in order round the edge (3, 4 and 6 seen; the DXF cuts them into SOLIDs) | 78+8n |
| 7 | text | 38 insert x, y; 46 end of the base line x, y; 54 height; 58 angle (radians); 62 width factor; 66 obliquing angle (radians); 86 font name, NUL-ended (`txt` standard, `romans`); u32 length at 154, characters at 158 (no NUL) | 162+n |
| 6 | dimension (all four kinds) | see below | 354 |
| 10 | group begin | u16 at 36, again at 38: how many objects are in it (an inner group is one) | 50 |
| 5 | group end | nothing | 42 |
| 16 | plot box, clip box | byte at 37: 0 plot, 1 clip; f8 at 46, 54: size on paper; corners at 62 (x1, y1, x2, y2) | 90 |

- An inserted **part** is stored as copies of its entities (our one-line part is a plain line record), not as a reference.
- A group's members are the records between type 10 and type 5; groups can be inside groups (`g_nested`). The group's bounding box is that of all of it.
- Arc angles run anticlockwise from start to end. The end can be smaller than the start (across 0, `arc_cross0`), and 0 can be kept as 2 pi (`e_mir_arc`). The picking order is not kept.
- Plot and clip boxes are not in the DXF.
- Text is kept as typed, with `%%d`, `%%p`, `%%c`. A text of spaces only is not kept.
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

| 266, 270 | u16 units (0 decimal, 1 architectural) and decimal digits, as they were when it was made |
| 274 | font name, NUL-ended (`d_h_roman`) |

Horizontal, vertical and aligned have no mark of their own: only the direction of the dimension line (98) tells. A turned horizontal dimension stays horizontal and is measured again (`e_rot_dim`). Text angle, width factor and slant from Settings > Text are not used, only height and font (`d_h_text`).

Angular dimension (the shown string ends with `%%d`): 54, 146-166, 266-274 as above; 98 the two arrow tips and 114 the four barb ends; 186 and 202 the two lines (x1, y1, x2, y2 each); 222 and 242 the two pieces of the arc beside the text (centre x, y, radius, start, end; radians, five floats each); 258 the angle in radians; 262 is 1, but in linear dimensions that place can hold anything; 342 the far corner of the text. The rest is old memory: a linear dimension can have pieces of font names in it.

The `plate` drawing also holds: box, four circles r 0.5, the two dimensions, text `PLATE`.

## Other outputs
- DXF (&DEA): ASCII, HEADER and ENTITIES ($LTSCALE, $LIMMIN, $LIMMAX ...). A curve has the control points (flag 16) and the fitted ones (flag 8). Fill is a SOLID, box and polygon a closed POLYLINE.
- Read DXF wants a TABLES section (`TABLES section is missing.`), drops a closed POLYLINE with bulges without a word, keeps no width, and put our ARC and TEXT on layer 10 although their group 8 said 1. After `Error in DXF file on line ...` (a layer called WALLS, or colour 200, or an ELLIPSE) the program hung.
- Slide (&DEC): starts `AutoCAD Slide`.
- Sprite (&FF9): RISC OS sprite of the screen.
- Plot to file (&DEB): HP-GL text (`.(;IN;SC;PU;VS35;PU;SP1;PA...`) with the HP 7475 configured.
