# The files of SuperCAD (Atari ST, 1987)

SuperCAD has three kinds of files, and all are built from the same records.

| File | What it is |
|---|---|
| `.ZNG` (Zeichnung) | a whole drawing: a header, up to one symbol file, and up to six layers |
| `.BID` (Bildebene) | one layer |
| `.SMD` (Symboldatei) | one symbol file, a library of symbols |

A `.ZNG` holds copies of the other two as they are, word for word. So one reader for records does for all of them.

**Where this comes from.** Our own drawings, made for this purpose with the copy in `p_2015.zip` (`Atari Forever 2.iso/serie_p/p_2015/` on discmaster.textfiles.com, item 10761, sha256 `a0f5674e1d118d11d1a6a5863f061dd8d186ac26b20c8e98eef66eb4327909d2`), and the four sample files in that archive. No other description was found. We didn't look into the program's code.

Each statement is marked:

- **[checked]**: a pair of our files that differ in one thing shows it, or numbers that we drew came back.
- **[seen]**: it's so in every file that we have, but nothing was varied to test it.
- **[guess]**: it fits, no more.

## Numbers and units

- Everything is in 16-bit words, high byte first (Motorola). Coordinates have a sign. A few lengths are 32 bits, also high byte first. **[checked]**
- **Lengths and offsets count words, not bytes.** Double them. **[checked]**
- One unit is 1/320 inch, 0.0794 mm on paper. The normal view has 4 units to a screen dot, so a screen is 2560 units, 8 inches. The program shows 19.0 mm for x = 240. **[checked]**
- x goes right and y goes down, from the upper left corner of the sheet. **[checked]**
- Angles are tenths of a degree, 0 to 3600, counterclockwise, 0 at the right. **[checked, `formen`]**
- There's no scale, no sheet size and no unit in the file. The same line saved with A4 upright, A4 sideways, A3, inches instead of millimeters, and zoomed in gives the same bytes. **[checked, `plinie`, `pquer`, `padrei`, `pzoll`, `pgross`]**
- In the normal view all points are multiples of 4, zoomed in once of 2, twice of 1. **[checked, `pfein`, `pfeiner`]** Middles of symbols can be odd.

## Telling the files apart

There's no signature. By name, or like this:

- the first long, doubled, is the size of the file. That's true for all three;
- in a `.ZNG` the words at the offsets below lead to the parts, and header and parts add up to the whole file;
- a `.BID` has names or zeros from byte 4 to 27 and then the word 3 at byte 28;
- an `.SMD` has zeros from byte 4 to 11, then the number of symbols.

## The drawing, `.ZNG`

A header of 80 bytes, 20 longs:

| Bytes | What |
|---|---|
| 0 | length of the file in words **[checked]** |
| 4 | how many symbol files are inside, 0 or 1 **[checked, `symbole`]** |
| 8 to 31 | where layers 1 to 6 begin, in words from the start of the file. 0 is a layer that isn't there **[checked, `ebenen`, `bidtest`]** |
| 32 to 43 | where symbol files 1 to 3 begin, or 0 **[checked for 1]** |
| 44 to 67 | the lengths of layers 1 to 6 in words **[checked]** |
| 68 to 79 | the lengths of symbol files 1 to 3 in words **[checked for 1]** |

Then come the parts, one after another with nothing between, and the file ends with the last one. **Their order isn't fixed, so go by the header.** The makers' sample has its symbol file first. `symbole` has it after layer 1, and `kasten` has layer 1, the symbol file, layer 2, layer 3. **[checked]** That looks like the order in which they came into the memory: in both of ours the symbol was made after layer 1 was begun. **[guess]**

The program won't save a drawing while two or three symbol files are loaded, and it has a message for drawings with too many of them. So we never saw a second one in a `.ZNG`. **[seen]**

Which layers are hidden isn't stored. **[checked, `ebenenv`]**

## The layer, `.BID`

