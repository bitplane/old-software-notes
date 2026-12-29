# GIGA-CAD Plus object file `ob.NAME` (SEQ)

Checked against a file of our own (`../testdata/`) and the program's sample objects. Reader: `tools/obread.py [-v]`.

1. Three numbers as PETSCII text, each ` N ` + CR (BASIC PRINT#): number of surface entries E, number of points P, number of named parts.
2. E entries of 3 bytes: index of the surface's first point (uint16 LE), flag byte. Entry 0 is a dummy (start 0), so there are
   E-1 surfaces. A surface's points run up to the next entry's start; the last one up to P.
3. P+1 points of 6 bytes: x, y, z as int16 LE, **in 1/16 of a drawing unit** (30 units = 480 = `E0 01`). Point 0 is a dummy
   (0,0,0 in our files; -32768 three times in `ob.wuerfel`).
4. Tail: in files with named parts (macros), one CR-ended string per part (`UNSINN0`; `HAUS4 `, `SCHIRM `, `TONN `; `SHUTTLE0`,
   `TANK0`, `BOOSTER 10`). The meaning of the last digit or space is not known. With 0 parts our files end in one CR;
   some samples carry stray bytes there (haus: 13 times 0xBF, `0`, CR).

**Seen in our own files (box, cone).** The third header number is the number of named parts: 0 for the box, 1 for the cone.
A duplicate joined with `*` adds no special structure: the box is 6 ordinary 4-point surfaces, flag 0x00 (order: original, copy,
4 sides), corners shared between surfaces are stored again in each.
A rotation body (one named part, name entered `kegel`): every surface has flag 0x01 (= part 1), the tail is `KEGEL ` + CR (upper case,
one trailing space; the box's and rectangles' tail is one CR). Surfaces run facet by facet, and within a facet outline segment by
segment; each is a 4-point surface with the point on the axis written twice (so a triangle has 4 points). Rounding leaves values such as
25.9375 (for 30*cos 30) and -0.0625 (for 0).

**Axes:** x = depth (toward the viewer), y = right, z = **down** (screen up is negative). The program calls up "Z".
One pixel of the 2D editor is one unit; grid dots are 10 units apart; the origin is the cross in the middle.

A surface drawn in the 2D editor has its corners once, in drawing order, without repeating the first (flag 0x00). Some samples
repeat the first point at the end (the first 6 surfaces of `ob.wuerfel`), others do not.

Flag bit 7 (0x80): the surface is a hole (entered with `@`) in the surface before it (our `ob.loch`, seen once).

Flag byte: the low bits are the part number (our cone 0x01; samples 0x01-0x04, 0x41-0x43); bit 6 (0x40) is unknown.

Seen with two parts (`ob.box3`, `ob.box4`): the flag byte of each surface is the number of its part (0x01, 0x02), and the tail
has one name per part, upper case with a trailing space (`KASTEN \r`, `KASTEN2 \r`). A copy made with Makro A is stored in full
(its own surfaces and points), not as a reference.

# Picture file `pi.NAME` (PRG)

Checked on one file of our own (`../testdata/pi.box1.prg`); reader `tools/piread.py FILE OUT.png`.
Load address $2000 (2 bytes `00 20`), then 8192 bytes, 33 disk blocks. The first 8000 are a C64 hires bitmap (25 rows of 40
cells of 8 bytes, set bit = dark); the picture drawn from them is the one on the screen. The last 192 bytes are outside the
bitmap (values 0, 8, 16, 128, 238, 247 in ours), meaning unknown. No colours are stored as far as seen.
`hv.*` and multicolour pictures were not looked at.

Not looked at: files `ma.*` (macros), variable axis, matrix, `hv.*`, `fi.*` (films).
