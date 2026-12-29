# Knitwear Designer pattern file (DFS file F.PATTERN, load/exec 0)

BBC BASIC II `PRINT#` items: `40 hh hh hh hh` integer (big-endian); `FF m0 m1 m2 m3 ee` real (mantissa low byte first, top bit = sign,
implied leading 1; value = m / 2^32 * 2^(ee-128); all zero = 0).

    s%, xd, wd                     grid step (1 inch mode; 5 cm; 10 cm in Freehand), stitches per unit, rows per unit
    3 times (BACK, FRONT, SLEEVE):
        n, mirror, top             last point index, -1 = draw mirrored about the first point's X / 0, index of the "top" point
        (n+1) x (X, Y)             screen units; 1 stitch = 4 in X, 1 row = 4 in Y; Y=20 is the cast-on edge

cm (or inch) = (X - X0) / (4*xd), (Y - 20) / (4*wd). Chest size and the other answers are not stored.
Reader: `tools/knit_read.py FILE [--svg OUT]`. Source: F.RAGLAN/SQUARE/DROP/FREE (writers), F.EDIT (reader), listed with `tools/detok.py`.
