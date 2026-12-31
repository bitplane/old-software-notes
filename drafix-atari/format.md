# Drafix 1.00 Atari DWG: additions from paired drawings

Big-endian. Drawings: `../testdata/fine/`, all reopened in the program, each with a DFXPORT export that agrees item by item.

## Header
| Offset | Meaning | Pair |
| --- | --- | --- |
| 0x22 | float 4.0, native units per inch; unchanged by mm units or scale | S pairs |
| 0x42 | float, 4.0 -> 1.0 at scale 1:4 | SMM / SSCALE |
| 0x4E | 4 floats, sheet xmin, ymin, xmax, ymax in native units (x4 at scale 1:4) | SMM / SSCALE |
| 0x5E + 32n | title, project, company, drawing number, revision, draftsman. The program prompts in the order title, project, company, draftsman, number, revision. Old text can remain after a shorter one (PJ1 company) | PJ0 / PJ1 |
| 0x133-0x135 | vary with nothing changed | S0 / S0B |
| 0x136 | current pen | SPROJ-state / SPEN |
| 0x137 | current layer | SBASE / SLAY |
| 0x138 | current linetype | SPEN / SLT |
| 0x13A | current font | SSCALE / SFONT |
| 0x143 | path of the file as saved, `C:\NAME.dwg`, NUL-ended, with leftovers | all |
| 0x1E3 | linear unit, index in the Units list (0 inches, 5 millimetres) | SLNAME / SMM |
| 0x2C6 | two floats, 0 -> (-136, -88) at scale 1:4; meaning unknown | SMM / SSCALE |

## After the fixed header, from 0x35E
1. Layer range names, then 2. layer names. Each list: `{u16 1; u8 number; u16 length; name NUL}` repeated, then `u16 0`. With no names both are just `00 00` and `Gdbg` is at 0x362; names move it (LN0-LN3).
3. `Gdbg`, one zero byte.
4. Symbol definitions (u16 type 0x0040 each), then `u16 0`.
5. Three item lists, each ended by `u16 0`: **normal, current group, masked** (F0, FGROUP, FMASK, FCOPY, FCLEAR).

The record type is a **u16** (1 line, 2 arc, 4 marker, 8 note, 0x10 poly, 0x20 insert). The "separator zeros" of the earlier reader were the list ends and the high byte of the type. Sizes including the type: line 22, arc 26, marker 22, note 28 + text count + 1, poly 18 + 8n.
Newly drawn items go to the front of the list (L1B1, B1L1, B2). The flags byte does not change with masking or grouping.

## Poly (after layer, pen, linetype, flags)
- u16 22 in every shape drawn by a Shape command.
- u16 shape code: 111 Box, 171 Poly, 231 Ellipse.
- u16 bits: 0x01 filled (B1 10, B1F 11), 0x02 closed (the opened ellipse in `../testdata/SHAPES.DWG` has 8), 0x08 set in all.
- u16 point count, 4 bytes that change from save to save (look like an address), then the points.
- Polys made by Path (SHAPES.DWG) have flags 0 and unexplained values in the three u16.

## Note
- x, y are where the text **starts**, after justification: centred is half the text width left of the point clicked, right side the whole width (0.414 and 0.829 for `ABC` at height 0.5).
- The text starts with two letters **once per note**, not per line: justification `L`, `C` or `R`, then `M` (meaning unknown). Lines end with LF (also the last); the count includes them; a NUL follows.
- The font number is in the byte where lines have the linetype.

## Numbers
All floats are the typed value times the factor at 0x22 (4.0): coordinates, radii, heights, symbol scales and **angles too** (45 degrees is stored as pi, radians times 4). A line stores its **second** point first (x1, y1 = where the line was drawn to). Arcs: centre, radius, start, sweep; a negative sweep is kept (ARCCW).

## Markers (the byte where lines have the linetype)
0 Cross +, 1 Cross x, 2 Box, 3 Diamond, 4 Circle, 5 Solid box, 6 Solid diamond, 7 Solid circle, 8 Omega cross, 9 Hemi cross, 10 Break mark, 11 Solid arrow, 12 Solid lg arrow, 13 Solid sh arrow, 14 Short arrow, 15 Crosshair, 16 Diamond *, 17 Open lg arrow, 18 Slash, 19 Backslash, 20 Hexagon, 21 Detail, 22 Round (`MKALL.DWG`). Linetypes 0-7 are stored as numbered in the list (`LT0`-`LT7`), pens 0-15 likewise.

## Symbols
Definition, before the item lists: u16 0x0040; **u32 number of inserts that use it, nested ones included** (`SYM1`-`SYMSC` count 1 to 5, `SYMNEST` 10); 4 floats xmin, ymin, xmax, ymax of the members about the base point; 8 bytes that look like addresses; 2 u16; name, NUL; one byte; the member records; u16 0.
Insert: u16 0x0020; layer, pen, one byte (2 in the export too), flags; floats x, y, scale, angle; 12 bytes as above; name NUL; the same name again, NUL; one byte.
Flags are 6 on the insert that Symbol Save leaves at the base point and 0x92 on inserts made with Enter; other items have 6. Copy keeps them.
**Names carry stray bytes** after what was typed, before `.sym` (`ell` -> `ell\xf8\xfe.sym`, or with leftovers of an earlier name). Take them as opaque and match inserts to definitions on the whole string.
There is no mirror flag: Copy > Mirror only adds 180 degrees to a symbol's angle (`SYMMIR`).
Nested symbols are inserts inside a definition; definitions of the inner symbol come first (`SYMNEST`).
A symbol file (`ELLF.SYM`) is `00 00`, one spare byte, one definition with count 0, and a zero; no unit factor (4 as in drawings).

## Hidden and erased
Mask > Layer moves the layer's items to the third list, as Mask of an item does (`LAY30`/`LAYHID`). Erased items are not stored (`TWO`/`ERASE1`). Erase All also drops the symbol definitions (`EMPTY`).

## DFXPORT ASCII
CR LF lines. `header`, six project lines, then `symdef` / name / box / members / `enddef` for each definition, then items; `symbol` / name / `layer pen 2 x y scale angle`. Angles in radians, lengths in inches. Masked and grouped items are listed like the others. Ends with `eof`.

## Reader
It now also reads `symdef` and `symbol` in exports and gives each definition its `references` count.
`read_drafix.py` was changed to match: name lists (`range_names`, `layer_names`), the three lists (`list` on each entity), and note codes taken once (it used to cut two characters off every line). `lettering_codes` is now one string.
