# GFA Draft 2.0 files (from the drawings in ../testdata and ../testdata/fine; reader: tools/read_gfa20.py)

Big-endian 16-bit words in records of three (6 bytes). A file is padded to a multiple of 512 bytes (512 for most, 3072 for a drawing of 445 records). Drawings have no extension, symbols end in `.SYM`.

## Drawing: header record, offset 0

| Offset | Word | Meaning |
|---|---|---|
| 0 | `0000` | always 0 |
| 2 | N | words in use, header included (records = N/3) |
| 4 | M | high-water mark: equals N, or is larger when something was removed or not confirmed since the picture was last emptied |

Records follow from offset 6. Bytes beyond N words are stale: do not read them. Between N and M lie removed records (`fine/WERASE`: N=9, M=15, the erased line is still there) or a preview that was never placed (`ROUNDED`: N=45, M=51). A dimension figure that has not been placed by a click also stays beyond N.

## Every record: code, x, y

**x, y: signed** 16-bit, **48 units per mm**, zero at the bottom left of the start view, y upward. Range -682 to +682 mm. Negative values come from Image > Déplacer (`fine/INEG`: -10 mm is `fe20`). The sheet is 660 mm wide for Image > Rotation 90: (x, y) becomes (660 - y, x) (`fine/IROT90`, one sample).

**The code says what the record is:**

| Code | Record |
|---|---|
| odd (bit 0 set) | move or draw |
| `0004` | group opens (symbol) |
| `0000` | group closes |
| any other even code | one character of text |

(Bit 15 does not mean "text": small text has it clear.)

## Move and draw (odd codes)

| Bits | Meaning |
|---|---|
| 0 | 1 |
| 1 | 0 move, 1 draw from the previous point |
| 2-3 | line type: 0 solid, 1 dashes, 2 spaced dashes, 3 dash-dot (low digit 1/3, 5/7, 9/B, D/F) |
| 4-7 | width in steps of 0.3 mm: 1 = 0.3, 2 = 0.6, 3 = 0.9, 5 = 1.5, F = 4.5; 0 = hairline used for dimension lines and hatching |
| 8-11 | 0 in everything drawn here. 1 in many segments of the disk's own TRACE, ELECTRON and ARCHITEC symbols; meaning unknown |
| 12-15 | line property (Lignes > Sélectionner ligne): 0 *sans*, 1 *électr.*, 2 *autres* (`fine/LPROPE`, `LPROPA`) |

A drawing emptied with Image > Effacer image holds one record `0001 0000 0000` (`fine/EMPTY`); circles, ellipses, segments and loaded symbols are appended after it, and it stays. A first line replaces it. A left click followed by the right button leaves a lone move (`fine/LONEMOVE`).

## Text

One record per character at its lower left corner. Spaces are not stored (`fine/TXTSPC`); a dimension figure does hold its leading spaces (`8040`).

| Bits | Meaning |
|---|---|
| 0-8 | twice the character code (bit 0 therefore 0). Codes 224-237 (Control-A to Control-N) set bit 8 |
| 9 | second character set (`fine/TXT2ND`) |
| 10-11 | turn: 0 = 0°, 3 = 90°, 2 = 180°, 1 = 270° |
| 12 | mirrored (`fine/TXTMIR`) |
| 13-15 | size: 1 = 1/2, 2 = 1/3, 3 = 1/4, 4 = 1, 5 = 2, 6 = 3, 7 = 4 |

So plain text is `80xx`. The characters advance 3 mm × size (0.75, 1, 1.5, 3, 6, 9, 12 mm), in the direction of the turn; mirrored text advances to the left. No string record exists: a line of text is recognised only by equal y (or x) and the advance. Text does not wrap: at the right edge of the view every further character gets the same x (`fine/TXTLONG`, x = 151).

## Shapes

Circles, ellipses, arcs and rounded corners are chains of short straight records (36 draws for a circle or ellipse, 18 for a half circle). No record marks them as objects. A three-point arc gives identical files whichever end is clicked first (`fine/ARCFWD`, `ARCREV`). Circle segments run clockwise. A dimension is a hairline, the end marks (arrow heads of 0.3 mm segments, strokes, or nothing) and the figure as text. Hatching is hairline move/draw pairs after the outline; with two directions there are two sets.

## What window operations leave in the file

The operation rewrites the part: the old draws are gone, the **old move records stay** as lone moves (`fine/WBASE` against `WMOVE`: move (30,30) and move (50,45) remain in front of the new copy), old text is removed, and the new records are appended. Copier appends a copy and leaves the original. Effacer contenu just lowers N.

Turned text keeps only quarter turns (a 30° turn leaves it upright at its new place). Mirroring about the vertical sets bit 12; about the horizontal, bit 12 and turn 180. Zoom contenu changes the size bits as well as the coordinates.

## Symbols

In a drawing, a loaded symbol is a group: `0004` + 4 characters, its records in drawing coordinates, `0000` + 4 characters. The 8 characters are the start of the file name (`SFIG` `.SYM`, `SNES` `T.SY`). Groups nest (`fine/SNEST.SYM`). The library files on the disk have 8 zero bytes there.

A `.SYM` file has **no header**: it starts with the `0004` record and ends with its `0000`. Coordinates are relative to the lower left corner of the window that was saved; when loaded, that point goes to the pointer's position.

## Not in the file

Scale (Image > Echelle) and the unit (mm or inch) are not stored: `fine/SCALE10` and `INCHRECT` have the same records as `RECTB`. Nor is the layer's pen colour (`fine/PLANCOL` against `NLINE`). Each layer is a drawing file of its own.

## Against the later GFA Draft Plus (1.5E, `programs/gfa-draft-plus-15e/new/notes/format.md`)

Same: 6-byte records, the header of counts, move/draw codes, width digit, 48 units/mm, `0004`/`0000` groups, one record per character with twice the code. Different here: zero is 0 (1.5E: `8440` = 33856); header starts `0000` (1.5E: `0040`); circles are not in a `0004` group and have no `0038` centre mark; drawings are saved without an extension (1.5E: `.000`).
