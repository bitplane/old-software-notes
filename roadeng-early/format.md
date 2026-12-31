# RoadEng 3.138 file formats (partial)

Readers: `tools/ter.py FILE.TER` (features, flags, colour, linetype, points, comments, offset and units from the .TLT) and
`tools/ter.py FILE.DB1` (traverse shots). Checked against the typed numbers of `../testdata/fine` (53 TER, 6 traverses).
All values little-endian.

## Terrain .TER

- Starts `09 00 87 05`; the file's own name in capitals, without extension, at 0x26.
- Holds symbol names ("Sml Stream" ... from 0x45, 34 bytes apart), the features, a run of 64-byte records, then label
  formats ("Comments (at feature points)", "Arial" ...). A folder path (the program's) is stored too.
- Unused bytes are left-over memory: two saves of the same drawing differ in many places and in length, so compare
  fields, not files.

### Feature records (64 bytes each, one after another; the first name was at 0x5b5 in every file here)

N = offset of the name.

| Offset | Type | Content |
|---|---|---|
| N-8 | u32 | number of points |
| N | char | name, NUL-terminated (rubbish after the NUL) |
| N+13 | u8 | flags: 01 not connected, 02 elevations off, 04 breakline, 08 not displayed, 20 negative area |
| N+15 | 3 x u8 | colour R, G, B (black 0,0,0; maroon 127,0,0; navy 0,0,128; lime 0,255,0; red 255,0,0) |
| N+19 | u8 | linetype number as in the list: 0 solid, 1 dash, 2 dot, 5 thick (medium) |
| N+25 | f32 | length |
| N+29 | 6 x f32 | xmin, xmax, ymin, ymax, zmin, zmax |
| N+53 | 3 x u8 | not understood (01 00 03 fresh, 02 .. after formatting or import) |

The order of the records is the display order (Shuffle To Back moved a feature to the front of the file). Delete removes
the record and its points; Duplicate adds a second record with the same name.

### Points

After the last feature record come all the point lists, in the same order, 32 bytes a point; the first starts at
N_first + 56 + 64 x (features - 1).

| Offset | Type | Content |
|---|---|---|
| 0 | 3 x f32 | x, y, z, **without** the offset in the .TLT |
| 16 | u16 | number (1-based) of the point's text record, 0 none |
| 18 | u16 | non-zero after a label's format was changed; not decoded |
| others | | zero in our files |

Elevations off keeps the z values.

### The 64-byte records after the points

Let P be the first byte after the last point. Record i (1-based) is at P + 64 x (i-1).

- Text record: u16 type at +8 (7 = comment, 0x0b = text from a DXF), text at +16, NUL-terminated, Windows code page 1252
  (checked with é, Ø, °).
- Format record: bytes `ff ff ff ff 2f 00`, then u16 symbol (0 none, 1 Square, 6 Cross) and i16 hatch (-1 none,
  0 Horizontal, 1 Vertical, 2 Forward Diagonal). With one feature there is one such record. **Which record belongs to which
  feature, when there are several, is not understood**; the reader gives symbol and hatch only for one-feature files.
- Other records (undo or label data, DXF curve data, type 0x33) are not decoded.

Label text size, angle and side (Edit > Modify Current Point > Labels) are not decoded; `fine/LBLSIZE`, `LBLANG`,
`LBLLEFT` differ from `CMT1` in one of them each.

## .TLT (text, beside each .TER)

INI-like. What a reader needs:
- `[Datum]` `offset=x,y`: add to every x and y of the .TER. Written with %g, six significant digits
  (`offset=500000,5.45e+006`); an offset needing more digits was not tried.
- `units=10000` metres, `units=3048` feet (unit of 0.1 mm). The .TER numbers are in that unit.
- `scale=2000.0,-1.00,-1.00,0,30`: plan scale; the last value is the rotation in degrees.

The rest is screen layout, linetype, symbol and label-format definitions.

## DXF import into Terrain

Feature names are the DXF layer names; each entity is a feature. CIRCLE became 65 points, a 90 degree ARC 17 points, a
closed POLYLINE repeats its first point, TEXT became a one-point feature with a text record (at the middle of the text),
POINT a one-point feature.

## Survey/Map

- Traverse: `.DB1 .DB2 .DB3 .KY1 .KY2` together (probably a Raima database). In `.DB1` the foresight shot records are
  0x130 bytes apart from 0x76c: f32 azimuth, f32 -1.0, f32 slope %, f32 slope distance. Side slopes, labels and ground
  types are not decoded. (Checked on one- and two-shot traverses typed in order.)
- "Ver 1 Traverse" `.RD` with `.IRD`: not decoded. Opening one converts it and deletes both.
- `.MAP`: not decoded.
- `.DXF` (AutoCAD R12 text) from a traverse or a map: layers SECTION1..3 (cross-section lines), TRAVERSE, station symbols
  as INSERTs with ATTRIBs. Its coordinates agree with the typed azimuth, slope and distance to 0.00001 m.
