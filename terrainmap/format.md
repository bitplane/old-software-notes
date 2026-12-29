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
