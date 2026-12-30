# VersaCAD Macintosh 2.1 D drawing (type `2D  `, creator `VCAD`), begun

Data fork only; big-endian; numbers are IEEE 754 doubles. Seen in three of our files (1024 and 1408 bytes):
**7 header blocks of 128 bytes, then 128 bytes per object.** Not tested: deleted objects, groups, levels, long text, polylines.

Header: word at 0 = 1, at 2 = 0x36 (both files). Byte 0x11 changed between two saves with no edit (drawing time?).
From 0x100: grid and drawing settings as words and doubles (10.0, pi/2, pi/4 ...), not decoded. They match the
`ST:S2`, `ST:S3` lines of VersaLINK's text export (GX 10, IR 0.785398, AH 0 0.15625 ...), which also names `UN:ud`.

Object record (offsets in the 128 bytes). Attribute bytes were proved by pairs that differ in one setting
(testdata/pair-line-*.vcad against obj-line.vcad).
| off | type | what |
|---|---|---|
| 0x00 | u16 | 0x002c in a drawing, 0x012c or 0x016c in a library; low four bits 0xc = object, 0xb = symbol name record |
| 0x02 | u8 | **level** (Ebene) |
| 0x03 | u8 | 0x10 (0x14 on one line of a radius dimension; unknown) |
| 0x04 | u8 | **width** (Weite) |
| 0x05 | u8 | **pen** (Stift); 0xff in DXF/IGES imports |
| 0x06 | u16 | **line type** (Typ) |
| 0x14, 0x18 | float32 | Z top (Z oben), Z bottom (Z unten); see format-3d.md |
| 0x1c | double | x |
| 0x24 | double | y, up |
| 0x3c | double | rotation, radians (ellipse, dimension text) |
| 0x44 | text, NUL ended | group name, "neu" or "new" |
| 0x4e | u8 | type: 0x10 line, 0x20 rectangle, 0x30 circle/ellipse/arc/polygon, 0x40 text, 0x50 linear dim, 0x60 bezier, 0x70 point, 0x90 angular dim; 0x80 symbol |
| 0x4f | u8 | **colour**, Mac 256-colour index (255 black, 35 red) |
| 0x50 | double | line dx / rect width / x radius / text width / dim dx / bezier control 1 x |
| 0x58 | double | line dy / rect height (negative = down) / y radius / text height / bezier control 1 y |
| 0x60, 0x68 | double | arc: two angles (radians; which is start not checked). bezier: control 2. linear dim: 0x60 = depth of the dimension line (15.0) |
| 0x70, 0x72 | u16 | type 0x30: 0x70 = number of sides; 0x72 = 1 polygon, 2 circle/ellipse, 0 arc. A fillet is written with 2 and its two angles at 0x60, 0x68; a full circle has both 0 |
| 0x70, 0x78 | double | bezier: end point offset. linear dim: 0x70 = half the length (text position along the line?) |
| 0x60 | u8 | text: 0x01 |
| 0x61 | u8 | text: 2 x number of characters |
| 0x62 | bytes | the text, MacRoman |

A linear or angular dimension is one dimension record followed by a separate text record. A radius dimension is not
kept as a dimension: text record plus three line records.

VersaLINK's ASCII export (`testdata/four-objects.versalink.txt`) is the best key: named fields per object
(`CL:LN/RT/EL/WD`, `IN`, `DL`, `AX`, `WH`, `NT`, `LV`, `PN`, `SC`, `LS`, `LW`). Reader: `tools/read_vcad.py`
(its output for the two test files tried matches what was drawn).

## Symbols and libraries (30 December 2026, from `symbol-placed` and `symbol-library`; partly read)
A placed symbol is a 128-byte record of type 0x80 (insertion point: doubles at 0x1c and 0x24; library name `lib1` at
0x50), then a 128-byte name record (library name at 0x02, symbol name at 0x0b), then the symbol's objects as ordinary
records with coordinates relative to the insertion point. Seen in the DXF import too: there
the rectangle came in as a symbol made of four lines.

A library (`2DL `): words at 4 and 6 = rows and columns, at 0x0c = number of cells (10, 10, 100 here). From 0x200 one
128-byte name record per cell (empty cells all zero), then the symbols' objects as ordinary records. The reader reads both.
How a name record points at its objects is not known: the library seen holds one symbol.
