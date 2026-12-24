# PC-Draft-CAD drawings: what our own drawings say

Program: PC-Draft-CAD 3.06g (shareware, 1993). Compared with `cad-survey/formats/formats/p/pc-draft-cad-drawing.md`. Every drawing was made in the program at known coordinates, saved, and listed with `tools/dwg.py`. All were read to the last byte with nothing left over. The program's own samples (HOUSE, FNDATION, DLINE) and libraries were read the same way.

"Checked" means that a drawing made for it, or the program's own window, shows it. "Guess" is marked.

## Disagreements with the page

| Page says | Found |
|---|---|
| Type 0 is "nothing", all zeros | **A point** (checked: the database window calls it "point"). `x1, y1` is its place. Every object that is started with New begins with one at its origin, 0,0. Undone elements are not written at all |
| 7 types plus 4 and 10 unseen | **4 is a circle** (x1, y1 centre; x2, y2 a point on it). **10 is a bent curve**, "curve" in the window. **13 is a joined-up line** and **14 a smooth curve**, both new (checked) |
| u16 at 13 "perhaps the current layer" | **The current view, counted from 0** (checked: saved from view 3, it was 2) |
| 168 bytes at 19 "probably the ten views" | Yes: **ten views of 16 bytes, then 8 bytes of extents** (checked), see below |
| Joined line and smooth curve: "u16 number of points" at 6, then 4 bytes of address (copied from an earlier version of these notes) | **Wrong, and my fault: the count is at 11.** My first curves all had 4 points, and the number at 6 is always 4. A curve of 7 points settled it, see below |
| Text byte 4 or 8 "not known" | **Part of the memory address.** The address starts one byte earlier than the page has it: its low half is 4 (3.06g) or 8 (older versions) in every text, joined line and curve, and its high half changes. Ignore all of it |
| Circles were not seen | They are type 4 also when drawn through three points. The third way isn't kept |

## The header, complete

| Offset | Size | Meaning | |
|---|---|---|---|
| 0 | 9 | name of the drawing | checked |
| 9 | 2 | number of layers | checked |
| 11 | 2 | number of objects | checked |
| 13 | 2 | view on the screen, 0 to 9 | checked |
| 15 | 4 | float: inches in one unit | checked with 0.125 |
| 19 | 160 | ten views, 16 bytes each | checked |
| 179 | 8 | i16 x1, y1, x2, y2: extents, as in the database window | checked |

**A view** is eight i16: width, height, x left, x right, y top, y bottom, then x and y of the base point that distances are measured from. The width counts the part under the panel. A new drawing has ten times `2560 1920 14720 17280 13024 14944 16000 13300`.

**The extents** aren't exact. They only grow, start from something like 16000, 13823 and can be set by hand (Alt-D). Don't use them to find the size of the drawing.

## Elements, complete

18 bytes each, unless said otherwise: u16 type, four i16, 4 bytes, u16 line style, i16 line width.

| Type | Name in the program | The four numbers | The 4 bytes | |
|---|---|---|---|---|
| 0 | point | place, second pair unused | | checked |
| 1 | line | both ends | | checked |
| 2 | D-line | both ends | u16 half the gap; u16 ends: bits 0-1 the first end, bits 2-3 the second | checked, all 16 |
| 3 | box | two corners, in the order drawn | | checked |
| 4 | circle | centre, point on it | | checked |
| 5 | arc | centre, start | float: radians, clockwise on the screen | checked for 90 and 270 degrees |
| 6 | ellipse | two corners of its box | | checked |
| 7 | text | see the page | | checked, turned too |
| 8, 9 | H-Dim., V-Dim. | the two places | zeros. Then u16 text size, i16 place of the line | checked |
| 10 | curve | both ends | i16 x3, y3: the point that pulls it | checked |
| 11 | fill | two corners | u16 object that is the pattern, counted from 1 | checked |
| 13 | M-Line | see below | | checked |
| 14 | Scurve | see below | | checked |

Type 12 was never written. The window's list of kinds has only 0 to 6.

**13 and 14** are longer: 18 bytes, then the points.

| Offset | Size | Meaning |
|---|---|---|
| 0 | 2 | type |
| 2 | 4 | i16 x, y of the first point, again |
| 6 | 4 | an address in memory: always 4, then a number that changes. Ignore |
| 10 | 1 | 0 |
| 11 | 1 | **number of points**. Perhaps u16 with the 0 after it |
| 12 | 2 | 0 |
| 14 | 4 | u16 style, i16 width |
| 18 | 4 each | i16 x, y, the first point included |

Checked with curves of 2, 3, 4 and 7 points and joined lines of 4.

**Text** the same way:

