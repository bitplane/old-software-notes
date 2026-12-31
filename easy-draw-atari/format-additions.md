# Easy-Draw 2.26 format: additions

From the pairs in [testdata/fine](../testdata/fine/README.md). Extends [format.md](../format.md). The pair files were all reopened in the program and read with read_easy_draw.py.

## The settings record (5/99, 158)
In every file here its integer words start at file offset 268, so word k is at 268+2k (the extension number 158 is word 0).

| k | offset | meaning | pair |
|---|---|---|---|
| 2 | 272 | a count of figures; a group counts as one more, a polyline as more than one (2 points: 2; 4 points: 3; 33: 18). Exact rule open | TWORECT 2, GROUP2 3, NEST 5, MANY 128, PBASE 2, FREEHAND 18 |
| 4 | 276 | page: 0 Letter portrait, 1 Legal, 3 Letter landscape, 7 DIN A4 portrait | PLEGAL, PLAND, PA4 |
| 14, 15 | 296, 298 | line start and end style: 0 square, 1 arrow, 2 round | LARRST, LARREND, LRNDST, LROUND |
| 3 | 274 | 1 with a text block, 0 without | TEXT1, RBASE |
| 7 | 282 | text effects: bold 1, italic 4, underline 8, outline 16 | TBOLD, TITALIC, TUNDER, TOUTL |
| 8 | 284 | face: Swiss 0, Dutch 1 | TDUTCH / TSIZE10 |
| 9 | 286 | point size | TSIZE24, TSIZE10 |
| 10 | 288 | text colour | TCOL2 |
| 12, 13 | 292, 294 | 13 follows Grid > Spacing: 114 (1/8 inch), 228 (1/4), 455 (1/2), 360 (10 mm, set by A4). 12 stayed 228, the step when Snap was switched on | PSNAP8, PSNAP2, PA4 |
| 16 | 300 | line style (VDI type; 0 = none) | RLINE2-6, RNOLINE |
| 17 | 302 | line width in screen steps: 1 default, 3/5/7/9 for the four bars | RWIDTH1-4 |
| 18 | 304 | line colour | RCOLLN |
| 19 | 306 | fill interior (VDI) | RF* |
| 20 | 308 | fill style (VDI) | RF* |
| 21 | 310 | fill colour | RFCOL2 |

## Lines and fills
- Menu line styles 1-6 write VDI 15 = 1, 2, 3, **5, 4**, 6.
- Width bars write VDI 16 = 23, 43, 63, 83 units. Choosing the solid style afterwards returned the width to the default.
- No line: 5/99 49 takes the place of VDI 108 and the outline polyline.
- Shadow: 5/99 50, a filled 11/1 offset by (90,90), then 5/99 51.
- Transparent: **5/99 157,0** and VDI 23 = 0 take the place of VDI 25, 104 and the filled GDP (RTRANSP / RBASE).
- Fill: VDI 23 (interior), 24 (style), 25 (colour) as in the table. Colours write VDI 17 (line), 25 (fill), 22 (text).

## Figures
| Figure | GDOS operations between 5/99 80 and 81 (after 25, 104) |
|---|---|
| rectangle | 11/1, 108, 6 (closed, five points) |
| rounded rectangle | 11/9, 108, 11/8 |
| circle, ellipse | 11/5, 108, 11/6 with 0,3600 |
| sector (circular or elliptical) | **5/99 156,0** first, then 11/7, 108, 11/6, 108 0,0, 6 (the two radii) |
| arc (circular or elliptical) | 11/6 only, with no 25, 104 or 108 |

Arc and sector angles are tenths of a degree: 2700,0 is the quadrant up and right of the centre.

**Header extents can be the whole page.** ELLIPSE, EPIE and EARC (unequal radii) store (-3640,-4550,3640,4550), not the figure's box. CIRCLE, PIE and ARC store a tight box. Don't trust the extents for elliptical figures.

## Groups
Grouping is written after the members. TWORECT to GROUP2 appends 5/99 151,2 and 5/99 10,2. NEST is: rectangle, rectangle, 151,2, rectangle, 151,2, 10,3. So 151,n closes a group over the n objects before it (an inner group counts as one). One 10,k follows the outermost group; k was 2 and 3 here, the number of simple figures, but GROUPED.GEM one folder up (three members, one of them text) has 10,2, so k stays open. NESTEXPL is rectangle, rectangle, 151,2, 10,2, rectangle.

## Text
Records: 32, 21 (face: Swiss 2, Dutch 14), 107 (points), 106 (effects), then 5/99 152, one 11/10 per line with 5/99 154,-32768 between lines, then 5/99 153,0.

- 152: justify word (**1 = justified, the default; 0 = not justified**), then x, y, width, height of the block (TJUST / TSIZE10).
- 11/10: first point is the line's position. The second point's x was 2280 in justified one-line text ending in a digit, 280 for the first of two lines (ABC) and 2280 for the last, 530 when justification was off. Its meaning is open. Integers are 0, 1, then one word per character (ASCII here).
- Choosing Dutch with 7 pt selected changed the size to 10 pt.

## Added 31 December

- **Polyline and freehand** figures: after 5/99 80 comes **5/99 155,c**: c = 1 open, 0 closed (POLY / POLYCLOS). Then VDI 23/24/25/104 (sub 99), **9 (filled area) and 6 (outline) with the same points**, then 5/99 81. Open ones carry the 9 too: don't fill them. A straight line from the Line tool has no 155 and no 9, only 6. Closing appends the first point again. Freehand is stored the same way, one point about every 60 units.
- **Line ends** are written inside the figure as 108 (sub 99) with [start, end] before the 6; a width other than default as 16 (sub 99).
- **Order** in the file is drawing order; Put in Front moves the figure's records to the end. A deleted figure leaves nothing behind. An empty page is header, state records and end word, with no 5/99 158.
- **Copy** offsets by (+450,+450) units.
- **Flip and rotate** rewrite the points; there is no stored transform. Arcs get new centre and angles about their bounding box: ARC (270-0, centre -910,-2730) flipped up/down is 0-90 at (-910,-2275).
- **Page size** changes header words 8-13 (output size in 0.1 mm; coordinate bounds) and k4. Coordinates stay relative to the page centre, so figures are renumbered to keep their place from the top left. Units per mm about 36 on both Letter and A4.
