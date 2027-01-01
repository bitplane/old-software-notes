# ST-CAD drawing: what our own drawings say

For the page `formats/s/st-cad-drawing.md`. We drew everything in ST-CAD 1.63, unregistered, which writes version 0110. The older versions are not covered here. We ran the program and read its own German guide. We did not take it apart.

**How it was checked.** We changed one thing at a time in the program, saved, and compared. Our lister, `tools/dvg.py`, reads 24 drawings and one symbol library of our own to the last byte. It also reads the program's examples and its two libraries, with 97 and 94 symbols, with nothing left over. ST-CAD opened the 23 drawings that have something in them again, and showed what we expected, apart from text and points, which our font driver draws wrongly. An object saved as selected comes back selected.

## Corrections to the page

| The page says | It is |
|---|---|
| 4 bytes, always 0, before the sheet size | number of objects that were selected when it was saved |
| floats "a place in the drawing" | the origin, set with "Nullpunkt setzen", in mm from the lower left corner of the sheet |
| sheet size 0 to 4 for A0 to A4 | also 6 for a free size. 5 is probably A5, as the program's list has it in that place |
| 0 upright, 1 on its side | also 2 for a free size |
| unit 0 mm, 1 cm | also 2 dm, 3 m, 4 km, 5 inch. We checked 0, 1 and 5. The rest follow the order of the program's list |
| second text, "title" | the program calls it "Stichworte", keywords |
| settings of 44 bytes | 45 bytes. The layout is below. The page's 38 bytes a layer and 19 at the end are right |
| layer: u8, 1 in all but one, probably "shown" | 1 shown, 0x80 switched off. Checked |
| layer: u8 0 | not always 0. We saw 0xd6 in a layer made by a DXF import. It looks like leftover memory |
| objects: u16 0 after the type | flags. Bit 0: selected when saved. 0x4000: on a layer that is switched off |
| text: width, then height | the height comes first, then the width |
| text: two unknown u16 | the first is the slant, signed, in tenths of a degree, with the sign turned round. The second changes at random between lines of one text, so it is leftover memory |
| type 12, diameter | a radius dimension. Both kinds of diameter are saved as type 11 |
| type 15: centre, 0, 0, angles, radius, angle of the number | centre x, y; radius and angle of the first measured point; radius and angle of the second; radius of the dimension line; angle of the number |
| filled area: bit 128 of the flags is set | that is the outline. Without it there's no outline |

## New

### Header, the 12 unknown bytes

Six u16:

| Place | Meaning |
|---|---|
| 1 | not known. Always 0 |
| 2 | decimals of lengths |
| 3 | way of writing lengths, 0 decimal |
| 4 | decimals of angles |
| 5 | way of writing angles, 0 decimal |
| 6 | line group: 0 none, 1 = 0.35, 2 = 0.5, 3 = 0.7, 4 = 1.0. We checked 0, 2 and 4 |

### Settings, 45 bytes

| Size | Meaning |
|---|---|
| 4 | float: height of dimension figures in mm |
| 2 | u16: style of dimensioning, 1 or 2 |
| 2 | u16: shape of points, with the numbers on the page |
| 4 | float: size of points in mm. Negative means percent of the window |
| 2 | u16: font of the dimensions |
| 1, 1, 1 | grid, right angles only, snap: 1 on. The order of the three is from the dialog |
| 4, 4 | floats: grid spacing x, y |
| 8 | 0. Probably the base point of the snap, as the dialog has one |
| 4 | float: angle of the snap |
| 4, 4 | floats: snap spacing x, y |

All points of a drawing have the same shape and size, from here. The style byte of a point is leftover memory. We saw 0, 1 and 255 in one drawing with equal points.

### Pens, 16 times 4 bytes

u16 width in thousandths of a millimetre, u8 colour in the output, u8 0.

Colours: 0 white, 1 black, 2 red, 3 green, 4 blue, 5 cyan, 6 yellow, 7 magenta, 8 grey, 9 dark grey, 10 to 15 darker colours.