| Offset | Size | Meaning |
|---|---|---|
| 0 | 2 | type, 7 |
| 2 | 4 | i16 x, y |
| 6 | 1 | number of letters |
| 7 | 2 | turn in degrees, anticlockwise. -30 is stored as 65506, and -45 of an object as 65491 |
| 9 | 4 | address in memory: 4 or 8, then a number that changes |
| 13 | 1 | 0 |
| 14 | 2 | size x 1000 |
| 16 | 2 | **line width**, as in the other elements (checked: 8 when the width was set to 8). The page says always 1 |
| 18 | | the letters |

**Dimensions** have no text of their own. The program works the figure out from the length, the drawing's scale and its own Units setting, which is in `DRAFT3.CFG` and **not in the drawing**. The same file showed `2'- 1"`, `25.0000`, `2.50` (metres) and `2.08` (feet).

**Libraries** (`.LIB`, checked: all of ours and the two that come with the program): u16 number of objects, then the objects exactly as in a drawing. Their own numbers needn't start at 1. Only the objects of the layer that was current are saved. The program doesn't shorten a library file when it saves a smaller one over it, so **old data can follow the last object**. That may also be where the 24 extra bytes in the page's old drawing come from (guess; 3.06g does shorten drawings).

**CAVE** (`.CAV`, checked against the drawings): the same data as text, ended by `^`, in lines of about 72 letters. Items end with `;`.

| Item | Meaning |
|---|---|
| `~name;scale;` | drawing. No scale if it is 0.0625 |
| `!name;` | layer |
| `@object;size;turn;x,y;` | an object placed. An empty value is the same as in the one before; at first size 1 and turn 0 |
| `#name;` | the elements of an object follow. The number if it has no name; left out if the only object is nameless |
| `"half gap;` | for the double lines that follow |
| `=style;` and `\|width;` | for the elements that follow |
| `$type;` | element. The type is left out if it is the same as before. Then `x1,y1,x2,y2;` and the extra values of the type |

In the coordinates, an empty x1 or y1 is the x2 or y2 of the element before, and an empty x2 or y2 is x1 or y1. Points (type 0) are left out. **Joined and smooth lines are damaged:** what stands there is the first point and the memory address, and not the other points, so they can't be read back, by the program or by anyone. Whether a layer is shown isn't written, nor the views.

## How things are drawn

Measured in HPGL files that the program wrote from our drawings (the `.PLT` files next to the drawings), so these are the program's own shapes. Good to about 1 unit.

**Text.** The place is the **middle of the first letter, on its base line**, not its left edge. One font step is `size / 1000` units (size 1000: capitals are 78 units high). Each letter moves on by the first byte of its own shape in the font file, so by about 80 units at size 1000.

**Font files** (`.FON`, checked: all five read to the last byte): u16 number of letters (95), 4 bytes of zeros, then for each letter from the space on: u16 how far to move on, then pairs of signed bytes x, y. `00 40` lifts the pen, `00 00` ends the letter. x is counted from the letter's middle, y from the base line and down. The drawing doesn't say which font was in use. The program starts with one named in its settings.

**Double line.** Let h be half the gap, d the direction from the first end to the second, and n the side to the right of someone walking that way on the screen. The two lines run at +h and -h along n. At each end, code 0 cuts both level with the end; 1 makes the n side stop h short and the other run h over; 2 is the other way round; 3 makes both stop h short. Checked on level and slanting lines. **For exactly upright lines, codes 1 and 2 change places.** The program stores a double line from left to right, whichever way it was drawn, without swapping the codes.

**Bent curve** (type 10): a conic through both ends that is pulled to the third point P, `(A(1-t)^2 + 2wPt(1-t) + Bt^2) / ((1-t)^2 + 2wt(1-t) + t^2)` with w = 0.7071. Fits to 0.6 units; the formula is a fit, not read from the program. If A, P and B make a right angle with equal sides, it's a quarter of a circle.

**Smooth curve** (type 14): a cubic spline through the points, by distance along the straight lines between them, and with "not-a-knot" ends (the first two pieces are one cubic, and so are the last two). Fits to 1.3 units over 7 points. The program draws it with 10n-1 equal steps for n points, but **leaves out the last step**, so it stops short of the last point. With **3 points it draws nothing at all**, and with 2 a slightly bent line; both look like faults. A reader should draw to the last point.

**Dimension.** At text size s, with u = 32 units: the side lines start u from the measured points and end u beyond the dimension line, on either side. (u doesn't change with s.) Arrow heads are two strokes, u along and u across. The letters stand 96s above the line, or to the right of it for an upright one, reading upwards. The first letter's middle was 67s left of the line's middle, or 156s below it for an upright one, with figures of 7 letters. How that goes with other lengths wasn't checked.

**Pattern.** Copies of the object side by side from the first corner (or from the object's origin: the test couldn't tell), each the size of the object's box. They are clipped at the sides for lines but circles run over the edge. The area has no outline.

**Mirrored objects** (F3 X, F3 Y) are changed in their elements. Text moves but stays readable.

**Layers.** A layer that is off is not drawn or printed.
