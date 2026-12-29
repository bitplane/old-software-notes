# T-CAD-Y file formats

Reader: `tools/tex_read.py FILE...` (`-o DIR` writes PNGs). Checked: its decode of 23 .TEX files matched the program's screen after
a restart and reload with 0 differing pixels (compared: x 2..545, y 0..172 of the sheet).

## .TEX (whole sheet) and .PEX (part of a sheet): raster pictures, no objects, no scale, no units
A GFA BASIC `GET` block, big-endian:

| offset | size | meaning |
|---|---|---|
| 0 | 2 | width - 1 (.TEX: 549) |
| 2 | 2 | height - 1 (.TEX: 174) |
| 4 | 2 | bit planes (2, medium resolution) |
| 6 | rows | ST screen words: per 16 pixels one word of plane 0, then one of plane 1; a row is ceil(width/16)*4 bytes (.TEX: 140) |
| end | 2 | CR LF after the picture |

.TEX is always 24508 bytes. .PEX is sized to the box chosen (PART1.PEX: 141 x 50, 1808 bytes).
BOX.TEX colour counts {3: 1044, 0: 95206} ; the last 2 bytes are 0d 0a (CR LF). So the background is colour 0 and black lines are colour 3 (both plane bits set).
Anything visible on the sheet is in the file, **including the grid dots** (BOX22.TEX, BOXMM.TEX). The grid size and inch/metric setting are not stored:
the same pixels mean different sizes on different grids.

## .POL (last polygon)
1 byte N, then ASCII: 6 digits per point (XXX then YYY, Atari screen pixels: sheet x + 1, row + about 9 or 10), then CR LF.
POLY.POL: N = 6, 8 entries: (100,49) (100,49) (250,30) (350,79) (300,139) (140,120) (420,149) (000,000). The first point appears twice;
(420,149) is where the right button was pressed to leave, although no segment to it was drawn on screen. One sample only.
`MORE > poly L` draws it following the pointer (PNG: testdata/reopened/poly-pol.png).

## .MAT (materials list)
Plain text report with CR LF, pound sign as byte 9C hex (CONCRETE.MAT, 257 bytes). The program writes it but cannot load it.
