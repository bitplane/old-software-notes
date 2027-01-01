# Drawing file, ProDOS $C5 / aux $C000 (all little-endian)

Reader: `tools/arch.py FILE...` (kind taken from the `#C5C000` ending of the name). `tools/verify.py ../testdata/fine`
compares it with the typed numbers (142 checks, none differ; 77 drawings end exactly on a record). `tools/dyoh.py`
prints the opcodes of the stored picture. `tools/shr.py` converts a Save Paint Files screen.

Layout: header $00-$CB, one QuickDraw II picture at $CC (length at $C8), then 196-byte records to the end.

## Header
| at | what | how sure |
|---|---|---|
| $00 | word: 1 = metric, 0 = feet-inches | sure (METRIC, DIM.CM) |
| $02 | byte: 1 = grid shown | sure (GRID) |
| $04 | word: grid choice (6 = 1', 8 = 2' at 1/4") | seen |
| $08 | word: scale: 2 = 1/8", 3 = 1/4", 5 = 1" = 1'; metric 8 = 1:50, 11 = 1:1 | those values sure, the series assumed |
| $0A | SANE extended (10 bytes): real units per inch: 4 (ft) at 1/4", 8 at 1/8", 1 at 1"; cm at metric: 127 = 1:50, 2.54 = 1:1 | sure |
| $14 | SANE extended: grid spacing in ft or cm (1, 2; 25 cm at 1:50) | sure (GRID, GRID2) |
| $1E | 16 colours, words $0RGB | sure (TWO.SWAP) |
| $4A, $4C | words: page height and width in pixels (378, 320; 396 seen after an Ok in Scale...) | likely |
| $A8, $AA | words: pages wide, pages high | sure (PAGES 3 x 2, FAR 8 x 8) |
| $BC.. | memory pointers, differ between sessions | ignore |
| $C8 | u32: length of the picture | sure |
| $CC | picture: size word 0, frame (0,0,350,320), `11 82` (version), QuickDraw II opcodes | sure |

The sister programs have a longer header (picture at $10C): Interiors aux $C004, Landscape $C006.

## Records (196 bytes), front-most first
| at | what | how sure |
|---|---|---|
| +0, +4 | memory pointers (next, previous) | likely |
| +8 | word: 1 line, 2 wall, 3 rectangle, 4 rounded rectangle, 5 oval, 6 arc, 7 polygon, 8 free-hand, 9 stud run, 10 dimension, 11 text | sure |
| +10 | data handle | likely |
| +18 | v1, h1, v2, h2: signed words, drawing pixels (negative: ROTR.EDGE; 2757: FAR). Filled shapes include the pen | sure |
| +26 | 32 bytes: fill pattern, 8 x 8, 4 bits a pixel (`77..` = palette colour 7). Text colour is here | sure |
| +58 | 32 bytes: pen pattern (a recoloured line has the colour in both) | sure |
| +94, +96 | pen width, height = the number of the line width chosen (1, 3, 4, 5 seen) | sure |
| +98 | group number, 0 = none (a ready-made piece is a group) | sure |
| +100 | in the first record of a group: records in it | likely |
| +102, +104 | arc: start angle and sweep, QuickDraw degrees (+/-90) | sure (ARC.*) |
| +106 | 1 = fill painted; 0 after Trn | sure |
| +108 | 1 = locked | sure |
| +141 | text: font ($FFFE Shaston, $14 Times), +143 style (1 bold, 2 italic, 4 underline), +144 size, +145 length, +146 characters | sure |
| +141 | dimension: Pascal string, the label as shown (`8'1'' `, with two apostrophes for inches, or `253.1 cm`) | sure |
| +141 | stud run: word spacing in inches, +143 top inch, +145 side inch, +147 orientation (0-7, the start one is 1), +149 SANE extended length in ft | spacing sure, others read at their start values |

Polygons and free-hand shapes (7, 8) are followed by their QuickDraw polygon: size word, bounds (4 words), points (v,h).
Other bytes of a record hold leftovers of memory (in STUD, DIM and text records), not data.

A line of text longer than about 38 characters is stored as two records (TEXT.LONG); Return makes one record a line.
Deleting an object removes its record. Move To Top / Bottom reorders records. Swap and Blend change only the palette.

## Other files
- $C002 custom objects (Save To Disk) and $C003 clipboard: records only, no header (MYOBJS, ARCH.CLIPBOARD).
- $C005 pattern set: 48 patterns of 32 bytes (MYPATS).
- $C1 / $0000 Save Paint Files: 32,768-byte super hi-res screen (320 mode), named NAME.1.
- ProDOS stores a drawing whose second block is all zeros as a sparse file: pad to the EOF with zeros when extracting.

Not decoded: $3E-$49, $4E-$A7, $AC-$BB (same or pointer-like in all our files).
