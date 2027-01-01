# bCAD 1.00 drawings, .BDF (ProPro Group, 1993)

bCAD 1.00 is a flat (2D) drafting program for DOS from Novosibirsk. This describes its own drawing file, `.BDF`, the macro file `.MCR`, and what its DXF and PCX files keep. Later versions of bCAD use the same extension for another layout, see the end.

Everything here comes from our own drawings, from the way they changed, and from the one sample that comes with the program. The program wasn't taken apart. Each statement is marked:

- **checked (FILES)**: two or more of our files differ in just this, or the program's screen, PCX or DXF shows the same value
- **seen**: always so in our files and in the maker's sample, but not varied
- **guess**

This is the copy of the notes that goes with `testdata/fine`, corrected where that set showed something new. Our first files are in `testdata/`, the later ones in `testdata/fine/`. `bcad.py` beside this page (which reads texts as KOI8-R) reads all of them and the sample `COLUMBIA.BDF` to the last byte, and complains about anything that it doesn't expect. Its picture was compared with bCAD's own PCX, dot by dot (`notes/tools/pcxcheck.py`), and its numbers with bCAD's own DXF (`notes/tools/dxfcheck.py`). 

**Results:** of 80 pictures, 74 have every dot in its place. In the others the difference is a few dots where a line runs through a grid dot or where two lines overlap, except LAYOFF, where a layer was hidden. All numbers in the DXF files agree to four places, except those that bCAD writes wrongly, see below. Every drawing except DXFIN2, which is empty, was opened again after a restart, looked right, and held the same objects when it was saved once more.

The reader was run over the 43 drawings of `testdata/fine`: all are read to the last byte; `notes/check-fine.py` compares them with the typed numbers (140 checks, none wrong); its pictures agree with bCAD's PCX dot for dot except for 5 dots in DIMANGRD, 1 in SPLCLOSE, and LINEFAR, where the comparison does not clip the long line the way bCAD does.

## Where the program comes from

