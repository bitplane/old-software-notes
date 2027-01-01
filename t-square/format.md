# T-Square 2.3 SS file format

Worked out from the drawings in `../testdata/fine` and `../../testdata`, made in the program, where
the numbers that were typed are known. `tsqread.py` reads it; `check.py ../testdata/fine` compares
its answers with what was typed. Offsets are in bytes from the start of the file.

## Records and numbers

- A `.DRW` or `.SEG` file is a run of 20-byte records. Record 1 is at offset 0, record r at 20 (r - 1).
- Numbers are Microsoft Binary Format singles (4 bytes: 3 of mantissa with the sign in the top bit
  of the third, then the exponent, biased by 128 for a mantissa of 0.1...). 0 exponent means 0.
- Records 1 to 9 (180 bytes) are the head. Objects start at record 10, offset 180.
- Positions are in mm on the paper, y up, from the sheet's corner. At 1:1000 a typed 50000 is stored
  as 50. A moved datum origin doesn't change stored positions. They can be negative or off the sheet.

## The head: 45 numbers at offset 4 i

| i | What | Shown by |
|---|---|---|
| 0 | first unused record (drawings). Objects are in records 10 to i - 1 | all |
| 1 | sheet size, 0 to 4 for A0 to A4 | sheet-a0, sheet-a4 |
| 2 to 10 | record of the first object of kind i (0 if none). Lines, kind 1, need none | many, label, balloon |
| 12, 13 | text height and width | settings |
| 14, 15, 16 | text pen, level, font | settings |
| 17, 18, 19 | hatch spacing, angle, level | settings |
| 20, 21 | level for lines, for circles and arcs | settings |
| 22, 23 | 1 / scale, across and up | settings, scale50, line-scale-0.1 |
| 25, 26 | symbol scale x and y, each divided by the ruler scale | settings |
| 27, 28 | level for symbols, for dimensions | settings |
| 29, 30, 31 | dimension text height, width, pen | settings |
| 32 | ruler scale N of 1:N (0.1 for 10:1) | scale50, line-scale-1000 |
| 33, 34 | grid step x, y | settings |
| 35, 36 | datum origin x, y, in mm on the paper | origin, line-origin-moved |
| 38 | gap for parallel lines, divided by the ruler scale | settings |
| 39, 41 | eye point x, y | settings |
| 40 | the same as 0 | all |
| 42, 43, 44 | left and right vanishing point x, their y | settings |

Not explained: 11, 24 (3 in every file), 37. Not found in the file: which levels are off
(`levels-both-on` and `levels-one-off` are byte for byte the same), pen and line type of the menus,
cursor step.

In a `.SEG` the head is different: number 4 is the **last** used record (10 for a symbol of one
line, 14 for `GATE`, whose circle takes records 13 and 14).

## Objects

The first record of an object begins with 4 bytes:

| Byte | What |
|---|---|
| 0 | kind x 15 + level (level 1 to 15) |
| 1 | line type x 15 + pen. In a text: font x 15 + pen |
| 2 | depends on the kind, below |
| 3 | how many records the object takes, this one included |

Then 4 numbers. **Objects are kept in order of their kind**, not of drawing: all lines, then all
circles, and so on. Within one kind they are in the order of drawing.

| Kind | What | Records |
|---|---|---|
| 1 | line | x1 y1 x2 y2. Byte 2: 0; 2 on the extension lines of a dimension; 52 on lines that Hatch Area picked and on the two lines that Parallel made (meaning not known) |
| 2 | circle | 2 records. First: the clicked point on it, twice. Second: centre, the point opposite |
| 3 | arc (ARCS menu) | 2. First: both ends, **in anticlockwise order** (the program swaps them if typed the other way). Second: centre, the third point that was typed |
| 4 | part of a circle (CIRCLES menu) | 2. First: start, end, anticlockwise. Second: centre, start |
| 5 | hatching | First: box x1 y1 x2 y2. Then one record for each edge of the outline, a copy of the line or circle. Last: 4 bytes `00 00 80 81` (-1), seed point x y, spacing, angle in degrees |
| 6 | symbol | First: x y of the insertion, scale x, scale y. Second: 4 characters of the name, then its box x1 y1 x2 y2. Then: the name again and the snapping points. Bytes 1 and 2 are **the turn in tenths of a degree, byte 1 x 100 + byte 2** (45 is 4 and 50, 200.5 is 20 and 5). A mirrored symbol that isn't turned has 3600. The symbol's lines aren't in the drawing |
| 7 | arrowhead of a label or balloon | 2. First: x y, scale x y. Second: starts with the angle in degrees |
| 8 | text | Byte 2: its length. First: bottom edge x1 y1 x2 y2. Second: 4 bytes of width (a number; the sign bit is set, take the size), then the top edge. Third: height the same way, then the characters (cp437), which run on through further records. Angle and slant are only in the corners |
| 9 | dimension | Byte 2: **the arrow number** (0 to 9). First: the ends of the dimension line. Then 3 or more records that are a text (kind 8 layout, without a record count of its own). The extension lines are separate lines of kind 1 |
| 10 | node | x, y. Level 15, byte 1 is 0 |

Text is stored as typed. Accented letters are one byte of cp437, though the screen draws most of
them as nothing. A text with no characters isn't stored at all.

## Deleting

Erasing an object moves the later ones up and lowers head numbers 0 and 40. **The file isn't
shortened**: the old bytes stay after the last used record (`two-lines-one-erased`, `hatch-erased`).
A reader must stop at number 0.

## DIRECT.DAT

A header of 78 bytes (`DIRECTYPE2`, date, `TSQUARE2.0`, the highest drawing number), then records of
78 bytes. The first is drawing 2 (`2.DRW`), the next drawing 3, and so on. In each: title (30),
date DD-MM-YY (8), reference (30), the used size of the drawing in bytes, which is head number 0
times 20 (8), and `0 `.

## Open

- Byte 2 = 52 on lines.
- Head numbers 11, 24, 37.
- How a mirrored and turned symbol stores its angle (only unturned ones were made).
- The old files in `../../testdata` read with this layout: their kinds are in order and head
  numbers 2 to 10 agree.
