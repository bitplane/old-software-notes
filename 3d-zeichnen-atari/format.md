# File formats (from our saves, 29 and 31 December 2026; all facts seen in files)

ASCII, lines end CR LF, no header, no end-of-file byte. Checked over testdata/fine (34 .CRD, 19 .PO) with notes/tools/check_fine.py.

## .CRD (folder \CRD\)
Line 1 (offset 0): number of entries N. Lines 2..N+1: `x,y,z`, one entry each. No leading zeros, no padding.
- `0,0,0` is not a point: it ends the polyline (key `*`). Typing the point 0,0,0 with `+` writes the same line (line-through-origin = lines-two, byte for byte).
  A coordinate may be 0 as long as not all three are (`0,0,50`, `50,0,0`).
- The last polyline has no terminator if `*` was not pressed. Empty polylines (two `0,0,0` in a row) and a polyline of one point occur.
- Empty drawing: `0` and then one line `0,0,0` (10 bytes), the only file with a line after the N entries.
- Deleted points (`-`) are not kept.
- Numbers: typed points are whole, 0..199 (x, y), 0..318 or so (z). `h` can give negative and fractional z (`-30`, `62.5`, `50.001`) and large ones (`100050`).
  Exponent form was not reached (an `h` rise large enough for it crashes the program).
- M MERGE: old entries, one `0,0,0`, the merged entries.
- Nothing else is stored: no fill, no view, no units.

H (raise by dz, last n entries, `0,0,0` counts as an entry) appends: `0,0,0`, the n entries with z+dz (`0,0,0` stays `0,0,0`), `0,0,0`,
then for each of the n: `x,y,z`, `x,y,z+dz`, `0,0,0` (the final terminator is missing). For a terminator among the n that gives three `0,0,0`.

## .PO (folder \PO\)
Eight lines, one integer each: AL, BE, GA (angles, degrees), PH (zoom/opening), XV, YV, ZV (observer position), and the view V0..V4 in force (0..4).
Angles are not brought into 0..360 (BE -25 and 395 saved as such); PH may be negative (-20).
Supplied files have 1 (perspective only) or 0 there, and loading DEDESSUS.PO (ends 1) switched to the perspective-only screen.
