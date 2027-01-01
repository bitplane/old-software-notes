# IBM CAD drawing format

These observations are for native DWG version 3.0 written by IBM CAD/3SX 3.0.1 for DOS. The tested OS/2 sample drawings have the same file version. The existing survey describes 1,024-byte blocks and a view, detail, shape hierarchy. The paired DOS drawings confirm that layout and identify the fields below.

Offsets are decimal unless prefixed with 0x. Multi-byte values are little-endian.

## Header and tables

- The header starts with 01 00 00 00. ACCORD starts at 6, IBM CAD at 22, and VER. 3.0 at 54.
- Eight 32-bit integers start at 0x100. They give the first view block, view count, detail count, shape count, geometry record count, name record count, layer record count, and a final count consistent with attribute records. The first view block is 8 in our drawings and 12 or 13 in the larger OS/2 examples.
- Read the tables in that order, starting each on a 1,024-byte boundary. The strides for views, details, shapes, geometry and names are 128, 128, 64, 128 and 128 bytes. The layer records have a 128-byte stride. Assigning the same stride to the last counted group leaves one terminal block in the larger attribute-bearing LAB and USAMAP samples. The meanings of those records remain unverified. In the blank and small fixtures, one terminal block remains after those tables.
- The view and detail tables expand from one to two records in VIEWS.DWG. The name records contain a 16-bit ID at 0, a type byte at 5, and a space-padded 52-byte name at 52. Type 8 identifies views and 9 identifies layers.

## Shape and geometry records

Checked against typed numbers with `tools/check-fine.py` over `../testdata/fine` (396 checks, all agree).

Shape record, 64 bytes:

