# Quilt-Pro 1.0 file format

Files of Quilt-Pro 1.0 (Quilt-Pro Systems, 1994; the program calls itself version 1.1). `.PRJ` (project), `.BLK` (block), `.BOR` (border) and `.SAS` (sash) are one format. Worked out from files saved by the program, mostly in pairs that differ in one thing (`../testdata/` and `../testdata/fine/`), and from the 250 blocks, 100 borders and 5 sashes that are installed with it. `tools/quiltpro.py` reads them, all of those and ours without an error.

All numbers are little-endian. Lengths are in 1/1000 inch, x to the right, y **down**, from the top left of the work area.

## Head

| Offset | Size | |
|---|---|---|
| 0 | 10 | `QULTVER5TY` |
| 10 | 2 | version, 3 in every file |
| 12 | 3 | `PRJ`, `BLK`, `BOR` or `SAS` |

Then chunks: a tag of two letters, a 16-bit length, and that many bytes. The one exception is `EN`, two letters with no length, which ends the file. Not all files have it: most of the installed blocks and many borders just stop after the last chunk. A reader should accept both.

What the program checks, by opening altered files: a wrong first ten bytes give nothing at all, with no message. The version (2 and 4 tried) and the three letters don't matter: a `.BLK` renamed to `.PRJ` opens. A text file named `.PRJ` opens as an empty drawing with no message.

## Chunks

| Tag | Length | |
|---|---|---|
| `NA` | 32 | title, at most 29 characters (a 40 character one was cut to 29), Windows ANSI bytes, ends at the first 0. The rest is what was in memory, often the end of an earlier, longer title |
| `LA` | 64 | layout, only in a project saved from a layout, after `NA` |
| `PA` | 771 | the palette, only with `LA` |
| `FA` | 2592 | the 16 fabrics, only with `LA` |
| `SH` | 44 | one object, followed by its `PT` |
| `PT` | 8 n | n points, each two signed 32-bit numbers |

The order of the objects is the drawing order, back to front.

A project saved from the drawing screen has no `PA` and `FA`. It holds only the number of each fabric (1 to 16), so what it shows depends on which bitmaps are loaded in those 16 places when it is opened.

## SH

| Offset | Size | |
|---|---|---|
| 0 | 2 | type, below |
| 2 | 2 | 1 if the object was selected when saved |
| 4 | 2 | palette number of the pen colour, 0 is "Color 1" |
| 6 | 2 | palette number of the fill colour |
| 8 | 4 | plain drawing: group number, -1 is none. Layout: number of the patch inside its design |
| 12 | 2 | pen style: 0 solid, 1 dash, 2 dot, 5 none (a Windows `LOGPEN`) |
| 14 | 2 | pen width, as typed in the dialog |
| 16 | 2 | the second number of the `LOGPEN` width |
| 18 | 4 | pen colour: red, green, blue, 2 |
| 22 | 2 | fill style: 0 solid, 1 none, 5 fabric (a Windows `LOGBRUSH`) |
| 24 | 4 | fill colour: red, green, blue, 2 |
| 28 | 2 | with fill style 5, the fabric place, 0 to 15 |
| 30 | 2 | what the object is part of, below |
| 32 | 2 | nothing we could tell, differs from save to save |
| 34 | 2 | number of points |
| 36 | 4 | which section or layout cell, below |
| 40 | 4 | nothing we could tell |

**The colour that counts is the RGB value.** A project with a patch in an edited palette colour showed that colour after a restart, with the palette back to normal.

## Types

| Type | What | Points |
|---|---|---|
| 400 | arc | 7: centre, start, end, two corners of the box round the whole ellipse, two corners of the box round the centre and the arc. Drawn anticlockwise on the screen from start to end |
| 402 | circle | 5: centre, right, top, left, bottom. But see "Circles" below |
| 403 | line | 2 |
| 404 | oval | 48 round the outline |
| 405 | rectangle | 4 |
| 406 | square | 4 |
| 407 | right triangle | 3 |
| 408 | equilateral triangle | 3 |
| 409 | hexagon | 6 |
| 410 | polygon, also what Join Lines makes | the corners |
| 411 | pie | 7, as the arc |
| 412 | short diamond | 4 |
| 413 | long diamond | 4 |
| 414 | curve | 15: 4 control points of a cubic Bezier, then 11 points on it (t = 0, 0.1 ... 1) |
| 415 to 418 | empty frame of a layout (corner, border strip, sash corner, sash strip) | 4 |
| 419 | setting triangle of an on-point layout | 3 |

The type stays when the shape is changed with Size or Point: a "square" with a corner dragged away is still 406. Flip and Rotate only change the points.

**Arcs and pies.** Points 4 and 5 are the top left and bottom right corners of the box round the whole circle, points 6 and 7 those of the box round the centre and the arc as drawn (`PIE90` 2,1 and 3,2; `PIE270` 1,1 and 3,3). Points 6 and 7 are not updated when the end is dragged with Point (`POINTARC`). Flipping keeps the drawing direction anticlockwise, so **start and end change places**: `ARC90` from (3,2) to (2,1) becomes after Flip Horiz from (3,1) to (2,2) (`ARCFLIP`, `PIEFLIP`). The end point need not be on the circle: it only gives the direction (`POINTARC`, and some installed files).

