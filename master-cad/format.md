# Master CAD 1.00 (Atari ST) file format

Worked out from our drawings in `../testdata/` and `../testdata/fine/`; reader `tools/readobj.py` (reads all of them).

## .OBJ (drawing: Save, Save as, Export to disk)
All big-endian signed 32-bit integers. No magic number, no version, no text, no settings. The file is exactly
`8 + 12*npoints + 20*nelements` bytes (every one of our files).

| Offset | Field |
|---|---|
| 0 | `npoints` |
| 4 | `nelements` |
| 8 + 12*i | point i: x, y, z in **1/2000 of a metre**. X right, Y "north" in Plan, Z up |
| 8 + 12*npoints + 20*j | element j: `first_point`, `point_count`, `kind`, `shade`, `object_number` |

An empty drawing is 8 zero bytes (`fine/EMPTY.OBJ`).

Elements are 3-D faces, not 2-D entities. A line drawn in Plan is a vertical 4-point face, in the order
(x1,y1,up) (x2,y2,up) (x2,y2,down) (x1,y1,down); up/down are the limit planes (default 3 and 0). Points are not shared:
a rectangle is 4 elements and 16 points. A line drawn in Front, Back, Left or Right view, where the planes are 0 and 0,
is a 2-point element. Circles, ovals and arcs are chords (20 degrees each at Spin Step 18). Text is strokes, each
extruded like a line.

- **kind** (element offset +8): 0 = a face made from a line in Planes mode; 1 = spun faces, dimension pieces
  (2-point lines, 3-point arrow heads, not extruded) and the flat lid or floor of HI-CONTAIN / LOW-CONTAIN.
- **shade** (+12): 0 unless Process > Texture was used (`fine/TEX1..TEX8, TEXM`; they differ from each other only here).
  Shade buttons, top row left to right: -9 (white), -2, -3, -4; bottom row: -5, -6, -7, -1 (black); MASTER SHADE: +1.
- **object_number** (+16): one per thing drawn (a rectangle, a text line, a spun solid), counted from 0. Group gives
  the selection one new number. Delete removes the elements and their points and leaves the other numbers as they were
  (`LINEDEL1`: the only element is object 1). Export of a selection keeps the numbers too. So numbers need not start
  at 0 or be without gaps.
- A cone's faces are 4-point faces with the apex twice (`SPINCONE`).
- With CUT off and HI-CONTAIN on, the flat polygon is all there is (`../testdata/HIONLY.OBJ`). With CUT and both
  CONTAINs off a line makes nothing.
- HI-CONTAIN / LOW-CONTAIN add one flat polygon of kind 1 on that plane, its first point repeated at the end
  (rectangle: 5 points; 18-sided circle: 19). `RECTHI`, `RECTLO`, `CIRCHI`.
- Angled planes need nothing special: the points just have different z (`../testdata/ANGLED.OBJ`).
- Export to clipboard writes `CLIPB.OBJ`, the same format.

Not stored: zoom (`RECTZ50` = `RECT`), origin (`ORIGIN` = `LINE`), units (`LINECM` = `LINE`; INCHES are converted to
metres, `LINEIN` ends at 3.988), grid, view, limit-plane settings. Text size is fixed in screen pixels, so its size in
metres follows the zoom it was placed at (`TEXTZ50` is half of `TEXTA`).

## .PI3 (Save Screen > DEGAS format)
Standard uncompressed Degas high-res: 2 bytes resolution (2), 32 bytes palette, 32000 bytes bitmap; 32034 bytes. The status bar is not checked.

## .PRF (Save Screen > MasterCAD print file)
For OUTPUT.PRG. Big-endian 32-bit: `1`, `zoom` (100), then one record of four numbers per line segment on the screen,
`x1 y1 x2 y2`, ended by a record `-222 -222 -222 -222`. It is 2-D: each face's edges as seen in the current view
(a wall gives its line twice, top and bottom; vertical edges are left out). With zoom 1:100 and the page frame placed by a
click at the screen centre: `page_x = 32750 - 2500*X`, `page_y = 25000 - 2500*Y` (turned half round; 2500 per metre).
Reader: `read_prf` in `tools/readobj.py`.

## Found while writing files

- Print files (`.PRF`) always have 2500 steps to a metre, on a page of 655 x 500 steps times the zoom. `fine/RECTZ50.PRF` is one at 1:50.
- With 4 MB, the program stops reading without a word at about 3000 elements or 10,000 points. The limit with 1 MB isn't known.