| Bytes | What |
|---|---|
| 0 | its length in words. In a `.ZNG` it's 0 unless the layer has been saved or loaded by itself. **Don't use it there**, use the header's **[checked, `ebenenv`]** |
| 4, 12, 20 | names of the symbol files 1 to 3, 8 bytes each, without ending, filled with zeros. Empty if that file was made in the program and hasn't been saved **[checked, `zweidat`]** |
| 28 | always 3 **[seen]** |
| 30, 32, 34 | how many symbols of file 1, 2 and 3 are placed on this layer **[checked, `zweidat`]** |
| 36 to 39 | 0 **[seen]** |
| 40 | the records, to the end |

A `.BID` doesn't have the symbols themselves, only the names of the files. The program doesn't load those by itself: without them the symbols are missing on the screen, and no message says so.

## The records

The first word is the kind, and the last word is the kind again, so a layer can be read from both ends. **The order is the order of drawing**, and filled shapes hide what's below them.

| Kind | What | Words between |
|---|---|---|
| 1 | line | x1, y1, x2, y2, begin, end, type, width |
| 2 | rectangle, hollow | x1, y1, x2, y2, type, width |
| 3 | circle or arc, hollow | x, y, r, a1, a2, begin, end, type, width |
| 4 | ellipse or its arc, hollow | x, y, rx, ry, a1, a2, begin, end, type, width |
| 5 | flood fill | x, y, pattern |
| 6 | text | see below |
| 7 | rectangle, filled | x1, y1, x2, y2, pattern |
| 8 | circle or slice, filled | x, y, r, a1, a2, pattern |
| 9 | ellipse or slice, filled | x, y, rx, ry, a1, a2, pattern |
| 10 | placed symbol | see below |

All **[checked, `linien`, `formen`, `muster`]**. A line that goes on is several records of kind 1. A whole circle has a1 0 and a2 3600. An arc goes counterclockwise from a1 to a2. A slice has straight edges to the middle.

**Type**: 1 solid, 2 long dashes, 3 dots, 4 dash and dot, 5 short dashes, 6 dash and two dots. **Width** in screen dots: 1, 3, 5 or 7, which the program calls 0.1, 0.3, 0.5 and 0.7 mm. It draws wide lines solid, whatever the type. **Begin** and **end**: 0 plain, 1 arrow, 2 round. **[checked, `linien`]**

**Pattern** is 0 to 35, down the columns of the program's box: 0 white, 1 to 7 greys, 8 black, 9 to 23 pictures such as bricks and scales, 24 to 35 hatchings. **[checked, `muster`]** They fit the fill patterns of the Atari's own graphics (VDI): 1 to 24 are fill style 2 with index 1 to 24, 25 to 35 are fill style 3 with index 1 to 11. **[guess, by eye]** A pattern belongs to the screen, so its dots don't grow when you zoom. The outline of a filled shape is thin and black.

**Flood fill** is only a point. The fill isn't in the file, neither as dots nor as an outline: it goes from the point to whatever was drawn before, as in a paint program. If the outline has a gap, it fills the whole sheet. **[checked, `fuell`, `fuellauf`]** To draw it you need a picture of everything before it.

**The fill is worked out from the dots on the screen, at the zoom of the moment.** Whether it leaks isn't settled by the file.

- **A dashed or dotted outline doesn't hold it.** It leaks between the dashes with every line type from 2 to 6 in the normal view, and zoomed in with types 2, 3 and 4. **[checked, `strich`, `strich2`]**
- **A gap leaks when there's at least one empty dot in it.** `spalt` has gaps of 1, 2, 3, 4, 6 and 8 units. In the normal view, 4 units to a dot, only 8 leaks. Zoomed in once, 4, 6 and 8 leak. Zoomed in twice, one unit to a dot, all but 1 leak. So the same drawing looks different at each zoom. **[checked, `spalt`]** This fits only if positions are rounded down to dots: 296 and 302 are then dots 74 and 75. **[guess, from that one drawing]**

A reader that wants the picture as it was drawn should fill at the normal view, 4 units to a dot, with positions rounded down. A reader that wants an area has to follow the lines and close gaps of less than 8 units, and there's no right answer when an outline is dashed.

Zoomed in once, `strich` stopped the program for good at the fill in the outline of type 5. It happened every time, under EmuTOS. We don't know if Atari's own system does the same.

