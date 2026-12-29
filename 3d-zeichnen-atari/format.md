# File formats (from our saves, 29 December 2026; all facts seen in files)

ASCII, lines end CR LF, no header.

## .CRD (folder \CRD\)
Line 1: number of entries N. Then N lines `x,y,z` (integers, no leading zeros).
`0,0,0` is not a point: it ends the polyline (key `*`). So no vertex can be at the origin.
The last polyline has no terminator if `*` was not pressed (prism.crd, wall.crd end on a point).
Empty polylines (two `0,0,0` in a row) occur: M MERGE puts one extra `0,0,0` between the old and the merged data (merged.crd);
H pressed after `*` also leaves them.
Nothing else is stored: no fill, no view, no units.

H (raise by dz, last n entries, `0,0,0` counts as an entry) appends: `0,0,0`, the n entries with z+dz (terminators unchanged), `0,0,0`,
then for each of the n: `x,y,z`, `x,y,z+dz`, `0,0,0` (the final terminator is missing).

## .PO (folder \PO\)
Eight lines, one integer each: AL, BE, GA (angles, degrees), PH (zoom/opening), XV, YV, ZV (observer position), and an eighth
number: the view (V0..V4) in force. Our saves in V0 have 0; supplied files have 1 (perspective only) or 0, and loading DEDESSUS.PO
(ends 1) switched to the perspective-only screen.
