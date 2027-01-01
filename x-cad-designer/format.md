# X-CAD Designer 1.0 files

Reader: `tools/xdr.py` (`python3 -I tools/xdr.py FILE.xdr`). It is the reader of the younger X-CAD 2000 3.1 with
the spline kind named. The container is the same: read `programs/x-cad-2000/new/notes/format.md` for the layout.

## Seen in this program's own files (`../testdata/`)
- `.xdr` starts `ACDR`, u16 100; record count at 6, length less 16 at 10. Layer bytes at 52 + layer
  (`82` red, `83` blue), palette of nine `0RGB` words at 318: the same values as 2000.
- Object kinds (header byte 7): 43 string, 44 circle/arc, 45 ellipse, 46 cpoint, 47 polygon, 48 line,
  **49 spline** (its chunk `03` holds the points as typed), 4a hatch, 4b text, 4d dimension, 4e symbol.
- A rectangle is four line objects. A label is a polygon (arrowhead), a string (leader) and a text.
  `draw arrow` is a string of four points.
- Hatch: chunk `03 02` with the boundary ring (hole included, circles as many points), chunk `08` spacing, angle.
- Dimension chunk `13`, first byte: 0 horizontal, 1 vertical, 2 linear, 4 angular, 5 diametric, 6 radial;
  then doubles (the picked points; radius and diameter for round ones). The figure is not stored.
- In a view at 1:50 in metres, coordinates are metres and the text style height is 0.006.
- Text chunk `0b` default: STANDARD, height 6, width 4, spacing 0.3, line spacing 1.5, justify -1 (left).
- `.sym`: the u32 at 6 is the "Total symbol size" the program prints (298 for `peg.sym`); layout below.

- Dimension settings, chunk `11`, 40 bytes: u16 1 if imperial fractions; u16 flags; f32 leader gap, extension,
  arrow length, ratio (length/width); f64 1.0; u16 fraction denominator; u8 precision; u8 ff; 8 zero.
  Flags: 0001 suppress first, 0002 second; 0004 filled, 0008 open, 0010 dash, 2000 no arrowhead (none set =
  closed); 0020 aligned text, 0040 horizontal text; 8000 trailing zeros off. `text format imperial` without
  fractions changed nothing. An exploded dimension is 3 lines, 2 strings, 1 text.

## From the fine set (1 Jan 2027, `../testdata/fine/`)
- Object record: u16 index (first object 0x0401 = 1025, as the program's `verify entity` shows), u32 address,
  u8 layer (+6), u8 type (+7), u8 shown (+8: 0x10, or 0 on a hidden layer), u8 0x60 | viewport number (+9).
  Chunks start at +30. The index runs past one byte: the earlier reader lost every object after the 255th.
- The count at 6 is the objects + 2; drawings with views have more (the view records).
- A deleted object is gone from the file.
- Layer names: `02 01` record of the layer list (`lname`, WALLS). A hidden layer: its byte at 52 + layer is 0 and
  its objects have 0 at +8. Opening such a drawing shows all layers again.
- Text chunk `0b`: byte 30 justify (-1 left, 0 centre, 1 right), byte 31 spacing (0 proportional, 1 uniform),
  f32 line spacing at 32.
- Dimension chunk `13` ends in 8 bytes of rubbish (the only difference from the same drawing made in 2000).
- Symbol parameters flags: 0040 plain, 0041 mirrored x. `mirrory` is stored as mirrorx and 180 degrees.
- `.sym`: `ACSY`, u16 1, u32 size, u32 entities, handle f64 x, y at 0x30. From 0x80, per entity: u16 1, u32 length,
  then index u16, layer u8, type u8, `10 60`, 6 bytes, first chunk at +12; 4 bytes between chunks, as in a
  drawing. Coordinates are as drawn: take the handle off. A nested symbol is an entity 0x4e with the file name.
- Radius and diameter dimensions: one point counts, the outer end of the line. The centre is in the third place and the
  radius is the x of the fifth.
- Files without strokes (flag 1 in the header) open, and the program makes the strokes. Anything over the edge of its
  view then stops it with error 1000, and the drawing isn't opened.
- A text of its own in a dimension (chunk `0c`, with or without bit 0 of the flags in `13`) is not shown: it writes the size.
- An ellipse whose start angle is below 0 is drawn wrongly. Add a whole turn to both.
- Word before the number of points in a stroke list: the length of the line in display units. With 0 it's a dot.
- STANDARD has no lines for `< > ` ~` and most accented letters, and leaves no space for them.
- HPGL: 40 units per mm on A4; y comes out one unit low now and then.

## Open
Opening these files in 2000: not tried. The 58 drawings of the fine set that share a name with 2000's hold the
same objects and numbers (dimension rubbish apart).
