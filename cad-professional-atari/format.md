# CAD project .CAD files (demo 1.3): what our drawings show

Big-endian. File size = 92 + 36 x (number of records). Reader: `tools/readcad.py FILE...`.

| Offset | Bytes | What |
|---|---|---|
| 0x00 | 72 | zero in our files |
| 0x48 | 16 | `02 00 04 00 00 ...` in ours (A4 landscape, mm, 1:1: probably sheet settings, no pair made). Samples differ: TITEL `02 00 04 00 7f ff ff ff 04`, 053DEMO `02 00 03 00 00 00 00 67 ... 67` |
| 0x58 | 4 | checksum: sum, over all records, of the first six longs (type, four coordinates, the two words at +20). The **low 30 bits** match every file read; bits 30 and 31 differ in some once the sum passes 2^31 (NGON6, TEXTMIX, both samples; rule unexplained). With no record (MARKER1) it holds a left-over value |
| 0x5C | 36 each | records |

Record: `+0` long type, `+4` x1, `+8` y1, `+12` x2, `+16` y2 (signed, 1/100000 mm, origin top left of the sheet, **y down**),
`+20` two words, `+24` to `+33` five words, `+34` word `AAAA`.

| type | What | x1..y2 | words +20 | +24.. |
|---|---|---|---|---|
| 200 | group header | box of the group | 0000 0004 | long: number of records that follow in the group (GROUP1 4, NGON6 9) |
| 201 | path (line, rectangle, polygon, freehand, point cross) | bounding box (for a single line: its ends) | 1011/1015 004C (004E inside a group) | long: number of vertex records that follow; then long 0, or 000003E7 (999) for a point cross |
| -201 | two vertices of the path before it | (x,y) and (x,y); a last odd vertex is repeated | 1011/1015 004E | zero |
| -5 | full circle | box of the circle | 1015 004C | long start angle, long end angle (tenths of a degree, 0 and 3600), word 0 |
| -7 | arc/sector with radius rays | box of the **whole** circle | 1015 004C | as -5 (ARC1: 0, 900) |
| -8 | rounded rectangle | its box | 1015 004C | zero |

- A line is 2 records (201 + one -201), a rectangle 4 (vertex list (20,30) (80,30) (80,60) (20,60) (20,30) (20,30)).
- Polygon and freehand vertices are stored in the order drawn in our files read backwards from the first click (POLY1: last clicked first).
- A point is a small cross (2 mm arms) as a path with flag 999. A regular N-gon is a group of its outline and such a cross at the centre.
- Arrow at a line end: the second word of the **-201** record is 304E instead of 004E (LINEARR against LINE1; checksum differs to match).
- A marker is not saved (MARKER1.CAD is 92 bytes).
- Arc angles count anticlockwise from the right (help: "Gegenuhrzeigersinn ... Nullage rechts vom Mittelpunkt").


## Attributes (the two words at +20), from pairs differing in one thing
Second word: `004C` on a header record, `004E` on vertex records. On the header only:
- bits 4-5, line type: `004C` solid (LINEB), `005C` dotted (LINEDOT, 3rd line icon), `006C` dashed (LINEDASH, 2nd line icon).
  The 4th icon and the user-defined line were not tried.
- bits 7-9, width = pen number - 1: `01CC` = pen Nr.4 (LINEW4).

First word, fill and outline; **not decoded**, only these values seen (header and vertices carry the same):

| value | where |
|---|---|
| 1011 | line, polygon, default |
| 1015 | rectangle, circle, default (white fill, outline) |
| 1013 | rectangle, black fill (RECTBLK) |
| 1014 | rectangle, white fill, `No Line` (RECTNOL; invisible on screen and on reopening): bit 0 looks like "draw the outline" |
| 1239 | rectangle, the brick pattern, 4th row, 5th column of the pattern box (RECTBRCK) |
| 1231 | line drawn after the brick had been chosen (LINEW4): the pattern stays preset and goes into new lines too |

The arrow icon at x=453 sets `3000` in the second word of the -201 record (LINEARR, `304E`); no arrow head was seen on reopening,
probably because it belongs to the line's start, which the icon column hides in LINEARR.

## Text (type 199), TEXT1 and TEXTMIX
One 36-byte record per string: `+0` 199; `+4..+19` box x1,y1,x2,y2 (12 x 6 mm for `ABC`, size 10); `+20` `B004 0294` (identical in all
ours); `+24` the characters (`41 42 43 20` = "ABC "), then `03`, zeros; `+34` `0000` instead of `AAAA`. Longer strings, other sizes,
styles, fonts and rotation: not made, so the string field's length and where size and style sit are open.
**Placement** (settled, TXT10 against TXTN): the text tool converts the clicked screen dot with the **normal view's** scale (0.375 mm
per dot). In the normal view the stored position is exactly the clicked one; in the overview it is not (X,Y dots are stored as
216+0.375*X, 129.75+0.375*Y mm), so the text jumps at the next redraw.

**Size** (TXT10 against TXT12): second word at +22 goes `0294` -> `0314`; the difference is 2*64, so the size looks like the word
divided by 64 (10 -> 660, 12 -> 788, low bits `0x14` unexplained). Box size stayed 12 x 6 mm. A five-letter string (`PLATE`) is stored
as `PLATE`, `03`, zeros, box 18 x 6 mm.

## Sheet settings (header 0x48)
`02 00 <n> <o>`: `<n>` = DIN A number (04; 05 in SCRN), `<o>` = 00 landscape, FF portrait (PORTRAIT). The program refuses a file whose
sheet differs from the chosen one ("Format nicht passend! Datei benötigt DIN A4 hoch.").

## Screen file (type 300), SCRN
One record of type 300, box (0,0)-(210,131.25), words 0000 0000, then long 4 = number of records that follow; the paths inside keep
`004C` in the second word. Coordinates are the visible cut scaled to the A5 sheet. The dimension settings, groups of library parts and
`.LIB` files are not decoded.

## Other observations
- Header bytes 0x48.. can also read `02 00 04 00 7f ff ff ff 00 00 7f ff ff ff` (RECTNOL, saved from a newly created file).
- Deleted objects, `select all` in text mode: see explored.md, traps.

## Open
Other fill patterns and line icons, colour, transparency, the other arrow end, text styles/fonts/rotation, libraries (.LIB),
other sheet sizes, units, scales.
