# FelixCAD 3.1b file formats

## What it writes
`SAVEAS` "Files of type": FLX 3.0, FLX 2.1, AutoCAD R12, R13, R14 DWG, DXF. With `FILEDIA` 0 the extension picks the format: `.FLX` = 3.0, `.DXF` = R12 ASCII (AC1009), `.DWG` = R12. `SAVEAS21` writes FLX 2.1. DWG headers: `AC1009`, `AC1012`, `AC1014`.
Side files: `NAME.BAK` (previous save), `NAME.FLK` (33-byte lock file, names date and account).
Every FLX stores full paths: its own folder and name, `C:\FELIX31\FONTS\TXT.FSH`, and after a hatch `C:\FELIX31\APPLIC\FCAD.PAT`.

## FLX 3.0 (and 2.1), little-endian
Worked out from the pairs in `../testdata/fine/` and checked with `tools/compare_listings.py`: every entity value there agrees with the program's own `entget` listing. Reader: `tools/read_flx.py`. Strings are a u16 length and that many Windows-1252 bytes. Points are three doubles. Angles are in degrees (the listings and DXF-style Lisp use radians).

**Header.** `00 04 'FCAD 97'` for 3.0, `00 02 'FCAD 24.05.95'` for 2.1; the rest is the same for both. At 0x28 are fourteen u32:

| At | Points to |
|---|---|
| 0x28 | settings |
| 0x2c | screen views (VPORT) |
| 0x30 | line types |
| 0x34 | layers |
| 0x38 | text styles |
| 0x3c | named views |
| 0x40 | named coordinate systems (UCS) |
| 0x44 | not used in any file here |
| 0x48 | application names for extended data |
| 0x4c | dimension styles |
| 0x50 | parts (blocks) |
| 0x54 | entities |
| 0x58, 0x5c | place (0x150) and length (0x3f88) of the thumbnail, a Windows DIB of 150 x 100 with 256 colours; length 0 in a file from PARTEXP |

`FFFFFFFF` means there is no such table. Each table starts with a u32 count.

**Values that change on every save.** Many records hold u32 addresses from the program's memory ("address" below). Two saves of the same drawing differ there. Skip them.

**Tables.**
- Line type: address, u16 status, address, u16 65, u16 number of dashes, double pattern length, address, u16 index, name, description, the dashes as doubles (negative = gap, 0 = dot).
- Layer: address, u16 status (1 frozen, 4 locked, 0x40 in use), i16 colour (negative = off), u16 line type index, u16 index, name.
- Text style: address, u16 status (4 = vertical), double height, width factor, slant, u16 backwards/upside down, double last height used, three u32, name, font path (plus the empty string for a second font, counted in the three u32).
- Named view: address, u16, doubles height, width, centre x y, direction, target, four more, u16 mode, name.
- UCS: address, u16, origin, X axis, Y axis, name.
- Application: address, u16, name.
- Dimension style: the DIM variables, then the name. Not decoded; the one in `dim-style.flx` begins at 0x47bc.
- Settings: no count. A list of the drawing variables in alphabetical order (`ANGBASE` ... ), each a u16, double, point or a string ended by a zero byte, so everything after a string moves with it. The reader gives those it knows. `CLAYER`, `CELTYPE` and `DIMSTYLE` are names, `CECOLOR` 256 is BYLAYER and 0 BYBLOCK. `ELEVATION`, `LTSCALE`, `LUNITS`, `LUPREC`, `INSBASE`, `LIMMIN/MAX` and `PDMODE` are in it.

**Entity.** u16 type, u16 flags, then in this order:

| Flag | Field |
|---|---|
| 0x01 | u16 layer index (absent: layer index 0) |
| 0x02 | u16 line type index (0xFFFE = BYBLOCK; absent: BYLAYER) |
| always | u64 handle |
| 0x08 | double thickness |
| 0x10 | u16 colour (0 = BYBLOCK; absent: BYLAYER) |
| 0x20 | u16 1: on the layout, not in the model |
| 0x40 | direction (extrusion): for each of x, y, z a byte 0 (zero) or 1 and a double |
| 0x80 | extended data: u32 count of items, then u16 code and value. 1000-1003 and 1005 string, 1010 point, 1040 double, 1070 u16, 1071 i32; the application name (1001) comes first and counts |

