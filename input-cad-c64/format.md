# INPUT-CAD V4 drawing files

PRG files on a C64 disk, name padded with spaces to 14 characters, then `.g` (Gesamtdaten, all data) or
another letter for the other data kinds (`.l` lines seen). The first two bytes are data, not a load address.
Reader: `tools/inputcad.py`. All from files made in the program (patched V4/1, VICE).

| Offset | Content |
|---|---|
| 0 | cursor x, u16 LE (the last point) |
| 2 | cursor y, u16 LE |
| 4 | screen window: left u16 LE, then presumably top u16 LE (seen: left 0 and 160, top always 0) |
| 8 | 9 stored positions, number 9 first: y u16 BE, x u16 BE |
| 44 | line section: u16 LE byte count, then records |
| then | u8 number of object definitions; if not 0: u16 LE byte count + data |
| then | text section: u16 count of bytes, then records |
| then | placed objects: u16 count of bytes, then 4-byte records |
| then | 8 line type patterns, one byte of dots each, type 7 first (type 0 = ff, solid) |
| end | ASCII `FROSCH@@@` (9 bytes) |

**Coordinates** are 10 bits (sheet 1024 x 1024, origin top left, y down): `x lo, hi, y lo`, where `hi`
bits 0-1 are y bits 8-9, bits 2-3 are x bits 8-9 (proved by lines of `testdata/coffee-line.g`, where only x or only y passes 255), and the top four bits are attributes.

- **Line**, 6 bytes: point 1 (3), point 2 (3). Attributes in point 1's `hi`: bit 4 thick, bits 5-7 line type 0-7.
  A rectangle is four lines.
- **Circle**, 12 bytes in the line section: centre (3, attributes as a line), then 3 bytes whose middle one
  has `30` in the top nibble (that marks a circle; the other two bytes are left-over data), then radius,
  start angle low, end angle low, high bits (bits 0-1 end, 2-3 start), one byte `01` (meaning unknown;
  perhaps the centre mark: every circle saved so far had it), one left-over byte. Angles: 1024 units = full turn,
  0 at the bottom of the circle (+y), anticlockwise on screen: the point at angle a is
  (cx + r sin a, cy + r cos a). The arc runs from start to end (seen: `testdata/arcs`, 0-255 and 256-767).
- **Text**: x lo, hi, y lo, length, then C64 screen codes. Attributes: bits 4-5 direction (x 90 degrees),
  bit 6 wide, bit 7 tall.
- **Placed object**: point (3), object number.
- **Object data**: not decoded. One object copied from the screen took 124 bytes; an object opened in the
  editor and left empty is `00 00 fe 00 fe` (so it is packed, probably run lengths).
  The outline of a square on columns and rows 0-8 (`testdata/square`, definition 1) is `00ff80000a8080000a8080000a8080000a8080000a8080000a8080000a8080000aff8000fe00fe`.

**FROSCH@@@**: nobody types it; every file ends so. (The save test reported `FROSCH@@@@`; the bytes show
three `@`.) A plain search of the built program `cad v4/1` (37377 bytes) finds it neither as PETSCII nor
as screen codes, so it is not stored there in the clear; whether the program builds or unpacks it was not traced.

**`.l` (Linien)**, seen in `testdata/arcs.l`: 67 bytes; bytes before the line records `30 00`, then the same 48 bytes of line and circle records as in the `.g` saved from the same memory, then `88 f6 e7 18 f0 cc aa ff 46 52 4f 53 43 48 40 40 40`.

Object field: squares of 48 x 42 points; an object is 96 x 42 (wide) or 48 x 84 (tall).