### Text, kind 6

| Word | What |
|---|---|
| 0 | 6 |
| 1 | n, bytes of the text, with its zero, rounded up to an even number |
| 2, 3 | x, y of the lower left corner of the first letter |
| 4 | style, bits added up: 1 bold, 2 light, 4 slanted, 8 underlined, 16 outlined, 32 shadow |
| 5 | height in points of the screen font: 5, 9, 10, 16, 18, 22. The box calls them 1.5, 3, 4, 5, 6 and 9 mm |
| 6 | turn: 0, 900, 1800, 2700, counterclockwise |
| 7 | the text, n bytes, ended by a zero, in the Atari's own letters |
| 7 + n/2 | n again, then 6 |

**[checked, `text`]**

### Placed symbol, kind 10

| Word | What |
|---|---|
| 1 | symbol file, 1 to 3 **[checked, `zweidat`]** |
| 2 | number of the symbol in it **[checked in the samples]** |
| 3, 4 | x, y of its middle |
| 5, 6 | width and height, after turning, before scaling. Not needed for drawing |
| 7 | turn: 0, 900, 1800, 2700, counterclockwise |
| 8 | mirror, bits: 1 upside down, 2 left to right |
| 9 | scale in tenths: 10 is as it was made |

**[checked, `symbole`]** To draw it: take the symbol's points, **mirror first, then turn**, then multiply by the scale, then add x and y. Checked by turning first and mirroring afterwards in the program: it writes a turn of 900 with the *other* mirror bit. Seen scales are 5 to 14. Words keep their size. Their starting point is turned, mirrored and scaled like any other, the letters are turned but never mirrored. Mirrored left to right, the word stood 2 dots further left than that; we don't know why.

So a placed symbol is a **link**. When we deleted the symbol in the program, all its copies vanished at the next redraw. **Their records stay in the file, though**, and the layer still counts them. So a reader has to expect links to symbols that don't exist, and draw nothing there. **[checked]**

## The symbol file, `.SMD`

| Bytes | What |
|---|---|
| 0 | length in words. In a `.ZNG` it can be 0, like that of a layer |
| 4 to 11 | 0 **[seen]** |
| 12 | how many symbols **[checked against the samples]** |
| 14 | the highest number given out so far. It stays when that symbol is deleted **[checked with a drawing whose second symbol was deleted]** |
| 16 to 39 | 0 **[seen]** |
| 40 | the symbols, one after another |

A symbol:

| Word | What |
|---|---|
| 0 | its number. Gaps and any order are possible |
| 1 | page on which it stands, 0 to 10 seen **[seen]** |
| 2 | its length in words |
| 3 to 6 | its cell on that page in screen dots: left, top, right, bottom |
| 7, 8 | width and height of the cell |
| 9, 10 | where the middle of the symbol is in its cell |
| 11 | 10 in every file. The scale of the small picture? **[guess]** |
| 12 to 19 | name, 16 bytes, up to 15 letters and a zero. Behind the zero there can be the end of an older name |
| 20 | records as in a layer, measured from the middle of the symbol |
| last | its length in words again |

**[checked, `winkel`, `ring`]** for words 0 to 10 and the records.

## What isn't known

- The word that's always 3 in a layer. It may be the number of symbol files.
- Word 11 of a symbol.
- Whether a `.ZNG` can hold symbol files 2 and 3. The header has room for them.
- Which sheet a drawing was made on. The program's sheets are 2560 by 3616 units (A4 upright), 3616 by 2560 (A4 sideways) and 3632 by 5120 (A3), measured on the screen to about 16 units.
- The exact dots of patterns, dashes and arrow heads, and of the letters.
- How the program would print a drawing. This copy can't.

## How well the reader agrees

`tools/supercad.py` reads all 20 of our files and the four samples to the last word, without anything unknown. We compared its pictures of ten drawings with the reopened ones on the program's screen, within 2 dots. Of what the reader draws, 97 to 100% is black on the screen too, but 80% for the drawing that's only words, because the reader has other letters. The other way round the figures are lower, 71 to 100%, because the reader draws the 23 picture patterns as plain dots.