Then the body:
- 1 POINT: point, double angle.
- 2 LINE: two points.
- 3 CIRCLE: centre, radius. With a direction, the centre is in the tilted plane's own coordinates.
- 4 ARC: centre, radius, start, end. Always counter-clockwise; `arc-reversed` is stored like `arc`.
- 6 2DFACE: four corners (drawn 1-2-4-3). A triangle repeats a corner.
- 7 TEXT: point, height, address, angle, width factor, slant, address, u16 mirrored (2 backwards, 4 upside down), u16 horizontal (0 left, 1 centre, 2 right, 3 aligned, 4 middle, 5 fit), u16 vertical (0 baseline, 1 bottom, 2 middle, 3 top), alignment point, text, style name. The first point is always the lower left start; if horizontal or vertical is not 0 the alignment point is the one the user gave.
- 11 ATTDEF: as TEXT, but three addresses and a u32 with the flags (1 invisible, 2 constant, 4 verify, 8 preset) after the height; strings: value, tag, prompt, style.
- 13 POLYLINE: u16 1, unused point, u16 flags (1 closed, 2 curve fitted, 4 spline or tension curve, 8 3D, 16 mesh, 64 polyface), start and end width, five u16 (mesh M, N, their densities, curve type), address, u32 vertex count, vertices.
  - Vertex: u16 flags, the optional fields and handle of an entity (a thick polyline has 0x08 in each), u32 mask, point, then by mask bit: 1 start width, 2 end width, 4 bulge (doubles), 8 u16 vertex flags (8 made by the spline, 16 control point, 32 3D, 64 mesh, 128 polyface), 0x10 double tangent, 0x20 0x40 0x80 0x100 four i16 vertex numbers of a polyface face (negative = hidden edge).
  - RECTANGLE, NGON, ELLIPSE, CHAIN and RING are all POLYLINE. An ellipse is 31 straight pieces. A RING is two half circles with a width. TRAPEZOID makes four LINEs.
- 17 3DFACE: four corners, u16 hidden edges (1, 2, 4, 8).
- 18 DIMENSION: address (0 when the text is the measured one), 8 bytes, seven points (DXF 10, 11, 12, 13, 14, 15, 16), five doubles (40 leader, 50 angle, 51, 52 oblique, 53 text angle), 8 bytes, u16 type (0 turned, 1 aligned, 2 angular, 3 diameter, 4 radius, 5 angle by three points, 6 ordinate; +64 for the x ordinate; +128 text moved by hand), part name (`*D0`), style name, and the typed text only if the first u32 is not 0. The drawn lines, arrows and text are in the part `*D0`.
- 23 INSERT: u32 mask, point, u16 1 if attributes follow (mask 1), part name, then by mask bit: 4 X scale, 8 Y scale, 0x10 Z scale and a second copy of it, 0x20 angle, 0x400 u32 count and the attributes. Absent scale = 1. Bit 2 is always set. Each attribute: the entity's flags and fields, then as TEXT with two addresses and the u32 flags; strings: value, tag, style.
- 26 VIEWPORT: centre, width, height, u16 status, u16 number, then its view. The first on a layout is the layout's own screen.

**Part.** u32 mask, u16 flags (mask 0x10), name (0x20), file name (0x80, external part), second name (0x40), u32 count, entities. Coordinates are relative to the base point; there is no base point field. Flags: 1 made by the program (`*D0`, `*X0`), 2 has attributes, 4 external, 0x40 in use. An external part holds one TEXT `XREF:` and the path; the program puts the real contents in after loading.

**Hatch.** An outline entity with `FCAD` extended data (`BORDER`, handle of the hatch), and an INSERT of a part `*X0` with the lines, whose extended data holds `HATCH`, the pattern name, the pattern file, factor and angle (radians). An exploded hatch is just lines.

**After the entities.** `GroupDic`, 00, six bytes, u32 count of groups: name, u16 2, description, u32 count, u64 handles. Then `AppDataDic`. A file from PARTEXP ends after the last entity.

## FLX 2.1
Same records. **It loses a drawing that has a layout:** `SAVEAS21` of the four layout drawings (`viewport`, `viewport-model`, `viewports-two`, `paper-space-line`) writes an entity count of 0, though the FLX 3.0 and DWG of the same drawing are full. Not a fault of the reader.

## Compared with FelixCAD 5 (`00 09`, `programs/felixcad/new/format.md`)
| | 3.1b (`00 04`) | 5 (`00 09`) |
|---|---|---|
| Offset table at 0x28, thumbnail | same | same |
| Table names in the file (`#RM_LayeR` ...) | none | yes |
| Handle in an entity | u64 | u32, followed by a u32 of attributes |
| Flat polyline | type 13, a full record per vertex | type 28, compact |
| 3D polyline | type 13 | type 13 |
| Types 1, 2, 3, 4, 6, 7, 18, 23, 26 | same numbers | same numbers |

## Open
The dimension style record; the rest of the screen view record (VPORT) and of the settings; the two bytes after `GroupDic`.
