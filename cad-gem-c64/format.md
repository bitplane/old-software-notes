# CAD GEM figure file

SEQ file on a 1541 disk; the name is byte $01 followed by what was typed at SAVE (listers often show $01 as a dot).
LOAD lists only such names: a file written as `?box` did not appear.
Saving a single figure stores the SAVE name as its figure name (CREATE `box`, SAVE `boxz` gave BOXZ; seen once).
A list of values, each ended by CR ($0D), written with BASIC PRINT#. No magic number, no version.

| order | value |
|---|---|
| 1 | number of points, P |
| 2 | number of lines, L |
| 3 | number of figures, F |
| next F | figure names (PETSCII; unshifted letters are $41-$5A) |
| next 4F | per figure: first point, last point, first line, last line (all from 0) |
| next 3P | per point: X, Y, Z |
| next 2L | per line: from point, to point (from 0, over the whole file) |

All names come first, then all the ranges.

Numbers appear in two spellings. Counts and indices are `space digits space CR` (PRINT# of a number).
Coordinates are `space digits CR` or `-digits CR` (text of a number). A reader should strip and parse.

Coordinates: X to the right, Y **down**, origin at the middle of the screen. Z is depth.
A line may run from a point to itself (Return twice on one point).

"Save as one figure?" answered N keeps F figures, as in two.seq.
A positive Z is farther away (VIEW draws the point nearer the middle). What Y writes has not been seen
(expected: F = 1).

Reader: `tools/cadgem_read.py`. Test files: `../testdata/`.

## Found while writing files

- CAD GEM opened a file with 445 points. How many it can hold isn't known.