**Circles** are drawn in the box given by points 2 to 5: left = point 4's x, right = point 2's x, top = point 3's y, bottom = point 5's y. Point 1 need not be the middle: after dragging one point with Point it isn't (`POINTCIR`, and some installed blocks).

Some circles are stored with **points 2 to 5 as offsets from point 1**: (r, 0), (0, -r), (-r, 0), (0, r). This happens to a freshly drawn circle that is small on the screen: radius 0.5, 0.56, 0.6 and 0.75 inch at 100% zoom, and 1.5 inch at 50%, were stored so; radius 0.875, 0.94 and 1 at 100%, and 0.5 drawn at 200% (`CIRCZOOM`), were stored as positions. So the limit is between 72 and 84 screen dots. Quilt-Pro itself then reopens such a circle centred on (0, 0) (`CIRCSM`, `CIRC2`); `quiltpro.py` draws it where it was meant to be and says so. Flip or Move on such a circle mangles its points. Options > Refresh before saving didn't help.

## Offset 30 and offset 36

Offset 30 says what the object is: 420 a patch, 416 part of a border strip, 415 of a border corner, 418 of a sash strip, 417 of a sash corner, 419 a setting triangle. Every installed block has 420.

Offset 36, in `.BOR` and `.SAS` files: 1 the strip that lies flat, 2 the upright strip, 3 the corner. In a plain `.PRJ` we saw 7 and 4. In the installed blocks it has many values. It seems to matter only in layouts.

## LA

| Offset | Size | |
|---|---|---|
| 0 | 32 | four 64-bit floats, in 1/1000 inch: block **height**, block **width**, border width, sash width (`LAYRECT`: width 4, height 6 is stored 6000, 4000) |
| 32 | 2 | blocks across |
| 34 | 2 | blocks down |
| 36 | 2 | 1 if there is a border |
| 38 | 2 | 1 if there is sashing |
| 40 | 2 | 1 if on point |
| 42 | 4 | border fitting along top and bottom ("Horizontal Settings"): two 16-bit numbers, mode and count. 2 1 is "One per block", 1 4 "Specific Count" of 4 (`BORDFIT`) |
| 46 | 4 | the same for the two sides ("Vertical Settings"). The words stay from the last fitting chosen, even in a layout with no border |
| 50 | 14 | seven more, not worked out: 2 1 2 1 1 0 0 without a border, 3 1 3 1 1 0 0 with one |

The widths of a border and sash that are switched off are still there.

## Where things are in a layout

A layout does not store where anything is. It stores every block, border section and sash **in the coordinates it was drawn in**, with a cell number at offset 36, and the program stretches the bounding box of each into its place. So a block that doesn't reach all sides of its square is stretched out of shape, and so is a border strip that doesn't reach both ends.

With r counted from 1 down the quilt, and c from 0 across:

| Offset 30 | Cell | Place |
|---|---|---|
| 420 | 10 r + c | block in row r, column c |
| 416 | 0, 1 | the flat and the upright strip as designed, not drawn |
| 416 | 20+n, 40+n | n-th strip of the top and bottom border, left to right |
| 416 | 30+n, 50+n | n-th strip of the right and left border, top to bottom |
| 415 | 2 | the corner as designed |
| 415 | 10, 11, 12, 13 | top left, top right, bottom left, bottom right corner |
| 418 | 10 r + c | upright sash right of column c, in row r |
| 418 | 100 + 10 r + c | flat sash under row r, at column c |
| 417 | 200 + 10 (r-1) + c | the square where the sashes cross under row r, right of column c |

The strips of one side share the length of that side, without the corners, equally. Borders are as wide as the border width, sashes as the sash width.

In a layout with no border or sash file opened, the program makes plain rectangles for them. The designs may then also carry an ordinary cell number, so the same cell can appear twice.

The program itself seems to fill the block places **in the order the blocks have in the file**, row by row, and not by the cell number: we swapped the numbers 10 and 21 in a file and nothing moved. In files it saves, the two orders agree. When blocks were missing from a file (see the guide, "Traps"), it filled their places with other blocks of the file.

On point: each place is a square with the **diagonal of the block** as its side. The blocks are still stored flat. The program turns them 45 degrees anticlockwise and then stretches the bounding box into the place. Border and sashing go as in a straight layout, with that diagonal in place of the block's width and height: 2 x 2 blocks of 4 inches, border 2, sash 1 is 16.31 inches (`ONPBORD`). The setting triangles (419) are stored in quilt coordinates, border included, and lie under the blocks. Blocks that aren't square were not tried on point.

## PA and .PAL

256 colours of 3 bytes, red green blue, and 3 more bytes of 0, 771 in all. The first colour is "Color 1". Saving a palette after changing the blue of Color 5 from 0 to 128 changed one byte, at offset 14.

## FA

16 records of 162 bytes: 2 bytes of no meaning that we found, the folder (80 bytes, such as `.\FABRICS\TEXTURES`), the file name (80 bytes). Both end at the first 0.

## Other files

- Fabrics are ordinary Windows `.BMP` files, 2 or 16 colours. **Color Edit writes the new colours into the bitmap itself.**
- `QUILTPRO.INI`, in the program's folder, holds the settings as text, under `[Quilt-Pro]`.
- The program exports no other drawing format. Besides printing, it can put a bitmap on the Windows clipboard.
