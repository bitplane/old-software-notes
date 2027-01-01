# MegaCAD drawings: what our own drawings say about the format

From drawings made in MegaCAD 1.5 Lt PL (1997, writes `MegaCad11`), one change at a time where that helped, and from the 58 samples that come with it. Read with `tools/mcdump.py`. Offsets are from the start of the file, or from the start of the record where it says "in the record". "Checked" means that we set the value in the program and found it in the file.

**Every `MegaCad08` to `MegaCad11` sample now reads to its last byte**, also the one that the page calls damaged. That one has a record type that the page doesn't have (23, a placed picture).

## Disagreements with the page

| The page says | What we found | |
|---|---|---|
| high four bits of the line type: "a second value" | **pen**, 1 to 16, stored as pen − 1 | checked |
| high four bits of the colour byte: "probably the pen" | **line width**, 1 to 8 | checked |
| arc height in an outline is positive when it runs anticlockwise | it's **negative when anticlockwise**, positive when clockwise | checked with half circles both ways |
| type 16 with the 32 bit is a "group" | it's a **placed symbol**, which the program calls a macro. The groups of the program are only the number in byte 5 | checked |
| bit 32 "is added if the object is part of a group" | it marks the shapes that belong to the symbol before them | checked |
| byte 12 of the hatch: "a point, the distance of the lines" | the point is the pattern's base point, and the next number is a **scale of the pattern** and not a distance. The angle after it is in **degrees**, unlike all the others | checked: scale 2, angle 30 |
| dimension: "the number is stored as text" | as text **and** as a float, the last of the six before the font | checked |
| last number of a text not known | **line spacing divided by 1.6**. The program shows 1.6 and stores 1 | checked with 2.5 |
| versions 09 to 12 | there are `MegaCad08` files too, laid out as 09, and older kinds, see the end | read |

## Start of the file, version 11

| Offset | Type | Meaning | |
|---|---|---|---|
| 0 | text | `MegaCad11`, 0 | |
| 10 | u16 | 432 | |
| 12 | 33 × 4 bytes | what new objects get: group, layer, line byte, colour byte. The place in the list is the record type, and entry 32 is the bar at the top of the screen | checked in part |
| 144 | 4 doubles | box round everything: x, y, x, y | checked |
| 178, 186 | doubles | **origin that typed positions count from**, x and y, mm (top left fields of the Siatka box) | checked: 7, 13 |
| 194, 202 | doubles | the second origin of that box (top right fields), x and y | checked: 3, 4 |
| 210, 218 | doubles | angles of the dot grid, 0 and π/2 | seen |
| 226, 234 | doubles | dot spacing of the grid on the screen, x and y, **in mm**: 20 typed in inches is 508, in m 20000 | checked |
| 242, 250 | doubles | angles of the snap grid | |
| 258, 266 | doubles | spacing of the snap grid, x and y | checked |
| 274 | byte | unit: 0 inch, 1 mm, 2 foot, 3 cm, 4 yard, 5 m, 6 own scale | 0, 1, 2, 3, 5 and 6 checked, 4 by the order in the box |
| 275 | byte | paper size: 3 A3, 4 A4 | checked |
| 276 | byte | decimals shown | checked |
| 278 | double | the own scale: millimetres for each typed 1 | checked |
| 288 | 6 floats | settings for new texts: letter angle, text angle, width, height, gap, line spacing | seen |
| 316 | 5 doubles | for dimensions, as parts of the text height: 1, 0.4, 1.2, 0.6, 5 | guess from the values |
| 356 | 6 floats | settings of the dimension texts, as at 288 | seen |
| 380 | 32 bytes | **which of the 256 layers are on**, a bit for each, lowest first | checked |
| 412 | 32 bytes | which of the 256 groups are on, the same way | checked |
| 444 | u16, names | layer names | checked |
| next | u16, names | group names | checked |

**Coordinates are always in millimetres**, whatever the unit or the scale. Only what's typed and shown changes. At a scale of 10, a typed 100 is stored as 1000, while texts and arrows keep their size.

## Bytes 2 to 5 of a record

- 2: line style 1 to 14 in the low four bits, pen − 1 in the high four.
- 3: colour 1 to 15 low, width 1 to 8 high.
- 4: layer 0 to 255. 5: group 0 to 255. **So an object is in one layer and one group.**

