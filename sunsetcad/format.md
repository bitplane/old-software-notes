# SunsetCAD SSD 1.00

The writer and reader use a binary format. The two-byte words and 32-bit integers are little-endian. The coordinate values checked against exact entry and the screen are little-endian IEEE-754 binary32. Positive Y is up. In the inch-mode tests a line from (4, 5) to (7, 6) stored those four values directly.

[read_ssd.py](../tools/read_ssd.py) reads the layer table and entity records and reports the remaining byte count. It has no writer. Its JSON includes geometry, layer indices and the raw group number. Use it with `python3 -I read_ssd.py DRAWING.SSD`.

## Header

| Hex offset | Size | Observed meaning |
|---|---:|---|
| 000 | 2 | Current layer, zero-based |
| 002 | 128 | 64 display flags, one 16-bit word per layer |
| 082 | 128 | 64 protect flags, one 16-bit word per layer |
| 102 | 128 | 64 colour indices, one 16-bit word per layer |
| 182 | 1024 | 64 layer names, 16 bytes each, usually space padded and NUL terminated |
| 582 | 128 | 64 line-style indices, one 16-bit word per layer |
| 60A | 4 | Entity record count, read as 32 bits. The high word was zero in all specimens. |
| AB4 | 42 × count | Entity records |

Layer 2 named CUT changed bytes at 0x1A2. Its red and dashed values changed the words at 0x106 and 0x586 to 4 and 1. A separate visibility and protection change on layer 2 changed 0x006 to 0 and 0x086 to 1. The file starts directly with layer data. There is no identified magic or version stamp. Offsets between the layer tables and records are largely unresolved.

## Entity records

Each record starts with a 16-bit type at +0. At +40 there is a 16-bit layer index. The 16-bit value at +34 is 0 for the first independent line and 1 on all four box sides in the small example. Later, the twenty Bézier segments all have group 2, and both polyline segments have group 3. This field appears to identify groups. The words at +36 and +38 still need a fuller interpretation. The BASE/EXPLODE fixture pair has identical geometry and shows the four box members changing from group 1 to group 0.

| Type | Entity | Fields checked after the type |
|---|---|---|
| 1 | Line segment | Four floats at +2, +6, +10, +14 give start X/Y and end X/Y. Floats at +18 and +22 hold the slope and intercept, with a large sentinel slope and the constant X on vertical lines. |
| 2 | Circle | Four floats at +2 through +14 give min X/Y and max X/Y. Centre X/Y at +18/+22, radius at +26. |
| 3 | Arc | Four floats at +2 through +14 gave the bounds of the full circle for the measured arc. Start X/Y at +18/+22 and end X/Y at +26/+30. Sweep conventions need more cases. |
| 4 | Text settings | Insertion X/Y, width, height and angle in radians at +2, +6, +10, +14 and +18. |
| 5 | Text line | Four floats at +2 through +14 gave bounds for the trial label. The text characters are in the tail. |
| 6 | Point | Four floats at +2 through +14 give bounds. Centre X/Y at +18/+22 and radius at +26. |

A box adds four type-1 records. A three-point polyline adds two type-1 records. The four clicks used for one Bézier added twenty type-1 records. The first and second clicks were the endpoints. The group lets the editor treat each set as one object.

The reader found these record types in the unchanged archive and all three files opened in the editor.

| Drawing | Total | Line | Circle | Arc | Text settings | Text line |
|---|---:|---:|---:|---:|---:|---:|
| JACK.SSD | 360 | 282 | 8 | 22 | 22 | 26 |
| SUPPORT.SSD | 275 | 237 | 16 | 20 | 1 | 1 |
| ORDER.SSD | 49 | 17 | 0 | 0 | 13 | 19 |

## Drawing setup and trailing bytes

The tail varies with the contents. Offsets below count bytes back from the end of a complete SSD file. They were checked by comparing BASE, PGSCALE and PGORIGIN, where the entity coordinates and count are identical.

| Offset from end | Type | Field |
|---|---|---|
| −28 | binary32 | Drawing scale. BASE stores 1 and PGSCALE stores 2. |
| −24 | binary32 | Drawing origin X. PGORIGIN stores 1. |
| −20 | binary32 | Drawing origin Y. PGORIGIN stores 0.5. |

Other positions in the same tail were checked using letter and A4 fixtures.

| Offset from end | Type | Field |
|---|---|---|
| −36 | uint16 | Paper index, 0 for letter and 5 for A4 in these files. |
| −32 | uint16 | Orientation, 1 landscape and 2 portrait. |
| −30 | uint16 | Units, 1 millimeters and 2 inches. |
| −12 | binary32 | Page width in the selected unit. |
| −4 | binary32 | Page height in the selected unit. |