### The last 19 bytes

Nine bytes of "show" switches in the order of the "Zeigen" dialog, resolution of curves (36), size of the pick box (5), number of the current layer, three pairs of flag and pen (drawing, text, dimensions), and the current line style. In a pair, flag 1 means that the pen comes from the layer.

### Objects

The order in the file is the drawing order. "In den Hintergrund" moved an object to the first place in the file.

| Type | Object | Fields |
|---|---|---|
| 11 | dimension of a length | x, y of both points; distance of the dimension line; its angle; x, y of the number. A diameter drawn across the circle has distance 0. One drawn beside it has the ø bit in its style |
| 12 | radius dimension | centre x, y; x, y of the point on the circle; length of the line, 20 or 13.7 here, negative for the kind with the line outside; angle; x, y of the number |
| 15 | dimension of an angle | see above |
| 31 | construction line | x, y of both ends. A ray starts at the first. The ends lie far outside the sheet, and they depend on the view at the time |

Flags of an object: bit 0 colour from the layer, bits 4 and 5 left end of a dimension, bits 6 and 7 right end, bit 7 outline of a filled area.

A dimension's style, checked: decimals in bits 0 and 1, 4 unit, 8 ø, 16 brackets, 32 no number.

Brightness of a filled area: the eight squares in the program write 0, 32, 64, 128, 160, 192, 224 and 255. A higher number is a stronger colour. The brightness commands then add or take away 8, for every filled area in the drawing.

Text sizes are points on paper, mm x 3.966. A negative width means mirrored. Several lines typed as one text become separate text objects in one group, 1.4 heights apart.

### Things that aren't kept as such

| Drawn as | Saved as |
|---|---|
| rectangle, polyline, polygon, freehand line | single lines in one group |
| "M-Rechteck", a rectangle round a middle line | three lines. The program leaves the fourth side open on purpose |
| hatching | the finished lines, type 2, one group for each hatching. The pattern, the spacing and the outline aren't saved. Crossed hatching is two sets of lines in one group |
| arrow line to a note, surface sign | lines and a text in one group |
| inserted symbol | a copy of its objects in one group, already scaled and turned |
| copies | copies in a group, with nothing that ties them to the first one |
| DXF polyline | single lines without a group |

### Symbols

A drawing doesn't say that a group was once a symbol. It holds neither the symbol's name nor the library's. The definitions are only in the `.sym` file:

| Size | Meaning |
|---|---|
| 14 | `ST-CAD-SYM0110` |
| texts | six: author, topic, four lines of notes. The unregistered program fills in the author with "Unregistrierte Version" |
| 4 | when it was started, in seconds since 1970 |
| 4 | when it was last changed |

Then symbols follow until the end of the file. There is no count.

| Size | Meaning |
|---|---|
| text | name, ends with a zero |
| 4, 4 | floats: base point x, y |
| 4 | number of objects |
| 4 x 4 | floats: box round the objects, x1, y1, x2, y2 |
| objects | as in a drawing |

The objects keep the coordinates of the drawing they came from. To place a symbol, take the base point off first.

The clipboard file `scrap.dvg` is a third kind. It starts with `ST-CAD_SYM0110`, with an underscore, then has base x, y, a u32 count and the objects.

## Guesses

- The first of the six u16 and the 0 between the two times are still unknown.
- The 8 zero bytes in the settings are the snap base.
- The field in type 12 that holds 20 or 13.7 is the length of the pointer line.
- Types 8, 13 and 14 are left over from an older version. No command in 1.63 that we tried writes them.

## Not tried

- DXF export and printing. The unregistered program doesn't export.
- GEM import, and the second kind of DXF import ("Technobox/CAD").
- Versions before 0110.
- More than one dimension height in a drawing. The height is a setting for the whole drawing.

## Added from the pairs in testdata/fine (1 January 2027)

Same program, unregistered 1.63. Where this section and the text above differ, this one is right: each point comes from a file that differs from another in one thing.