| Offset | Type | Meaning |
| --- | --- | --- |
| 0 | u16 | detail (pattern) id |
| 4 | u16 | low byte: kind. High byte: role inside a dimension or leader |
| 6 | u16 | next shape, 1-based; 0 for the last |
| 10 | u16 | first geometry record, 1-based |
| 24 | u8 | color: 1 white, 2 red, 3 green, 4 blue, 5 yellow, 6 cyan, 7 magenta, 8 dark blue, 9 orange, 10 purple, 11 dark green, 12 turquoise, 13 mustard, 14 gray, 15 brown |
| 27 | u8 | line type: 1 solid, 2 long dash, 3 medium dash, 4 short dash, 5 dash-dot, 6 dotted, 7 phantom, 8 center, 23 break line |
| 28 | u8 | 1 when solid filled |
| 30 | f32 | line width |
| 34 | u16 | layer id (the name table's type-9 id) |
| 38 | u8 | fill color; stays after Un-fill |
| 40 | 4 x f32 | ymax, xmax, ymin, xmin |

Kinds: 1 line or path, 2 circle, 3 text, 4 dimension or leader line, 5 hatch, 7 image, 8 polygon, 9 ellipse, 10 arc, 11 dimension or leader text, 12 spline, 13 point. A circle converted to lines has kind 1 with role 1.

Roles seen (high byte) for kind 4: 1 and 2 extension lines, 4 arrows and leader, 8 dimension line, 16 box, 32 balloon, 64 datum frame. For kind 11: 0 leader text, 1 value, 3 alternate units, 4 lower limit, 6 prefix, 7 suffix, 32 and 64 upper and lower tolerance. The roles of kind 4 are read from the geometry of a few drawings.

Geometry record, 128 bytes: u16 at 0 is the next record of a chain (0 ends it). From offset 8, six tuples of 18 bytes: u16 code, f64 x, f64 y; code 0 ends the list.

- Code 2 moves with the pen up, 4 draws. An erased middle segment of a path is a 2 inside the shape.
- Code 3 opens a circle, arc, ellipse or polygon with its center. The next tuple (2) is the circle or arc's start point, the ellipse's axis point or the polygon's radius point. The rest trace the curve. Arcs are stored counter-clockwise, whatever the order of picking.
- Spline: a first code-3 tuple holds the initial and final tangent angles in degrees (not a point), then the typed points.
- Hatch lines are stored as 2/4 pairs in the hatch shape's own chain; the outline is a separate shape.

Text geometry record (kinds 3 and 11):

| Offset | Type | Meaning |
| --- | --- | --- |
| 10, 18 | f64 | anchor x, y |
| 40 | u8 | justification: high nibble 0 bottom, 1 center, 2 top; low nibble 0 left, 1 center, 2 right |
| 41 | u8 | character count (typed text: length + 1, the extra one is a space) |
| 42 | f32 | rotation, degrees |
| 46 | f32 | character width |
| 50 | f32 | character height |
| 54 | f32 | slant, degrees |
| 66 | 8 bytes | font name, space or zero padded |
| 86 | bytes | text, code page 437. A long string goes on at offset 10 of the next record |

Bytes after the counted text can hold leftovers of earlier strings.

Coordinates are stored in the drawing's own unit: millimetres and metres drawings hold millimetres and metres; a feet-inch-fraction drawing holds inches. The byte at file offset 0x846 was 2 for inches, 4 feet-inch-fraction, 7 millimetres, 9 metres (other units not tried).

Names: type 6 is a placed symbol's name, 8 a view, 9 a layer. Drawing notes are plain text further into the file (offset 4096 in our example, 64 bytes a note). Save Drawing and Compress+Save gave byte-identical files for a fresh drawing.

The [reader](tools/ibm-cad-dwg.py) follows the chains and returns these fields as JSON. Not decoded: view transforms and points of reference, dimension association records, the attribute-table records, the settings block apart from the unit byte, symbol libraries.

## File inspection

The DOS program copies fixed publisher signatures from its working database into the status blocks. Compressed drawings also retain stock settings. The newly drawn files were checked for local paths and user fields. Supplied sample drawings stayed in the private work folder.

LINEA and LINEB differ in exactly two bytes. One is in the X bound and the other is in the final X coordinate. The red, green and short-dash versions change only the relevant shape byte and its matching default in the settings block. The ordinary plate save keeps six extra blocks and starts its geometry tables later. The compressed and ordinary saves render the same outline, holes and witness line on restart.

## Additional DOS fixtures

The second set in [testdata](../testdata/README.md) adds these independently reopened cases. The existing reader still describes unconfirmed geometry as raw records or shape codes.

- ARC90 uses kind 10 (arc); CIRCLE uses kind 2. ELLIPSE uses kind 9 and SPLINE uses kind 12. IMAGE uses kind 7 and stores the basename `PROFILE.TIF`; the placed image rendered when that file was present in the configured Images directory.
- BASEBOX, FILL, DBOX and ROUNDED all use kind 1. OFFSET has two separate records of that kind for its inner and outer boundaries. DBOX has two geometry records attached to one shape. ROUNDED stores straight segments around the fillet.
- PATTERN has one view, two detail records and one layer. LAYER has one view and two layer records, with separate type-9 name entries for LAYER 1 and LAYER 2. NAMED adds the BASE name to the line shape. SYMBOL and SYMRAW have type-6 name entries for their RAMP instances. The ordinary save can retain the preceding drawing path in its working settings.
- LINEDIM has separate shape codes 260, 516, 2052, 1028 and 267 for the associated dimension, plus the type-1 box. LEADER has type 1028 for the arrow and line and type 11 for the label. The plotted linear size is 3.000.
- PARTS.SYM starts with `ACCORD SYMBOLS` at offset 6 and `VER. 3.0` at offset 54. The library was made with Files → Symbol File and Draw → Symbol → Save Symbol. It has a single original entry named RAMP.
- PROFILE.TIF is a little-endian palette TIFF at 527 × 426 pixels, 8 bits per pixel and about 75 pixels per inch. LABEL.TXT is six bytes including CRLF. Both were exported and imported by the DOS editor.
