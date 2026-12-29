# FloorPlan Plus 2.0 `.FP2` (notes, partly worked out)

Reader: `tools/fp2read.py`. Evidence: the single-object drawings in `../testdata/`.

- Starts with `FloorPlan Plus/3D Drawing File` and NUL. Little-endian.
- Then settings and the default style tables (names, part numbers, categories as fixed-width NUL-padded text).
  In our drawings this block has one size: the **first object starts at 0x7b6f**, also in the maker's `SAMPLE1.FP2`.
  Drawings made with other default styles might differ (not tried).
- A file ends with byte `ff`. An empty drawing is about 31,600 bytes.
- Coordinates are float32 pairs x, y in **inches**, y upwards, origin not at the drawing's corner
  (e.g. our line is (-204,36)-(0,36)). DXF export shifts the lowest corner to 0,0.

## Objects: one list per building level
From 0x7b6f: the records of level 1, a `00` byte, the records of level 2, a `00`, and so on (19 such bytes in all), then
`ff`. Seen in `LEVELS.FP2` (two levels) and fits the 19 zeros after the record in every single-object drawing. The
reader takes the level from the zeros passed.

Each record: type byte, then a u32 **object number within its level** (1, 2, 3...; not the level).

Types: 01 wall, 02 door (by its place after the wall in `WALLDOOR`; not decoded), 04 floor, 05 symbol, 06 railing,
07 straight stairs, 08 spiral stairs, 09 wire/pipe, 0a area, 0b line shape (line, rectangle, polygon, arc, circle,
ellipse, filled shape, freehand), 0c text, 0d dimension. Only 0b is decoded. A plain wall is 213 bytes in our files.

## Line shape record (0b)
| Offset | Size | Meaning |
|---|---|---|
| 0 | 1 | 0b |
| 1 | 4 | object number within the level |
| 5 | 1 | colour: index in the colour list, 0 black ... 9 bright blue, 12 red |
| 6 | 1 | 06 for outlines, 0b on the solid filled shape: line or fill style (not separated) |
| 7 | 1 | 0 |
| 8 | 1 | 1 = closed |
| 9 | 2 | number of points n |
| 11 | 8 | unexplained; differs between files that look alike (`... 00 bf` / `00 df`) |
| 19 | 8n | points |

Curves are stored as points: circle and ellipse 32, our quarter arc 11.

## Symbol library `.LIB`
Starts `FPWIN/3D Symbol Library Version 1.0` and NUL; the library's description is NUL-padded text at 0x2c (the program
lists the `.LIB` files in its folder under these). Symbol description and category follow further on
(`OURSYMS.LIB`: 0x279a, 0x27ee). Not decoded.

## Elsewhere in the file
LINE and LINERED (red set in the style bar before drawing) also differ at 0x6f85: `09 06 00 00 09` / `0c 06 00 00 0c`,
apparently the current line style saved with the drawing.

## Other formats
- DXF: entities have x >= 0 and y <= 0 (top left corner of the drawing is 0,0), while `$EXTMIN/$EXTMAX` say
  0,0 to +w,+h. One origin for all building levels.
- DXF: R12-style, `HEADER` with `$EXTMIN/$EXTMAX` and `ENTITIES` only; `LINE`, `POLYLINE`, `TEXT`, `SOLID` (walls).
  Curves come out as polylines. Colour 5 for bright blue, 1 for red.
- 1992 `.FPW`: about 6,600 bytes for one object; not analysed. 2.0 reads it with File > Import.
