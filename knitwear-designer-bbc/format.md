# Knitwear Designer pattern file (DFS file F.PATTERN)

A file the program creates appears in the catalogue as `F.Pattern` (that is how `OPENOUT"Pattern"` writes it), load 0, exec &3FFFF. The one
on the original disc is `F.PATTERN`. DFS takes either.

BBC BASIC II `PRINT#` items: `40 hh hh hh hh` integer (4 bytes, high first); `FF m0 m1 m2 m3 ee` real (mantissa low byte first, its top bit
is the sign, leading 1 implied; value = m / 2^32 * 2^(ee-128); all zero = 0). The tension is stored as two reals, everything else as integers.

| Offset | Item |
|---|---|
| 0 | integer: grid step: 1 = inches; 5 = centimetres (Raglan, Square, Drop); 10 = centimetres, Freehand |
| 5 | real: stitches per unit (2 to 15) |
| 11 | real: rows per unit (2 to 15) |
| 17 | BACK, then FRONT, then SLEEVE: n, mirror, top (3 integers, 15 bytes), then n+1 pairs X, Y (integers, 10 bytes a pair) |

So a file is 17 + 3 x 15 + 10 x points bytes: Raglan 282 (7+8+7 points), Square 262 (7+8+5), Drop Shoulder 402 (11+12+11).
`n` is the last point index, `mirror` -1 = draw mirrored about the first point's X / 0, `top` the index of the point marked "Arrow=Top"
(the last armhole point in Freehand; in the styles a fixed number: Raglan 5, 5, 5; Square 5, 5, 4; Drop 9, 9, 10).

X, Y are screen units: 1 stitch = 4 in X, 1 row = 4 in Y, Y = 20 is the cast-on edge. Point 0 is the centre line at the cast-on edge.
cm (or inch) = (X - X0) / (4 * stitches), (Y - 20) / (4 * rows). X0 depends on style and tension, not on the garment alone:

- styles: X0 = 10 + 4*stitches + INT(chest * 1.05265)/2 * 4*stitches / 2 (chest truncated to a whole number);
- Freehand: X0 = 10 + (j DIV 2) * 4*stitches, where j is the first multiple of the grid step above 714 / (4*stitches).

Back points are left of X0. A styles FRONT is the back's left half again with its own two last points (neck, then centre). A Freehand FRONT
is the BACK mirrored to the right of X0, plus one point: X(last-1) = X of the point before it - 8 (2 stitches), before the user's front edits.

Chest size and the other answers are not stored. No name, date, version or checksum. A design left before `CLOSE#` leaves a 16384-byte file of
zeros (tried: CTRL+BREAK at the neckline question); Edit Pattern then stops with "Type mismatch at line 2830".

Reader: `tools/knit_read.py FILE [--svg OUT]`. Source: F.RAGLAN/SQUARE/DROP/FREE (writers), F.EDIT (reader), listed with `tools/detok.py`.
Checked against `testdata/fine/` with `tools/data-set/check.py`, which works the same numbers out from the typed answers.

## Printout (`-printfilebin`, not a drawing)
Plain ASCII for an Epson printer: each piece's name in wide type (ESC codes) and its knitting instructions. The pictures are not printed.
