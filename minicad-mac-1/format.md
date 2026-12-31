# MiniCad+ 1.0 drawing file (reader: tools/read_mcad.py; test drawings with one thing each: ../testdata/fine)
Type `CAD+`, creator `CADP`. Data fork = the drawing; resource fork 5310 bytes in ours = 36 `ppat` patterns; the program won't open a drawing without it. All numbers big-endian.

**The easy way in: File > Export > Text** writes the whole drawing as a MiniPascal program: units, grid, snaps, layer scale, then `Rect(left,top,right,bottom)`, `Oval(...)`, `MoveTo/LineTo`, `TextOrigin ... 'string'`, with `NameClass`,
`PenSize`, `PenPat`, `FillPat`, `FillFore/Back`, `PenFore/Back`. Order (x1,y1,x2,y2), Y up. **File > Import > Text reads the same language back**, so any drawing can be written as text. Worksheet cells are exported only while the worksheet's window is open.

## Data fork
- Starts `00 00 08 18 00 00 00 00`. 2072 bytes of settings, then records one after another to the end of the file. The settings hold leftovers of the Mac's memory and heap addresses (`01 85 xx xx`), so two saves of one drawing differ.
- Reals are 80-bit Mac extended (`3FFF 8000 ...` = 1.0). Coordinates are i32 **steps**, from the page centre; steps per unit are at 454.

