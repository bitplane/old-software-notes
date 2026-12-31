# Object file (SEQ), written by lines 6180-6290, read by 6100-6170

`PRINT#` text, one number per line ended by CR (13): `N`, then N x (x, y, z), then `M`, then M edge entries
(point number from 1, 0 = pen up). No header, no view data, no end mark, no padding.
Also inside the program itself: `DATA` lines 8020.. (x,y,z ..., 999) and 9020.. (edges ..., 999).

## Numbers
As BASIC 3.5 prints them: a space or `-`, digits, a space, CR. So byte 0 of a file is a space (`20`), and
every line is `" 10 \r"`, `"-1 \r"`.
- At most 9 significant digits: .333333333333 gives `.333333333`, 123456789.5 gives `123456790`,
  1.0000000001 gives `1`, -7.123456789 gives `-7.1234568`.
- No zero before the point: `.5`, `-.01`.
- `E` form below .01 and from 1E+09 up: `.01`, but `9.999E-03`, `1E-03`, `1E-30`; `999999999`, but `1E+09`, `1E+10`.

## Loops that run once (BASIC 3.5 `FOR i=1 TO 0`)
- N = 0: one stray point (three lines) still follows the count. M then comes after it.
- M = 0: one stray entry still follows.
The stray values are whatever is left in the arrays: 0 when nothing was ever read, 999 where a `DATA` list
that was only `999` was read (its point gives 999, 0, 0).

| file (`testdata/fine/`) | contents, one line each |
|---|---|
| nothing | 0, 0, 0, 0, 0, 0 (N, stray point, M, stray entry) |
| empty-data | 0, 999, 0, 0, 0, 999 |
| point-one | 1, 5, 0, 8, 0, 999 |
| points-unread | 4, 12 coordinates, 0, 0 |
| edges-only | 0, 0, 0, 0, 3, 1, 2, 0 |

## Edge entries
Stored as typed, not checked: `9` with 4 points (edge-beyond), `2.75` (edge-fraction; drawing uses point 2).
A leading 0, two 0s in a row and a missing final 0 are kept as they are. An edge is drawn between two
neighbouring entries when neither is 0.

Reader: `tools/read_cadc4.py` (SEQ or D64). Checked: all files in `testdata/` and `testdata/fine/` give back
the typed values (to 9 digits). Saving a loaded file again gives the same bytes (flag, flag-resaved).
