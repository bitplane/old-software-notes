# MacDraft 1.2 drawing files

Data fork only, no resource fork. Type DRWG, creator MDFT. All numbers big-endian. Worked out from the drawings in ../testdata and
../testdata/fine, saved by 1.2b. Reader: tools/read_mdft.py, which reads every one of them to the end mark.

## Layout

- 0x000 to 0x271: a fixed-size start: page and view settings, the current line, fill and text settings, and scraps of memory.
- From 0x272: records, one after another. Each is a 16-bit length and then that many bytes, in drawing order, back to front.
  **The members of a group follow the group's record and end with a length of 0.** Groups can sit in groups.
  A length of 0 outside any group ends the drawing.
- Then three more zero words, and after them the fills changed with Edit Pattern, if there are any: length 30, then at 4 the fill number,
  at 14 the old and at 22 the new pattern, 8 bytes each, one bit to a dot (../testdata/fine/pattern-edited).
- What follows (menu names such as "Rotate to Zero") is memory left in the file.

## The start

| offset | meaning |
|---|---|
| 0xfe | 8 bytes: the current fill pattern; 0x106 its fill number. 0x10a and 0x112: the same for the ink |
| 0x108 | the current scale code (below) |
| 0x114 | current line ends: 0 plain, 1 to 3 arrowheads, 4 dimension line |
| 0x11a, 0x11c | current pen width in 1/72 inch; 0x154 its number from 0; 0x156 1 for dashed; 0x166 line 0 inside, 1 centred, 2 outside |
| 0x15a | current text: style (one byte), 0x15c font, 0x15d size, 0x15e alignment, 0x160 spacing, 0x161 case, as in a text record |
| 0x16e, 0x170 | the scale as two numbers: 1 and 48 for 1/4" = 1', 10 and 1 for 10X |
| 0x172 | 1 for metric; 0x176 1 for fractions |
| 0x178, 0x179 | sizes shown in feet, in inches (both for feet and inches) |
| 0x17e | zoom: 0x100 is Home View, 0x80 Zoom Out 2X |
| 0x186, 0x188 | height and width of the sheet, 576 to the inch; 0x244 pages across, 0x246 pages down |
| 0x1d4 | stored units to an inch of paper, for the inch scales |
| 0x21c, 0x21d | 1 for snap to grid, 1 for grid lines shown; 0x21e the grid spacing's number, 0x220 the spacing in stored units |
| 0x232, 0x234 | the last point used, down and across, 576 to the inch |
| 0x236 | 1 with rulers |

## A record (offsets from the byte after the length)

| offset | size | meaning |
|---|---|---|
| 0 | 8 | a memory address and zeros |
| 8 | 1 | 0x80 selected; type in bits 0x7c (below); 0x03 and the top bit of the next byte: the line weight, 0 to 7 |
| 9 | 1 | 0x7e: the ink, a fill number (32 black is ordinary, 0 no line); 0x01 and the top five bits of the next byte: the fill number |
| 10 | 1 | 0x06: line inside the shape (0), centred (2) or outside (4) |
| 11 | 1 | 0x08 arrowhead at the end, 0x10 at the start; 0x20 dimension line; 0x40 dashed |
| 12 | 1 | 0x80 locked; the rest is the scale code of the sizes (below) |
| 13 | 1 | scale code of the position at 24. Differs from the other one only after Edit > Convert Units |
| 14 | 2 | 0x1ff: degrees turned, clockwise, about the middle of the shape's own box; 0x200 mirrored left to right, before turning; 0xc00: metric sizes shown in mm, cm, dm or m; 0x4000 the object was moved or resized by hand |
| 16 | 8 | box on the page, of the turned shape: top, left, bottom, right, signed, 576 to the inch |
| 24 | 4 | reference point in real units: down, across |
| 28 | 4 | zeros, or left-over addresses in dimension lines and groups |
| 32 | 8 | the shape's own box, before turning: top, left, bottom, right in real units from the reference point. Lines and polygons have half the height and width in place of bottom and right |

The points of a turned or mirrored shape stay as they were drawn. Upside down (Flip Vertical) is mirrored and turned by 180.
The reference point of a group is how far it has been moved since it was made (0, 0 at first). Moving, turning or mirroring a group changes only the
group's record and the page boxes of its members, not their real positions and angles. To place a member: mirror and turn it about its own
middle, add its reference point, then do the same with the group's angle, middle and reference point, and so on outwards. `place` in the reader
does this, and agrees with the page boxes in fine/group-moved, group-mirrored, group-rotated and text-turned-group.

Weights 0 to 7 are 1, 2, 3, 4, 6, 8, 12 and 16 dots of 1/72 inch. A fill number is row * 4 + column in the Fill menu, from 0:
0 none (see-through), 4 white (the ordinary one), 20 gray, 30 level lines, 32 black. fine/fills-all has all of them but 0.

