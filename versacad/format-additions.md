# VersaCAD 5.3 drawing files (.2D)

Worked out from the drawings in `../testdata/` (made with VersaCAD Design 5.3). Reader: `tools/read2d.py`
(`python3 -I read2d.py FILE.2D [--svg OUT.svg]`). Its output drawn at the new-workfile view matched the
program's screen for every test drawing without text (within 3 dots), and for the dimension lines and arcs checked
(arrowheads, slashes and the gap in an angular arc are not drawn).

All numbers little-endian. Doubles are IEEE 64-bit, floats 32-bit. The file is an array of **128-byte records**,
padded to a multiple of 512 bytes. Coordinates are in drawing units (inches here), Y up, angles in radians
counterclockwise.

## Record 0: header (16-bit words)

| word | value |
|---|---|
| 0 | 0x0800 |
| 1 | 52 (format version) |
| 2 | number of header records H (7 in new drawings, plus one for each saved window; 10 and 17 in shipped samples) |
| 3 | number of drawing object records N (a text of 30 characters or more takes two) |
| 4 | number of symbol definitions S |
| 5 | number of records belonging to symbol definitions' contents |
| 6, 7 | unknown |

Records 1..H-1 hold the workfile's settings (next section).

Then N object records (in the order added), then S definition headers, then the definitions' objects.

## Settings records (H = 7)

Each starts with a u16 tag (0x1000 x record number: bytes `00 10`, `00 18`, `00 20`, ...); offsets are from the start
of the record. Found by saving drawings that differ in one setting (`UN*`, `UNSET`, `BASE60`, `SWSCENE`/`SWOFF`,
`DIM*` in testdata).

| record @offset | type | setting |
|---|---|---|
| 1 @02, 0A, 12, 1A | 4 doubles | current window: left, right, bottom, top (new: 0, 30, 0, 22.156) |
| 1 @22, 2A, 32, 3A | 4 doubles | base window, same order |
| 7.. | record | one per saved window (Window > Save): u16 tag 0x4800, 4 doubles @02 (left, right, bottom, top), name NUL ended @22 |
| 2 @02, 14 | doubles | grid X spacing, Y spacing |
| 2 @12, 24 | u16 | grid X divisions, Y divisions |
| 2 @26 | double | snap increment (0.25) |
| 2 @2E | double | rotation increment, radians |
| 2 @36, 3E | doubles | symbol scale (both changed together) |
| 2 @46 | u16 | angle display: 0 decimal, 1 min/sec (1 by order of the menu, not saved here), 2 bearing |
| 2 @48 | u16 | coordinate display: 0 absolute, 1 relative (by order), 2 polar |
| 2 @4A | u16 | drawing units: 0 user defined, 1 inches, 2 inches as feet, 3 inches decimal, 4 feet, 5 feet as inches, 6 feet decimal, 7 miles, 8 millimetres, 9 metres, 10 kilometres |
| 2 @4C | u16 | equivalent unit of the user unit (same codes; kept even when unused) |
| 2 @4E | double | equivalent factor (3 for yards with feet) |
| 2 @5E | char[] | user unit abbreviation, NUL ended ("ud", "yd") |
| 3 @02 | u16 | switches, bit set = Yes: 0x8000 marker, 0x4000 template, 0x2000 grids, 0x0400 hatch, 0x0080 symbols, 0x0040 outline, 0x0020 reverse sketch, 0x0010 text upright, 0x0008 words, 0x0002 fat lines (other bits unknown) |
| 3 @04 | bits | bit 0 = "all levels" switch, bit n = level n shown (byte 0 bit 0 first) |
| 4 @02.. | u16 | current level, colour (@04), pen (@06), density (@08), width (@0A), style (@0C); Z floats @12, @16; text width, height doubles @1A, @22; group name @3A |
| 5 @70 | u16 | dimension linear units: 0 decimal, 1 inch, 2 feet |
| 5 @72 | u16 | angular units: 0 decimal, 1 degrees/minutes/seconds |
| 5 @74 | u16 | bits 13-15 linear precision, 10-12 angular precision, 6-8 linear marker, 2-4 angular marker, bit 1 linear break, bit 0 angular break |
| 5 @76 | u16 | 0x8000 linear lock, 0x2000 linear center (0xF008 by default; other bits not tested) |
| 5 @78 | u16 | 0x8000 linear outside; 0x0040 X axis, 0x0080 Y axis; 0x0800 set after a chain (0x3000 by default) |

