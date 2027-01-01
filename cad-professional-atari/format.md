# CAD project .CAD files (demo 1.3): what our drawings show

Big-endian. File size = 92 + 36 x (number of records). Reader: `tools/readcad.py FILE...`. `tools/verify.py ../testdata/fine`
compares the reader with the numbers typed for those drawings. File names below are in `../testdata/fine/` unless said otherwise.

## Header (92 bytes)
| Offset | Bytes | What |
|---|---|---|
| 0x00 | 68 | zero in our files |
| 0x44 | 4 | scale, fraction: scale = (1 + this / 2^31) x 2^e. 0 at 1:1, `20000000` at 1:5 and 1:10, `48000000` at 1:25 |
| 0x48 | 1 | `02` in ours |
| 0x49 | 1 | scale, exponent e: 0 at 1:1, 2 at 1:5, 3 at 1:10, 4 at 1:25 (SCALE5, SCALE10, SCALE25). Enlarging scales not tried |
| 0x4A | 1 | sheet DIN A number: 0 (SHA0), 3 (SHA3), 4, 5 (SHA5) |
| 0x4B | 1 | 00 landscape (`Quer`), FF portrait (`../testdata/PORTRAIT`) |
| 0x4C | 12 | zero in `fine/`; older files of ours have `7f ff ff ff` in places, samples differ (TITEL, 053DEMO). Not decoded |
| 0x58 | 4 | checksum: sum over all records of the first six longs. The low 30 bits match every file; bits 30, 31 differ in some once the sum passes 2^31 (NGON6, TEXTMIX, samples). With no record it holds a left-over value |

The unit (mm, m, Inch) is not stored: coordinates are always millimetres (UNITIN: typed 2 and 5 inches, stored 50.8 and 127;
UNITM: typed 0.06 m, stored 60). Coordinates are **paper** millimetres: at 1:10 a typed 600 is stored as 60 (SCALE10).

## Records (36 bytes each)
`+0` long type, `+4` x1, `+8` y1, `+12` x2, `+16` y2 (signed, 1/100000 mm, origin top left, **y down**), `+20` word A, `+22` word B,
`+24` 12 bytes by type.

| type | What | x1..y2 | +24.. |
|---|---|---|---|
| 200 | group header | box | long: records that follow in the group, inner groups included (NEST: 6, inner 4) |
| 201 | path (line, rectangle, polygon, freehand, point) | bounding box | long: number of -201 records that follow; long 0, or 999 for a point cross; 0; `AAAA` |
| -201 | two vertices | (x1,y1) and (x2,y2) themselves; a last odd vertex is repeated | zero, `AAAA` |
| -5 | circle | box of the circle | long start, long end angle (0, 3600), `0000 AAAA` |
| -7 | arc / sector | box of the **whole** circle | start and end in tenths of a degree, anticlockwise from the right (ARCX0: 3300, 300) |
| -8 | rounded rectangle | box | zero, `AAAA` |
| 199 | text, one word | box | 12 characters, see Text |
| 198 | text turned by 90 degrees | box | as 199 (TROT90) |
| 202 | group of pieces of one long word | box | long: number of 199 records that follow |
| 300 | screen file | (0,0)-(210,131.25) | `../testdata/SCRN`: long = records that follow |

- A line is 201 + one -201; a rectangle 201 + three (five points, the last repeated). A polygon closed by setting the last point
  on the first stores that point again (POLYCL).
- A point is a small cross as a path with 999. A regular N-gon is a group of the outline and such a cross (NGON3, NGON12).
- Deleted objects are not written (DELETED). Markers are not written (`../testdata/MARKER1`).
- Order of records = drawing order: `IN DEN HINTERGRUND` moves the records to the front of the file (FRONT against BACK).
- There is no ellipse: dragging a circle's handle leaves a -5 circle of another size (CRESIZE).
- `KREISBOGEN durch 3 Punkte` with numbers gave a full circle, -5 (`../testdata/ARC3`, and once more).
- Negative positions are stored as typed (NEG), and so are positions beyond the sheet (BIG).

