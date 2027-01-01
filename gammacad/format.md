# GammaCAD drawings (.GC1) and symbols (.SYM)

From our own drawings saved by GammaCAD PRO 3.00 for Windows 95, and from the drawings that came with 1.10, 2.02 and 3.00.
Numbers are little-endian. Symbols and drawings have the same format.

**What was checked, and how**

- 3.00: every field below was read back from drawings with known contents, unless it's marked as a guess.
- 2.x and 3.00: all 147 such files in the program's folders and in the 2.02 package read to their last byte, with no unknown type.
- 1.10: eight of its drawings and symbols were opened and saved by 3.00. The objects of five of
  them (769) were then compared one by one. Everything agreed. Text heights agree once they're multiplied by the plot scale.
  All 155 different 1.10 files in the three packages read to their font table.
- I had no 2.x program running, so 2.x comes from its sample files only.

## Three kinds of file

| Starts with | Where | How it's stored |
|---|---|---|
| `GammaCAD    1.10c` | 1.10, and most samples and symbols of later versions | plain, no record lengths |
| `GammaCAD PRO 2.00b` | 2.02 | plain, u16 record lengths |
| `GammaCAD PRO 3.00c31` | samples that came with 3.00 | plain, u32 record lengths |
| `GammaCAD PRO 3.00c95` | saved by 3.00 on Windows 95 | the same, inside an OLE compound file (`D0 CF 11 E0`) |

In the OLE file, the stream `Contents` is the whole drawing. `OcDocument` is 8 zero bytes. **A search for the text at the start
of the file misses every drawing that 3.00 saved on Windows 95.**

The guess for `c31` is the Windows 3.1 build of 3.00. The name is 30 bytes, padded with spaces.

## 2.x and 3.00

### Header

| Offset | Type | What |
|---|---|---|
| 0 | 30 bytes | name and version |
| 30 | u16 | n, the length of the rest. Records start at 32 + n. Seen: 192, 229, 240 |
| 32 | double | plot scale, drawing units to an inch of paper. For metric it's units to a centimetre x 2.54 |
| 40 | 4 doubles | the view: left, bottom, right, top |
| 72 | 4 doubles | extents: left, bottom, right, top. 1, 1, 0, 0 when empty |
| 104 | 2 doubles | bottom left of the page, in drawing units |
| 120 | 2 doubles | grid origin x, y |
| 136 | 2 doubles | grid step x, y |
| 152 | byte | 1 = show the grid |
| 163 | u16 | number format: 101 decimal, 102 scientific, 103 feet and inches |
| 165 | u16 | decimal places |
| 167 | u16 | denominator for fractions |
| 169 | byte | decimal point character |
| 170 | byte | 1 = metric plot scale |

Byte 171 is 0, then two u16 of 1 at 172 and 174 (guess: the display switches). At 176 is the current layer (u16 length with the zero, name),
then the printer's name in the same way. With "MAIN" and "Laser" the name ends at 190.

### Page settings

After the printer's name comes the start of Windows' `DEVMODE`, from `dmOrientation` on, as u16 numbers. Offsets are for "MAIN" and "Laser".

| Offset | Field | Seen |
|---|---|---|
| 191 | orientation | 1 portrait, 2 landscape |
| 193 | paper size | 1 Letter, 9 A4 |
| 195 | paper length, 0.1 mm | 2794, **also on A4** |
| 197 | paper width, 0.1 mm | 2159, **also on A4** |
| 199 | scale | 100 |
| 201 | paper source | 7, or 15 once the Setup Page box has been closed with OK |
| 203 | print quality | 300 |
| 205 | colour | 2 |
| 207 | duplex | 1 |
| 209 | y resolution | 300 |
| 211 | TrueType option | 3 |

