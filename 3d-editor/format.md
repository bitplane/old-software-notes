# 3D Editor scene (RISC OS file type 050), file version 204

Read by `3d-editor.py` here (a copy of `../../notes/tools/3d-editor.py`). All numbers little-endian, `i32` signed.

## Header
| Offset | Size | What |
|---|---|---|
| 0 | 8 | `3DEditor` |
| 8 | i32 | file version x100 (204) |
| 12 | i32 | program version x100 (216) |
| 16 | i32 | length of the item data |
| 20 | i32 | length of the colour table, 60 per colour |
| 24 | i32 | -1 |
| 28 | i32 | zoom in percent |
| 32 | 3 i32 | viewer: sideways, up and down (degrees), distance |
| 44 | 20 | 0 |
| 64 | i32 | number of objects |
| 68 | 16 each | object: i32 offset into the item data, u8 item count, 11 bytes name ending in CR |

Then the item data, then the colour table. The view that was active isn't stored.

## Item data
Each object: i32 length (with these 4 bytes), then its items. Each item:

| Offset | Size | What |
|---|---|---|
| 0 | u8 | kind: 1 plane, 2 matrix, 3 placed object, 4 lamp, 5 mesh, 8 sweep, 9 extrusion, 10 two-sided sweep |
| 1 | u8 | colour number from 0, 255 = none |
| 2 | 2 | not used |
| 4 | 3 i32 | position |
| 16 | 3 i32 | turn in degrees about x, y, z, kept in 0..359 (-35 is stored as 325, 400 as 40) |
| 28 | 3 i32 | scale x1000, cut off, not rounded (1.2345 is 1234). Negative mirrors |
| 40 | i32 | length of the data |
| 44 | | data |

- plane: 4 points of 3 i32.
- matrix, sweep, extrusion, two-sided sweep: i32 w, i32 h, then (w+1)(h+1) points, row by row.
- mesh: i32 points-1, i32 planes-1, the points, then 4 i32 point numbers for each plane.
- placed object: i32 object number.
- lamp (52): u8 type (low 4 bits: 0 parallel, 1 point, 2 spot; high 4 bits: 2 = barndoors), 3 u8 colour in percent, i32 distance, i32 radius, 3 i32 aim, 6 i32 box, i32 beam angle x1000.

## Colour (60)
| Offset | What |
|---|---|
| 0 | name, 19 letters and CR. Bytes after the CR are left from longer names |
| 20 | diffuse r,g,b in percent (u8) |
| 23 | transmission r,g,b |
| 26 | specular r,g,b |
| 29 | mirror r,g,b |
| 32 | i32 refractive index x1000 |
| 36 | i32 specular coefficient x1000 |
| 40 | i32 0 faceted, 1 smooth |
| 44 | 16 bytes not used |

## How points are placed
Stretch by the scale about the item's own position, turn about x, then y, then z, move. A matrix made at 0,0,0 and scaled by 0.2 keeps its point 0,0 at 0,0,0. A placed object adds its position and turns to each item's and multiplies the scales.

The exports round the placed corners to whole units, halves towards 0: 42.5 is 42, -12.5 is -12, 172.8 is 173. With that rule every corner of every QRT and BAU export in `testdata/` and `new/testdata/fine/` agrees with the reader (the older reader rounded halves up and was 1 off in 10 files).

## Seen in `new/testdata/fine/`
- Joining planes into a mesh lowers numbers above 0 by 1, and splitting it again by 1 more (`unmeshed`).
- Fit to a box changes the points themselves. Position, turn and scale stay as they were (`fitted`).
- Make root moves that object to number 0; the old main object follows it (`make-root`).
- A pasted item is a copy of the points with its position 100 further along x, y and z (`pasted`).