## Text, types 1 and 15

In version 11, after the 6 bytes:

| In the record | Type | Meaning |
|---|---|---|
| 6 | 32 bytes | name of the font file, or of a TrueType font, up to a 0 |
| 38 | u16 | 0x00FF for the program's own fonts, 0x2200 with Arial |
| 40 | u16 | bits: 1 own font, 0x100 italic, 0x200 struck through, 0x400 underlined, 0x800 bold, 0x1000 letters below each other |
| 42 | 12 floats | letter angle (π/2 is upright), text angle, letter width, height, gap, line spacing ÷ 1.6, x, y, vector along the text, vector up |
| 90 | u16 | letters in the longest line |
| 92 | u16 | number of lines |
| 94 | u16 | length of the text with its 0 |
| 96 | | the text |

- So **the two angles come in this order**: how the letters lean, then how the text runs.
- The stored width is the factor in the box times the height, 0.7 × 3.5 = 2.45.
- x, y is 0.3 of the height below the clicked point. The vector up is 1.6 × the height long.
- In versions 08 to 10: 12 floats at 6, u16 font number at 54, u16 length at 56.
- Bold and italic only work with TrueType fonts.

## Dimensions, types 6 to 12

In version 11:

| In the record | Type | Meaning |
|---|---|---|
| 6 | 8 floats | four points, see below |
| 38 | 6 floats | arrow length, half width of it, height of the tolerance text, half of that, length of a pointer, **measured value** |
| 62 | 36 bytes | font, as in a text |
| 98 | 12 floats | as in a text |
| 146 | 6 bytes | switches |
| 152 | u16 | length of the three texts |
| 154 | texts | the number, the upper and the lower tolerance, each with a 0 |

In versions 08 to 10 there are four floats after the points, and the fourth is the value.

Switches, by changing one at a time:

- byte 1: 0x10 text above the line, 0x50 below, 0x90 in a gap of the line. 0x30 in round kinds.
- byte 2: kind of arrow, three bits for the left end and three for the right. 1 filled, 2 hollow, 3 slash, 4 open, 5 circle, 6 bar.
- byte 3: 0xB0 usually. **0x40 more (0xF0) means that somebody typed over the number.** Radius and pointer kinds have 0xB2 or 0x12.

| Type | Kind | The four points |
|---|---|---|
| 6, 7, 8 | level, upright, along | two measured points, two ends of the dimension line |
| 9 | angle | end of the first line, end of the second (moved out to the arc if it was short), start of the arc, **centre** |
| 10 | diameter with lines | two ends of the diameter, two ends of the dimension line |
| 11 | radius | centre, point on the circle, then the same or the end of the text |
| 11 | diameter with a pointer | far point, near point, elbow, end of the text |
| 11 | radius with a pointer | centre, point on the circle, elbow, end |
| 11 | chamfer | four points, value 45 and text `45°` |
| 12 | frames for tolerances of form and place, and letters for reference edges | only in samples. We found no way to make one in Lt |

So the page's "text with a pointer" for type 12 looks wrong: pointers are type 11. The diameter sign is letter 0xED.

## Other records

| Type | What | Data |
|---|---|---|
| 0 | first record of a symbol file | handle point x, y; u16 length; lines of text for parts lists, a 0 after each |
| 13 | curve | **only points**. The curve through the clicked points isn't kept, nor its Epsilon |
| 16 + 32 | placed symbol | scale, angle in **radians**, x, y, 86 bytes that are mostly 0 (with a second copy of the four attribute bytes), u16 length at 102, then the **whole path of the symbol file**, 0, and its texts |
| 18 | hatch | 8 floats: box, base point, scale, angle in degrees. 8 bytes name of the pattern. u16 points at 46 |
| 21 | the hatch's lines | cut to length already |
| 22 | outline | one object with straight and round pieces |
| 23 | placed picture | 4 doubles (its box), then 128 bytes with the path of the picture. 166 bytes in all. Only in a sample |

- A hatch with a hole: `FF FF FF FF` starts the second outline, and a circle becomes two half circles with their height equal to the radius.
- Rectangles and polygons are single lines. Ellipses are kept as ellipses.
- A symbol's shapes are **in the drawing too**, already turned and scaled, after its type 48 record. So a drawing shows right without the symbol file. The path and the texts are for parts lists.
- When a hatch is scaled, its base point and its scale change with it.

