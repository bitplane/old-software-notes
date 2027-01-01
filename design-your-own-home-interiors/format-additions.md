# Interiors drawing file, ProDOS $C5 / aux $C004 (little-endian)

Readers: `tools/interiors.py FILE` (header and objects, `-a` every record) and `tools/dyoh.py FILE` (the stored picture,
`-v` for pens and patterns). interiors.py reads all 105 drawings in `../testdata` to the last byte (31 Dec 2026).
Compare `../../../design-your-own-home-architecture/new/notes/format.md` (aux $C000) and the Landscape notes ($C006).

## Layout
header ($0-$10B), one QuickDraw II picture at $10C, then object records to the end of the file.

| offset | what | how sure |
|---|---|---|
| $00 | 4 bytes, `c4 ef 02 00`, `ba ee 02 00` or 0: a memory pointer, differs between sessions | seen |
| $08 | word: scale, 3 = 1/4" = 1' (the start value), 2 = 1/8" = 1' | sure (SCALE18) |
| $12, $1C | words $4001/$3FFE at 1/4", $4002/$3FFF at 1/8" | seen |
| $1E | 16 colours, words $0RGB: 0 black, 1 grey, 4 blue, 7 red, F white | sure |
| $4A | page 378 high, 320 wide | likely |
| $A8 | word: view saved in: 0 plan, 1 from the top edge, 2 from the bottom edge, 3 right, 4 left, 5 finishing tools (on the plan) | sure (V.*, F.*) |
| $AA | word: room height in inches | sure (ROOM.H8, .MAX, .MIN) |
| $AC | v1, h1, v2, h2 of the last side view drawn (0 if none): stays in the file after going back to the plan | likely |
| $108 | 4 bytes: length n of the picture; records start at $10C + n | sure (105 files) |
| $10C | QuickDraw II picture of the drawing: size word 0, frame (0,0,177,320), `11 82`, ClipRgn ... | sure |

## Records: 196 bytes each, front-most first
Types 7 (polygon) and 8 (freehand) are followed by their QuickDraw polygon: size word, bounds (4 words), points (v, h).
A ready-made piece is a run of records (2 to 11 shapes); the walls are one `line` record each, locked, after the pieces.

| at | what | how sure |
|---|---|---|
| +0, +4 | next and previous pointers (memory, differ between sessions) | likely |
| +8 | type: 1 line (and wall), 2 double line, 3 rectangle, 4 rounded rectangle, 5 oval, 6 arc, 7 polygon, 8 freehand, 11 text | sure (8 seen in FREE and a fireplace side view) |
| +10 | data handle ($E0xxxx) | likely |
| +18 | v1, h1, v2, h2: signed words, sheet pixels (can be negative: F.POLY5.ROTR) | sure |
| +26 | 32 bytes: fill pattern, 8 x 8, 4 bits a pixel. Text: its colour is here | sure |
| +58 | 32 bytes: pen pattern | sure (F.LINE.RED: 7 here and at +26) |
| +94, +96 | pen width and height: 1, 3, 5 for the first, third, fifth line width; walls 3 | sure |
| +98 | group word, 0 = none. A ready-made piece: item number + 1. A group made with Group: 2, 3, ... | sure |
| +100 | in the first record of a group: number of records in it | sure |
| +102, +104 | arc: start angle, sweep (QuickDraw degrees, -90 = the other way) | sure (F.ARC*) |
| +106 | 1 = fill painted; 0 after Trn | sure (F.RECT.TRN) |
| +108 | 1 = locked (walls, side-view backdrop, Edit > Lock) | sure |
| +116 | `80 01 40` at 1/4" | seen |
| +133 | word: item number of a ready-made piece; $FFFF in a group of one's own | sure |
| +135 | word: height above the floor in inches | sure (CHAIR.UP12: 12; picture 54, mirror 60, hanging lamp 65, window 42, curtain 32, table lamp 18) |
| +141 | text: font family ($FFFE Shaston, $14 Times, $15 Helvetica), +143 style (1 bold, 2 italic, 4 underline, 8 outline, 16 shadow), +144 size | sure |
| +146 | text: at +145 the length, then the characters. Long text is cut at the sheet's edge into several records (F.TEXT.LONG); each line is a record | sure |

## Sheet, rooms, items
- At 1/4" a foot is about 9.8 sheet pixels across and 7.75 down. The default 15 x 12 ft room: walls h 86..233,
  v 42..135; 15'6" wide: h 84..236; 13 ft deep: v 38..139. Room width and depth are not stored as numbers.
- Changing to 1/8" leaves every record as it was; only $08/$12/$1C change (SCALE18 = CHAIR but for those). With
  Rescale Objects the coordinates are halved.
- Item numbers by letter key: A 234, B 66, C 330, D 354, E 306, F 246, G 312, H 18, I 366, J 216, K 162, L 252, M 378,
  N 198, O 258, P 390, Q 462, R 270, S 276, T 144, U 90, V 108, W 438, X 342, Y 0, Z 42 (KEYS.*).
- Item + 1 is the piece drawn at 45 degrees (the armchair, 235). Saving in a side view adds, after the plan records and
  a second copy of the walls, one group per piece seen from that side: item + 2 from the bottom edge, + 3 from the
  left, + 4 from the top, + 5 from the right (chair 236..239, window 440..443), then the sky and floor rectangles.
- Saving with the finishing tools on writes the plan records followed by the records of the finished view (F.TABLE has
  every piece and wall twice). After Group the second set carries the group (F.GROUP: one group of 6).
- Rotate and Flip rewrite the shapes' boxes; no angle or mirror flag is stored.
- Seen several times, cause not found: after some redraws (Move To Top in OVER.TOP) every unlocked piece is stored
  10 pixels up and 24 left of where it showed, and comes back there on opening.

## The other files the program writes
| type | what |
|---|---|
| $C5/$C002 | custom objects (Objects > Save To Disk): the records alone, no header (CUSTOM.TWO: 2 x 196 bytes) |
| $C5/$C003 | INT.CLIPBOARD, written on the data disk by Cut and Copy; not looked into |
| $C5/$C005 | pattern set (Options > Patterns > Save): 1536 bytes, 48 patterns of 32 bytes. PATS.EDIT differs from the disk's INTERIORS.PATS in the two bytes of the two pixels changed |
| $C1/$0000 | Save Paint File: a 32768-byte super hi-res screen |

`INTERIORS.OBJS` on the program disk ($C001, 82227 bytes) holds the ready-made pieces; not read.