Types: 04 group, 0c text, 14 rectangle, 18 round rectangle, 1c oval, 24 circle by radius, 28 circle by diameter, 30 arc by radius,
34 arc through three points, 38 line or polygon, 3c the same smoothed, 40 free entry (it stays 40 when smoothed), 44 level and 48 upright line of the + tool.
Type 00 follows a dimension line and is its label, 26 bytes: at 11 the font and size, at 16 the box,
at 24 the number of decimal places. It has no text; the program works that out from the length.

## Real units

The upper six bits of a scale code are the scale and the lower two the kind of units: 0 decimal inches, 1 fractions, 2 decimal feet, 3 metric.

| scale | code, fractions | units to the inch | decimal inches | units to the inch | decimal feet | units to the foot |
|---|---|---|---|---|---|---|
| 10X | 45 | 5120 | 44 | 5000 | 46 | 50000 |
| 4X | 49 | 2048 | 48 | 2000 | 4a | 20000 |
| 2X | 05 | 1024 | 04 | 1000 | 06 | 10000 |
| 1 to 1 | 09 | 512 | 08 | 500 | 0a | 5000 |
| 1 to 2 | 0d | 256 | 0c | 200 | 0e | 1000 |
| 3"=1' | 11 | 128 | 10 | 100 | 12 | 1000 |
| 1 1/2"=1' | 15 | 64 | 14 | 50 | 16 | 500 |
| 1"=1' | 19 | 32 | 18 | 40 | 1a | 500 |
| 3/4"=1' | 1d | 32 | 1c | 20 | 1e | 200 |
| 1/2"=1' | 21 | 16 | 20 | 20 | 22 | 200 |
| 1/4"=1' | 25 | 8 | 24 | 10 | 26 | 100 |
| 1/8"=1' | 29 | 4 | 28 | 5 | 2a | 50 |
| 1"=10' | 2d | 4 | 2c | 5 | 2e | 50 |
| 1"=20' | 31 | 2 | 30 | 2 | 32 | 20 |
| 1"=30' | 35 | 1 | 34 | 1 | 36 | 10 |
| 1"=40' | 39 | 1 | 38 | 1 | 3a | 10 |
| 1"=50' | 3d | 1 | 3c | 1 | 3e | 10 |
| 1"=100' | 41 | 0.5 | 40 | 0.5 | 42 | 5 |

Metric codes: 07 (2:1), then 0b (1:1), 0f (1:2), 13 (1:5), 17 (1:10), 1b (1:20), 1f (1:50), 23 (1:100), 27 (1:200), 2b (1:500), 2f (1:1000),
33 (1:2000), 37 (10:1), 3b (4:1). At 1:n there are 20/n units to the millimetre.

Changing the drawing's scale afterwards halves or doubles the page boxes but leaves codes and real sizes alone (fine/scale-changed).

## The rest of each shape

- Lines, polygons, free entry: at 40 the number of sides, at 42 that many points and one more, each down then across, in real units from the
  reference point. Polygons and free entry are always closed: the last point is the first again.
- Smoothed polygons: the same corners. The curve is drawn inside them.
- Round rectangle: at 40 the height and width of the corner oval: twice the corner radius.
- Circle and arc: the box at 32 is that of the whole circle. Circle: at 40 the two points that the mouse gave, from the box's top left corner.
- Arc: at 40 where it starts and at 42 how far it goes on, in degrees clockwise from the top, rounded. Then three points, from the box's
  top left corner: centre, start, end; for type 34 start, middle, end. These are exact. Filled arcs are pie slices.
- Text: the reference point is the left, middle or right of the first base line. At 44 the style (1 bold, 2 italic, 4 underline, 8 hollow, 16 shadowed; the byte after it is
  left-over memory), at 46 the font (Mac font number, 3 is Geneva), at 47 the size, at 48 the alignment (0 left, 1 centred, -1 right), at 50 the line
  spacing (0, 1 for 1-1/2, 2 double), at 51 the case (1 upper, 2 lower, 3 title: the characters stay as typed), at 54 the number of characters,
  negative for Unscale Text, at 58 the characters, Mac Roman, lines ended by a carriage return.

## PICT export

Type PICT, creator MDFT: a 512-byte header, which MacDraft does not clear, then a version 1 QuickDraw picture, 72 to the inch, with the
drawing area's place on the screen as its zero: 35 to the right, the page's top edge at 0. Polygons and turned shapes become regions.

## When writing a file

MacDraft hangs unless both of these are right:

- The file ends with a 32-bit length of 120 and then that many bytes.
- A dimension's line has 1 in the word at 28.

## Not known

The rest of the start; the curve that Smooth draws, exactly; the zero words before the changed fills; where text at 48 to 50 has a 2.
