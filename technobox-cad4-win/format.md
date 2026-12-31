# .TCD drawings and .TCB libraries of Technobox CAD4 (little-endian)

Worked out from the test drawings in `../testdata/` and `../testdata/fine/`. Reader: `tools/readtcd.py FILE...`
(also `read(path)` as a module).

## Layout
A header of about 24.5 KB, then element records up to the end of the file. Its length is in the file, at 4. It is
24568 bytes for a new drawing with one layer and no text, **+58 per further layer, +54 per font used** (and a few
other amounts in drawings with much history).

| offset | type | meaning |
|---|---|---|
| 0 | u8 | changes from save to save; meaning unknown |
| 4 | | length of the header: where the records start |
| 12 | u16 | version, 4000 or 4010. The program opens nothing without it |
| 14 | f64 | drawing scale (1.0; 0.5 for 1:2) |
| 22, 30 | f64 | left and bottom of the sheet |
| 38, 46 | f64 | sheet width, height in drawing mm (paper size divided by the scale: A4 at 1:2 is 594 x 420) |
| 86 | 6 x 16 u16 | line type patterns A-F: dash, gap, ... in 1/100 mm, 0 ends (as supplied A = solid, B 600,160, C 80,160, D 600,160,80,160, E 300,160, F 800,160,80,160,80,160) |
| 310 | 8 u16 | width of pens 1-8, 1/100 mm (as supplied 18 25 35 50 70 100 140 200) |
| 0x156 | 9 u32 | colours as 0x00BBGGRR: sheet, then pens 1-8 |
| ~1086 | | font table, 54 bytes a font: Windows LOGFONT-like fields, then a 32-byte face name |
| 1318 + 54 x fonts | f64 | millimetres per sheet unit: 1.0, or 25.4 when the sheet was made with unit Inch |
| after `SymbolInfo` | | layer table, below |

Coordinates and sizes are millimetres even in an Inch drawing (`INCH.TCD`, `bell-crank/`).

Layer table: entries of 58 bytes. A layer's number is its row in the table; a deleted one leaves its row, with
index 0xFFFF. u16 index (from 0), u16 flags (2 visible, 4 active, 8 locked; a hidden layer was
1), 32-byte name, 22 more bytes. The first entry is `Grundebene`, shortly after the string `DefSymbolInfo`.

The header also holds macro variables, strings and paths taken over from the base drawing `CAD4BHV.TCD`, and the
path the file was saved under.

## Element record
| offset | type | meaning |
|---|---|---|
| 0 | u8 | type: 1 mark, 2 line, 3 circle/arc, 4 ellipse/arc, 10 hatch, 12 text, 13 dimension, 20 symbol/group |
| 1 | u8 | 2 if made by the last command before saving, else 1 (not the layer) |
| 2 | u16 | length of the record, these four bytes included |
| 4 | u8 | pen * 8 + line type (pen 1-8, line type 1-6 = A-F); marks and dimension lines use 0 and 7 as type; pen 0 or line type 0 is not drawn |
| 6 | u16 | 0x0100 in drawings (byte 7 = 1); in a .TCB byte 7 is the symbol's number |
| 8 | u16 | layer index, from 0 |
| 10 | 4 f64 | bounding box xmin, ymin, xmax, ymax (with a hair of padding) |
| 42 | u32 | running number of the element (gaps after deletions and regrouping) |
| 46 | | body |

Bodies:
- **2 line:** x, y, dx, dy. Rectangles, polylines, polygons and hatch strokes are all stored as lines; a spline (`CURVE.TCD`) is one type 20 group of lines.
- **3 circle/arc:** cx, cy, r, start, end (degrees, always counter-clockwise, also when start > end; full
  circle 0..360).
- **4 ellipse/arc:** cx, cy, a, b, rotation, start, end.
- **12 text:** x, y, angle, line spacing, width, height (6 f64), then u16 slant angle (90 upright, 75 italic), u8
  flags (high nibble 1 left, 2 centre, 4 right; 2 bold, 1 underline; 4 is set on some and not others, no visible
  difference), u8 (3 with Arial, 7 with AvantGarde: not explained), the characters (Windows-1252, lines split by CR
  LF), 0, padding of arbitrary bytes.
- **1 mark:** u16 kind (1 to 13 are the shapes of marks), then 5 f64. Kind 1: arrowhead of a dimension: tip x, y, direction, two sizes (5, 5). Kind
  0x0100: the reference points of a placed symbol: x1, y1, 0, x2, y2.
- **Groups (10, 13, 20):** u32 = total bytes of the member records that follow directly, then 4 f64 bounding box.
  - 10 hatch: members are lines. Pattern, angle and spacing are **not** stored: only the strokes.
  - 13 dimension: members are texts (the figure; then upper and lower tolerance, a single space if unused), marks
    (arrows) and lines (extension lines, dimension line). A prefix is part of the figure's string (`ø116.62`).
  - 20 symbol: after the box, the name (NUL-ended, up to 12 characters), then leftover bytes. Members: a
    reference-point mark, then the elements, already placed, turned and scaled. There is no block reference: each
    placing carries its own copy. Ungrouping (Lösche Gruppen-Status) drops the group and the mark.

## Libraries (.TCB)
Same header and records: one type 20 group per symbol, its elements at the coordinates where it was defined.

## Other things seen
- Deleted elements are not kept in the file.
- A circle scaled unequally is saved as an ellipse record (`SCALE.TCD`).
- DXF export (AC1006) has header and tables but an empty ENTITIES section. WMF export is a standard Windows
  metafile.

## Not decoded
Grid and catch settings,
printer set-up, the macro variables, the font byte of texts, the first byte of the file.