Take the paper from the paper size: choosing A4 left the length and width of Letter. The margins in that box aren't in these bytes
(they weren't changed in any test).

### Records

3.00: **u32** length, u16 type, body. 2.x: **u16** length, u16 type, body. The length includes itself and the type.

| Type | What | Body |
|---|---|---|
| 1 | line | common, line, x2, y2 |
| 2 | arc | common, line, start, end (radians, anticlockwise from start to end), radius |
| 3 | insert | common, u16 name length, name, angle (radians), x scale, y scale. A negative scale mirrors |
| 4 | start of a block | u16 name length, name, base point x, y. Everything after it, up to the next type 4, belongs to it |
| 5 | section | u16 length, `FONT` or `LAYER` |
| 6 | circle | common, line, radius |
| 7 | point | common, u16 kind, double size |
| 8 | text | below |
| 13 | font | below |
| 14 | layer | below |
| 15 | DXF value | u16 group code, u16 kind (3 = double), value |
| 17, 18 | start and end of a `DXFELEMS` list | 18 is a guess, seen once |
| 19 | polyline | common, line, u16 closed (1 = closed). A list follows |
| 20 | list name | u16 length, `VERTICES` |
| 21 | vertex | 6 bytes, x, y |
| 22 | fill | common, i16 kind. A `VERTICES` list of its own follows |
| 25 | bitmap | common, u16 scaled, x2, y2, then a Windows DIB (header, palette, pixels) |
| 99 | end | none |

*Common* is u16 layer index, u32 colour, x, y. *Line* is u16 line type, double width (0 = thinnest).
All coordinates are doubles. Names include their zero in the length.

- The block `MAIN` is the drawing. The others are symbols. A fill or polyline list ends where a record that isn't type 21 comes.
- Colour is red, green, blue, 0.
- Line types: 0 solid, 1 dash, 2 dot, 3 dash-dot, 4 dash-dot-dot. A width other than 0 is always drawn solid *(from the help)*.
- Point kinds: 101 plus, 102 x, 103 circle, 104 box.
- Fill kinds: -1 solid, 0 horizontal, 1 vertical, 2 like `\`, 3 like `/`, 4 cross, 5 diagonal cross.
- The base point of the drawing (Set base point) is the base of the `MAIN` block record (`base-point.gc1`: 2, 2.5).
- Arc angles are stored as drawn: the start can be larger than the end (`arc-across-zero.gc1`: 5.4978 to 0.7854).
- A closed polyline has `closed` 1 and doesn't repeat its first vertex.
- Deleted objects aren't kept (`line-deleted.gc1`).
- A symbol can hold symbols: block `NEST` has an insert of block `ROUND`.
- A line break typed into a text by automation is kept as CR LF, and shows as two boxes.
- An insert puts the block's base point at x, y: `p = insert + rotate(angle, scale * (q - base))`.

**Text (8)**: common, i16 font (-1 = the System font), double height, *double width factor (3.00 only; 0 = normal)*, double angle,
double orientation (radians), u16 justification, u16 length, words with a zero.
Justification is Windows' SetTextAlign: 0 left, 6 centre, 2 right; plus 0 top, 8 bottom, 24 baseline. x, y is that point of the text.

**Font (13)**: u16 index, then in 3.00 a LOGFONTA (28 bytes, then 32 for the name), and in 2.x a LOGFONT with 16-bit numbers (18, then 32).
Height in it means nothing; use the text's. Bytes after the name's zero are leftovers of memory.

**Layer (14)**: byte flags, u16 index, u16 length, name, then what's set for new objects on it: u32 line colour, u16 line type,
double line width, i16 font, double text height, *double width factor (3.00 only)*, u32 text colour, double angle, double orientation
(**degrees** here), u16 justification, u32 point colour, u16 point kind, double point size, u32 fill colour, i16 fill kind,
double arrow size, double dimension offset. Flags: 4 = on, 8 = locked, 16 = prints. A normal layer is 20.

### Things to know for a reader

- An ellipse is an open polyline of 54 vertices. Rectangles are open polylines whose last vertex is the first one again.
- A dimension is only lines, text and two inserts of a block called `D_ARROW`. Nothing links it to the object.
- A circle in a symbol becomes a polyline of 54 vertices in the block when the symbol is placed. In `circle-symbol-twice.gc1`,
  placed at scales 1 and 2, the block still has it once. (It was seen added twice in an earlier drawing; that hasn't been reproduced.)
- A DXF import brings its own font (Courier New) and leaves `DXFELEMS` lists (`dxf-imported.gc1`, 100 type 15 records).
- Both `FONT` before `LAYER` and the other way round are seen.
- Type 18 was in none of the drawings of the `new/testdata/fine` set.
- After a DXF export, the saved texts have `DXFELEMS` lists with codes 40, 11 and 21. They can be skipped.
- In the one bitmap I tried, the program drew the picture upside down from its stored rows. That may be Wine, and not the program.

## 1.10

The same common part and the same types 1 to 8, but no lengths, so each size has to be known.

- Header: 30 bytes of name, then doubles from offset **30** with no size word. The first is the plot scale. Then the view (guess).
  The first block record is at 102.
- 1 line 50 bytes, 2 arc 58, 6 circle 42, 7 point 34 (kinds 0 and 1 were seen; 3.00 turned them into 100 and 101. The only 100 sat at the page's
  corner, and I don't know what it looks like).
- 4 block: name in a fixed **9 bytes**, then base x, y. 27 bytes.
- 3 insert: common, name in 9 bytes, angle, **scale minus 1** (one double). 49 bytes.
- 8 text: common, u16 font, height, angle, orientation, u16 justification, u16 length, words. The height is on paper:
  multiply by the plot scale.
- 5 `FONT` comes last: u16 5, the name and its zero, 4 zero bytes, then type 13 records to the end of the file. They're 54 bytes
  each: type, u16 index, LOGFONT with 16-bit numbers.
- There are no layers, fills, polylines or bitmaps in the ones I read. Hatching there is separate lines.

## Reader

`gc1read.py` reads 2.x and 3.00 files (not 1.10) and prints them as JSON. `check-set.py ../testdata/fine` compares that set with the typed
numbers: 72 files, 1715 checks, none differ. No 2.x file was run through `gc1read.py` for this.
