# BobCAD for Windows .CAD (worked out from the demo's supplied drawings; the demo cannot save, so none are ours)

Binary, little-endian. Starts `LSNAH-Magic Ver 2.0 ` or `Ver 2.5 ` (both among the supplied files). Then what looks like a
preview bitmap and a 4x4 view matrix of doubles; records start near offset 1850 and lie end to end. Some gaps and a block
after the last record were not decoded.

## Record head (certain: record counts match the program's own on two files)

| offset | bytes | meaning |
|---|---|---|
| 0 | 1 | type |
| 1 | 2 | `02 00` in version 2.0 files, `04 00` in 2.5 files |
| 3 | 2 | entity number |
| 5 | 8 | colour `00 00 R G B 00 00 f` (f is 00 or 01, meaning unknown) |
| 13 | 2 | layer, signed. 1000-1002 are the program's pocket layers (help); negative values seen, meaning unknown |
| 15 | 6 | usually zero; `ff ff 00 00 00 00` on some; used by text |

## Types

| type | length | contents | confidence |
|---|---|---|---|
| 1 point | 45 | doubles x y z at 21 | good (plausible coordinates; not compared on screen) |
| 2 line | 71 | 2 style bytes at 21 (`01 01`, `ff 01`, `01 03`), doubles x1 y1 z1 x2 y2 z2 at 23 | good |
| 3 arc | 87 | style at 21; doubles cx cy cz r start end at 23 (angles in radians), then 2 more | good |
| 7 text | 90 | 4-byte floats from 17; string, NUL-ended, at 49 (20 bytes); meaning of the floats unknown | string certain |
| 8 | 161 | surface or 3-D element (most of the shaded samples): not decoded | |
| 4, 5 | 143 | not decoded | |
| 6 | 135 | not decoded | |

Lengths are the usual distance to the next record. The units of coordinates are **millimetres** whatever the display shows
(25SPOT.CAD: a 0.25 inch tool has radius 3.175). That also explains the DXF polyline fault (25.4 applied once too often).

Checked: SAMPLES/SPIRALPK.CAD reads 203 records and SAMPLES/BRAKE1.CAD 4521, the "Entities" figures the program shows for them.
Reader: `tools/cad.py` (`python3 -I`); it finds each record by its head and lists points, lines, arcs and text strings.