### Where things are, when the six header texts are empty

| Offset | Size | |
|---|---|---|
| 0 | 9 | `STCAD0110` |
| 9 | 6 | six empty texts |
| 15 | 12 | three u32 times: created, 0, changed |
| 27 | 4 | number of objects |
| 31 | 8 | floats: origin |
| 39 | 4 | number selected |
| 43 | 8 | floats: sheet width, height |
| 51 | 2+2 | format, orientation |
| 55 | 4 | float: scale (1:10 = 0.1, 2:1 = 2.0) |
| 59 | 2 | unit. Changing it leaves all stored numbers as they are, in mm |
| 61 | 12 | six u16 |
| 73 | 2 | next group number |
| 75 | 2 | number of layers, then 38 bytes a layer from 77 |

With one layer the 45 settings bytes start at 115, the pens at 160, the last 19 bytes at 224 and the objects at 243.

### The six u16 at 61

1 still 0. 2 decimals of lengths. 3 length format: 0 decimal, 1 scientific. 4 decimals of angles. 5 angle format: 0 decimal, 1 degrees/minutes/seconds, 2 radians. 6 line group: 0 none, 1 = 0.35, 2 = 0.5, 3 = 0.7, 4 = 1.0.

### The layer record

Name 32 bytes (ends at the first zero; what follows is leftover: renaming "Layer 1" to "Walls" left `Walls\0 1`), u16 colour, u16 line type, then u8 flags and u8 0. **Flags: bit 0 = shown. Bit 7 is set on every layer made with "Neu", shown or not** (0x81 shown, 0x80 off); layer "0" has 0x01. So 0x80 does not mean "switched off" by itself. An object on a switched-off layer has 0x4000 in its flags word.

### Settings, 45 bytes (at 115)

+0 float dimension height, +4 u16 dimension style (1 or 2), +6 u16 point shape, +8 float point size, +12 u16 dimension font, +14 u8 grid, +15 u8 right angles only, +16 u8 snap (the order is now checked), +17 two floats grid spacing, +25 eight bytes that stayed 0, +33 float snap angle in radians, +37 two floats snap spacing.

The 8 bytes at +25 are probably the snap base, but we could not prove it: a base of 7,11 typed in "Zeichnungshilfen", or picked with "Basis festlegen", read 0,0 again after the window was closed, and the file held zeros.

### Pens and colours

A new width for one pen (set in Zeigen > Stiftzuordnung) changes its u16 in thousandths of a mm.

### Objects

- A deleted object is not written. "Komprimieren" matters only for the program's memory.
- Text: the style byte holds the alignment: 0 left, 8 centred, 16 right. x,y is the point that was given. A mirrored text has a negative width. Slant 15 typed reads back as 15 with the reader's sign rule. One line holds at most 65 characters. An empty text window places nothing. Lines typed together: at 7 mm they were exactly 10 mm apart.
- Bytes above 127 are the Atari character set (ÄÖÜäöüßéñ checked).
- Dimension ends, in the flags byte: bits 4 and 5 left end, bits 6 and 7 right end; 0 arrow inside, 1 arrow outside, 2 dot, 3 none (0x01, 0x51, 0xA1, 0xF1 with "colour by layer").
- The place of the figure (left, middle, right) is only the x,y of the number.
- A dimension with its own words is type 11 with style bit 32, then a type 10 dimension text, both in one group.
- Type 12: the float after the two points was 40 for a radius of 40 with the line inside: the length of the line, here the radius. (The 20 and 13.7 above were other kinds.)
- Closed and open polylines differ only in the end points; nothing says "closed". "Gruppe auflösen" sets the group numbers to 0.

### Groups inside symbols

A `.sym` file keeps the group number of each object, so a symbol made from a group plus a loose line has group 1 and group 0 inside. Putting it in a drawing gives all objects one new group: nesting is lost.

### The clipboard file

`scrap.dvg` is written by Copy (Control C). testdata/fine/clipboard-line.DVG is one: four lines, base point 20,20.
