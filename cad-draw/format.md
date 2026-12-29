# CAD/DRAW 1 format: additions

To the notes in `notes/format.md`. All from drawings in `new/testdata/`, made with 1.11a. Offsets in a record are from its start.

## Dimensions (kinds 52 and 50)

A distance dimension record (306 bytes): points at 90..179, entry 0x10 at 180, entry 0x20 at 198, five 0x40 entries from 216. The eight u16 of entry 0x20:

| Record offset | Arrow line (kind 50) | Field | Settled by |
|---|---|---|---|
| 200 | 146 | number height, 1/100 mm (0 in arrow lines) | dimh7: 700 |
| 202 | 148 | tolerance height | dimtolh: 400 |
| 204 | 150 | text shown (1) | 0 in arrow lines |
| 206 | 152 | line shown (1) | not varied |
| 208 | 154 | extension line at the start | dimnoex (old set) |
| 210 | 156 | **arrow head type at the start** | dimnoa1, dimah2, dimah9, arrow2 |
| 212 | 158 | extension line at the end | dimnoex2: 0 |
| 214 | 160 | **arrow head type at the end** | dimnoa2, dimah2, dimah9, arrow2 |

So the "arrow" fields are not yes/no. They hold the type: 0 none, 1 inside filled, 2 outside filled, 3 inside unfilled, 4 outside unfilled, 5 inside open, 6 outside open, 7 oblique, 8 oblique jutting out, 9 point, 10 point jutting out, 11 circle, 12 circle jutting out. 0, 1, 2, 7, 9, 11 are checked in files; the others follow the order in the window.

- **The dimension colour is in the record**, at 72 (the "pattern colour"), not in the line colour at 68 (dimred: ff 00 00 at 72). The old note that the text colour isn't kept is wrong.
- Line width of a dimension is the usual field at 88 (dimlw: 70).
- Fractional digits aren't stored; only the text changes (dimdig0).
- "Centered", "Close to line", "Fixed distance", "Moved perpendicularly" aren't flags: only the points differ. With "Close to line" off the fifth point is the clicked place.

## Header and groups

- 0x29E is Change author (chauthor). 0x9E (Author) can't be typed: the details window only shows it.
- 0x2F8 is the number of groups: 2 in grp2. After releasing one (grpfree) the other is renumbered from 2 to 1 and 0x2F8 is 1.
- Layer at record 62 counts from 0 (lay5: 4).

## Lettering

"A1" from the line editor is 3 objects: polyline, line, polyline. No text object, as noted before.

## Symbol library `.TVL` (shapes.tvl, 1062 bytes)

`TommySoftware TVL 1.00`, u32 file size at 0x18, u16 0x2E0 at 0x1C. Only the header was looked at this time.

## Splines

- Resolve doesn't change a spline, so the program gives no exact points on the curve.

## Settings file `.MPI` (21,572 bytes), pairs against mbase

| Offset | mbase | changed file | Meaning |
|---|---|---|---|
| 0x4B2C | 07 00 01 | msheet: 00 00 00 | sheet format choice (3 bytes) |
| 0x4B60 | 210 | msheet: 420 | sheet width, f64 |
| 0x4B68 | 297 | msheet: 297 | sheet height, f64 |
| 0x4B28 | 02 | minch: 06 | unit |
| 0x4B98 | -85 | minch: -79.6 | f64 that changes with the unit, meaning open |
| 0x4B30 | 00 | miso: 01 | grid kind: 1 isometric |
| 0x4B70 | 1 | mscale: 2 | scale, f64 |
| 0x4B78 | -105 | morigin: -55 | origin x, f64 |
| 0x4B80 | 148.5 | morigin: 48.5 | origin y, f64 |

- Layer 2's name is at 0x2B5A = 0x2B3E + 28 (mname), which confirms the 28-byte entries.
- Around 0x36A is the drawing's file name, and bytes at 0x1F6 are part of a time.
- **Still open:** the hidden, frozen, dyed and parameter-set fields. Our attempts to set them through the window did not reach the file (the files were the same as mbase), so they are not included. Note: OK in Layer status makes the selected layer current, and refuses a hidden or frozen one; select layer 1 again before OK.

## Spline shape (from the screen pictures, about 0.4 mm a pixel)

- splbig3: natural cubic spline with knot steps chord^a. a=1: max 0.69 mm; best a=1.00: max 0.69 mm, rms 0.19 mm
- splbig3h: natural cubic spline with knot steps chord^a. a=1: max 0.69 mm; best a=0.45: max 0.69 mm, rms 0.27 mm
- splbig3u: natural cubic spline with knot steps chord^a. a=1: max 0.69 mm; best a=1.00: max 0.69 mm, rms 0.22 mm
- splbig4: natural cubic spline with knot steps chord^a. a=1: max 3.98 mm; best a=0.95: max 4.46 mm, rms 1.62 mm
- splbig5: natural cubic spline with knot steps chord^a. a=1: max 2.98 mm; best a=1.05: max 2.59 mm, rms 1.26 mm

Reading: about 0.7 mm is the floor here (a free fit of every segment gives the same). With 3 points, equal or unequal spacing, a natural cubic spline with chord-length knots (a=1) fits to that floor; uniform (8.4 mm) and centripetal (4.7 mm) do not on splbig3u. With 4 and 5 points a=1 is 3 to 4 mm off, so the rule there is still open unless a line above shows a value of a that reaches the floor. A free fit of splbig4 gives these Bezier tangents (3 x control offset, mm): segment 1 out (10,192) in (131,58); 2 out (50,23) in (50,-23); 3 out (131,-59) in (11,-192). At point 2 both sides have one direction, but lengths 143 and 55, a ratio of 2.6, where the chords are 168 and 90.
