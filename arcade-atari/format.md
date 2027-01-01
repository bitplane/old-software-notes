# ARCADE 1.2 file formats (worked out from our test files, testdata/fine)

All numbers big-endian. Units: 500 per cm (0.02 mm), x right, y down, from the top left corner of the sheet.
Reader: `tools/read_arcade.py` (reads all of testdata/fine and agrees with its README).

## .BID (one layer)
| Offset | Size | Meaning |
|---|---|---|
| 0 | 4 | file length in 16-bit words |
| 4 | 2 | header length in words: 12 |
| 6 | 8 | `ACB 2.0\0` |
| 14 | 2+2 | two words that always add up to 0x089A (2202) in all our layer files; differ between two saves of the same drawing |
| 18 | 6 | zero |
| 24 | | records; an empty layer is just the 24-byte header |

The file holds no layer number, sheet or units. Records are in drawing order (last is on top; *nach hinten* moves one to
the front of the file). Deleted objects are not kept.

**Record**, in 16-bit words: 0 = `n` (length of this record), 1-4 = box x1 y1 x2 y2, 5 = type, ..., n-1 = `n` again.
Types: 1 line, 2 rectangle, 3 arc / ellipse, 4 polygon, 5 text, 10 group.

**Types 1-4:**
| Word | Meaning |
|---|---|
| 6 | 1 = member of the group before it, else 0 |
| 7 | fill pattern 0-35, plus 40 for a quarter turn anticlockwise, 80 for half a turn, 120 for three quarters (the pattern turns with the object; a polygon carries it even with pattern 0) |
| 8 | line style 1-6 |
| 9 | line width in pixels: 1, 3, 5, 7, 9 |
| 10 | 0 |
| 11 | what is painted: bit 0 fill (*Füllen*), bit 1 outline (*Umrandung*); 3 = both (default), 2 = outline only, 1 = fill only |
| 12 | mode: 1 Normal, 2 Transparent, 3 XOR, 4 Revers |
| 13, 14 | 0 |
| 15.. | geometry |

Patterns are numbered down the columns of the window *Objektattribute* (column * 9 + row, from 0): 0 white, 8 black,
9 brick, 35 horizontal lines.

Geometry: types 1 and 4 x y pairs (a polygon repeats its first point; a line record has two points). Type 2 x1 y1 x2
y2. Type 3 cx cy rx ry start end; angles in tenths of a degree, counter-clockwise on screen from 3 o'clock; a full
circle is 0, 3600. A circle is an ellipse with rx = ry. A quarter ellipse is a type 3 with a quarter's angles.

**Text (5):** 6 group flag, 7-8 x y (left end of the baseline), 9 angle in degrees, 10 slant in degrees, 11 height in
units (100 = 2 mm), 12 unknown (0, 1 or 2 seen), 13 thickness in pixels, 14 0, 15 1, 16-18 0; from byte 38 of the
record the string, NUL padded to even length. Character set: Atari ST (ä = 84, ö = 94, ü = 81, Ä = 8E, Ö = 99, Ü = 9A).

**Group (10):** 12 words. 7 = length in words of the group record plus all its members, 8 = number of members; the
members follow with word 6 = 1. A placed symbol is such a group (no name, no reference to the symbol file). Breaking a
group up leaves no trace.

## .ZNG (drawing), 800 bytes
Nine 80-byte entries: folder (60 bytes, NUL padded, e.g. `C:\ARCADE\T\`) + file name (20 bytes); entries 1-6 are
layers B1-B6, 7-9 symbol files S1-S3; unused ones are empty. Then 80 bytes of settings (offsets in the file):

| Offset | Words | Meaning |
|---|---|---|
| 720 | 6 | numbers of the layers that are shown, 0 = none |
| 732 | 1 | how many are shown |
| 734 | 1 | active layer, 0 = none |
| 736 | 1 | 2 in all our files |
| 742 | 1 | sheet: 0 to 5 are A4, A3 and A2, each upright and then sideways; 6 and 7 are the user's own |
| 744 | 2 | user sheet, 14500 x 10000 = 29 x 20 cm |
| 748 | 1 | rulers: 0 cm, 1 inch (geometry is stored the same) |
| 750 | 2 | 500, 500 (1 cm): probably the copy offsets |
| 754 | 2 | 10, 10: unknown |
| 762.. | | unknown, mostly zero (a 34 at byte 783 in one file) |

The number of copies (*Objekte kopieren*) is not stored. No geometry: the layers must be saved as `.BID` files too.

## .SMD (symbol file)
| Offset | Size | Meaning |
|---|---|---|
| 0 | 4 | file length in words |
| 4 | 2 | header length in words: 20 |
| 6 | 8 | `ACS 2.0\0` |
| 14 | 2+2 | two words that add up to 21 in MINE.SMD and HAUS.SMD |
| 18 | 8 | 1, 639, 639, 399 (screen size) |
| 26 | 2 | highest symbol number |
| 28 | 12 | unknown |

Then one entry per symbol (in HAUS.SMD numbers are missing where symbols were deleted, and the last one has no name):
| Offset in entry | Size | Meaning |
|---|---|---|
| 0 | 2 | length of the entry in words |
| 2 | 8 | frame on the symbol screen, x1 y1 x2 y2 in pixels |
| 10 | 2 | page |
| 12 | 2 | symbol number |
| 14 | 4 | float: scale of the little picture |
| 18 | 16 | name, NUL terminated (16 characters fill it); bytes after the NUL are leftovers |
| 34 | 6 | words: x and y of the little picture in its frame, then 0 |
| 40 | | a group record and its members, as in `.BID`, coordinates from the symbol's own top left corner |

## Open
The header check words; text word 12; ZNG bytes 736, 754-759 and 796-799; SMD bytes 28-33.

## Found while writing files
- ZNG bytes 760-795 are nine 32-bit file lengths, in words. If they're wrong, ARCADE won't open the file.
- Groups can be inside groups.
- ARCADE crashes on a polygon of more than 50 points, and on a text with any of the characters 233-255.
