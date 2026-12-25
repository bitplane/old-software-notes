# JWC, checked with drawings made in Jw_cad 2.22B for DOS

What the format page (`jw-cad-drawing.md`) says, compared with drawings of known contents that the program itself saved. The reader is `tools/jwcread.py`. It explains every byte count of our 18 drawings and the program's 13 samples, with nothing left over.

## The page is wrong or incomplete here

### Coordinates aren't millimetres (checked)

They're in dots of the drawing area, with the whole width of the sheet across it.

    mm on paper = value x sheet width in mm / dots across

The dots across are in the first settings line, field 30 counted from 0. It's 518 in a drawing saved at 640x480 and 678 in one saved at 800x600 (`big-screen.jwc`). The oldest files don't have the field, and 518 fits there too.

| Sheet | Field 11 | Width | One unit at 518 |
|---|---|---|---|
| A0 | 0 | 1189 | 2.295367 |
| A1 | 1 | 841 | 1.623552 |
| A2 | 2 | 594 | 1.146718 |
| A3 | 3 | 420 | 0.810811 |
| A4 | 4 | 297 | 0.573359 |

A3 is checked with many typed positions. A1 and A4 are checked by one line that kept its place in mm when the sheet was changed. The large sheets (codes 20 to 1000) are in the program's menu, and weren't saved.

A drawing saved at 800x600 and opened at 640x480 was saved again with 518 and the same millimetres.

### Head

| Offset | Meaning | |
|---|---|---|
| 22 | `f` when the scales are floats. Seen as soon as one of them was 0.5, 1, 2, 2.5 or 4.5. With 5, 10, 50, 100 and 200 they were whole numbers. The rule in between isn't known | checked |
| 40, 72, 104, 136, 168 | five memo lines that the program asks for when saving | checked |
| 200 | first settings line, see below | |
| 1775 | 11 u16: gap between letters, in tenths of a mm, for the free size and sizes 1 to 10 | checked |
| 1829 (+32 with `f`) | states of groups and layers, 544 bytes | checked |
| 2373 (+32) | current layer of each group, as on the page | checked |

The states are two tables of 272 bytes, each 17 rows of 16: first the 16 groups themselves, then a row for each group with its 16 layers. 1 is yes and 0 is no.

- The first table says if a layer can be edited and snapped to.
- The second says if it's shown.
- So 1,1 is normal, 0,1 is shown only, and 0,0 is hidden.

First settings line, counted from 0:

| Field | Meaning | |
|---|---|---|
| 0 to 3 | numbers of lines, arcs, texts, points | checked |
| 5, 6 | text size, dimension text size | seen to follow the settings |
| 9 | scale of the current group | checked |
| 10 | current group x 16 + layer | checked on four drawings (4, 23, 16, 3) |
| 11 | sheet | checked |
| 12, 13 | pen, line type | seen to follow |
| 18 | grows with work. Probably the drawing time in seconds | guess |
| 26, 27 | grid spacing in mm | checked |
| 30 | dots across the sheet | checked |

There are three settings lines, at 200, 400 and 600, 200 bytes each and ended by byte 10. What follows at 800 isn't text.

Line 3 has the latitude and the season for shadows, fields 17 and 18. They're 36 and -23.45, the sun's height at midwinter, and the second is 0 in a drawing saved with the equinox.

### Marks on objects (checked by setting them with "change attributes")

The three unknown bytes of a line, and those of the others, are a leftover and two bytes of marks.

| Kind | Line (bytes 20, 21) | Arc (byte 30) | Point (byte 10) | Text (bytes 22, 23) |
|---|---|---|---|---|
| hatch | 0x20 in 20 | 0x20 | 0x20 | |
| figure | 0x08 in 21 | 0x10 | 0x10 | 0x08 in 23 |
| dimension | 0x20 in 21 | 0x40 | 0x40 | 0x40 in 23 |
| door or window | 0x80 in 21 | 0x80 | 0x80 | 0x20 in 23 |
| curve: first, middle, last piece | 0x40, 0x80, 0xC0 in 20 | none seen | | |
| height for a shadow | | | | 0x80 in 22 |
| north line's texts | | | | 0x40 in 22 |
| height for 2.5D | | | | 0x80 in 23 |
| vertical writing | | | | 0x20 in 22 |
| dimension value written by the command | | | | 0x10 in 22; 23 is 64, 65 on a radius, 68 on an angle |

- Our door-or-window lines also had 0x10 in byte 21. The samples have 0x80 alone.
- The pattern hatch has 0x30 instead of 0x20 on a few pieces.
- **Marks can be missing.** In files from older versions, nearly all numbers on dimension lines have no dimension mark, so a reader can't count on it.
- Bits 0x01 and 0x02 of line byte 20 come from picking, and mean nothing.
- The equal-time shadow curves have 0x10 as well on some pieces. Not understood.
- Line byte 19, arc byte 31 and point byte 11 hold leftovers of other work. **They don't link the pieces of a hatch or symbol**, which was the page's guess.

