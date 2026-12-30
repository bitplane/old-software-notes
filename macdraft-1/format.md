# MacDraft 1.2 drawing files

Data fork only, no resource fork. Type DRWG, creator MDFT. All numbers big-endian. Worked out from the 33 drawings in
../testdata, saved by 1.2b. Reader: tools/read_mdft.py, which reads every one of them to the end mark.

## Layout

- 0x000 to 0x271: a fixed-size start: page and view settings, the current line and fill, and scraps of memory. Not decoded.
  The drawing's current scale has not been found in it.
- From 0x272: records, one after another. Each is a 16-bit length and then that many bytes. A length of 0 ends the list.
  What follows (menu names such as "Rotate to Zero") is memory left in the file.

## A record (offsets from the byte after the length)

| offset | size | meaning |
|---|---|---|
| 0 | 8 | a memory address and zeros |
| 8 | 1 | type in bits 0x7c (below); 0x80 selected; 0x03 the upper bits of the line weight |
| 9 | 1 | top two bits: the rest of the line weight; low six: the upper bits of the fill number |
| 10 | 1 | top four bits: the rest of the fill number; low four always 2 or 0 with the fills seen |
| 11 | 1 | 0x20 arrows with a length (dimension line); 0x40 dashed |
| 12 | 1 | 0x80 locked; the rest is the scale code the object was drawn at (below) |
| 13 | 1 | the scale code again |
| 14 | 2 | rotation in degrees: 330 on a box turned 30 degrees anticlockwise. Bit 0x4000 is also set on some objects, meaning not known (many of them copies) |
| 16 | 8 | box on the page: top, left, bottom, right, signed, 576 to the inch |
| 24 | 4 | top, left in real units (below) |
| 28 | 8 | zeros for most shapes; other values in circles, arcs, text and dimension lines |
| 36 | 4 | rectangles and ovals: height, width in real units. Lines and polygons: half of each |

Weight 1 is the thin line and 7 is Thick. Fill 2 is the ordinary one, 10 Gray, 15 level lines, 16 black.

Types: 04 group, 0c text, 14 rectangle, 18 round rectangle, 1c oval, 24 circle by radius, 28 circle by diameter, 30 arc,
38 line or polygon, 3c the same smoothed, 40 free entry, 44 horizontal line, 48 vertical line. Type 00 follows a dimension
line and is its label; it has a box but not the text, which the program works out from the length.

## Real units

Sizes after the box are real ones and depend on the scale code: 09 (1 to 1) 6144 to the foot, or 512 to the inch;
21 (1/2" = 1') 192 to the foot; 25 (1/4" = 1') 96; 29 (1/8" = 1') 48. Codes for the other scales have not been seen.
Changing the drawing's scale afterwards halves or doubles the page box but leaves the code and the real size alone
(rect48 and rect96).

## The rest of each shape

- Lines, polygons, free entry: at 40 the number of sides, at 42 that many points and one more, each vertical then
  horizontal, in real units from the object's top left corner.
- Round rectangle: at 40 the corner size, twice.
- Circle: at 46 the diameter (type 28) or the radius (type 24).
- Text: at 44 the style (1 is bold; the byte after it is left-over memory), at 46 the font (3 is Geneva), at 47 the size, at 54 the number of
  characters, at 58 the characters.
- Group: its members' records follow it. How many belong to it has not been found.
- Arc: the radius and the two angles are among the numbers from 36 on; not worked out.

## PICT export

Type PICT, creator MDFT: a 512-byte header, which MacDraft does not clear, then a version 1 QuickDraw picture.
MacDraft opens it again (../testdata/parade-wagon-pict).
