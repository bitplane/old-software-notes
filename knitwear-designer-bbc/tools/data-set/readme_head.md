# Knitwear Designer: one-of-each test drawings

Knitwear Designer (BBC Micro, Database Publications, 1987; the title screen says "by Kendall Down"), the only release we have (its listing says
"this version 11:13 - 2/6/87"). Made in b-em (BBC B, 1770 DFS) on 31 December 2026 with typed answers and counted arrow-key presses; the list
and every key is in `../../notes/tools/data-set/spec.py`, the driver is `drive.py` beside it.

- `NAME.pattern`: the program's own file (DFS `F.Pattern`, load address 0, exec &3FFFF), copied off the disc after
  the emulator was closed. Each was made on a fresh disc with no earlier PATTERN.
- `NAME.prn`: the printed knitting instructions of the same run for back, front and sleeve, the raw printer bytes (Epson codes). The program's
  only other output. The making-up text that follows was not printed.
- `pictures/NAME.png`: the file opened again with **Edit Pattern** in a fresh emulator, on a disc where it was the only saved pattern:
  back, front, sleeve. The program's own drawing, before editing.
- `points.txt`: every number in every file, in screen units and in cm or inches, as `knit_read.py` reads it.

The base raglan is: centimetres, 3 stitches and 4 rows per cm, chest 60, rib 5, underarm 25, neck 40, "/" pressed 6 times, wrist to shoulder 40.
The base Freehand piece is in the first `free-` row. In Freehand one arrow press is one stitch sideways or one row up or down (L, R, U, d);
each move starts at the previous point. Front editing starts on point 1; N goes to the next point.

The files here were checked against the program's BASIC listing: a model of its arithmetic and of its editor, fed the typed answers and key
presses, gives the same header and the same points (`check.py`).
