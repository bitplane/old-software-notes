# INPUT-CAD V4 drawing files

PRG files on a C64 disk, name padded with spaces to 14 characters, then `.` and a letter for the kind of data.
The first two bytes are data, not a load address. Every file ends in ASCII `FROSCH@@@` (9 bytes).
Reader: `tools/inputcad.py` (all seven kinds). All from files made in the program (patched V4/1, VICE);
pairs and exact numbers in `../testdata/fine/README.md`.

| Kind on screen (DATENART) | Letter | Body, before `FROSCH@@@` |
|---|---|---|
| Gesamtdaten | `g` | header, lines, object pictures, texts, placed objects, patterns |
| Linien | `l` | lines, patterns |
| Objekte | `o` | object pictures, placed objects |
| Texte | `t` | texts |
| Objektdefinitionen | `i` | object pictures |
| Linientypen | `k` | patterns |
| Parameter | `p` | header |

Sections, in `.g` order:

| Section | Content |
|---|---|
| header, 44 bytes | +0 last point x, +2 last point y (u16 LE); +4 screen window left, +6 top (u16 LE); +8 nine stored positions, number 9 first: y u16 BE, x u16 BE |
| lines | u16 LE byte count, then line and circle records |
| object pictures | u8 number of definitions; then for **each**: u16 LE byte count, data. Object n is the n-th |
| texts | u16 LE byte count, then records, **newest first** |
| placed objects | u16 LE byte count, then 4-byte records, oldest first |
| patterns | 8 line type patterns, one byte of dots each, type 7 first (standard, types 0-7: `ff aa cc f0 18 e7 f6 88`) |

So an empty drawing (`empty.g`, 68 bytes) is 44 bytes of header, `00 00`, `00`, `00 00`, `00 00`, 8 patterns, trailer.

**Coordinates** are 10 bits (sheet 1024 x 1024, origin top left, y down): `x lo, hi, y lo`, where `hi`
bits 0-1 are y bits 8-9, bits 2-3 are x bits 8-9, and the top four bits are attributes.

## Line, 6 bytes

Point 1 (3), point 2 (3). Attributes in point 1's `hi`: bit 4 thick, bits 5-7 line type 0-7.

- The points are not kept in typed order: the line tool puts the smaller x first (`line-reversed` has the same
  record as `line-base`; `line-diag-rev`), and for a vertical line the larger y (`line-vertical`).
- A rectangle is four lines, always in the order bottom, left, top, right for corners typed top left then
  bottom right; its right side has the smaller y first.
- A zero-length line is kept (`line-zero`).
- A deleted line, text or placed object is removed from the file; nothing is left behind (`*-deleted`).
- "Move drawing" adds the shift to every point modulo 1024, end by end (`shapes-wrapped`: a line from
  x 40..120 moved 920 right is stored as x 960 and 16). The last point in the header is not moved.

## Circle, 12 bytes in the line section

Centre (3, attributes as a line), then 3 bytes whose middle one has `3` in the top nibble (that marks a circle;
the other bytes are left over), then radius, start angle low, end angle low, high bits (bits 0-1 end, 2-3 start),
**centre mark** (1 on, 0 off: `circle-mark` / `circle-plain`), one left-over byte.

Angles: 1024 units = full turn, 0 at the bottom of the circle (+y), anticlockwise on screen: the point at angle a is
(cx + r sin a, cy + r cos a). The arc runs from start to end (`arc-over-zero` 768-255, `arc-long` 255-0).
0-1023 is a full circle, and so is start = end (`arc-equal`, 256-256).

## Text

x lo, hi, y lo, length, then C64 screen codes (0 `@`, 1-26 A-Z, 32-63 as ASCII, 64-127 graphic characters,
+128 reverse video). `hi` bits 4-5 direction (x 90 degrees), bit 6 wide, bit 7 tall. The point is the top left
corner of the text's box in every direction. **At 180 and 270 degrees the characters are stored backwards**
(`text-180`: `ABC` typed, `CBA` stored). At most 34 characters.

## Placed object, 4 bytes

Point (3; no attributes seen), object number.

## Object picture

Byte 0: shape, 0 = wide (96 x 42 points), 1 = tall (48 x 84). Then the rows of the bitmap, top first, 12 or 6
bytes a row, MSB left, packed: `00 n` stands for n zero bytes, any other byte is itself. The zeros at the end are
not exact: the unpacked length varies from 505 to 606 bytes, so ignore everything past the last row.
An empty object is `00 00 fe 00 fe`; the outline of a square on columns and rows 0-8 is
`00 ff80 000a 8080 000a ... ff80 00fe 00fe`.

## Open

- The left-over bytes of a circle record, and the four top bits of a placed object's `hi`.
- The patterns: which bit is the first dot was not checked (`linetype-edit` changes type 1 from `aa` to `a0`).

**FROSCH@@@**: nobody types it; every file ends so. A plain search of the built program `cad v4/1`
(37377 bytes) finds it neither as PETSCII nor as screen codes.

Object field in the editor: squares of 48 x 42 points; an object is 96 x 42 (wide) or 48 x 84 (tall).
