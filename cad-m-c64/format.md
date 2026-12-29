# CAD-M display file (SEQ, no extension)

The only format CAD-M writes. Worked out 29 Dec 2026 from our own saves (`../testdata`); reader `tools/cadm.py`.
The file is a memory block written from low to high address. The program's "display file" grows downward, so
parts of it read backwards. 16-bit values are big-endian signed in file order.

## Header, 107 bytes

| offset | size | content |
|---|---|---|
| 0x00 | 1 | 03 in every file of ours. Unknown |
| 0x01 | 16 | file name, **reversed** PETSCII: read backwards it is the name, 00, spaces |
| 0x11 | 80 | NOTES (2 lines of 40), **reversed**, C64 screen codes with bit 7 set; A0 = blank |
| 0x61 | 4 | colours, C64 colour numbers: colour 3, colour 2, colour 1, background (default 0A 07 01 00) |
| 0x65 | 1 | decimal point of the readout: 6 = `XXXXX.`, 4 = `XXX.XX` |
| 0x66 | 1 | readout range: 0 = 8448, 3 = 67584 (so 8448 << n) |
| 0x67 | 3 | 80 80 80 in every file. Unknown |
| 0x6A | 1 | number of polygons + 3 |

## Polygons, from offset 0x6B, one after another: 6*n + 13 bytes each (as the manual says)

- n points of 6 bytes, in the order entered: **Z, X, -Y** (Y is stored negated). Units are those of
  COORDS at range 8448: the world box is -8448..+8448. The decimal point and range do not change them.
- 12 bytes: two more points in the same Z, X, -Y order: a point moved 512 along the normal, and the point itself
  (for our triangle the middle of its first edge; all zero in our 2-point line).
- 1 flag byte:
  - bits 7-6: the polygon's **colour**, 1 to 3 (0x40 = colour 1, 0x80 = colour 2; 3 = 0xC0: `col3`, flag e3). `colch` (COLCHG to colour 2) and `col2new` (drawn in colour 2) differ from `tri` in this byte only.
  - 0x20: the face is opposite to the normal. A polygon is drawn solid from the front when (normal points +Z) XOR (0x20 set).
    63 normal -Z solid; 43 and 44 normal -Z dotted; 43 and 40 normal +Z solid. `1 FACE` and `ABFACE` change only this bit.
  - 0x10: **two-faced** (`2 FACE`): `face2b` = ABFACE then 2 FACE, 43 -> 53, solid from front and back after reloading. A 2-point line also has it. `2 FACE` on a
    polygon already facing the viewer (63) left the file unchanged in the one try (`face2`).
  - low 4 bits: number of points mod 16.

There is no end marker. The count in the flag is only modulo 16, so `cadm.py` walks back from the end of the
file and, for more than 15 points, takes the first boundary that lands on a byte with a colour (bit 7 or 6 set): a guess that
can be wrong. Walking forward is not possible without it.

Polygons keep the order of entry; MERGE appends the merged file's polygons. The name, notes, colour table and
readout settings come with the file. View, perspective, F mode and the F0COOR origin are not saved (testdata `tri-f0`
equals `tri` but for the name).