| File | sha256 |
|---|---|
| [bcad100.zip](https://discmaster.textfiles.com/browse/5610), folder `cad_gen` of "ASME Mechanical Engineering Toolkit 1997 December" | `075491067d0c59dec8a33f101e9ec99fd12978ce7801a5e92e489e7f582bd00e` |
| `BCAD.EXE` in it, 549,483 bytes, 17 March 1993 | `7924f015404d48777f5f22ea2796669d9056f64c61548874c135871084a1b175` |

## The basics

- **Numbers:** whole numbers of 32 bits and floating point numbers of 32 bits, lowest byte first. *checked (FRAC against LINE)*
- **Lengths:** millimetres at full size. There is no scale and no sheet. A drawing made with the unit set to inches holds millimetres too, and nothing says so. *checked (INCHES)*
- **Positions:** always x, y, z, with y up. The program is flat and z is 0. In dimensions z can be a leftover such as `1.9e-38` or `0.625`. Ignore it. *checked (LINE on the screen and in the DXF; DIMHOR, DIMANG)*
- **Angles:** radians, anticlockwise. *checked (TEXTANG)*
- **Text:** one byte for each letter, with its length in front and no zero at the end. A drawing that was reopened may have it backwards, see below. Byte 4 is the diameter sign and byte 7 the degree sign. *checked (DIMDIA, DIMANG)* **Russian letters are stored in KOI8-R**, not in the DOS code page 866: `Привет` typed with its code page 866 numbers (143, 224, 168, 162, 165, 226) is stored as F0 D2 C9 D7 C5 D4, and the screen shows `Привет`. The numbers 240 and 248, which are `Ё` and `°` in 866, were stored as they were, and show as the KOI8-R capitals `П` and `Ь`. *checked (fine/TEXTRUS)*
- **No sizes and no tags.** A record doesn't say how long it is. A reader that meets something unknown can't skip it and has to stop.

## The file

| | |
|---|---|
| int | 1 |
| int | 100, the version |
| int | number of layers, at least 1 |
| | the layers, one after another |

Nothing follows the last layer, and the file ends there. An empty drawing is 60 bytes. *checked (EMPTY, LINEWALL, LAYERS)*

**Recognising it:** the first twelve bytes are 1, 100 and a small number. Versions 2 and 3 have 1, 112 and 0. *seen*

## Everything turns around at each saving

A drawing that was opened and saved again has the same objects, but these are in the opposite order: *checked (all of our drawings, saved a second time and compared with `tools/same.py`)*

- the layers
- the points of polylines and pieces, and the pieces of each object
- **the letters of every text.** `Back plate` is stored as `etalp kcaB`, and the number `120` of a dimension as `021`

The outline of the solid hatching is an exception. It keeps its direction, and starts one corner further on each time. *checked (HATCHES2, saved three times)* Arrow heads turn around. *checked (ARROWS)*

The screen stays right, since it shows the strokes. After the next opening and saving it's all as before. *checked (TWICE)* So what's called first or last on this page is as in a drawing that was never reopened.

**How to tell whether a text is backwards:** the strokes turn around with the letters. While the text is right, the strokes begin with its last letter. The text's corner is at its first letter, also after it was turned or mirrored. So if the first piece is nearer to the corner than the last piece, the letters are backwards. *checked (all of our texts, in both states)* A text with just one stroke, such as `8`, doesn't show it. If it has more than one letter, look at the other texts.

## A layer

| | |
|---|---|
| 16 bytes | name, ended by a zero. What comes after the zero is leftover memory: nothing in ours, bits of other text in the maker's sample |
| list 1 | always empty |
| list 2 | circles |
| list 3 | arcs |
| list 4 | always empty |
| list 5 | polylines, which includes lines, boxes and arrow heads |
| list 6 | texts |
| list 7 | always empty |
| list 8 | groups |

Each list is an int, how many, and then the records. All eight are always there, so an empty layer is 16 + 32 bytes. *checked (EMPTY, LINE, CIRCLE1, ARC1, TEXT, GROUP)* Lists 1, 4 and 7 were empty in everything that we could draw. They may be for kinds of objects that this version doesn't have. *guess*

- **Order of layers:** the newest first, `default` last, in a drawing that wasn't reopened. *checked (LAYERS)*
- **Order of objects:** within a list, the oldest first. Between the lists the order is lost: all circles come before all lines. So what lies on top of what can change when a drawing is opened again. *checked (CROSSMID, COLORS; CUT adds the piece in the middle last)*
- **Which layer is the working one, and which are hidden, isn't stored.** *checked (LAYOFF)*
- The unit, the grid, the snap, the view, and the settings for dimensions and dashes aren't stored either. *checked (EMPTY is 60 bytes; INCHES, DASH12, DIMBIG hold only their objects)*

## The pieces: what was drawn

Nearly every object has the shape itself, such as centre and radius, and then its **pieces**: the straight steps that the program put on the screen.

| | |
|---|---|
| int | number of pieces, 0 if the object is drawn just as its points say |
| | for each: an int, number of points, and the points, x, y, z |

- A plain straight line has no pieces.
- A curve has one piece. A circle is 37 points, so 36 steps of 10 degrees. *checked (CIRCLE1 to CIRCLE5)*
- A dashed line or circle has one piece for each dash. *checked (LINEDASH, LTYPES)*
- A text has the strokes of its letters. *checked (TEXT)*

**Draw the pieces when there are any.** They aren't only a copy, because some tools change the pieces and leave the shape wrong:

- **Enlarging a circle leaves its radius as it was.** The centre moves and the pieces grow. LARGER, 1.5 times as big, still says radius 15, but its pieces are at 22.5, and so is the screen. The DXF gets the wrong radius. *checked (LARGER against PART)*
- **A circle stretched in one direction** is an ellipse only in its pieces. *checked (WIDER)*
- **A turned or mirrored text** keeps angle 0 and only its place moves. The strokes are turned, or in mirror writing. *checked (TEXTTURN, TEXTMIRR against TEXT)*
- **Two of the hatchings with dashes** have lines of type 0, continuous, with the dashes as pieces. *checked (HATCHES1, HATCHES2)*

An angle or radius from the shape can be tested against the pieces: for a circle, compare the radius with the distance from the centre to any point.

## Circle

| | |
|---|---|
| 3 floats | centre |
| float | radius, see the warning above |
| | pieces |
| int | line type |
| int | color |

All five ways to draw one end as the same record. *checked (CIRCLE1 to CIRCLE5)*

## Arc

| | |
|---|---|
| 9 floats | start, a point on the way, end |
| | pieces |
| int, int | line type, color |

The three points are always stored in the order along the arc, also when they were given in another. The point on the way is the middle of the arc if it was made from an angle or belongs to a dimension. Stored arcs may run either way round. *checked (ARC1, ARC2, ARC3)* There's no centre and no radius. An arc stretched in one direction is right only in its pieces. *checked (ARCWIDE)*

## Polyline

| | |
|---|---|
| int | number of points |
| | the points, **the last one first** |
| | pieces |
| int | 0 straight, 1 smooth curve through the points, 2 filled |
| int, int | line type, color |

- A single line is a polyline with two points. *checked (LINE, LINEREV)*
- A box has five points, a hexagon seven: the first is repeated. There's no mark for a closed shape. *checked (BOX, HEX, POLYSHUT)*
- A curve has the steps between its points as one piece. After "decurve" the kind is 0, and a copy of the points stays behind as a piece. *checked (SPLINE, UNSPLINE)*
- Filled ones are arrow heads, with three points, and the solid hatching, with as many as its outline. *checked (ARROWS, HATCHES2)*

## Text

| | |
|---|---|
| int, bytes | length and letters |
| | pieces, the strokes |
| 3 floats | lower left corner. The typed or clicked point is the *top* left corner of the letters, so this is one letter height below it, turned with the text. The result can be rounded to whole millimetres: 112.93,122.93 is stored as 113,123, and 129.2 as 129. *checked (fine/TEXTNEG, TEXTTINY, TEXTANG9)* |
| 2 floats | width and height of a letter |
| float | angle |
| float | slant. 10 degrees leans to the right, as in dimensions. The number typed for "italic" is stored as 360 less that number, so a typed 15 leans to the left and a typed 345 is stored as 15 and leans to the right. An upright text has 360, not 0 |
| int | color |

*checked (TEXT, TEXTBIG, TEXTANG, TEXTSLAN, TEXTRED)* There's no line type and no name of a font. Two rows are two texts. *checked (TEXTLINE)* Fonts are said to be `.PLF` files, and none came with this copy.

## Group

The same lists 1 to 7 as in a layer, without a name and without list 8. So **a group can't hold a group**. When a group and a line were marked together and made into a group, the old group stayed as it was, and the line became a group of its own. *checked (GROUP, GRPGRP)* A group has no name and no color, but its objects have. *checked (GRPRED)*

**Hatchings and dimensions are plain groups.** Nothing says what they were.

- A hatching is its lines, without the outline. *checked (HATCH, HATCHANG, HATCHSTP)*
- A length is two arrow heads, four lines and three texts: the number, the upper tolerance and the lower one, both at half height. Tolerances that weren't given are there as empty texts. *checked (DIMHOR, DIMTOL, DIMVER, DIMSLOPE)*
- A radius or diameter has the arrow heads, two lines and the three texts. *checked (DIMDIA, DIMRAD, DIMRAD9)* An angle has two arcs, two arrow heads, two lines and the three texts. *checked (DIMANG, DIMANGL)*
- The number is text such as `120`, `R50`, byte 4 and `100`, or `42`, byte 7, `35'59"`. It doesn't follow the drawing. *checked (DIMEDIT)*

## Line types and colors

| Line type | |
|---|---|
| 0 | continuous |
| 1 | dashed |
| 2 | center: dash, dot |
| 3 | phantom: dash, two dots |
| 4 | thick, drawn wider and without pieces |

*checked (LTYPES)* The lengths of dash, dot and gap are a setting of the program. The file has only the result, as pieces. *checked (DASH12 against LINEDASH)*

| | | | |
|---|---|---|---|
| 1 | red | 9 | orange |
| 2 | yellow | 10 | brown |
| 3 | green | 11 | olive |
| 4 | cyan | 12 | dark teal |
| 5 | blue | 13 | dark purple |
| 6 | magenta | 14 | pink |
| 7 | light grey, the usual one | 15 | white |

*checked (COLORS, with the PCX)* 8 isn't offered. It would be the dark grey that the program uses for marked objects. *guess* The colors in the PCX are 170,0,0 / 255,255,0 / 0,170,0 / 0,170,170 / 0,85,170 / 170,0,170 / 170,170,170 / 85,85,85 / 255,170,0 / 170,85,0 / 85,85,0 / 0,85,85 / 85,0,85 / 255,170,170 / 255,255,255, for 1 to 15.

## Macro, .MCR

| | |
|---|---|
| int, int, int | 1, 100, 0 |
| 3 floats | 0, 0, 0 |
| 3 floats | base point |
| | lists 1 to 8, as in a layer |

There's no name, and the layers of the objects are lost. *checked (HOOK, HOOK2)* The objects keep their old places. bCAD moves them by the difference when it puts them into a drawing. *checked (MACROIN)*

## What the DXF keeps

*checked with `tools/dxfcheck.py` for all of our drawings; the lengths of dashes with DASH12, the names of blocks with PLATE*

| In the drawing | In the DXF |
|---|---|
| line, polyline, box | POLYLINE with VERTEX |
| solid hatching | SOLID, several for one outline, in the block of the group. *(fine/SOLIDBOX, SOLIDCIR)* |
| circle | CIRCLE, with the old radius if it was enlarged |
| arc | ARC |
| smooth curve | a polyline through its points. **The curve is lost** |
| text | a block of LINEs, one for each step of a letter, and an INSERT at 0,0. **The words are lost** |
| hatching, dimension, group | a block and an INSERT at 0,0 |
| text in a dimension | a block inside the block of the dimension, with no INSERT. Another program may not show it |
| texts beside dimensions | **several blocks with the same name.** The numbering starts again in each group, so `defaultTX0` may be a word of yours and also the number of a dimension |
| layers and colors | kept. There's no table of layers. A layer that's hidden is written too |
| line types | with their lengths, but dash and gap are swapped: a dash of 5 and a gap of 3 are written as 3 and -5. In DXF the one above 0 is the dash. The names are `BCONTINUOUS`, `BDASHED`, `BCENTER`, `BPHANTOM`. Thick lines become continuous |

**Some numbers are wrong by nearly 1.** A number that's a hair under a whole one is rounded only behind the point: 192.99999 is written as `192.10000` where 193.0000 is meant. A number that ends in `.10000` with five places is one of those, and all others have four. Read `192.10000` as 193. *checked (ARC3, MIRROR, TEXTANG)* It happens in positions, and probably in any number.

**Reading DXF** in bCAD brings a drawing back only in part. *checked (DXFIN1 to DXFIN6)* Lines, polylines, arcs, circles, colors and layers come back. A dashed circle comes back continuous, a text as loose lines and a curve as straight lines. Blocks work for a group and a hatching, but the dimension of DIMTOL came back as nothing at all, probably because of its blocks inside a block.

Pictures (`.PCX`) show the window with its grid, 584 by 428 dots and 16 colors when the window fills the screen. *seen*

## More from the second set (`testdata/fine`)

- A line from 0,0 to 10000,11 is taken. With 16383, 20000, 30000, 40000 or 100000 as x, and with -20000, nothing was drawn. A circle's radius of 100000 was taken. *(LINEFAR, CIRCBIG)*
- A line of no length and a circle of radius 0.01 are stored. *(LINEZERO, CIRCTINY)*
- An empty text isn't stored.
- The angle dimension is written in degrees also when the units are set to radians. *(DIMANGRD)*
- Empty layers are stored. A name of 15 letters fills the 16 bytes with its ending zero. *(ALL, LAYNAME)*
- The solid fill of a circle is a group of one filled polyline with the 37 points of the circle. Of a box it has five points, the first repeated. *(SOLIDCIR, SOLIDBOX)*
- Hatching goes straight through a circle inside the outline: there are no holes. *(HATCHHOL)*

Printouts: for an EPSON, `ESC A 8` and then `ESC Z` bands of 8 pins, 8/72 inch apart, 240 dots per inch across. For an HP LaserJet, PCL raster rows.

## Later versions

- **bCAD 2.0H**, a preview for DOS, [bcad20.zip](https://discmaster.textfiles.com/browse/10846), sha256 `e32a501747445cacec2796442bcbb2f660c31745f25a0f18b4932f39fc1848d5`, comes with `ORBITER.BDF`.
- **bCAD 3**, for Windows 95, on the disc of [PC Format 75](https://discmaster.textfiles.com/browse/16120), November 1997, comes with about 20 samples. Four were looked at.

All five begin with 1, 112 and 0. After that come chunks with a tag and a length, and names such as `LINEPATT`, `MATRPATT` and `FONTPATT`. So it's a different layout under the same extension, and the version number tells them apart. This page doesn't cover it. The programs weren't run.

According to [Russian Wikipedia](https://ru.wikipedia.org/wiki/BCAD), bCAD went on to version 4.1 in 2019, and its own format was still called BDF.

## Not worked out

- What lists 1, 4 and 7 are for.
- Whether anything else than 1 can be the first number.
- Whether color 8 can occur, and what the program does with it.
- How letters above 175 of code page 866 other than those typed (such as `ё`) are stored.
