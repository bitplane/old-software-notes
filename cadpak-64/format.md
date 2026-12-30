# CADPAK-64 files

All are ordinary CBM DOS `PRG` files on a D64/1541 disk. CADPAK adds the prefix itself: `p.` picture,
`o.` object/font sheet (same format as a picture, only the prefix differs), `z.` set of 7 fill patterns
(program disk: `z.fill.p`). There is no export to other formats; the only other output is the printer.

## Picture (`p.`) - seen in our files; 37 blocks, 9266 bytes
| file offset | memory | size | contents |
|---|---|---|---|
| 0 | | 2 | load address `00 A0` = $A000 |
| 2 | $A000 | 8000 | hires bitmap 320 x 200 in C64 order: 25 rows of 40 cells of 8 bytes (top line first, bit 7 leftmost) |
| 8002 | $BF40 | 192 | unused (zero in our files) |
| 8194 | $C000 | 1000 | one colour byte per 8 x 8 cell: high nibble = set pixels, low nibble = clear pixels (`01` = black on white) |
| 9194 | $C3E8 | 72 | sprite pointers (cursor shapes, at $C3F8) and program variables from $C400; meaning not decoded |

- The black frame of the chosen paper size is part of the bitmap, so it is in every picture.
- **No paper size, units or scale that we could identify**: the file is the screen. The manual says to clear the
  screen with the same printout size and dimensions before restoring, or measurements are wrong.
- The bytes from $C400 on differ between pictures whose drawing differs (last points, work values).
- Screen scale at the small paper used here (4.5625 x 3.21875 in): 70 pixels per inch across, 62 up
  (the frame runs from x 0 to 319 and y 0 to 199). Point (x,y) inches -> pixel about (70x, 199-62y):
  (3.6,0.6) was drawn at (252,162).

Reader: `tools/cadpak_read.py DISK.d64` or `tools/cadpak_read.py p.name out.png`.

## `o.` object/font sheet - seen in our `o.obj`
Byte for byte the same layout as a picture (load $A000, 9266 bytes, 37 blocks): it is graphic screen 2, paper frame
included. An object is just the pixels in its 16 x 16 place on the sheet; nothing else marks it. The one we drew with
the blue cursor in its starting (middle) position has its pixels at x 157-164, y 85-95 (8 x 11 of the 16 x 16 place).
Manual 7.21: 104 objects a sheet, each with its key letter under it. **The grid of places (origin, spacing) is not
decoded.** The program's supplied sheets `o.tutor objects` and `o.old english` have the same size and load address.

## `z.` fill patterns - seen in our `z.test` and the supplied `z.fill.p`
514 bytes, 3 blocks: load address `40 C8` = $C840, then eight 64-byte blocks, each a C64 sprite image (24 x 21 dots,
3 bytes a row), used to show the patterns beside the drawing. Blocks 1-7 are patterns 1-7 from the top of the on-screen
list; block 0 is some other shape. In a pattern block the first two bytes of a row are the same 8 dots twice and the
third is 00; the 8 x 8 pattern is byte 0 of rows 0-7 (file offset 2 + 64 n + 3 r), repeated downward in the sprite.
Byte 63 of a block is non-zero in places and not decoded. Editing one pixel of pattern 2 (the bricks) changed exactly
four bytes: rows 3 and 11, bytes 0 and 1 (`80` -> `A0`).

## Printer
With printer type 3 (CBM 1525) a small printout, captured raw by VICE, starts `0F 08 1B 10 00 50 FF 81 81 ...`
(1525 graphics mode and dot position). Not decoded.