Markers: 0 none, 1 arrows without extensions, 2 forward slashes without, 3 back slashes without, 4 forward slashes
with, 5 back slashes with, 6 arrows with extensions.

Header word 7 changes from save to save; meaning unknown.

## Long text

A text of up to 29 characters is held in its own record. From 30 characters (72 is the most the input line takes) the
length byte at 0x61 is **0x80 + length**, the record holds no characters, and the **next record** holds them from
byte 2, NUL ended: byte 0 = 0, byte 1 = 0x44 (an ordinary object has 0x64). The rest of that record is leftovers. It
counts in N. (`fine/TEXT29`, `TEXT30`, `TEXTLONG`.)

## Object record

| offset | type | meaning |
|---|---|---|
| 0x00 | u8 | 0; bit 0x80 set on an object inside a symbol definition |
| 0x01 | u8 | 0x64; bit 0 = template (0x65; line style is then 8) |
| 0x02 | u8 | level (1-250) |
| 0x03 | u8 | low 4 bits density (1-15); 0x10 arrow; 0x40 marker |
| 0x04 | u8 | line width |
| 0x05 | u8 | pen |
| 0x06 | u8 | 0 |
| 0x07 | u8 | line style |
| 0x14, 0x18 | float, float | Z top, Z bottom |
| 0x1C, 0x24 | double, double | x, y: start, corner, centre, position |
| 0x2C, 0x34 | double, double | extra handle point (Modify > Handle), offset from (x, y) in the object's own unrotated frame; 0, 0 if none |
| 0x3C | double | rotation |
| 0x44 | char[8] | group name, NUL ended ("new" by default; bytes after the NUL are leftovers) |
| 0x4E | u16 | **colour × 16 + type** |
| 0x50... | | by type |

| type | object | fields |
|---|---|---|
| 1 | line | 0x50 dx, 0x58 dy (second end minus first); u16 @0x60 = hatch set number for a hatch line, 0 for an ordinary line. Multilines and their caps are saved as separate lines |
| 2 | rectangle | 0x50 width, 0x58 height along axes turned by the rotation from corner (x, y); either may be negative |
| 3 | circle, arc, ellipse | 0x50 x radius, 0x58 y radius, 0x60 start angle, 0x68 end angle (equal = full), u32 @0x70 bit 0x40000000 = runs clockwise from start to end |
| 3 | regular polygon | same, with u32 @0x70 = 0x80000000 + number of sides; radii = circumradius; first vertex at the rotation angle |
| 4 | text | (x, y) lower left; 0x50 character width, 0x58 height (doubles); u8 font @0x60, u8 length @0x61, characters from 0x62. Drawn length = width x (1.5 n - 0.5) |
| 5 | linear dimension | see Dimensions below |
| 6 | Bezier | three points relative to (x, y): doubles @0x50/58 (control 1), 0x60/68 (control 2), 0x70/78 (end). A spline is saved as one Bezier per span |
| 7 | point | (x, y); arrow and marker bits give the three looks |
| 8 | symbol placed | below |
| 9 | angular dimension | see Dimensions below |

Guide lines are not saved. Deleted objects (Modify > Delete) are not saved either (`fine/DELLINE`). A user origin
(F3) changes only what is typed and shown: stored coordinates stay in world units (`fine/ORIGIN`: typed (1,1) with
the origin at (10,5), stored (11,6)). Objects are stored in the order added (`fine/ORDERLC`, `ORDERCL`).

What editing leaves in a file (no new record types): Fillet = the two lines shortened or lengthened plus an arc
(type 3; the clockwise bit tells which way it runs); Chamfer = two lines trimmed plus a third line; Parallel of a
circle = a second circle (start and end angle equal but not zero); Explode = a rectangle becomes 4 lines, a circle
180 short lines, an arc or Bezier likewise straight lines only; a trimmed line may be stored from its other end.

## Hatching and groups

A hatch is not an object: every hatch line is stored as an ordinary line (type 1) with the current properties and the
hatch set number at 0x60. The boundary, spacing, angle and shift are not stored in the drawing. Deleted hatch sets
are not saved. (Set numbers also seen in the shipped CABIN sample.)

