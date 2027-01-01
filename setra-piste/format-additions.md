# Sétra Piste 5 files (demo 5.05), what is known

Reader: `tools/piste_read.py` (checked against typed values with `tools/check_fine.py ../testdata/fine`, 776 checks).
All binary numbers little-endian; f32/f64 = IEEE float/double, u16/u32 unsigned. Offsets are bytes from the start.
The manual says files of the limited (demo) and full versions are not compatible.

| File | Module | Kind |
|---|---|---|
| .Hap / .Hpl | history | cp1252 text, CR LF: `REM` header with date, commands of the **last session** that opened the file (upper-cased), `FIN` date time. After `LIR` a long `REM LIR` line ends in stray bytes (NUL included) |
| .Eap / .Epl | command chain | 60-byte records, words of 6 chars padded with spaces; values appear as `ABS`; ZON is not in it |
| terrain.xyz | import | text `x. y. z.` (a leading whole number is ignored); reals need a decimal point |
| .DVT .PRO .TRF .dxf | exports | text, see below |

## .dap (plan design), 63104 bytes (some older ones 65024)
u16 counts: @0 points, @2 bearings, @4 distances (includes `NUL` = 0), @8 lines, @10 circles.
Names are 6 bytes, space padded, in 128-byte records: 21 names then 2 unused bytes, so name i is at base + 128*(i//21) + 6*(i%21).
Values are contiguous.

| Element | Names at | Values at | Value |
|---|---|---|---|
| point | 128 | 11904 | f64 x, f64 y (16 bytes) |
| bearing | 3328 | 20096 | f64: trigonometric angle (from East, anticlockwise) in grades. `GIS G1 23.333` stores 76.667 |
| distance | 4992 | 22144 | f64 (signed) |
| line | 6912 | 28288 | f64 a, b, c of ax+by+c=0, (a,b) unit normal to the left of the direction (24 bytes) |
| circle | 8576 | 34432 | f64 centre x, centre y, radius (signed: negative = clockwise) (24 bytes) |
| link | 10240 | 40576 | first one: f64 start x, y; @+24 end x, y; @+40 angle (rad); with clothoids @+72, @+80 their lengths. Rest not decoded |

Axes, zones, origin: stored, not decoded. Erased elements drop out of the tables; renaming changes only the name.

## .dpl (long profile), 37376 bytes
u16 counts: @0 points, @2 distances, @6 lines, @8 parabolas. Names as in .dap.

| Element | Names at | Values at | Value |
|---|---|---|---|
| point | 128 | 9984 | f64 station, level |
| distance | 3328 | 18176 | f64 |
| line | 6656 | 22272 | f64 a, b, c |
| parabola | 8320 | 28416 | f64 station and level of the summit, radius (negative = crest) |

## .PIS (cross-section project): 2048-byte header, then one 2048-byte record per section
Header: u16 @0 = 10402, @2 plan axis elements, @4 first section number, @6 **number of sections**; title at 0x32 (80 chars).
Rest not decoded.

Section record:

| Offset | Type | Meaning |
|---|---|---|
| 0 | u16 | 1 when the section has ground (also seen 0) |
| 2, 10, 18 | f64 | station, x, y on the axis |
| 26 | f64 | angle, radians (-pi/2 for an axis running East) |
| 34 | f32 | project level |
| 42, 46 | f32 | superelevation left, right (%), 2.5 and -2.5 before any is computed |
| 200 | u16 | number of ground points (40 at most) |
| 202 | f32 | reference level |
| 206 | f32 x 40 | offsets, negative to the left |
| 366 | f32 x 40 | levels minus the reference level |
| 526 | u16 x 39 | 1 = the segment from point i to i+1 is existing carriageway |

Project lines, subgrade etc. of a finished project are further on in the record: not decoded.

Companions: a .PIS is read with .APL (and .PEL) of the same base name. A .PIS alone gives
"forrtl: severe (36)" and an empty .APL is created.

## .APL / .PEL (axis elements for the project)
.APL 108-byte records: u16 type (1 line, 2 circle, 3 clothoid), name 6 chars @2, f64 from @16: line = x0 y0 s_end x1 y1.
Clothoid and circle fields not worked out. .PEL 130-byte records: u16 type (1 line, 2 parabola), name, f64 from @16:
line = z0 s_end z_end slope% ...; parabola = z0 s_end z_end radius s_apex z_apex.

## .SEM (terrain points): 1100-byte header, then 1100-byte blocks of 50 points
Header: u32 count @0 (again @4), f32 @26 search distance the program proposes (inferred: 54 for the 40 m grid),
f32 @30 min x, y, z; f32 @42 max x, y, z; u32 @56 number of blocks + 1.
Block: f64 x[50] @0, f64 y[50] @400, f32 z[50] @800, u16[50] @1000 (1 for each used point).
Points are in file order.

## .typ (typical cross-sections): 2304 bytes for one profile, 768 more for each further one
Profile i starts at 1536 + 768*i: name (6 chars). f32 offsets inside the profile: 40 carriageway width;
76 first shoulder width, 92 its slope %; 140 first cut width, 188 its slope %; 332 first fill width, 364 its slope %;
496 subgrade depth. The other rows, central reservation and ditches: not decoded.

## Text exports
- .DVT: one change point per line: station (4 dec.), left %, right %.  .PRO: zone lines as typed.
- .TRF: fixed-column blocks with a header line `type 400 count` (320 for version 3); layouts in the help.
  In a terrain block offsets and levels are in mm.
- Terrain profiles export: `n X Y` per section, then offset level pairs (m), 3 pairs per line.
- Terrain points export: `id X Y Z [A]`, id = section*100 + rank, A marks the axis point.
- DXF: ASCII R12-style, POLYLINE/VERTEX/SEQEND and TEXT only.
Reader for TRF/DVT/DXF summaries: tools/piste_text.py.
