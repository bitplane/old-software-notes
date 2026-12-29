# Flexidraw 5.5 files (C64)

## Picture (PRG on a CBM DOS disk, 32 blocks)
| offset | size | content |
|---|---|---|
| 0 | 2 | load address: `00 20` ($2000) in files saved by the drawing program; the sample `irish spring` has `00 80` |
| 2 | 8000 | VIC-II hi-res bitmap |

No header, no colour, no size field: 8002 bytes exactly. Cells run left to right, top to bottom
(40 x 25); each cell is 8 bytes, top row first; bit 7 is the left pixel. 1 = ink. So pixel (x,y) is
byte `2 + (y//8)*320 + (x//8)*8 + y%8`, mask `0x80 >> (x%8)`.
The drawing area beside the menu is x 0-271, y 0-199 (the menu covers columns 34-39 on screen).
The symbol libraries (`*.lib`) and `clip art` are the same format: ordinary pictures.
Checked: `line1`/`line2` in testdata differ in one end point by one pixel; 52 bytes differ, and the
reader gives bounds (40,40)-(200,120) and (40,40)-(200,121), the coordinates that were clicked.
Reader: `tools/flexidraw.py picture.prg out.png`.

## Colour (`NAME.gp`), written by Pen Palette ("Save a Color file")
PRG, 1025-1026 bytes, goes with picture `NAME`.
| offset | size | content |
|---|---|---|
| 0 | 2 | load address (`00 58` in ours) |
| 2 | 1000 | one byte per 8x8 cell, 40 x 25, left to right: the **pot number**, A=1 ... W=23 (0 under the menu columns) |
| 1002 | 23-24 | colour table: entry 0 (unused, `10`), then pots A-W; high nibble = ink colour, low nibble = paper colour |

Checked on `circle.gp`: unpainted cells hold 1 (pot A), the 32 cells painted with pot B hold 2, and table entry 2 is
`27` (red on yellow), as chosen in the program. Untouched pots are `cf` (two greys).

## Fonts, from the disk files only
PRG: load address + 512, 1024 or 2048 bytes = 8x8 glyphs in C64 screen-code order (64, 128 or 256
glyphs). `_old english` / `^old english` and `_times` / `^times` look like two halves of double-height
fonts (inference; confirmed for `/times` + `^times`: each letter is 2x2 cells, top halves at glyph codes c and c+64 of `/times`, bottom halves at the same codes of `^times`). `patterns` is a font of 8x8 fill tiles.

## Programs on the disk
`preferences` is a BASIC program that writes a small `preferences` file (printer choice).
