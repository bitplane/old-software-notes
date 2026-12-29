# Easy Draft files: additions

These add to `format.md` (the layout, angle and length formulas, types 0-4, 6, 7, 9-12), which holds.
Drawings named here are in `new/testdata/main` and `more`. Reader: `tools/edread.py FILE...` (python3 -I); it ran on
all 36 files.

## Layout, with places
Text, CP437, CR LF, one value per line, no end mark. Lines counted from 1:

| Line | Value |
|---|---|
| 1 | sheet width in feet (" 40 ") |
| 2 | unit, "FT." |
| 3 | number of entries n |
| 4 to 3+5n | n entries of five lines: x, y, hidden, distance, name. Entry 1 is the start (0 0 0 0, empty name) |
| 4+5n on | items of four lines: angle, length, colour, type |

So with no objects, item k (from 0) starts at line 9+4k. Object files (`OBJn`) are the unit line and then items.

## What had no drawing before, and what was open

| Question | Answer | Shown by |
|---|---|---|
| Types 5 and 8 | No sample has them. In a hand-made file both draw nothing and move the pen by their step (colours 12 and 14) | `tools/hand/` (made by hand, not by the program) |
| IN. objects | Numbers are copied into the FT. drawing unchanged, with no unit kept: a 5/8 in bolt head becomes about 8 in across | DISKIN against `OBJ3` of the package |
| Loading a FT. object | Items copied unchanged, followed by the type 6 item `90 1 0 6`; one entry added | DISKFT against `OBJ1` |
| Scale 1/4, 1/8 | Not saved. Lines drawn then are stored in true feet | SCALE4, SCALE8 = BASE byte for byte; SC4LINE |
| Zoom, Pan, Rotate | Not saved. Positions are in the unmoved, unturned sheet and can be negative | ZOOMED = BASE; PANLINE; ROTLINE |
| No Paint | Not saved; the fill item stays and shows on reload | NOPAINT = BOXFILL |
| Circle centre marks | Not saved | MARKS = CIRC |
| Undo | The line's item goes; the blank move to its start stays (TWO 5 items, UNDO2 4) | UNDO2 |
| Erase | Same item count as TWO; the erased line's colour becomes 0 | ERASE2 |
| Move object | Only its entry changes (x 162 to 321, distance 14.1192 to 21.996). Items are identical | OBJMOVE |
| Turn object | 90 is added to the angle of its items; entry unchanged; it turns about its first point | OBJTURN |
| Hide | Entry line 3 (hidden) 0 to 1 | OBJHIDE |
| Recolour | Colour of its items changes; the type 6 item keeps 0 | OBJCOL |
| Copy | Second entry with the same name, and a second block of items | OBJCOPY |
| Remove | Entry and items go. The type 6 item stays behind as a blank move (`90 1 0 1`) | OBJREM |
| Dotted walls and boards | Colour 30 on type 11, drawn dotted | BOARDDOT |
| Fill | `0 0 colour 7` at the pen, reached by a blank move; a zero move `360 0 0 1` follows | BOXFILL |
| Fill's border colour | Not stored. A colour-2 line before the fill in the file did not make the colour-4 box spill on reload, so "the colour of the line before" is not the rule | BOXFILL2 |
| Arc | Type 3 is centre to start; type 4 has the direction centre to end, but the pen moves by it from the start point | ARC |

## Placing objects
An object's block runs from its type 0 item to its type 6 item, blocks in the order of the entries. Its start is the
direction of (x, y) from entry 1, at the entry's distance; after type 6 the pen is where it was before the block,
plus 1 ft right. For objects drawn in the program this matches the screen within a dot (OBJ, OBJMOVE).

## Still open
- The two objects loaded from disk show 3 dots right and 5 down of that rule (DISKFT, DISKIN; entry 322,245, distance
  24.5, click 320,240). The distance is that of the click, not of x, y.
- What colour or rule bounds a fill when it is redrawn.
- What types 5 and 8 were meant for.
- A drawing in IN.: the freeware gave no way to make one.