| offset | meaning |
|---|---|
| 60 | 4×i16 page rectangle top, left, bottom, right in points, Y down (-360, -288, 360, 288 = one page 8" wide, 10" high; 0, 0, 1440, 1728 for `DrwSize(2,3)`) |
| 148 | Gray Other Layers; after it the snap switches, a byte each; `Snap(FALSE,FALSE,FALSE)` clears 151 and 152 (the third isn't found) |
| 292, 294 | u16 pages across, pages down |
| 454 | i32 steps per unit: 4096 in feet and inches, 10000 in the others |
| 460 | real, units per inch: 1, 25.4 (mm), 2.54 (cm), 0.0254 (m) |
| 470 | names of the unit as length byte and text (`Ft & Inch`, `MM`, ...) |
| 560 | i32 rounding of shown lengths: 16 or 64 (fractions), 100 (decimals) |
| 566 | 2×i32 origin y, x |
| 574 | i32 pen grid (256 = 1/16") |
| 1806 | a byte for each class, by its index: 0 shown, 1 shown without fill, 0xFF hidden (leftovers after the last class) |
| 642 | 3×4 matrix of the 3D view, i32, 0x40000000 = 1 |

Order of the records: class list (35), name list (33), saved views (43), layer `Symbol Layer` with the symbol definitions, then each layer (31) with its objects. A 22-byte record of type 0 ends each list: of a layer, group, symbol, extrusion.
- **Class list (35)**: u16 at 18 = highest index; from 20 one 22-byte entry each (length byte and text): 0 `None`, 1 `Dimension`, then yours. Whether a class is shown is in the settings at 1806.
- **Name list (33)**: u16 at 18 = how many; from 20 entries of 26 bytes, u32 address and 22-byte name; entry 0 is `NoObject`. Holds object names and symbol names.
- **Saved view (43)**: name at 26 (length byte and text), 184 bytes; the 26-byte one without a name is always there.

## Object record
| offset | size | meaning |
|---|---|---|
| 0 | u32 | record length, counting these 4 bytes |
| 4 | u32 | `05 79 2C A4` in most; no meaning found |
| 8 | u32 | 0, or a heap address |
| 12 | u16 | type |
| 14 | u16 | index into the name list, 0 = none |
| 16 | u8 | index into the class list |
| 17 | u8 | 1 selected, 2 on dimension lines, 0x80 locked |
| 18 | i8 | pen pattern (2 = solid); below 0 = dash style, -1 to -6 |
| 19 | u8 | line weight |
| 20 | 4×u8 | **colours**: fill fore, fill back, pen fore, pen back, as an index into the Mac's 256 system colours (0 white, 255 black, 0x23 red, 0xB9 green, 0xD2 blue, 0x05 yellow). The program picks the nearest, so other colours change on saving and in the text export too |
| 24 | u16 | fill pattern: 0 none, 1 white, 13 hatch ... |
| 26 | 4×i32 | top, left, bottom, right (Y up). Line: y1, x1, y2, x2 |

The system colours: index 0 to 214 = 6×6×6 cube from white down, 255 - 51·(i/36, i/6 mod 6, i mod 6); then ten reds, ten greens, ten blues, ten greys (EE DD BB AA 88 77 55 44 22 11); 255 black.

| type | what | after that |
|---|---|---|
| 2 | line | u8 at 42: size of the ends in points; u8 at 43: which ends (1 start, 2 end, 3 both) + 4 x the kind (two arrows, bullet, slash, cross) |
| 3, 4 | rectangle, oval | |
| 5, 8 | polygon, freehand | u16 at 42: 1 closed, 0x80 Bezier, 0xC0 cubic spline; u16 at 44 = points; from 46 (y,x) i32. A turned rectangle becomes a closed polygon; Clip Surface and Add Surface make polygons |
| 6 | arc | u16 start at 44, u16 sweep at 46, whole degrees **clockwise from 12 o'clock**. In the export's sense: start = 90 - start - sweep. Box = the whole oval |
| 7, 10 | dimension text, text | u8 size 42, font 43 (Mac number), face 44 (1 bold, 2 italic, 4 underline, 8 outline, 16 shadow); u16 length 46; u8 justify 48 (1 left, 2 centre, 3 right), flip 49; u16 turn in degrees 50; u8 line spacing 52 (2 single, 3 one and a half, 4 double); u16 lines at 58, then where each starts. The MacRoman text follows the record, padded to an even length and not counted in the record length |
| 11 | group | members follow, then an end record. A symbol folder is a named group in the Symbol Layer |
| 12 | quarter arc | u16 at 44: quadrant 1 top right, 2 top left, 3, 4. The box holds just the quarter |
| 13 | round rectangle | i32 corner height 42, width 46 |
| 15 | symbol placed | u16 at 44 = index into the name list; 3×3 matrix from 50 (0x40000000 = 1); x, y, z i32 at 86 |
| 16 | symbol definition | name at 56 (length byte and text); objects follow in a group. Once it has been placed turned or mirrored, a polygon with the same corners follows each rectangle in the definition: skip it |
| 17 | locus | only y, x at 26 |
| 18 | worksheet | below |
| 22 | picture | the PICT follows inside the record |
| 24, 38 | extrusion, multiple extrusion | max x, y, z i32 at 50, min at 62 (as placed); 3×3 matrix at 74, x, y, z of the move at 110 (0 in ours: Move3D changes the points); from z, to z at 124, 128. 24: profile objects and a wire frame (42) follow. 38: only the wire frame; **the program can't read its own file back** then |
| 25 | 3D polygon | u16 at 44 = points; from 74 (x,y,z) i32 |
| 34 | sweep | as 24 up to 124; pitch i32 at 132 (rise per turn); reals: segment angle 136, start 146, sweep 156 (degrees; start as in arcs, 90 - start - sweep). Turns round the Y axis. Profile and wire frame follow |
| 40, 41 | mesh, its faces | mesh: u16 at 74 = points, from 76 14 bytes each: x, y, z i32 and u16. Face: u16 at 44 = corners; from 74 corner numbers from 1, u16 |
| 42 | wire frame of a 3D object | no usual start: u16 at 28 = corners of the profile, u16 at 30 = steps; from 32 (x,y,z) i32, all steps of the first corner, then the next. Extrusion: 2 steps, bottom and top. Sweep: sweep / segment + 2, the last one twice |

**Dimensions** are loose objects of class `Dimension`: a line with arrowheads 3 (an arc for an angle), the text (7) and two extension lines.

**Layer (31, 196 bytes)**: name at 54; u16 at 76: 0 shown, 2 grey, 0xFFFF hidden; u16 at 86 transfer mode (8 Paint, 9 ...); real at 104 scale (2 for 1:2; the program keeps one scale for all layers); at 146 steps per printed point.

## Worksheet (18)
u8 size 42, font 43; u16 columns 46, rows 48; from 50 a table of u32 ends, one for each of: the corner, the column headings (u16 width in points, 8 for each character), the row headings, then the cells row by row. Part i starts where i-1 ends; an empty cell has no bytes.

Cell: u8 align 0; u16 font 2, size 4; u8 face 6; u8 borders 7 (1 top, 2 left, 4 bottom, 8 right); u8 number format 10 (1 decimal, 2 comma, 3 scientific, 4 fraction), decimals or denominator 11; text before at 12 and after at 20 (length byte and text);
u8 kind 28: 0 text (length byte and text at 32), 1 formula, 2 number; u8 30: 0 number, 1 true/false (value at 31), else an error with its code at 31; real value 32; u8 at 42 = bytes of tokens, tokens from 43 (a typed number has them too).

Tokens: `0E` digits (a byte each, 0 to 9) `0B` = whole number; `0F` digits with `31` as the point `0B` = decimal number; `10` i16 columns i16 rows = a cell, **as the distance from the formula's own cell**; `16` text `0B`;
`14 nn` = function of objects: 1 width, height, depth, xcenter, ycenter, topbound, leftbound, botbound, rightbound, 0A area, perim, length, angle, volume, 0F srfcarea, 10 count;
`15 nn` = what to look for: 1 class, name, foreColor, backColor, fPattern, layerName, lineWeight, lineStyle, kind, 0A symName, 0B to 0E symField1 to 4. One byte each:

| from | |
|---|---|
| 0C | space |
| 17 | + - * / ÷ div mod ** ^ = |
| 21 | ≠ < ≤ <= > ≥ >= |
| 28 | and & or \| not ¬ ( ) , . : ' |
| 34 | true false pi π e sin cos tan asin acos atan log ln exp sqrt √ |
| 44 | sum average int round d2r r2d min max |

`<>` is turned into ≠; `deg2rad` and `rad2deg` into `d2r` and `r2d`. Ranges (`A1..A2`) don't work in `sum`; commas do.

Open: the third snap switch, grid lines and double line spacing in the settings, the last two bytes of a mesh point, saved view numbers, symbol text fields.
