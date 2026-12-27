# IBM CAD drawing format

These observations are for native DWG version 3.0 written by IBM CAD/3SX 3.0.1 for DOS. The tested OS/2 sample drawings have the same file version. The existing survey describes 1,024-byte blocks and a view, detail, shape hierarchy. The paired DOS drawings confirm that layout and identify the fields below.

Offsets are decimal unless prefixed with 0x. Multi-byte values are little-endian.

## Header and tables

- The header starts with 01 00 00 00. ACCORD starts at 6, IBM CAD at 22, and VER. 3.0 at 54.
- Eight 32-bit integers start at 0x100. They give the first view block, view count, detail count, shape count, geometry record count, name record count, layer record count, and a final count consistent with attribute records. The first view block is 8 in our drawings and 12 or 13 in the larger OS/2 examples.
- Read the tables in that order, starting each on a 1,024-byte boundary. The strides for views, details, shapes, geometry and names are 128, 128, 64, 128 and 128 bytes. The layer records have a 128-byte stride. Assigning the same stride to the last counted group leaves one terminal block in the larger attribute-bearing LAB and USAMAP samples. The meanings of those records remain unverified. In the blank and small fixtures, one terminal block remains after those tables.
- The view and detail tables expand from one to two records in VIEWS.DWG. The name records contain a 16-bit ID at 0, a type byte at 5, and a space-padded 52-byte name at 52. Type 8 identifies views and 9 identifies layers.

## Shape and geometry records

- In each 64-byte shape record, offset 0 holds the detail ID, offset 4 the 16-bit shape kind, and offset 10 the one-based first geometry record ID. Observed kinds include 1 for a line or box path, 2 for a circular shape, 3 for text, 5 for hatch, 8 for polygon, and 13 for point.
- Byte 24 is 1 for white, 2 for red and 3 for green in the same-line fixtures. The coordinate geometry is identical across those colors. Byte 27 is 1 for solid and 4 for short dash.
- Four 32-bit floats from offset 40 store the bounds in ymax, xmax, ymin, xmin order. The line endpoint change moves xmax. The circle radius change moves all four bounds.
- In a path geometry record, the first point begins at offset 8. Each 18-byte tuple contains a 16-bit operation and two doubles. A line has operation 2 at the start and 4 at the end. A box has one operation 2 followed by four operation 4 vertices, the last repeating the start. A point has one operation 2.
- Both circle fixtures have operation 3 for the center and 2 for a point on the circumference. The later operation 4 tuples trace the circle with straight segments. In both fixtures the nonzero first word of the geometry record refers to the continuation. The first circle points preserve the exact radius independently of the displayed polyline.
- The short text fixture stores the insertion X and Y as doubles at 10 and 18, a font field at 66, and the text beginning at 86.

The [reader](tools/ibm-cad-dwg.py) lists the tables and the confirmed fields as JSON. For points it reports the first geometry record. For text it reports the first payload. Arcs and circles share a shape kind, so it reports center and radius candidates. View transforms, continuation rules and specialized shape types need further comparisons. The reader accepts version 3.0. It walked the tables of all 15 original fixtures and all seven tested manufacturer drawings. The manufacturer drawings include shapes that the reader labels or leaves as raw records without reconstructing their full geometry.

## File inspection

The DOS program copies fixed publisher signatures from its working database into the status blocks. Compressed drawings also retain stock settings. The newly drawn files were checked for local paths and user fields. Supplied sample drawings stayed in the private work folder.

LINEA and LINEB differ in exactly two bytes. One is in the X bound and the other is in the final X coordinate. The red, green and short-dash versions change only the relevant shape byte and its matching default in the settings block. The ordinary plate save keeps six extra blocks and starts its geometry tables later. The compressed and ordinary saves render the same outline, holes and witness line on restart.

## Additional DOS fixtures

The second set in [testdata](../testdata/README.md) adds these independently reopened cases. The existing reader still describes unconfirmed geometry as raw records or shape codes.

- ARC90 uses kind 2, like CIRCLE. The bounds and rendered sweep separate the arc from a full circle. ELLIPSE uses kind 9 and SPLINE uses kind 12. IMAGE uses kind 7 and stores the basename `PROFILE.TIF`; the placed image rendered when that file was present in the configured Images directory.
- BASEBOX, FILL, DBOX and ROUNDED all use kind 1. OFFSET has two separate records of that kind for its inner and outer boundaries. DBOX has two geometry records attached to one shape. ROUNDED stores straight segments around the fillet.
- PATTERN has one view, two detail records and one layer. LAYER has one view and two layer records, with separate type-9 name entries for LAYER 1 and LAYER 2. NAMED adds the BASE name to the line shape. SYMBOL and SYMRAW have type-6 name entries for their RAMP instances. The ordinary save can retain the preceding drawing path in its working settings.
- LINEDIM has separate shape codes 260, 516, 2052, 1028 and 267 for the associated dimension, plus the type-1 box. LEADER has type 1028 for the arrow and line and type 11 for the label. The plotted linear size is 3.000.
- PARTS.SYM starts with `ACCORD SYMBOLS` at offset 6 and `VER. 3.0` at offset 54. The library was made with Files → Symbol File and Draw → Symbol → Save Symbol. It has a single original entry named RAMP.
- PROFILE.TIF is a little-endian palette TIFF at 527 × 426 pixels, 8 bits per pixel and about 75 pixels per inch. LABEL.TXT is six bytes including CRLF. Both were exported and imported by the DOS editor.
