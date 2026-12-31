# First CADD 1.0 files

Reader: `python3 -I tools/read_fcadd.py FILE...` (.DWG and .CMP, ST or PC form). `python3 -I tools/check_fine.py ../testdata/fine` compares it with the Save ASCII files and with the typed numbers (64 drawings, no differences, 31 Dec 2026). The record layout is Generic CADD's (`programs/generic-cadd/new/notes/format.md`), without its file header.

## .DWG and .CMP
A bare stream of 10-byte records, ending `ff ff` + 8 zeros. No header, version, limits, layer table or view. A .CMP holds one component definition (types 30, members, 31) and the end record.

**Entity header:** `00 00 TT LL MM CC LT xx nn nn`: type, layer, component number (below), colour, line type, a per-type byte, number of records that follow (16-bit).
- Seen by one-difference pairs (LINE against LINELAY, LINECOL, LINETYPE): byte 3 = 05 for layer 5, byte 5 = 02 for colour 2, byte 6 = 02 for line type 2. Nothing else changes.
- Byte 7 (`T#` in the ASCII file): 6 for the hexagon (number of sides); the character code for font entities; 0 otherwise.

**Point record:** `ii ii X X X X Y Y Y Y`, 16-bit index from 1, then two 4-byte floats, inches, origin bottom left.

| Type | Entity | Records |
|---|---|---|
| 1 | point (PO) | 1 point |
| 2 | line (SL) | 2 points |
| 3 | rectangle (RE) | 4 corners |
| 4 | regular polygon (RP) | centre, one vertex; sides in byte 7 |
| 10 | circle (C2, C3) | centre, point on circle |
| 11 | arc (A3, A4) | 3 points on the arc: start, middle, end |
| 12 | ellipse (EL) | major axis ends, minor axis ends (4) |
| 13 | curve (CU) | the points passed through |
| 20, 21 | font character definition start, end | 20 holds the name `MAIN`+character; then lines and arcs in unit coordinates |
| 22 | one placed character | insertion, scale (= text size), rotation + 0, name (`MAIN`+character), a second name record |
| 30, 31 | component definition start, end | 30 holds the name; members are relative to the reference point and have byte 4 = 1 |
| 32 | component placement | insertion, x/y scale, rotation in degrees + 0, name, second name record |

A text string is not stored as a string: each letter is its own type 22 entity, after a type 20 definition for each different letter used (so 9 letters give a 1780-byte file). Name records are padded with whatever was in memory: read up to the first zero.

## Layout of a file (seen in `../testdata/fine`)
- **Name fields are 20 bytes**: records 2-3 of types 20 and 30, records 4-5 of types 22 and 32. The name ends at the first zero; the rest is leftover memory (old points, spaces). This is the "second name record".
- **Component number (byte 4).** 0 for ordinary entities, and otherwise which component of the drawing it is, counting from 1. The definition's records, its members and each placement of it carry that number. One that's used inside another is defined first and has the lower number: 1, 2 and 3 in NEST3. (We took it for how deep a component is nested before. Our own drawings with more than one all have them nested, so they can't tell the two apart; it was seen while testing written files.) The program goes by the names. A top-level placement has it too, so byte 4 = 0 does not mark "top level": count the 30/31 pairs instead.
- **Definitions first.** The `.DWG` writes all component and character definitions before the entities (ALLKINDS, TXLINES), whatever order they were made in.
- **Only what is used is saved.** A component that is defined but not placed, or whose only placement was erased, and the definition of an erased character are not in the `.DWG` (CPUNUSED, CPERASE, TXERASE). The `.TXT` still has them. Erased, moved-away and broken-off objects leave nothing behind (ERASE1, WERASE, BREAK).
- **A space is stored** as a character like any other (type 22, byte 7 = 32), after its own empty definition (TXSPACE).
- **Not stored:** limits (LIMITS = LINE), which layers are displayed (LAYHID = LAYERS2), units (MMLINE is in inches).
- A change with `LG` on a placement changes only the placement's header (CPLG); members keep their own colour, type and layer.

## Numbers
- **Atari ST:** big-endian. Floats are Motorola FFP: 3 bytes mantissa (0.5 <= m < 1), 1 byte sign bit + exponent excess 64. 10.0 = `a0 00 00 44`.
- **PC form** (written by `CONVDWG.TTP`): the same records with little-endian words and IEEE single floats. Checked on five files (`../testdata/TEXTPC, COMPPC, PADPC, ELLIPSPC` and `../try/SHAPESPC`): entity types and coordinates are identical; the end record is missing (file 10 bytes shorter), so a reader must accept end of file; names of glyphs and components get a length byte in front (`03 'PAD'`, `05 'MAINP'`) where the ST form is zero-terminated; unused bytes are junk. PC to ST drops the length byte again but does not add the end record; First CADD loads such a file. Generic CADD's notes also give layer names a length byte. This matches Generic CADD's record form (10 bytes, types 2, 3, 10), and its Level 3 `.DWG` is also a bare record stream; not opened in Generic CADD.

## .TXT (SA, Save ASCII)
Text with LF line ends (no CR). After the LF of a tag line (`SL`, `C#`, `T#`, `LK`, `LT`, `LI` ...) and of a name line there is one NUL byte. A point is two 12-character columns (6 decimals), which touch when a number is wide (BIG: `1000.50044012345.005273`). `SZ`, `"`, `0.0`, then attribute changes (`SL` layer, `C#` component member, `T#` byte 7, `LK` colour, `LT` line type) and entities (`PO LI RE RP C2 A3 EP CV TD TE TP CD CE CP`) with one `x y` line per point, printed with 6 decimals. The program's decimal printing drifts (10 prints as 10.000005) though the binary value is exact. `EP` writes only three of the ellipse's four points. `CV` ends with `PU`. No command to read this file back was found.

## Open
Dimensions don't exist in this program; text rotation is the third pair of a type 22 (degrees, `TEXTROT`), colour its byte 5.

A `.FNT` is the same record stream: for each character type 20 (name = font+character), its lines and arcs, type 21.
