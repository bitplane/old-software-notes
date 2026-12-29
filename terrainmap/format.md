# TerrainMap 2.0 file formats

Worked out 29 December 2026 from files made by the program. `tools/tmapread.py` reads every TIN, TGC, CTO and GRD in `../testdata` with no bytes left over.
All numbers are little-endian: `i` = int32, `d` = float64.

## Common start (all four)
| offset | what |
|---|---|
| 0 | `81 96 98 00` magic |
| 4 | `ver10` + NUL (6 bytes), then 2 bytes of leftover memory (`00 00`, `d1 7b`...) to offset 12 |
| 12 | `i` kind: 1 = TGC (File > Save), 3 = TIN, 4 = GRD, 5 = CTO |
| 16 | `i` 1 (always seen) |

## TIN (kind 3), from offset 20
- `i` npoints, then npoints x 32 bytes: `d` 0 (unused), `d` x, `d` y, `d` z. Input order is kept.
- `i` ntriangles, then 28 bytes each: `i` 0 (unused), 3 x `i` point index (0-based), 3 x `i` neighbouring triangle (-1 = none, outer edge). Which neighbour faces which corner was not checked.
- Break line points are ordinary points added at the end (SQUAREBR.TIN). No separate record says which edges are break lines.

## Contour list (in TGC and CTO)
Repeat: `i` n, `d` level, n x (`d` x, `d` y). Ends with `i` -1. A closed line repeats its first point.

## TGC (kind 1)
The TIN body (from offset 20) followed by the contour list. A grid or Voronoi polygons made before saving are not stored (PYR150.TGC is exactly TIN + contours).

## CTO (kind 5), from offset 20
- 13 x `d`: x0, y0, min z, max x, max y, max z, contour interval, start Z, then 20 (perhaps the 3D RatioZ default; a guess) and 4 zeros. All 13 are 0 for contours imported from ASCII (CONT3.CTO).
- contour list. File length = 124 + lines + 4.

## GRD (kind 4), from offset 20
- 6 x `d`: x0, y0, min z, width, height, z range (max - min)
- 2 x `i`: rows, cols (counts of points, not cells)
- 2 x `d`: cell width, cell height
- rows x cols `d`, row by row. The first row is the lowest y (see GRID54 in `../testdata/README.md`), columns left to right.
- From an ASCII import, `width` = NCOLS x GridWidth and `height` = NROWS x GridHeight (125 x 100 for 5 x 4 points 25 apart), one cell more than the drawn extent. From TIN To Grid it is the true extent.
- Smoothing changes only the values; the header keeps the old z range (HILL81S.GRD).

## VOR
The program has a `VOR FILES(*.VOR)` filter and a "Save As VOR File" title in the EXE, but no menu item or button leads to it. No VOR file made.

## ASCII inputs (CR LF lines, as the samples have)
- XYZ: `x y z` per line.
- Contours: blocks of `ELEV = z`, `NVERTS = n`, n lines `x,y`.
- Grid: `OriginX =`, `OriginY =`, `OriginZ =`, `NROWS =`, `NCOLS =`, `GridWidth =`, `GridHeight =`, then values, row by row (the shipped GRID.TXT wraps each row of 20 over two lines).
- Break lines: `COLOR = r, g, b`, `NVETRS = n` (spelled so), n lines `x y z`. The shipped BRKLINES.TXT holds one such block; several blocks were not tried.

## Additions (29 December 2026, from the pairs in `../testdata/fine/`)
These replace what is said above where they differ. All offsets in bytes from the start of the file.

### All kinds
- Offset 10, 2 bytes: leftover memory. Seen `00 00`, `01 00`, `22 00`, `98 00`, `d1 7b`; two saves that differ in nothing else differ here (P10.TGC / P10S.TGC). Ignore.

### TIN and TGC
- `i` npoints at 20; point i at 24 + 32i: `d` 0, x at +8, y at +16, z at +24.
- **Neighbour k of a triangle lies across the edge opposite its corner k** (450 of 450 links in these and the older files).
- **Triangles are counter-clockwise** seen from above (181 of 181).
- Point order is input order. A second point at the same x,y is stored but used by no triangle (DUP.TIN). Grid To TIN stores points row by row from the lowest y.
- A break line's colour is not stored (BRKRED = BRKBLUE, TIN and TGC).
- TGC of a TIN with no contours is the TIN with kind 1 and `ff ff ff ff` appended.
- Grid To Contour also builds a TIN, which File > Save writes into the TGC (SPIKEC.TGC).
- Display settings (contour colour, Points, Point Label) and 3D settings are not stored in TGC.

### CTO header (the 13 doubles are really 12 doubles and two int32)
| offset | type | what |
|---|---|---|
| 20, 28 | d | min x, min y |
| 36 | d | min z |
| 44, 52 | d | max x, max y |
| 60 | d | max z |
| 68 | d | contour interval |
| 76 | d | StartZ |
| 84 | d | 3D RatioZ (default 20) |
| 92, 100, 108 | d | 3D rotation X, Y, Z in degrees |
| 116 | i | 1 = Hidden line removal (P10H.CTO) |
| 120 | i | 0 |
| 124 | | contour list |

- The 3D values are written but were **not** applied when the file was loaded: P10R.CTO gives the same 3D view as P10.CTO, and the 3D Setting box showed 20, 0, 0, 0.
- Imported contours have an all-zero header and load as a blank window. **Contour > Contour Setting > OK before saving fills the header, and the CTO then shows** (CSQ10.CTO / CSQ10S.CTO).

### GRD header
| offset | type | what |
|---|---|---|
| 20, 28 | d | OriginX, OriginY |
| 36 | d | **OriginZ as typed** in the ASCII import (not the lowest value); from TIN To Grid and Contour To Grid it is the lowest z of the source |
| 44, 52 | d | NCOLS x GridWidth, NROWS x GridHeight (import) |
| 60 | d | import: highest value - lowest value; TIN To Grid: z range of the TIN |
| 68, 72 | i | rows, cols |
| 76, 84 | d | cell width, height |
| 92 | d | values, lowest y first |

- The Grid To Contour box shows offset 36 as "MinZ" and offset 60 as "MaxZ" (G32: 0 and 5 for values 101..106; G32C, OriginZ 101: 101 and 106).
- TIN To Grid puts 0 outside the triangles; offsets 36 and 60 do not count those zeros (TRI.GRD).
- Flap: UL reverses the rows, LR the columns, UR both.
- Smooth 3x3 on SPIKE equals a mean taken **in place**, row by row (each result feeds the next), over columns 1-3 of rows 1-2 (0-based); row 3 and the border stay. Smooth 5x5 left 13.6 (= (24 x 10 + 100) / 25) at row 1, column 2, and 10 everywhere else, the spike included.

### For the guide (not about the format)
- A break line file with two `COLOR` blocks, one after the other: only the first was read. Importing two files in turn works.
- Grid To Contour on a 3 x 2 grid (cells 10 x 20) froze the program, twice (OriginZ 0 with the default levels; OriginZ 101 with StartZ 102, interval 2). The menus stopped answering. The cause was not found; a 5 x 5 grid with square cells worked.
- Three points on one line give no triangles and no TIN file.
