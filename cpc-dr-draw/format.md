# DR Draw 1.0.1 .PIX (CP/M, CPC 6128)

Worked out from our drawings; reader `tools/readpix.py` (run over every `testdata/*.pix`). It is DR Draw's own record file, not a GSX metafile.

- File: whole 128-byte CP/M records. Content: fixed **records of 188 (0xBC) bytes**; record 0 is a header, records 1.. hold elements. Bytes after the last whole record are left-over buffer contents.
- Numbers: 4 bytes. Byte 0: bit 7 sign, bits 0-6 binary exponent (two's complement); bytes 1-3 mantissa, big-endian, value = m/2^24 * 2^exp. All zero = 0. `01 e0 00 00` = 1.75, `04 98 00 00` = 9.5.
- Coordinates: page units, y upwards (about 43 units-to-CPC-pixel across in mode 1; probably inches, not proven). Portrait default: values to about 10.5 seen.
- Words are 16-bit little-endian.

## Element record
| Offset | Size | |
|---|---|---|
| 0 | 1 | element type: 1 line, 2 polygon, 3 arc, 4 text, 5 bar, 6 markers, 7 circle. 0x80 = a spare/free slot (holds a stale copy), 0 = empty |
| 1 | 16 | bounding box: top, bottom, right, left |
| 17 | 2 | 1 in every sample (unknown) |
| 19 | 2 | style: polygon fill 0 hollow, 1 solid, 3 vertical lines; line type 1 solid, 2 long dash |
| 21 | 2 | colour (1 default, 2 red) |
| 23 | 2 | record number of the continuation record, 0xFFFF = none |
| 25 | 1 | chunk kind (below) |

For text, the style word is the lettering: 1 Machine, 2 Simplex. Enlarging Simplex text (`testdata/simp-small.pix`, `simp-large.pix`) changes only the box (offsets 1-16), the start point (27-33) and the height (42-45).

`p4-copy.pix` opens zoomed in, `p4.pix` was saved from a different session state; their header records differ at offsets 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 79, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108. The view is probably stored in the header (not proven).

## Chunks (from offset 25)
- 1 line, 2 polygon, 6 markers, 0x1F continuation: count word at 26, then count x (x, y) from offset 28. At most 20 points a record (a circle of 69 points takes records of 20+20+20+9, each repeating the element header).
- 4 text: y, x of the left end of the base line (note the order), direction x, y (1, 0), character height, length byte at 46, text from 47.
- 5 bar: the four box numbers again (top, bottom, right, left), no count.
- A circle is stored as its computed outline points (our one circle is open: first chunk kind 1).

## Arc record (type 3; `testdata/arc-open.pix`, `arc-fill.pix`)
Both are the same arc (centre (4.25, 8.0), radius 1.5, from 0 to 90 degrees, anticlockwise), ended with `Open` and with `Fill`.
- **No centre, radius or angles are stored**, only the box and computed points; `readpix.py` derives them from the points.
- Header as for any element: box = the curve's own extent (here reaching the centre), word 17 = 1, style 1 (line type solid when open, solid fill when filled), colour 1.
- 69 points in four records (20+20+20+9): record 1 has the chunk kind, records 2-4 are 0x1F continuations, each repeating the 25-byte element header; record 5 is a 0x80 slot.
- Open: chunk kind 1 (as a line). 69 points on the curve, equal steps of 90/68 = 1.32 degrees; the first is exactly the start, the last (4.25, 9.4999).
- Filled: chunk kind 2 (as a polygon). The first 66 points are those of the open arc, point 67 is the exact end (4.25, 9.5), point 68 the centre, point 69 the start again: a pie sector.
- Between the two files the headers differ only in the chunk kind; the other differences are in the last points.
- Our full circle also has 69 points, so the count does not seem to depend on the angle (two cases only).

## Unknown
Header record 0 (starts `20`, holds page/window-like numbers such as 10.5, 5.5, 8.645, -0.1448); word at 17; the style codes of Complex and Italic text; what follows the string in a text record; colour 0 and 3-7; fill codes above 3.