### Objects

- **Arc height** (`flat`) is cut down, not rounded: 10 of 30 is 3333. So an ellipse loses a little precision. Tilt is i32 in 1/65,536 degree, as on the page.
- **Line types** 1 to 8 are the menu's, 9 is the helper line that isn't printed. 11 to 18 are extra types, which the program only offers when started with `-L`.
- **Pens** are 1 cyan, 2 white, 3 green, 4 yellow, 5 magenta, 6 blue on the screen.
- **Text:** the end of the base line follows from the letters. Each half-width letter is half the width of the size plus half the gap. Vertical writing runs down. `^u` and `^d` before a letter make it small and raised or lowered. `$f` and similar codes are filled in only when printing.
- **Layer names** hold 8 bytes, so four Japanese letters. Longer ones are cut.

## Answers to the open questions

| Question | Answer | |
|---|---|---|
| Position on paper or real | On paper. But when a group's scale is changed, the program recalculates its positions so that real sizes stay the same. Changing the sheet keeps the positions in mm | checked |
| Several scales at once | Yes, one for each of the 16 groups. `scales.jwc` has 1:100, 1:10, 1:1 and 1:2.5 | checked |
| Layers | 16 groups of 16, each shown, shown only or hidden, and so are the groups | checked |
| Dimensions | Lines, points or arrows, and a text, with a mark. Not linked, and the value isn't updated | checked |
| Hatching | Single lines with a mark. No outline or area | checked |
| Filled areas | None as objects. With `-L`, a layer named `#p...` is filled when printing, and `#h`, `#i` or `#j...` is hatched, one closed outline per shape | checked in the plot file, for `#p` and `#h`. Plotted without `-L`, `fills.jwc` gives only its 8 lines and the circle |
| Curves | Short lines with start, middle and end marks | checked |
| Symbols | Placed as plain objects with a mark. No name, scale or place is kept | checked |
| Heights for shadows | In the drawing, as texts in metres at the ends of lines, on the same layer | checked. A box marked `9.000` at 1:200 throws a shadow of 15.247 m at midwinter noon, and 9 m / tan 30.55° is 15.25 m |
| Heights for 2.5D | In the drawing too. Texts such as `6,0` (top, bottom, in metres) at the ends of lines and the middles of circles | checked |
| Height of a layer | In its name: `#lv3.0` lifts it by 3 m | checked by measuring. Placed as a true isometric view at 1:100, the layer's foot is 24.49 mm higher, and 30 mm x 0.8165 is 24.49 |
| Height of a group | A text in metres at 0,0 of the sheet, on that group. The `4` in `levels.jwc` lifts by 32.66 mm in the same view, which is 4 m. A name `#lv...` for the group is only read about | first part checked |
| The view itself | Not kept. The drawn view is plain lines on the sheet | checked |
| Names, dates, paths | None in a drawing. The settings file outside it keeps folders and recent file names | checked |

## Figure files (`.jwk`)

Two seen, both ours. `part1.jwk` has 549 bytes:

| Offset | Meaning |
|---|---|
| 0 | `jw_cad(c)sym`, filled up with dots |
| 200 | settings line: numbers of lines, arcs, points, texts (4,1,0,1), then 4.0, 4.0 and 0.0176 (not known), then 5, the bytes of strings, then 100, the scale of the group that it was drawn in |
| 400 | lines, arcs, texts, strings, sized as in a drawing |

- **Positions are real millimetres** (checked). A box of 50 by 30 mm on paper is 5000 by 3000 from a group at 1:100, and 2500 by 1500 from one at 1:50. The second was placed in a group at 1:100 and became 25 by 15 mm on paper, so the real size is kept.
- The base point is 0,0.
- The order of points and texts in the numbers, and where points would come, are guesses.
- It has no name inside. The file name is the figure's name.

## DXF written by the program

- Only ENTITIES, layers, line types and the sheet's limits. No version.
- Sizes are real ones **by the scale of group 0**, whatever the group. Details at 1:10 beside a plan at 1:100 come out ten times too big.
- Layers are named after their name, or `1-0` for group and layer when they have none. Helper lines aren't told apart by group. Group names, states and marks are lost.
- Pens become colours 4, 7, 3, 2, 6, 5 for pens 1 to 6.
- Ellipses and their arcs become lines. Curves and hatches are lines already.
- Lines with the extra types 11 to 18 get rubbish as the name of their line type. That's why there's no DXF of `xlines`.
- Read back in, everything goes to group 0 with layers in order, and the shapes and texts are right. Dimensions weren't compared.

## Not known

- Most of settings lines 2 and 3, and fields 14 to 17, 19 to 25 of line 1.
- The five `#h` letters beyond what the help says.
- If the large sheet codes use the widths in the menu.
