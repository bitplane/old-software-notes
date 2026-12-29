# RoadEng 3.138 file formats (partial)

Reader for .TER: `tools/ter.py FILE.TER` (features, names, points). Checked on the files in `../testdata`.

## Terrain .TER (binary, little-endian)
- Starts `09 00 87 05`; the file's own name in capitals without extension at 0x26.
- Holds, in one file: symbol names ("Sml Stream", ...), linetype names ("Road CL", "D-Line", ...), the features, then label
  formats ("Comments (at feature points)", "Arial", ...). The full path of a folder (`C:\ROADENG\BIN\`) is stored too.
- A feature, with N = offset of its name (NUL-padded):
  - N-8: u32 number of points (N-4: 4 bytes, not understood)
  - N+25: f32 length (300.0 for our 100 x 50 rectangle)
  - N+29: f32 xmin, xmax, ymin, ymax, zmin, zmax
  - N+56: points, 32 bytes each: f32 x, y, z, then 20 bytes (zero in plain points; comment/symbol/label links not decoded)
- Coordinates are in project units (metres here).
- Several features (third round, TWOFEAT.TER): the headers are 64-byte records one after another (name at record+8,
  point count at record+0, so N-8 above is the record start), and only after the last record come the point lists, in
  the same order. With one feature this looks like "points at N+56". tools/ter.py now reads TWOFEAT.TER.
- Not decoded: where colour, linetype, hatch, connected, breakline, negative area and comment text sit. The pairs in
  `testdata` differ from BASE.TER in one of these each, but whole blocks shift between saves (sizes 5922 / 5986 / 6050
  for near-identical content), so a byte diff alone doesn't show the field.

## .TLT (text, beside each .TER)
INI-like screen layout: `[main]`, `[enabled]`, `[backgrd]`, `[plan]` (scale=5000.0, ...), `[Status]`. No geometry.

## Survey/Map
- Traverse: `.DB1` `.DB2` `.DB3` `.KY1` `.KY2` together (database and key files; the help mentions "Raima Error Messages",
  so probably a Raima database). Not decoded.
- "Ver 1 Traverse": `.RD` with `.IRD` beside it. Not decoded.
- `.MAP` (2020 bytes for our one-traverse map). Not decoded.
- `.DXF` (AutoCAD, text) from a traverse (BOXLINE.DXF) or a map (MAPBOX.DXF, after a "Select layers for DXF export" dialog
  with layers 0, TRAVERSE, SECTION1-3, RS, SYM, HUB, COMMENT, CULVERT, GND1-3, SSL, SSR).
