# CAD GEM figure file

SEQ file on a 1541 disk; the name is byte $01 followed by what was typed at SAVE (listers often show $01 as a dot).
LOAD lists only such names: a file written as `?box` did not appear. Spaces typed in a name are not kept
(`PART 2 OF 10` was saved as `PART2OF10`).

A list of values, each ended by CR ($0D), written with BASIC PRINT#. No magic number, no version.

| order | value |
|---|---|
| 1 | number of points, P |
| 2 | number of lines, L |
| 3 | number of figures, F |
| next F | figure names (PETSCII; unshifted letters are $41-$5A) |
| next 4F | per figure: first point, last point, first line, last line (from 0, both ends included) |
| next 3P | per point: X, Y, Z |
| next 2L | per line: from point, to point (from 0, over the whole file) |

All names come first, then all the ranges. Example, `line.seq` (byte offsets):

| offset | bytes | meaning |
|---|---|---|
| 0 | ` 2 \r` | P = 2 |
| 4 | ` 1 \r` | L = 1 |
| 8 | ` 1 \r` | F = 1 |
| 12 | `LINE\r` | figure name |
| 17 | ` 0 \r 1 \r 0 \r 0 \r` | points 0-1, lines 0-0 |
| 33 | `-60\r-20\r 0\r` | point 0 |
| then | ` 60\r 20\r 0\r` | point 1 |
| then | ` 0 \r 1 \r` | line 0 |

## Numbers

Two spellings. Counts and indices are `space digits space CR` (PRINT# of a number). Coordinates are
`space digits CR` or `-digits CR` (the text of a number). A reader should strip and parse.
Typed coordinates are whole. ROTATE, SCALE and DISTORT rewrite them, and the file then holds fractions
to BASIC's 9 digits: ` 14.125241`, `-42.432035`. A rotation is not exact: (-40,-30,-20) turned right 45 degrees
is (-42.432035, -30, 14.125241). No exponent form was seen.

## Figures

- One figure in memory: SAVE stores the **save name** as the figure name (CREATE `first`, SAVE `second` gave SECOND).
- "SAVE AS ONE FIGURE? Y": F = 1, the name is the save name, the ranges cover everything.
- "N": F figures with their CREATE names, each with its own ranges. Line indices stay counted over the whole file.

## Odd files the program itself writes

- **EDIT > ADD > POINTS does not raise P.** The new point is counted in the figure's range but P is not,
  so SAVE writes only the first P points: `edit-add-point.seq` has P = 4, range 0-4, four points; the added point is lost.
- Deleting a point after that lowers P again, and a file can then have lines to a point that is not there:
  `edit-del-point.seq` has P = 3 and a line 2-3.
- A reader should not trust the ranges to stay inside P, or line indices to be below P.
- A line may run from a point to itself (`line-dot.seq`), and the same line may appear twice (`line-twice.seq`).

Coordinates: X to the right, Y **down**, origin at the middle of the screen. Z is depth; a positive Z is farther
away (VIEW draws the point nearer the middle).

## The program's own text list

EDIT > LIST > PRINTER prints the points (4 decimals) and the lines (point numbers **from 1**). The
`.list.txt` files beside the test drawings are these printouts; they agree with the reader.

Reader: `tools/cadgem_read.py`. Test files: `../testdata/` and `../testdata/fine/` (`tools/check.py` compares
them with the typed numbers and the printouts).