## Word A and word B of paths, circles, arcs (on the 201 or -5/-7/-8 record; -201 records repeat them)
Word A is fill and colour:

| bits | what |
|---|---|
| 0 | outline drawn (0 after `No Line`, OVNOLINE: `1014`) |
| 1-3 | fill, as GEM VDI interiors: 0 none (`1011`), 1 black (`1013`), 2 white (`1015`, rectangle default), 4 pattern (`1009`+) |
| 4-9 | pattern number = 8 x column + row in the box of 40 patterns (PATTERNS). Kept when the fill is black, white or none; 1 by default |
| 12 | black; 0 = white lines and text (`LINIEN-TEXTFARBE`, LCOLOR: `0011`) |
| 13 | transparent (OVTRANSP: `3011`) |

Word B is the line:

| bits | what |
|---|---|
| 0-2 | 4 on a header, 6 on -201 records and on records inside a group |
| 3-5 | line type as GEM VDI: 1 solid (`004C`), 3 dotted (`005C`), 5 dashed (`006C`), 4 dash-dot (`0064`, fourth line icon, LSTYLE4). User-defined line not tried |
| 6 | set in all |
| 7-9 | width n: pen `Nr.n+1` (PEN2, PEN8). `Alternativ Breite in Pixeln` d sets n = (d-1)/2 (DOTS5: pen 3) |
| 12, 13 | arrow at the first, at the last point (ARROW1 `104C`, ARROW2 `204C`, ARROWS `304C`). The -201 record has the two swapped (ARROW1 `204E`) |
| 14 | radius rays of an arc (ARCRAYS `404C`, ARC `004C`) |

## Text (types 199, 198, 202)
One record **per word**; the next word on the line starts where the box of the one before ends. `+24`, 12 bytes: the characters, a
space, then `03` (sizes 10, 12) or `01` (sizes 6, 8), zeros. No `AAAA`. A word too long for one record is a 202 record followed by
199 records of up to 12 characters each (TLONG, TSYM). Several lines are just more records, 6 mm lower at size 10 (TLINES).

The stored box of size 10 and 12 is 3 mm per character (the space counts) by 6 mm; its top is 5.25 mm above the typed point. Sizes
6 and 8: 2.25 mm per character by 2.25 mm. Italic and outline boxes are wider (15 mm for `ABC `), outline also taller.

| | bit | seen |
|---|---|---|
| word B bits 6-11 | size 6, 8, 10, 12 | `0194`, `0214`, `0294`, `0314` (low bits `14` unexplained) |
| word B bit 13 | bold | TFETT `2294` |
| word B bit 14 | draft | TDRAFT `4294` |
| word B bit 15 | italic | TKURS `8294` |
| word A bit 0 | underlined | TUNDER `B005` |
| word A bit 1 | outline | TOUT `B006` |
| word A bit 4 | turned (with type 198) | TROT90 `B014` |

Word A of plain text is `B004`; of a 202 record `3004`, of the pieces after it `F004` with word B `0296`.

**Placement**: the text tool converts the clicked screen dot with the normal view's scale (0.375 mm per dot); text typed in the
overview is stored elsewhere than it showed (`../testdata/TXT10` against `TXTN`).

## Screen file (type 300)
`../testdata/SCRN` (A5): one record of type 300, then the records it holds, coordinates scaled to the A5 sheet.

## Open
Umlauts and other characters above 127; a user-defined line; colour of fills; a third and fourth turn of text; enlarging scales;
A1, A2; header 0x4C..0x57; dimensions (no number could be made); libraries (`.LIB`); the screen file's inside.

## The checksum in full

Before adding each of the six longs, the program clears the highest two bits of its running total: `total = (total & 0x3FFFFFFF) + number`. The last total is stored as a signed 32-bit number. That gives the right value for every file. In an empty drawing it's left over from an earlier one.
