# DR Draw 1.0.1 .PIX (CP/M, CPC 6128)

Worked out from our drawings; reader `tools/readpix.py` (run over every `testdata/*.pix` and `testdata/fine/*.pix`). It is DR Draw's own record file, not a GSX metafile.

- File: whole 128-byte CP/M records. Content: fixed **records of 188 (0xBC) bytes**; record 0 is a header, records 1.. hold elements. Bytes after the last whole record are left-over buffer contents.
- Numbers: 4 bytes. Byte 0: bit 7 sign, bits 0-6 binary exponent (two's complement); bytes 1-3 mantissa, big-endian, value = m/2^24 * 2^exp. All zero = 0. `01 e0 00 00` = 1.75, `04 98 00 00` = 9.5.
- Coordinates: page units, y upwards (about 43 units-to-CPC-pixel across in mode 1; probably inches, not proven). The default view shows y 5.5 to 10.5 and x -0.14 to 8.64; zoomed out, points can be negative or past the page (`line-beyond-page`: -2, 11.5).
- Words are 16-bit little-endian.

## Header record 0
| Offset | Size | |
|---|---|---|
| 0 | 1 | 0x20 |
| 1 | 24 | 0xFF |
| 26 | 1 | layout letter: `s` Full (the default), `p` Portrait, `l` Landscape |
| 43 | 16 | view window: top, bottom, right, left. Default 10.5, 5.5, 8.645, -0.145. Zoom In, Zoom Out and Pan change it, and the file reopens in that view |
| 59 | 16 | a second window: the page frame. Landscape 10.375, 5.625, 7.485, 1.015; Portrait 10.375, 5.625, 6.182, 2.318 |
| 75 | 8 | grid spacing x, y (0.25; 0.5 after `Sz*2`, 0.125 after `Sz/2`) |
| 91 | 1 | grid dots: 0x01 shown, 0xFE hidden |
| 92 | 1 | snap: 0x01 on, 0xFE off |
| 93 | 16 | a third window, the same as the one at 43 in every file but the landscape and portrait ones |

Offsets 27-42 change with the drawing and are not understood.

## Element record
| Offset | Size | |
|---|---|---|
| 0 | 1 | element type: 1 line, 2 polygon, 3 arc, 4 text, 5 bar, 6 markers, 7 circle. 0x80 = a spare/free slot (holds a stale copy), 0 = empty |
| 1 | 16 | bounding box: top, bottom, right, left |
| 17 | 2 | fill style index (GSX), 1 where there is no choice; see below |
| 19 | 2 | fill interior, line type, marker type or lettering; see below |
| 21 | 2 | colour 0-7 (1 default white, 2 red, 3-7 green in mode 1, 0 black) |
| 23 | 2 | record number of the continuation record, 0xFFFF = none |
| 25 | 1 | chunk kind (below) |

### Words 17 and 19 (every value the menus offer; `testdata/fine/`)

| Element | word 19 | word 17 |
|---|---|---|
| line, open arc, open circle | 1 solid, 2 long dash, 3 dots, 4 dash-dot, 5 second dashes | 1 |
| polygon, bar, filled circle or arc | 0 hollow, 1 solid | 1 |
| same, the six dot patterns | 2 | 1-6, thin to dense |
| same, hatched | 3 | 1 vertical, 2 horizontal, 3 diagonal /, 4 diagonal \\, 5 square grid, 6 diagonal grid |
| markers | 1 `.`, 2 `+`, 3 `*` (default), 4 `o`, 5 `x` | 1 |
| text | 1 Machine, 2 Simplex, 3 Complex, 4 Italic | 1 |

## Points are lost: a bug in the program
A line, polygon or marker set picked with more than 20 points loses the 21st, 42nd, ... point. The record's count word says 21, only 20 points fit (28 + 20*8 = 188), and the continuation starts with point 22. 25 picks give 21 + 4 in the counts and 24 points in the file; 45 give 21 + 21 + 3 and 43. The loaded drawing shows the gap. Read at most 20 points per record. Arcs and circles (computed points) count 20 and lose nothing.

## Order, deleting
- Records are in drawing order. Put to Back moves the element to the first place (`bars-two` against `bars-two-put-to-back`).
- A deleted element is gone from the saved file (`lines-two-deleted`), and Undelete after reloading finds nothing. Undelete before saving appends it at the end (`lines-two-undeleted`).
- A 0x80 slot after the last element holds a stale copy of an element, not the deleted one.

## Text
The Machine height is 0.2339 as typed and becomes 0.2047 after any change (colour, move). The restyled (stroked) texts of `testdata/fine/` are 0.2047. Enlarging Simplex text (`testdata/simp-small.pix`, `simp-large.pix`) changes only the box (offsets 1-16), the start point (27-33) and the height (42-45).

## Chunks (from offset 25)
- 1 line, 2 polygon, 6 markers, 0x1F continuation: count word at 26, then count x (x, y) from offset 28. At most 20 points a record (a circle of 69 points takes records of 20+20+20+9, each repeating the element header).
- 4 text: y, x of the left end of the base line (note the order), direction x, y (1, 0), character height, length byte at 46, text from 47.
- 5 bar: the four box numbers again (top, bottom, right, left), no count.
- A circle (type 7) is stored as 69 computed outline points: open = chunk kind 1, filled = 2. Its box gives centre and radius (`circle-open`: top 9, bottom 7, right 5, left 3 for centre 4,8 radius 1). Scaled unevenly it is an ellipse with the same type (`circle-scaled-ellipse`).

## Arc record (type 3; `testdata/arc-open.pix`, `arc-fill.pix`)
Both are the same arc (centre (4.25, 8.0), radius 1.5, from 0 to 90 degrees, anticlockwise), ended with `Open` and with `Fill`.
- **No centre, radius or angles are stored**, only the box and computed points; `readpix.py` derives them from the points.
- Header as for any element: box = the curve's own extent (here reaching the centre), word 17 = 1, style 1 (line type solid when open, solid fill when filled), colour 1.
- 69 points in four records (20+20+20+9): record 1 has the chunk kind, records 2-4 are 0x1F continuations, each repeating the 25-byte element header; record 5 is a 0x80 slot.
- Open: chunk kind 1 (as a line). 69 points on the curve, equal steps of 90/68 = 1.32 degrees; the first is exactly the start, the last (4.25, 9.4999).
- Filled: chunk kind 2 (as a polygon). The first 66 points are those of the open arc, point 67 is the exact end (4.25, 9.5), point 68 the centre, point 69 the start again: a pie sector.
- Between the two files the headers differ only in the chunk kind; the other differences are in the last points.
- Arcs of 45, 90, 180 and 270 degrees and full circles all have 69 points: the count does not depend on the angle.

## Unknown
Header bytes 27-42 and past 108; what follows the string in a text record. An empty picture cannot be saved, so there is no file with no elements.
