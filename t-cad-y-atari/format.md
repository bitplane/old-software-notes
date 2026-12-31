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
| 6 | rows | ST screen words: per 16 pixels one word of plane 0, then one of plane 1; a row is ceil(width/16)*4 bytes (.TEX: 140). The bits past the width in a row's last words are rubbish (below) |
| end | 2 | CR LF after the picture |

.TEX is always 24508 bytes. .PEX is sized to the box chosen (PART1.PEX: 141 x 50, 1808 bytes).
BOX.TEX colour counts {3: 1044, 0: 95206} ; the last 2 bytes are 0d 0a (CR LF). So the background is colour 0 and black lines are colour 3 (both plane bits set).
Anything visible on the sheet is in the file, **including the grid dots** (BOX22.TEX, BOXMM.TEX). The grid size and inch/metric setting are not stored:
the same pixels mean different sizes on different grids.

**Padding bits** (31 Dec, testdata/fine): a .TEX row is 560 bits wide for 550 pixels, and the last 10 are not part of the picture.
BOX.TEX and UNDO.TEX show the same pixels but differ in 6 bytes, at offsets 142-145 (end of row 0) and 24503-24504 (end of the last row).
Compare decoded pixels, not bytes.

A .PEX is exactly the rectangle of the sheet: PART16/17/32/PARTBOX match PARTS.TEX pixel for pixel at (100,39), (100,39), (100,39),
(90,35). Widths 16 and 17 show the row padding: 4 bytes a row against 8 (92 and 176 bytes for 21 rows).

Grid dots, as columns between dots (1 ft apart in feet mode): 91.0*65.0: 6; 45.0*32.0: 12; 22.0*16.0: 24; 09.0*06.0: 60; metric 13.9*9.80: 10.

## .POL (last polygon)
1 byte N, then ASCII: 6 digits per entry (XXX then YYY), then CR LF. X = sheet column + 1, Y = sheet row + 10 (checked against
POLY5.TEX). Entry 0 repeats the first corner; **entries 1..N-1 are the corners**, which is what poly L draws; entry N is the place
where the right button was pressed. Usually one more entry follows (000000, or left over from an earlier polygon), so N+2 entries
in all and 6*(N+2)+3 bytes. POLYCLOS.POL (last click back on the first point) has only N+1 entries, N=6, and its entries 4 and 5
are (101,50) and (401,149), so the place of the right button became a corner: on screen too a line was drawn to it. Read N-1 corners
from entry 1 and do not count on anything after entry N.

## .MAT (materials list)
Plain text report with CR LF, pound sign as byte 9C hex (CONCRETE.MAT, 257 bytes). The program writes it but cannot load it.

## Checked on 31 December (testdata/fine, 80 .TEX, 4 .PEX, 4 .POL, 5 .MAT)
All 80 .TEX decoded the same as the program's screen after a restart and reload (0 differing pixels). Against the clicks: columns
exact (one dashed line ends a column short, in its gap), rows the same or one higher (the emulated pointer). .MAT: heading line
(material), column names, one line per item, CR LF, padded with spaces.