A "group" is only the 7-character name at 0x44 on each object (stored in lower case when typed in capitals in Group >
Properties here). The working selection built with Group > Build is not saved. Group copies, mirrors and rotations
are plain objects. An isometric view (Group > View) is plain lines and rotated ellipses (a rectangle becomes 4
lines).

## Symbols

A placed symbol carries its objects with it: the drawing does not need the library to open.

Placed with **Global** (Add > Symbol, G), the placed symbol's record also has level, density, width, pen, style, group
name and colour filled in (the current ones), and the definition's objects keep their own (`fine/SYMGLOB`, which shows
in the global colour; `SYMBASE` has zeros there).

Placed symbol (type 8, the other property bytes zero): (x, y) = where the symbol's own origin lands;
0x2C, 0x34 doubles = handle offset (scaled); 0x3C rotation; 0x50 library name (char[8]+NUL); 0x5B, 0x63 doubles
= width and height of its box; 0x6B, 0x73 doubles = X and Y scale factors; u16 @0x7B = record number of its
definition header. Mirroring is stored as rotation + pi with a negative Y factor.

A point (u, v) of the definition lands at `(x, y) + R(rotation) · (sx·u, sy·v)`.

Definition header (byte 1 = 0x58): library name @0x02, symbol name @0x0B (e.g. "s3"), u16 @0x14 symbol number
(from 0), u16 @0x16 record number of its first object, u16 @0x18 number of objects.

## Symbol libraries (.2DL)

Same 128-byte records; the file is not padded to 512 bytes. Header words: 0x0800, 52, 0, 0, E = 4 + last used box,
R = record after the last object in use, B = number of boxes (10 in a new library of ours, 100 in DEMOLIB). Records
1-3 are zero. Record 3 + n is box n (all zero if empty), for n = 1..B; the objects start at record 4 + B. A file can
be longer than R records (DEMOLIB: presumably space left by editing; Library > Crunch not tested on it).