## Found with the second set of drawings (`testdata/fine`)

| What | |
|---|---|
| Arc, type 5 | x, y, radius, start, end, radians. It runs **anticlockwise** from start to end. The three quarters left over from a quarter 0 to 90 is stored as start π/2, end 0 |
| Ellipse, type 19 | x, y, half axis a, half axis b, tilt of a in radians |
| Part of an ellipse, type 20 | the same five, then start and end in radians. They are **parametric** angles, atan2(v/b, u/a), not the direction seen from the centre |
| Symbol mirrored | its record has scale **−1** and angle π. Its shapes are stored mirrored |
| Symbol inside a symbol | there is no nesting. A symbol file made from two placed symbols holds only their six lines, and placing it gives one symbol record and six shapes |
| The 86 bytes of a placed symbol | the copy of the attribute bytes is 0 after mirroring, and in the one nested symbol we placed |
| A line of text | **78 characters at most.** 199 typed gave the first 78 |
| Characters code page 852 lacks | replaced by look-alikes: ± was stored as +, µ as u |
| Hatch pattern names | 8 bytes, longer ones cut, so two pairs of patterns share a name (`Plastik`, `Trójkąt`). All 84 are in `hatch-patterns-1` to `-7` |
| Deleted objects | not kept. The file just gets shorter |
| Changing the colour of a drawn line (`EA`) | changes only that record's colour byte. Picking a colour before drawing also changes entry 32 of the settings (offset 143) |

## For a shared model

| Question | Answer |
|---|---|
| Does a dimension follow what it measures? | **Not by itself.** It holds no link. We moved the side of a rectangle and the dimension stayed. But "stretch" with a window moves the measured points that are in the window, and then the program writes the new number. A number typed over by hand stays |
| Is the number only text? | Text and a float. After **scaling** the drawing by 2 both stay as they were, so points 80 apart say 40. Trust the text for what's shown, and the points for the size |
| Does a hatch follow its outline? | It has an outline of its own, without a link. Moving the side of the rectangle left the hatch as it was. Stretching a window over both works the hatch out again |
| Can an object be in several groups? | No. One number from 0 to 255 |
| Is there 3D? | No. No record has a z. The samples that look solid are flat lines |
| Where do symbols live? | In files of their own (`.MAC`), in libraries of them (`.MTL`), and as finished shapes in each drawing |
| Does a placed symbol know where it is? | Not for sure. After a stretch its shapes are in the new place, and its own record still has the old one (`RAIL2.PRT`). Use the shapes |
| Units | always mm in the file |

## Other versions and formats

- "Save as" only offers `.PRT` and writes `MegaCad11`. There's no choice of an older one.
- The DXF converter writes **a symbol as loose shapes** (no block), a hatch as a block of lines, an ellipse or part of one as a circle or arc in a block that is inserted squashed, a curve as a polyline, and a dimension as loose lines and a text. No block is a real dimension. Reading that DXF back gives a symbol record without a file name for each block, so the dimension is then lines and a text for good.
- The DWG converter writes AutoCAD 2.5, 2.6, 9, 10, 11 and 12 (`AC1002`, `AC1003`, `AC1004`, `AC1006`, `AC1009`, `AC1009`).
- HP-GL has each letter as strokes. 40 units a millimetre, with 0,0 in the middle of the sheet.

## Older files, read only

Found among the samples and in no page:

| Start of the file | Records | Differences |
|---|---|---|
| `MegaCad08` | after the names | as 09 |
| `Vers 2.10`, `Vers 3.10` | at 444, no names | u16 type, as later. Type 0 is 14 bytes |
| `struktur2`, `struktur3` | at 444, no names | u8 type, then line, colour, layer and group, and one more byte. Type 16 is 6 bytes. High bits of the type (0xC0) not understood |

Three files didn't read: one that starts with `Struktur1`, one `struktur3` with dimensions of another size, and one `Struktur2` symbol with a text.

## Not known

- The 86 bytes in the middle of a placed symbol, apart from the attributes.
- Bytes 0, 4 and 5 of the switches of a dimension.
- Where the origin of the grids is.
- What makes type 12.
- Anything about version 12.