In METRIC, a line entered from (25.4, 50.8) to (101.6, 50.8) is stored in millimeters. In PGENTRY, the scale of 2 and origin of (1, 0.5) map the entered line (4, 4)–(8, 4) to the stored page coordinates (3, 2.5)–(5, 2.5). Changing the mapping on an existing drawing changes neither the stored entity coordinates nor the stroke positions on the paper.

The separate LAYERS/PROTECT/HIDDEN series isolates the two layer flags while preserving every entity, including the hidden line.

### Data hygiene

Data after the records varies in size. One controlled text insertion added a NUL-terminated five-letter string near a table of font names. The mechanism linking type-5 records to strings, the grouping tables and most page settings are unresolved. An attempted empty save reported a write error and stopped exactly at 0xAB4. That partial file is unsuitable as an empty SSD fixture.

Some unassigned bytes in the entity area and tail repeat fragments of the editor's dialog templates. Examples include parts of the Line and Box menu labels and a fragment of the Save As dialog. This occurs in brand-new drawings and after trying a fresh CAD session, a reduced font set, and mouse-only drawing. Similar fragments occur in the bundled sample records. The padding or scratch fields should be treated as opaque. The [controlled SSDs](../testdata/README.md) are original unmodified editor outputs. A string audit found no workshop file paths or account identifiers. The reader leaves the opaque bytes alone.

## Additions (finer test drawings, `testdata/fine/`)

These settle several points left open above. Offsets inside a record count from its first byte; records are 42 bytes from 0xAB4.

### Text object, type 4

| Offset | Type | Meaning | Pair |
|---|---|---|---|
| +2, +6 | float | insertion X, Y | |
| +10, +14 | float | width, height as typed | TBASE / TWIDE, TTALL |
| +18 | float | angle, radians | TBASE / TANG90 |
| +22 | float | index (0-based) of this object's first string in the string pool | TTWOOBJ, TTHREE (0, 1, 2) |
| +26 | float | font index into the font table (0 Sans, 1 Mono, 2 Serif, 3 Marlett here) | TMONO, TSERIF, TTHREE |
| +32 | u16 | alignment: 0x434F Left, 0x4351 Centre, 0x4353 Right, 0x4355 Middle | TCENTRE, TRIGHT, TMIDDLE |

The words at +36 and +38 are 1 and a varying value (0x220, 0x20, 0x200, 0x2200) that does not follow anything typed.

### Text line, type 5

It follows its type-4 record. +2 to +14 are min X, min Y, max X, max Y and +18, +22 are the box's size in X and Y. The Y extent follows the height and the number of lines, but the X extent does not follow the real string width (TBASE stores 4 to 4 for `AB`, TLONG 4 to 5). +36 was 0 in all our files. **+38 is the style, as bits: 1 bold, 2 italic, 4 underline, 8 strike-out** (TBOLD, TITALIC, TUNDER, TSTRIKE). +30, +32 and the group word +34 hold values that look left over from memory.

Our drawings hold one type-5 record and one string per text object, with the two lines joined by CR LF (TTWOL, TTHREE). The supplied ORDER.SSD has several type-5 records after one type-4, and its type-4 indices (0, 2, 5, ...) count those lines.

### Strings and fonts

In all our files with text, and in SUPPORT.SSD, the end of the file is:

1. u16 bytes used, u16 bytes free (together 2048), at 114 bytes before the string pool.
2. The string pool: `used` bytes of NUL-terminated strings.
3. The font table: 8 names here, 30 bytes each, NUL padded.
4. 118 bytes ending in the drawing settings described above.

So in these files the pool starts at `file length - 358 - used`. The number of fonts depends on the fonts installed, and a field giving it has not been identified. A search by this rule did not match ORDER.SSD or JACK.SSD.

### Arcs, layers

- Arcs are shown counterclockwise from the stored start (+18, +22) to the stored end (+26, +30) (ARCCCW, ARCREV, ARC270).
- Colour indices 0 to 15 are stored as typed in the table at 0x102 (COLOURS). In order: black, dark blue, dark green, teal, dark red, purple, olive, grey, dark grey, blue, green, cyan, red, magenta, yellow, white.
- Line styles 0 to 4 at 0x582 are Solid, Dash, Dot, Dash Dot, Dash Dot Dot (STYLES2).

### Reader

`read_ssd.py` was run on the arc, colour and style drawings and on TBASE, and what it reports matches what was typed. It does not read strings, font, alignment or style.

### Running it

On a hidden X server inside the box, turn MIT-SHM off (`Xvfb ... -extension MIT-SHM`): with it the Toolbox draws as garbage and Wine can exit with `BadValue ... X_ShmPutImage`.
