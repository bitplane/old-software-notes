# VersaCAD Macintosh 2.1 D drawing and 2D library (types `2D  ` and `2DL `, creator `VCAD`)

Data fork only; big-endian; doubles are IEEE 754, "float" is 4 bytes. Everything is in 128-byte records. Worked out from
pairs that differ in one setting (`testdata/fine/`, 136 files; the library also from `testdata/symbol-library.vcadlib`) and checked against VersaLINK's DXF and ASCII exports of the
same drawings. Reader: `tools/read_vcad.py`.

    drawing:  7 header records | object records | symbol definitions | the objects inside the symbols
    library:  4 header records (1 used) | slots for symbol definitions, some empty | their objects

## Header
| off | type | what |
|---|---|---|
| 0x00 | u16 | 1 |
| 0x02 | u16 | 0x36 |
| 0x04 | u16 | drawing: number of header records. Use it: it is usually 7, but not always |
| 0x06 | u16 | **number of object records** that follow the header (a long text counts as 2; symbol definitions and their objects do not count) |
| 0x10 | u16 or longer | drawing time in seconds: changes at every save, ignore it when comparing |
| 0x82 | double x 4, twice | view windows: left 0, right 300, bottom 0, top 201.76 at the start |
| 0x102 | double | grid, 10 |
| 0x148 | u16 | angles: 0 decimal degrees, 1 degrees/minutes/seconds, 2 bearings |
| 0x14a | u16 | **unit**: 1 inch, 4 foot, 5 foot as inch, 8 millimetre, 9 metre, 10 kilometre, 11 centimetre. It is not the place in the menu. Coordinates are the numbers shown, never converted |
| 0x15e | text | name of the user's own unit, "ud" |
| 0x182 | bit 0x10 | text readable ("Text lesbar"); off = text drawn as a box |
| 0x183 | bit 0x01 | markers shown |
| 0x184 | u16 x 16 | levels shown, one bit each, bit n of word m = level 16 m + n. Bit 0 of the first word = "Zeige alle Ebenen": then all are shown, whatever the other bits say |
| 0x1c0 | double | line type scale |
| 0x202 | | attributes for the next object, in the same order as in an object |
| 0x210, 0x21a, 0x222 | u16, double, double | font, text width, text height for the next text |
| 0x2c8 | double | multiline width for the next one |

The header keeps the last settings used, so two files with the same objects differ there. The first two bytes of each later
header record number it (2 to 7).

A library has only the first record, with other things in it: u16 at 0x04 rows and 0x06 columns of its window, 0x08 record number of
the next free slot, 0x0a number of all records in the file, 0x0c number of definition slots. The slots start at record 4; the
objects come after the last slot. Tell the two kinds apart by the file type, or by the word at 0x80: 2 in a drawing, 0 in a library.

## Object record
| off | type | what |
|---|---|---|
| 0x00 | u16 | 0x002c. Bit 0x80 of the second byte: template (Vorlage). Inside a symbol 0x016c or 0x012c |
| 0x02 | u8 | level (Ebene) |
| 0x03 | u8 | high four bits: density. Bit 0x04: arrow. Bit 0x01: marker (Markierung) |
| 0x04 | u8 | width (Weite) |
| 0x05 | u8 | pen (Stift); 0xff in DXF/IGES imports |
| 0x06 | u16 | line type (Typ); a template gets 8 |
| 0x14, 0x18 | float | Z top, Z bottom |
| 0x1c, 0x24 | double | x, y (up) |
| 0x3c | double | rotation, radians |
| 0x44 | text | group name, NUL ended, "neu" or "new" |
| 0x4e | u8 | type, below |
| 0x4f | u8 | colour, Mac 256-colour index (255 black, 35 red) |
| 0x50 ... | | depends on the type |

All distances from 0x50 on are from x,y.

