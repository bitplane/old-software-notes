# .TCD format (from these test drawings; little-endian)

The first ~24.5 KB are header, settings and data copied from the base drawing CAD4BHV.TCD (strings: program
name, date, own path, macro variables). Element records follow at the end.

## Element record
| offset | size | meaning |
|---|---|---|
| 0 | u8 | type: 2 line, 3 circle/arc, 4 ellipse/arc, 10 hatch area, 12 text, 13 dimension/group, 20 group: spline or placed symbol (a symbol's body holds its name) |
| 1 | u8 | 2 (seen always) |
| 2 | u16 | record length including these 4 bytes |
| 4 | u8 | pen*8 + line type (pen 1-8, type 1-6); 0x21 = pen 4 solid |
| 5 | 5 bytes | 00 00 01 00 00 on drawn elements |
| 10 | 4 f64 | bounding box xmin, ymin, xmax, ymax (mm, with tiny rounding padding) |
| 42 | u32 | running number of the element |
| 46 | ... | geometry |

- line: x, y, dx, dy (start and offset to the end)
- circle/arc: cx, cy, r, start, end (degrees, counter-clockwise; circle = 0..360)
- ellipse: cx, cy, a, b, rotation, start, end
- text: x, y, angle, spacing, width, height (6 f64), then u16 (0x5a, or 0x4b on the italic one),
  u8 0, u8 style flags?, u8 length?, the characters, 0. Font not decoded.
- Rectangles, hexagons and splines are plain line records. Hatching = a type 10 record followed by line records.
  A dimension is a type 13 record, lines and text records (arrowheads are one-character texts).

Not decoded: the header, pen colours/widths table, layers, symbols, types 10 and 13 bodies.
Reader: `tools/readtcd.py FILE...` (finds records by their header pattern; it does not parse the file header).
The WMF is a standard Windows metafile. The DXF export is AC1006 with header and tables but no entities.

Also seen: byte 1 is 1 (not 2), with 00 01 00 00 at offset 5, on the original of a copied element
(COPY.TCD). Clockwise arcs are stored counter-clockwise, so start > end (ARCCW.TCD). A circle scaled
unequally is saved as an ellipse record (SCALE.TCD).

A symbol library (.TCB) has the same header as a drawing (program name, paths, the symbol name); readtcd.py
finds no element records in TEILE.TCB with its pattern, so the library body is not decoded.
