# PCQuilt for Windows file formats

Files of the PCQuilt for Windows demo, version 1.0 (Nina Antze, 1987-1996). The demo writes nothing, so this was worked out from the sample files that are installed with it, and checked by opening **altered copies** of them in the program. `tools/pcquilt.py` reads all the installed blocks, borders, quilts, the library, the four text palettes and the fabrics without an error, and its drawings of four quilts and two blocks match the program's picture in shapes, places and colours. It draws patterns as hatching and has no lattice.

Marks: **[C]** confirmed by altering a file (or a picture that leaves no other reading), **[I]** inferred from the samples, **[?]** unknown.

All numbers are little-endian 16-bit integers unless said otherwise. y points **down**.

## Block (`.PC3`, `.PC4`, ... `.PCn`)

The whole file is one block:

| Offset | | |
|---|---|---|
| 0 | | [?] 0 in block files. In quilts also 16, 21, 22, 23, 44. Changing it had no visible effect |
| 2 | n | [C] number of shapes. Data after them is ignored |
| 4 | grid | [I] 1 to 12, the number in the file type |
| 6 | n x 82 bytes | the shapes, back to front |

## Shape, 82 bytes

| Offset | | |
|---|---|---|
| 0 | 10 words | [C] x of the points |
| 20 | 10 words | [C] y of the points |
| 40 | 4 words | [C] bounding box: left, right, top, bottom. **Not used to draw** a polygon or line; it is what a drunkard's path piece is drawn from |
| 48 | 4 bytes | [C] a colour value (red, green, blue, 0), **not used to draw**; often 0. In drunkard's path pieces: the corner, 1 to 4 |
| 52 | word | [C] number of points (2 a line, 3, 4, 5 seen) |
| 54 | 11 words | zero |
| 76 | word | [C] kind: 10 and 11 are the two halves of a drunkard's path. Everything else is an ordinary polygon (0, 1, 3, 224 tried, all drawn alike). Four-point shapes carry many other values, meaning [?] |
| 78 | word | [?] 0 or -1. -1 made no visible difference |
| 80 | word | [C] **colour number**: this is what is drawn |

Colour numbers 0 to 63 are places in the current palette. **65 to 82 are the 18 places of the pattern bar**, left to right (65, 66, 68, 73, 77, 80, 81, 82 tried). A file with 64 stopped the program with "Subscript out of range".

A block is drawn in a square from (14, 14) to (206, 206): 192 units, so a grid 3 cell is 64 and a grid 4 cell 48.

**Drunkard's path** [C]: two shapes with the same box and corner, the four points unused (they hold leftovers such as 0 or -64). Kind 10 is a quarter circle in the named corner, radius three quarters of the side; kind 11 is the rest of the square. Each has its own colour. Corner 1 is bottom right, 2 bottom left, 3 top right, 4 top left. A kind 11 alone fills the whole square; a kind 10 alone behaves oddly (corners 1 and 3 filled the square and drew the arc, 2 and 4 drew nothing).

## Library (`.LBR`)

[C] A word with the number of blocks, then for each a block as above followed by a **13-byte name**, padded with spaces.

## Border (`.BDR`)

[C] Three blocks, one after the other: the **side unit** (repeated down the left, mirrored on the right), the **top unit** (along the top, mirrored at the bottom) and the **corner** (all four corners). Any of them may have no shapes.

[C for Crows Foot: its shapes are not drawn] **Anything after the third block is not used.** Most installed borders are much longer than their three blocks and carry old data there, as if the file had been written over a longer one.

Coordinates are those of the border grid: the corner is in the square whose lower right is (48, 48), the top unit runs from x 48 to 96 above y 48, the side unit from y 48 to 96 left of x 48.

## Quilt (`.QLT`)

Head, 16 bytes:

| Offset | | |
|---|---|---|
| 0 | 0 | |
| 2 | n | [I] number of blocks in the quilt, across x down |
| 4 | across | [I] |
| 6 | down | [I] |
| 8 | 40 or 0 | [?] 40 changed to 13: no visible change |
| 10 | 0 | [?] set to 15 the program closed |
| 12 | 0 | [?] |
| 14 | m | [I] 7 or 9: number of 6-byte records that follow |

Then **m records of three words** (flag, colour number, 0). [C] In a record with flag -1 the colour paints the band round the quilt (offset 18, the colour of the first record, changed from 13 to 9 in `TWISTER.QLT`: the band turned from cyan to red). Where there are two such records the later, non-zero one is what shows [I]. What each record stands for is [?]; presumably painted areas such as band and lattice.

Then **38 border blocks** and **n quilt blocks**, each a block as above (empty ones are 6 bytes), and the file ends.

[C] The quilt blocks are row by row, left to right. Each is drawn in the usual 14 to 206 square and fills one place of the quilt, 48 units wide: block c of row r (from 0) has its top left at (48 + 48 c, 48 + 48 r).

Border blocks are stored **already in place**, in quilt coordinates (band from 0 to 48, inner quilt from 48):

| Slot (from 0) | |
|---|---|
| 0, 1 | [C] first piece of the left and of the right side |
| 2 to down | [I] the other left pieces |
| then down - 1 more | [I] the other right pieces |
| 20, 21 | [C] first piece of the top and of the bottom |
| 22 ... | [I] the other top pieces (across - 1), then the other bottom pieces |
| 34 to 37 | [I] corners: top left, top right, bottom left, bottom right |

Unused slots are empty. Corner blocks can be large (in `1TEST.QLT` they cover the whole 48 x 48 corner).

No sample has lattice stripping, so how it is stored is [?].

## Palette (`.PAL`)

[C] Text: a line `[ARTAPI]`, then `Colors Row1=` to `Colors Row4=`, each with 16 decimal numbers separated by spaces. Each number is a Windows colour, red + 256 green + 65536 blue. Colour number 0 is the first of row 1, 16 the first of row 2. A new `.PAL` file in the program's folder appears in the palette list.

The default palette is inside `PCQWDEMO.EXE` as the same four rows of numbers; the reader takes it from there with `--pal PCQWDEMO.EXE`. **`PALETTE.PAL` as installed is not such a text file** (1988 bytes of binary that looks like shapes) [?].

## Fabric pattern (`.FBQ`)

[C] An ordinary Windows bitmap (`BM`), 8 x 8 pixels, 4 or 8 bits.

## Other

`.pct` and `.pcd` are named in the program; no such files are installed [?].

A bad file can end the program: "Illegal function call" or "Subscript out of range", then Windows is back.