| type | what | 0x50 | 0x58 | 0x60 | 0x68 | 0x70 |
|---|---|---|---|---|---|---|
| 0x10 | line | dx | dy | | | |
| 0x20 | rectangle | width | height, may be negative | | | |
| 0x30 | circle, ellipse, arc, polygon | radius | second radius | angle 1 | angle 2 | u16 sides, u16 kind |
| 0x40 | text | width of a letter | height | u8 font, u8 length, text | | |
| 0x50 | linear dimension | dx | dy | depth: + left of the direction, - right | half the width of the gap for the number | place of the number along the line; flags at 0x78 |
| 0x60 | bezier | control 1 x | y | control 2 x | y | end x, y |
| 0x70 | point | | | | | |
| 0x80 | placed symbol | see below | | | | |
| 0x90 | angular dimension | second point dx | dy | how far the line is past the first point | distance from the corner to the first point | float sweep, float half width of the number (radians), float middle of the number |

* **0x30**: the word at 0x72 is 1 for a polygon (0x70 = sides; the rotation points at a corner). Otherwise bit 2 = clockwise.
  Both angles 0: a full circle or ellipse. Else an arc from angle 1 to angle 2, anticlockwise, or clockwise with bit 2
  (`arc-ccw` and `arc-cw` differ in this bit only). Do not take the value 2 for "circle".
* **Text**: the byte at 0x61 is twice the number of characters and the text starts at 0x62 (MacRoman). With its lowest bit set
  the text is in the **next record** instead: two bytes (the low five bits of the second are 8, a note), then the text; the length is still the byte at 0x61 / 2. Seen: 24 characters inside, 40 in the next record.
  The insertion point is the lower left corner. The fonts draw ? for äöüß, but the right letters are in the file.
* **0x90**: the angle starts at the turn in 0x3C, and the values at 0x50, 0x58 and 0x78 are measured from that turn.
  The first samples all start at 0 degrees, which hid this; five more that start elsewhere showed it.
* **Linear dimension flags**, byte 0x79: bits 2-3 dimension line style, bits 4-5 line 0 normal, 1 broken for the number,
  2 arrows from outside, bits 6-7 kind of end mark. The number is a separate text record after the dimension and does not
  change by itself. Tolerances are more text records.
* Not kept as objects: polyline and multiline (lines), spline (beziers), hatch (many short lines, patterns too), radius,
  diameter and base point dimensions (lines and texts), groups (only a selection), fillet and chamfer (arc or line).
* A deleted object leaves nothing behind (`line-after-delete`).

## Symbols
Placed symbol, type 0x80: attributes 0 unless the option "Aktuelle Attribute" was on.
| off | type | what |
|---|---|---|
| 0x1c, 0x24 | double | insertion point |
| 0x2c, 0x34 | double | offset of the lower left corner from the insertion point (0,70 for a symbol whose corner is not its handle); not certain |
| 0x3c | double | rotation, radians |
| 0x50 | text | library name |
| 0x5a | u8 | cell in the library, from 0 |
| 0x5c, 0x64 | double | width, height as placed; negative when mirrored |
| 0x6c, 0x74 | double | scale in X and Y; Y is -1 when mirrored |
| 0x7c | u16 | **record number of the definition** (file offset / 128) |

Definition record, starts with 0x000b:
| off | type | what |
|---|---|---|
| 0x02 | text | library name |
| 0x0b | text | symbol name, 8 letters |
| 0x14 | u16 | cell, from 0 |
| 0x16 | u16 | record number of its first object |
| 0x18 | u16 | number of object records |
| 0x1a, 0x22 | double | width, height |
| 0x3c | u16 | how many times it is placed (`symbol-twice` has 2) |

Its objects are ordinary records with coordinates from the insertion point. One definition serves all placements.
In a library the definitions are in the slots from 0x200 on.

## Exports, for checking
VersaLINK writes DXF and IGES in inches: millimetres are multiplied by 0.03937, metres by 39.37, feet by 12. **Centimetres come
out as 0**: every coordinate in the DXF of `units-cm` is 0.0, a fault of VersaLINK. Its ASCII file has the numbers
unchanged and named fields (`CL:LN/RT/EL/WD`, `IN`, `DL`, `AX`, `AN`, `WH`, `NT`, `LV`, `PN`, `SC`, `LS`, `LW`).

Not worked out: most of 0x86 to 0x17f, 0x1a4 to 0x1bf and 0x226 to 0x37f in the header (current settings), 0x7e in a symbol.
