# PC-DOGS drawings (PAFEC, 1988)

PC-DOGS 3.1B is a flat (2D) drafting program for DOS by PAFEC Ltd. of Nottingham, dated 29 January 1988. This describes what it writes: the drawing, the same drawing as text (`.CPS`), the file of public symbols and the plot file. Drawings of version 3.1 only.

Everything here comes from our own drawings and the way they changed. The program wasn't taken apart. Each statement is marked:

- **checked (FILES)**: two or more of our files differ in just this, or the program's screen, plot file or plotter output shows the same value
- **seen**: always so in our files and in the maker's two samples, but not varied
- **guess**

Every one of our 46 drawings was reopened after a restart, and nothing in it changed but the two counters in block 1. The picture that the reader makes was compared with the program's screen, dot by dot: 97.8 to 100% of the dots agree, within one dot. The rest are mostly the centre marks that the screen adds to arcs.

Our files are in `drawings/`, and `drawings/list.md` says what each contains. `tools/pcdogs.py` reads all of them, also as `.CPS`, and both of the maker's samples to the last word, and complains about anything it doesn't expect.

## Where the program comes from

| File | sha256 |
|---|---|
| [h129a.zip](https://discmaster.textfiles.com/browse/10594/LibrisBritannia.cdr/graphics/cad_draw/h129a.zip) | `d90bf4446da9de24630acd8180653ec595ef1d9b9b5e381c8766fbc1874874f4` |
| [h129b.zip](https://discmaster.textfiles.com/browse/10594/LibrisBritannia.cdr/graphics/cad_draw/h129b.zip) | `d13ded7938244f45e194f579c5cd8af1c976979907f2db7a898c478afe5806e6` |

They are the ten 360K disks of the free edition, on the CD-ROM Libris Britannia.

## The basics

- **Numbers:** all are 32-bit whole numbers with a sign, lowest byte first. There are no floating point numbers. *checked (all)*
- **Blocks:** 500 numbers, so 2000 bytes. The file is a whole number of blocks, at least 8 in ours. *checked (BIG, HATCHES 10 blocks, VIEWC, GRID 9, TILES 11)*
- **Lengths:** 100,000 to the millimetre **on the paper**. Geometry is stored already scaled. A line drawn from 20,30 to 120,30 at 1:2 is stored as 10,15 to 60,15. *checked (SCALE against L2)*
- **Positions:** from the lower left corner of the paper, x to the right, y up. *checked (L2 on the screen and in the plotter output)*
- **Angles:** in millionths of a degree for the sweep of an arc, in ten-thousandths for a text. Anticlockwise is positive. *checked (ARCS, TEXT2)* Sweeps come out a little off, such as 90000008.
- **Text:** four letters to a number, the first in the lowest byte, filled up with spaces. The bytes are those of DOS code page 437: é is 82, ü 81, ñ A4, Å 8F, µ E6, £ 9C (TXTACC). The program's own signs are B0 for degree and F9 for diameter. `*` is the plus-minus sign: the program writes it before a tolerance, and draws a typed `*` as one too. *checked (TEXT2, LENS, DIM4, TXTACC)*
- **Order of drawing:** the order in the file. *seen*

Below, numbers are counted from 1, so number 1 of block 1 is bytes 0 to 3 of the file.

**Recognising it.** There is no name or signature. The length divides by 2000, number 1 is 310 (version 3.1; 320 in a drawing that `CONVERT.BAT` changed, see `.CPS`), number 3 is 61 and number 12 is 500. *seen* The extension is normally missing.

## Block 1, the header

| Number | Meaning | |
|---|---|---|
| 1 | 310, the version | seen |
| 2 | 1 | seen |
| 3 | 61, where the table of views begins | guess |
| 4 | 1 closed properly, 2 while it's open or after a crash | checked (EMPTY0, DXF2) |
| 6 | unit: 0 cm, 1 m, 2 mm, 3 inch, 4 foot. Only for typing and dimensions | checked (UNITS, UNITM, UNITI, UNITF) |
| 7, 8 | width and height of the paper | checked (A4) |
| 9 | height divided by 8, and 1 more. Meaning not known | seen (A4) |
| 10 to 12 | 20, 7, 500. Probably rows and size of the table in block 2 | seen |
| 13 | number of the next free data block | checked (BIG, VIEWC, TILES) |
| 14 to 16 | 20, 8, 500 | seen |
| 17 | tiles of a view and 1 more: 2 by 2 tiles give 5, 4 by 4 give 17. With one tile it is 1, though | seen |
| 18 | 100 | seen |
| 19 | last data block of view 0 | checked (BIG) |
| 20 to 30 | 11, 500, 9, 0, 0, 12, 500, 1, 1, 500, 10 | seen, not understood |
| 35 to 39 | 30000, 50000, 80000, 120000, 170000 | seen, not understood |
| 43 to 50 | the drawing's own line type 7: eight lengths, dash and gap in turn, repeated until all eight are used | checked (TABLES) |
| 51 | their sum | checked (TABLES) |
| 52 to 60 | line type 8 in the same way | checked (TABLES) |
| 61 to 100 | first data block of views 1 to 40, 0 where there's none. Number 40 is view C, for construction | checked (VIEWC) |
| 500 | how many times the drawing was opened. 1 when it's new, and 1 more after each `Retrieve` | checked (all 46, before and after reopening) |
| 101 | goes up in the same way, from 2. The maker's samples have 17 and 9 in both places | checked, the reason isn't known |
| 131 | 150 | seen |

Block 2 has 20 rows of 25 numbers, each starting with its own row number and otherwise empty. *seen, not understood*

## Blocks 3 to 6, the views

40 records of 50 numbers, one for each view from 1 to 40. An unused one only has its number at the end.

| Number | Meaning | |
|---|---|---|
| 5, 6 | width and height | checked (A4) |
| 7, 8 | scale, such as 1 and 2 for 1:2 | checked (SCALE) |
| 9, 11 | number of tiles across and up | checked (TILES) |
| 10, 12 | width and height of a tile | checked (TILES) |
| 15 to 30 | last data block of each tile | checked (HATCHES, TILES) |
| 32 to 47 | numbers of the tiles, 1, 2, 3 and so on. All 0 with only one tile | seen |
| 48, 49 | the user origin, x and y from the corner of the paper, as `FA2` set it. Geometry is still stored from the corner of the paper | checked (LINEORIG and NUMNEG against LINE) |
| 50 | number of the view | seen |

**Tiles.** With the line `DSA=n` in the settings file, each view of a new drawing is divided into n by n tiles, up to 4 by 4, so that a zoom has less to read. The maker's samples have 4 by 4. Tiles run from left to right, and then up. The first blocks of a view's tiles follow one another: if the view begins in block 3, tile 2 begins in block 4. An object is in one tile only, also when it runs into others. For a line that is the tile of **one of its two ends**: so for all 155 loose lines in the maker's two samples and all of ours. Which end isn't known. The tile of the lowest x and lowest y, which fits our own files, fails for 22 of the 155, and neither the first end nor the second fits them all. For an arc it is the tile of its centre, and for a symbol or hatching that of its point in numbers 5 and 6. *checked (TILES, TILES2, the maker's FILE1 and FILE2), the rule for arcs from two circles only*

A reader can ignore that and take the tiles one after another, but the order of drawing between them is then lost, as in the program.

View 0 begins in data block 2 and has no record here. It holds what was drawn with view 0 active. Colours, line types and so on aren't tied to views. Views are the only thing like layers. *checked (VIEWS)*

## Data blocks

Data block n is block n + 5 of the file, so data block 2 is block 7.

| Number | Meaning | |
|---|---|---|
| 1 | its own number | checked (all) |
| 2 | number of the first free place, 7 when it's empty | checked (all) |
| 3 | next data block of this tile, 0 for the last | checked (BIG, HATCHES) |
| 4 to 6 | 0 | seen |
| 7 on | records | |

A record is a multiple of 6 numbers, called a unit here. 82 units fit into a block, and a record doesn't run over into the next one. What is after the last record is 0. *checked (all)*

**Deleted things stay.** The first number of a deleted record becomes negative, and nothing else changes. A changed object is mostly deleted and written again at the end: a line that is moved, turned or mirrored (`DR1`, `DR4`, `DR3`), a text whose size is changed (`TE23`). Only the pen and line type of a line were changed in place, and a line changed that way is the same as one drawn with that pen (LINEPCH, LINEPEN2). Compacting the drawing, in the main menu, drops the deleted ones and keeps the old file as `NAME.U1`. *checked (GONE, GONE2, CHANGE, MOVED, PACK1)*

**A deleted symbol header can have members that aren't marked.** When the same objects are made into another symbol, only the old header gets the minus sign, and the records that belong to it keep theirs. They are deleted all the same: after "Compact Drawing File" they are gone. So a reader has to leave out everything that belongs to a deleted header. *checked (SYMMAKE, SYMMAKE2, and SYMMAKE compacted)*

## The first number of a record

Take away the sign, then:

| Bits | Meaning |
|---|---|
| 0 to 2 | pen (the program says intensity), 1 to 7. 0 is construction, which isn't plotted. On our VGA screen the pens were shades of grey. *checked (PENS)* |
| 3 to 5 | line type of lines and arcs, see below. For texts and dimensions, how many numbers of the last unit are in use. For groups, the kind of symbol |
| 6 | underlined, for texts. *checked (TEXT2)* |
| 7 to 11 | units after the first |
| 12 on | kind: 1 line, 2 arc, 3 text, 4 dimension, 5 group |

Line types, *checked (TYPES, TABLES)*: 0 solid, 1 short dashes, 2 chain, 3 long dashes, 4 with barbs, 5 the drawing's own type 7, 6 its own type 8, 7 wavy. In the menu they are 1, 2, 3, 4, 5, 7, 8 and 6. The plotter draws the barbs as a zigzag 4 mm long and 1.3 mm up and down after every 20 mm, and the wave as arcs of 45.8 degrees, 1.92 mm across each. The built-in dashes repeat every 4 mm (short), 14 mm (chain) and 8 mm (long): that is what the plotter gets, and the screen agrees.

## Line, kind 1

2 is 0. 3 to 6 are x1, y1, x2, y2. *checked (L2)*

A line with pen 0 and a length of exactly 1 in x and in y is a construction point. The program makes one at the old corner when it rounds or cuts one off. *checked (POINTS, CORNER)*

## Arc, kind 2

| Number | Meaning |
|---|---|
| 2 | sweep, 360000000 for a circle, negative for clockwise |
| 3, 4 | from the start to the centre |
| 5, 6 | start |

*checked (ARCS, also in the plot file)*

A very short clockwise arc is right in the file and in the plot, but the screen shows it as a full circle. *seen (WHEEL12, 0.75 degrees; where that starts isn't known)*

There are no other curves. A smooth curve through points becomes a chain of arcs that touch, and nothing says that they belong together. Rounded corners are arcs, and an arc in a skewed symbol becomes six arcs. *checked (BENDS, CORNER, SYM3)*

A circle drawn with an end of `A=360` is stored with a sweep of 360000032, one with the same point for start and end with 360000000. Automatic hatching (`HA2`) that had to go round the first kind drew nothing. *checked (CIRCLE, FIXFULL, ALL)*

## Text, kind 3

At least 12 numbers.

| Number | Meaning | |
|---|---|---|
| 2 | −(16777216 + angle × 10000), with 4194304 added for slanted letters and 8388608 for a property (see symbols) | checked (TEXT2, SYMMAKE2) |
| 3, 4 | lower left corner, also of centred text | checked (TEXT2, also at the plotter) |
| 5 | 4 | seen |
| 6 | height | checked (TEXT2) |
| 7 | 0 left, 1 centred, 2 right | checked (TEXT2) |
| 8 | 0 | seen |
| 9 on | the letters | checked (LENS) |

A letter takes 6/7 of the height. A second row of text is a text of its own, two heights lower. There is one font, inside the program, and no name of a font in the file.

## Dimension, kind 4

18 numbers and then the text. It keeps finished places, and **nothing says which line it measures**. The number is kept as text, such as `80`, `80*0.1` or `ABOUT 80`. The `*` is a plus-minus sign. It doesn't change when the thing beside it is changed. A dimension that is **copied** at another scale gets a newly worked out number, from its own points, unless `DI34` was used first, and its letters are scaled with it (DIMCOPY against DIMCPOFF). *checked (DIM1 to DIM6, SCALE, DIMCOPY, DIMCPOFF)*

| Number | Meaning | |
|---|---|---|
| 2 | as for a text. Here 4194304 is a radius or diameter, 8388608 an angle, and neither is a plain length | checked (DIM4, also in the plot file) |
| 3 | 4 | seen |
| 4 | height of the text | checked |
| 5 | 192 in all 31 of ours, 0 in all 38 of the maker's samples | not understood |
| 6 | 0 | seen |
| 7 to 20 | seven points, below | |
| 21 on | the text | checked |

| Point | Length | Radius, diameter | Angle |
|---|---|---|---|
| 1 | start of the first arrow line, normally the middle | start of the first arrow line | two sweeps, one for each arrow |
| 2 | tip of the first arrow | tip of the first arrow | tip of the first arrow, where its arc starts |
| 3 | start of the second arrow line | tip of the second arrow | from point 2 to the centre |
| 4 | tip of the second arrow | start of the line to the text | tip of the second arrow |
| 5 | lower left corner of the text | the same | the same |
| 6 | start of the first projection line | bend of the line to the text | point 2 again |
| 7 | start of the second one | end of the line to the text | point 4 again |

Projection lines run 3 mm past the arrow. An arrow head is 4 mm long and 1 mm wide. A single arrow (`DI1`) is a length with its text at −1000000000, which means "nowhere". *checked (DIM1, DIM2, DIM4 against the plotter output)*

## Group, kind 5

A header, followed by its finished records. The number of records counts those that come after it.

**Hatching**, bits 0 to 2 are 0, one unit:

| Number | Meaning | |
|---|---|---|
| 2 | how many lines belong to it | checked (HATCH1, HATCH2, HATCH16) |
| 3 | 1 | seen |
| 4 | its last unit, see below | checked |
| 5, 6 | start of the first line | seen |

A hatching is only its lines, cut at the holes. The outline, the angle and the distance aren't stored. Solid shading is a hatching with very close lines. *checked (HATCH2, HATCHES)*

**Symbol**, bits 0 to 2 are 2, or 3 for a linked one, three units:

| Number | Meaning | |
|---|---|---|
| bits 3 to 5 of number 1 | 0 flexible (may be stretched), 1 defined (turned and enlarged), 2 fixed, 3 skew | checked (SYM2, SYM3) |
| 2 | how many records belong to it | checked |
| 4 | its last unit | checked |
| 5, 6 | first point of its last record | seen |
| 7 to 12 | the places the user gave: third point, second, first. −1000000000 for a missing one | checked (SYM1, SYM2) |
| 16 to 18 | name, 12 letters | checked |

The records after it are plain lines, arcs and texts, already moved, turned, enlarged or mirrored, so **a reader needs no symbol file**. A symbol in a symbol is flattened. A placed **shape** leaves only its objects, with no header of its own; a symbol in it keeps its header. *checked (SYM2, SYMMAKE2)*

"Its last unit" is 100 × data block + number of the unit in the block, counted from 1. A group can run on into the next block. *checked (HATCH1, HATCH2, SYMMAKE2, and the maker's FILE2)*

Properties are texts in a symbol with the 8388608 mark, such as `PART=BOLT`. The program asks for the part after `=` when the symbol is placed. *checked (SYM3)*

## Parametrics

A parametric symbol is a text file with commands, `NAME.PAR`. Running it leaves ordinary lines in the drawing, with nothing about where they came from. *checked (every one of our drawings was made that way)*

## Typed points off the paper

A point typed outside the paper is put on its edge, x and y each for itself, without a message: a line typed from -20,50 with a length of 60 is stored from 0,50 to 60,50, and one from 400,100 on a sheet 420 wide ends at 420,100. So no negative positions were seen in geometry. *checked (NUMEDGE, level lines only)*

## `.CPS`, the drawing as text

"Compress" in the main menu writes it, and a drawing in it was meant for sending to other computers. It holds the same numbers in the same order, unused ones too, in lines of at most 80 characters that end with CR LF. The very first number is the number of blocks.

Numbers are written in base 95. A digit is the character code less 32, so a space is 0 and `~` is 94. The first character says how to read what follows, by its digit d:

| First character | d | Means |
|---|---|---|
| space to `:` | 0 to 26 | five characters, positive. The first digit is d |
| `;` to `H` | 27 to 40 | three characters, positive. The first digit is d − 27 |
| `I` to `c` | 41 to 67 | five characters, negative. The first digit is d − 41 |
| `d` to `q` | 68 to 81 | three characters, negative. The first digit is d − 68 |
| `r` to `y` | 82 to 89 | two characters: that many zeros. The first digit is d − 82 |
| `z` `{` `\|` `}` | 90 to 93 | 1, 2, 3 or 4 zeros |

A number never runs over the end of a line. If a line stops short of 80 characters, it ends in `~`, which is no number and is left out. In column 80, `~` can also be the last digit of a number.

*checked: L2, TEXT2, BENDS, SYM3, BIG and GONE read from the text are the same as the drawings, number for number, and so were all 46 in the end. The program itself unpacked PLATE again with only the counters and the mark for "open" changed.*

A batch file on the disks, `CONVERT.BAT`, changes the first number of a drawing from the larger DOGS from 3206 to 320, so that program wrote the same kind of text. *read from the batch file, not tried*

## `SSPUBL`, the public symbols

64000 bytes, the same numbers and blocks, 32 blocks. Read only in part, and not needed for drawings.

- Block 1: 32 blocks, then the next free place in the last block. *seen*
- A list with 5 numbers for each symbol: 12 letters of name, block, first number. The first letter of the name decides the block of the list. *seen, the rule is a guess*
- Each symbol has a header of 20 numbers: kind, number of records, box, up to three points, one more point. Ordinary records follow. *seen (SSPUBL)*

## The plot file

**A plot holds the window that was on the screen**, not the whole drawing. Its 0,0 is the window's lower left corner, lines and arcs are cut at its edges, a text is cut too, and a dimension that reaches over an edge is left out. With the whole sheet on the screen, positions are those of the drawing. *checked (testdata/fine/ALLWIN.PLT against ALL.PLT; TXTLONG and DIMOUT plotted zoomed and whole)*

Option FA17 writes it for the plotting programs on the disks. The same numbers, in records of 62: a 248, 60 numbers, and 248 again, which is the length with both ends. The rest of a record can hold leftovers from the one before.

It starts with `DOGPLOT ` and has the paper size in numbers 6 and 7. **It also holds the user's initials, the date and the time**, and the names of the drawing. Commands follow one another, each a number and its values:

| Command | Values |
|---|---|
| 0 | the rest of this record is unused |
| 3 | line type, numbered as in the drawing |
| 4 | height of text |
| 5 | 1 slanted text, 0 upright |
| 6 | pen |
| 8 | line: x1, y1, x2, y2 |
| 9 | text: x, y, angle, how many numbers, how many letters, underlined, then the letters |
| 11 | arc: start, from the start to the centre, sweep |
| 12 | dimension: how many numbers of text, angle, 0 length, 1 radius or 2 angle, seven points, text |
| 13 | end |
| 16 | 0 before the captions, 1 before the drawing. *guess* |
| 1, 2 | at the start only, with one value each. *not understood* |

Construction isn't in it. *checked (L2, TYPES, PENS, ARCS, TEXT2, DIM4 and HATCH2 against their drawings)*

## Not worked out

- the numbers marked "not understood", and most of block 2
- number 5 of a dimension (still 192 in all of the new set)
- which end of a line decides its tile
- most of the symbol file
- private symbol files, archives, IGES and views 2 to 39, which the free edition doesn't have
- drawings from other versions
- the plot file in its ASCII form