Box record = the definition header above (byte 1 = 0x58, names, number, first record, count), plus: 0x1A, 0x22
doubles = width and height of the symbol's box; 0x2A, 0x32 doubles = handle, from the box's lower left corner.
Objects are ordinary object records with coordinates from that lower left corner; the first object of each
definition has bit 0x02 of byte 1 set (0x66), and byte 0 is 0x80 on the others (except the file's first object).
The u16s from 0x3A are not worked out. Checked on MYLIB (testdata) and the shipped CABIN and DEMOLIB.

A placed symbol's (x, y) in a drawing is where that lower left corner lands, and 0x2C/0x34 is the handle measured
from it, so the point the user clicked is (x, y) + R(rotation) · handle.

## Dimensions

The dimension text object is turned to lie along the dimension line. A dimension is two objects: the dimension record (type 5 or 9) followed by a text object (type 4) holding the number
as typed or computed (`10.0000`, `10"`, `18.5/16"` = 18 5/16", `1'-6.5/16"`, `49.23'55.20"`). The text is not
linked to the dimension by any field seen. Properties (level, colour, ...) are those current when it was made.

Linear (type 5); (x, y) = first measured point:

| offset | type | meaning |
|---|---|---|
| 0x50, 0x58 | doubles | second point minus first |
| 0x60 | double | depth: dimension line's offset from the first point (perpendicular to p1-p2 for true angle; its Y for an X-axis dimension, its X for Y-axis), signed, positive to the left / up / right |
| 0x68 | double | half the Break gap: text width w x (0.75 n + 0.25) for n characters (half the text plus half a character); with text rotated 90 degrees it was 0.25, the text height |
| 0x70 | double | half the measured distance (plus 2.5e-6 for some values) |
| 0x78 | u16 | 0x8000 X axis, 0x4000 Y axis, 0x2000 first extension, 0x1000 second extension, 0x0800 break, 0x0400 outside, bits 6-8 marker |

In a chain or baseline, a shared extension line's bit is set in only one of the records.

Angular (type 9); (x, y) = first endpoint, angle @0x3C = direction of the first side (vertex to first endpoint):

| offset | type | meaning |
|---|---|---|
| 0x50, 0x58 | doubles | second point minus first, in a frame turned by @0x3C |
| 0x60 | double | arc radius minus the next field (0 or more) |
| 0x68 | double | distance vertex to first endpoint; vertex = (x, y) - this x (cos, sin) of @0x3C; arc radius = 0x60 + 0x68 |
| 0x70 | float | angle swept, radians, counterclockwise from first side (the unreversed angle) |
| 0x74 | float | not understood |
| 0x78 | float | angle of the text, radians from the first side (mid angle; about 0.001 more) |
| 0x7C | u16 | 0x8000 first extension, 0x4000 second, 0x2000 break, 0x0100 direction reversed (arc is the other way round), bits 9-11 marker |

## Not covered
Header word 7, settings bits not listed, parts of the `.2DL` box record, angular "outside".

# 3D scenes (.3D) - first pass

Reader: `tools/read3d.py FILE.3D [-v]`. Checked against the typed coordinates of the drawings in testdata.

- The file is a run of **32-byte records**, each starting with a u16 type (little-endian). Unused tail bytes of a
  record hold leftovers. Record 0 is type 1 (header), u16 at +2 = 53 (version 5.3). Type names, from the program's
  debugging messages: header, points, object, object names, polygons, lines, object header, levels, object and
  system defaults, grids, units, window, free.
- Type 2, point: 3 doubles at +2 (X, Y, Z).
- Type 4, object name: u16 points @2, u16 polygons @4, object name @6 (8 bytes), group name @14 (8 bytes).
  The record before it (type 18, object header): u16 points @2, polygons @4, **colour @6**, @8 = level (7 in `fine/B3LEVEL7.3D`), then
  a float 1.0 @14 (density?).
- After the name come **6 point records holding a 4x4 matrix**, row by row (first 16 of the 18 doubles): rows
  0-2 are the images of the local X, Y and Z axes, row 3 the position, last column 0 0 0 1. Move changes row 3,
  Rotate and Scale change rows 0-2; the vertices are not rewritten. world = x*row0 + y*row1 + z*row2 + row3.
- Then the object's vertices, one point record each, in local coordinates.
- Then for each polygon a type 5 record (u16 number of lines @2) and type 6 record(s): up to five lines per
  record, each 3 u16 (first vertex, second vertex, hole), vertex numbers from 0 within the object.
- **Objects transferred from the Create editor** differ: the name record (type 4) has 0 points and 0 polygons (take
  the counts from the type 18 record before it), the type 18 colour is 0xFFFF, and **each type 5 record holds its
  polygon's colour** as u16 @10 (0 in the four ready-made solids, which use the object's colour). A polygon may have
  any number of lines up to the editor's surface type (6 seen).
- A saved window (F7 > Save) adds three records: one of type 17 with the name at +0x14 and a double at +0x0C
  (1.0472 = the 60 degree lens), then two point records, eye (0, 0, 86.603) and centre (0, 0, 0) for a plan view
  (`fine/B3VIEW.3D`).
- Not decoded: the records before the first object (view, windows, screen groups, settings), links between
  records, sheer.

# 3D object files (.3DO, the Create editor's Filer > Save)

Reader: `tools/read3do.py FILE.3DO`. 32-byte records with a u16 type, like .3D, but its own numbering.

- Header: u16 version (50), u16 0, u16 points @4, u16 surfaces @6, u16 objects @8.
- The first 512 bytes are the header and the editor's settings (seen there as doubles: increment 0.25, rotation
  pi/2, coalesce range 1/64 three times, view values). Points start at offset 0x200.
- Type 16, point: 3 doubles at **+4** (not +2 as in .3D).
- Type 18, object: name @2 (8 bytes), group name @10 (8 bytes).
- Type 19, surface: u16 corners @4, u16 colour @8. Followed by type 20: up to 15 u16 point numbers from 1 (only
  6 seen; continuation records are assumed for more than 15). A surface of 2 corners is a line.
- Type 17 and the other words are not decoded. Unused record tails hold leftovers.

# Shade files (.SHD)

Reader: `tools/readshd.py`. The polygons of one view in screen coordinates, the same kind of file from Display >
Hidden and Display > Shade. u16 view height (531), u16 width (719), float (0.7385, meaning unknown), then per
polygon: u16 corners, u16 colour, float brightness 0..1, corners x float x, float y (y up, in the screen units of
the 2D export). 8 bytes are left over at the end (not decoded).

# 2D drawings exported from 3D

Ordinary `.2D` files. Wireframe/Backface/Hidden exports are lines in screen units; Orthograph exports are in model
units and keep each line's two heights in Z top / Z bottom; the group name is kept ("new").
