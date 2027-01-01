# CAD-M display file (SEQ, no extension)

The only format CAD-M writes. Worked out 29 Dec 2026 from our own saves (`../testdata`), checked and extended 31 Dec with the set in
`../testdata/fine`; reader `tools/cadm.py`.
The file is a memory block written from low to high address. The program's "display file" grows downward, so
parts of it read backwards. 16-bit values are big-endian signed in file order.

## Header, 107 bytes

| offset | size | content |
|---|---|---|
| 0x00 | 1 | 03 in every file of ours. Unknown |
| 0x01 | 16 | file name, **reversed** PETSCII: read backwards it is the name, 00, spaces |
| 0x11 | 80 | NOTES (2 lines of 40), **reversed**, C64 screen codes with bit 7 set; A0 = blank |
| 0x61 | 4 | colours, C64 colour numbers: colour 3, colour 2, colour 1, background (default 0A 07 01 00) |
| 0x65 | 1 | decimal point of the readout: 6 = `XXXXX.`, 5 = `XXXX.X`, 4 = `XXX.XX`, 1 = `.XXXXX` (6 minus the decimal places) |
| 0x66 | 1 | readout range: 0 = 8448, 1 = 16896, 2 = 33792, 3 = 67584 (8448 << n). Set it before drawing and a typed coordinate is divided by 1, 2, 4 or 8 before it is stored (`range*`) |
| 0x67 | 3 | 80 80 80 in the drawings made at range 8448; 40 40 40 in `tank` (range 16896 set before drawing; one file). `tset` (range changed to 67584 after drawing) keeps 80 80 80. So do `range16896`, `range33792`, `range67584` (range set before drawing), `f0coor` (false origin set), `fdrag` and `view-moved`: the range is not what made `tank` differ. Meaning unknown |
| 0x6A | 1 | number of polygons + 3 |

A drawing with no polygons is 108 bytes: the header with 03 at 0x6A, then one 00 byte at 0x6B.

## Polygons, from offset 0x6B, one after another: 6*n + 13 bytes each (as the manual says)

- n points of 6 bytes, in the order entered: **Z, X, -Y** (Y is stored negated). Units are those of
  COORDS at range 8448: the world box is -8448..+8448. The decimal point and range do not change them.
- 12 bytes: two more points in the same Z, X, -Y order: a point moved 512 along the normal, then the point itself.
  In our files the second is the middle of two of the points, give or take a unit (often points 1 and 2, but points
  2 and 3 in `odd`, and a diagonal in `limits`). Which two the program chooses is not known. The difference of the two
  is zero for points, lines and other shapes with no area (`point`, `line-*`, `tiny`, `collinear`).
- 1 flag byte:
  - bits 7-6: the polygon's **colour**, 1 to 3 (0x40 = colour 1, 0x80 = colour 2; 3 = 0xC0: `col3`, flag e3). `colch` (COLCHG to colour 2) and `col2new` (drawn in colour 2) differ from `tri` in this byte only.
  - 0x20: the face is opposite to the normal. A polygon is drawn solid from the front when (normal points +Z) XOR (0x20 set).
    63 normal -Z solid; 43 and 44 normal -Z dotted; 43 and 40 normal +Z solid. `1 FACE` and `ABFACE` change only this bit.
  A polygon drawn while looking from the back is stored the other way (`view-back` 43, `tri` 63).
  - 0x10: **two-faced** (`2 FACE`): `face2b` = ABFACE then 2 FACE, 43 -> 53, solid from front and back after reloading. A 2-point line also has it. `2 FACE` on a
    polygon already facing the viewer sets the bit too: 63 -> 73 (`face2-front`; the earlier try `face2` that showed no
    change was a slip of the script).
  - low 4 bits: number of points, with 0 meaning 16.

**A polygon has 1 to 16 points.** The 17th point typed with PUT PNT starts a new polygon (`pts17` = 16 + 1,
`pts33` = 16 + 16 + 1), and ADDPNT on a 16-point circle gives the same split (`circle-add`). The new polygon does
not repeat the last point of the one before. So the flag byte gives the whole count: start = flag offset - 12 - 6*n.
There is no end marker, and walking forward is not possible: `cadm.py` walks back from the end of the file, and checks
that the number of polygons from 0x6A uses up the file exactly.

## Order of points and polygons

A polygon that is selected and entered again (DRAG, MOVE 1, ALL) is written with the **selected point last** and the
others following round from the one after it: A,B,C selected at A is stored B,C,A (`drag`, `move1`). It also moves to
the end of the file (`reorder`: the first of two triangles is stored second). CUBE writes the polygon it was made from,
the sides and the new end: a triangle gives 5 polygons (`prism`), a square 6 (`frustum`), a 16-point circle 18 (`cyl`).

Polygons are in the order in which they were last entered; MERGE appends the merged file's polygons. The name, notes, colour table and
readout settings come with the file. View, perspective, F mode and the F0COOR origin are not saved (testdata `tri-f0`
equals `tri` but for the name; so does `view-moved`, after ROTATE, SLIDE, MAG, CLOCKWS and PERS 0). Points drawn in
false coordinates are stored as true ones (`f0coor`: typed + origin). F DRAG changes the stored points (`fdrag`).
SAVE is refused with `UNENTERED POLYGON` while a polygon is being drawn, so no file holds one.
