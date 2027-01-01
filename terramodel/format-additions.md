# Terramodel project (.pro), DBVersion 9.00

Worked out from our own drawings in `../testdata/fine/` (each named change has a pair there). Reader: `tools/tmread.py`.
All numbers little-endian. Offsets are from the start of the thing described.

## File
`TERRAMODEL Project File, DBVersion 9.00\r\n\x1a`, then binary: project settings and tables (about 24 kB), then the object records, then filler (`PFD-PFD-...`) and index data.
An empty project is about 25 kB. The previous save is kept as `.~pr`. **Deleted objects are not in the file after a save** (`line-deleted.pro` has no object record).
`8 bytes 49 4d 27 dd e2 37 29 c6` is the double about -9.99e29, which means "no elevation".

## Object record
Records follow each other. 18 bytes of header, then the body.

| off | type | meaning |
|---|---|---|
| 0 | u32 | record number, from 1 |
| 4 | u8 | flags: 0x40 set in all; 0x20 seen on changed, coloured, named, dashed, splined plines (not a test for any one of them) |
| 5 | u8 | type: 0x02 point, 0x06 polyline, 0x08 text, 0x0a set, 0x14 block reference |
| 6 | u16 | count (vertices, set members, text length) |
| 8 | u16 | group (a dimension's text and four lines share one) |
| 10 | u16 | layer index, in order of creation (0 = "0") |
| 12 | u8 | linetype index: 0 SOLID, 1 = second entry of the linetype table, ... |
| 13 | u8 | colour 0-63 (15 yellow) |
| 14 | u32 | 0 |

### Polyline (0x06); also box, polygon, circle, arc, building, parabola, plot box, leader, dimension lines
| off | meaning |
|---|---|
| 0 | u32 0x10000143; 0x30000143 for a B-spline |
| 4 | u32 0 |
| 8 | u16 name length L, then the name (`WALL-A`, or `DIM_X_1`, `DIM_L_1` in dimensions) |
| 10+L | 8 bytes 0 |
| 18+L | f64 elevation of the whole polyline (Modify > Elevation; vertices have none: typed `N,E,Z` loses Z) |
| 26+L | count vertices of 22 bytes: f64 east, f64 north, f32 radius, u16 type |

Vertex type: 1 plain; 5 curve (the vertex is the tangent intersection and the radius rounds it; a circle is a 6-vertex polyline, a square round the centre); 4 B-spline (also the splined leader); 6 Overhauser spline (u32 at 0 stays 0x10000143).

### Point (0x02)
u32 subtype: `01 08 00 00` unnamed, `81 10 00 00` named; +4 f64 east, +12 f64 north, +20 f64 elevation, +28 u32 0x08000000 | point number; named only: +32 u16 length, +34 name.

### Set (0x0a)
A few bytes of flags (7 in an open set, 16 after Close set), then count u32 references 0x08000000 | point number. A closed set repeats its first reference at the end. The points are ordinary point records; the set record comes after its first two points.

### Text (0x08), seen in dimensions only
+0 u32 0x00000204; +4 f64 east, +12 f64 north, +20 f64 elevation; +28 f32 height (5.0); +32 f32 0, 1.0, -0.0, 5.0, 33.33 (not identified); +52 u32 0; +56 u32 0x09000003 (not identified); +60 the text (count bytes, no NUL), then u32 = count.

### Block reference (0x14)
+0 u32 0x1000020a; +4 f64 east, +12 f64 north, +20 f64 elevation; +28 f64 rotation in degrees, **negative for clockwise** (typed 30 gives -30.0); +52, +60, +68 f64 scale x (east), y (north), z; +80 block name, NUL.
Insert's single Scale sets x, y and z. Modify > Scale with X 2, Y 0.5 changes x and y; X -1 mirrors.

### Block definition
Not a normal record: stored after the object records with its name (`SQC`), and its own copies of the geometry in coordinates relative to the block origin (box corners come out as 0 and 10). Its layout differs from the records above and is **not decoded**. The name comes with what looks like leftover memory (program folder paths `C:\tm2\...`).

## Tables
- **Layers**: 50-byte entries, the first (`0`) found by the reader's pattern: name[16] (padding is leftover memory), +16 u16 colour, +18 u16 status (0x24 normal; bit 0x04 visible: hidden = 0x20; bit 0x08 locked: 0x2c), +20 u16 point colour, +26 ff x 8. Pairs: `two-layers`, `layer-hidden`, `layer-locked`, `layer-renamed`.
- **Linetypes**: `ff ff`, u16 number (1 SOLID), f64 pattern length, u32 segment count, name. An object's linetype byte is number - 1.
- **Project information**: description and draftsperson are plain text (`project-info.pro`: offsets 3464 and 15533).
- **Units**: in `units-meters.pro` against `line.pro`, the byte at 11570 is 1 (0 in feet) and the letters at 12650 read `M` instead of `E`. Coordinates are stored as typed.

## Older notes
Files also differ in many places after any save (view, undo data, times), so compare records, not offsets.
