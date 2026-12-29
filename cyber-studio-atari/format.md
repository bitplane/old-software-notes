# .3D2, Stereo CAD-3D 2.02

Big-endian. Read from our own files; checked with `tools/read3d2.py` on all of `testdata/` (no bytes left over) and, for JOIN, by
eye against the program's object list `JOIN.TXT`.

| Offset | Size | What | How sure |
|---|---|---|---|
| 0 | 2 | `3D 02` | sure (1.0 files start `3D 3D`) |
| 2 | 2 | number of objects | sure (1 and 2 seen) |
| 4 | 6 | u16 x 3: lights A, B, C on (1) or off | sure (pair BASE14/LIGHT) |
| 10 | 6 | u16 x 3: strength 0-7 of A, B, C (7, 4, 3 at start) | sure for A |
| 16 | 2 | probably the ambient strength (0 at start) | guess |
| 18 | 18 | s16 x 9: height of A, B, C; then depth (TOP box, down = negative) of A, B, C; then left-right of A, B, C; -50..50 | A's depth and left-right sure; the rest fits the dialog |
| 36 | 2 | 0 | unexplained |
| 38 | 32 | 16 ST colour words 0RGB; a face's shade byte counts from 1 into this table. 7 shades: 7 of colour #2, 7 of colour #1 (dark to light), white, black; shade byte 1 = first word, 15 = white | sure |
| 70 | 30 | u16 x 15: for each palette entry, the 1-based first entry of its colour set (1.., 8.., 15) | fits 7 and 14 shades |
| 100 | 2 | 0 = 7 shades, 2 = Customized (1 probably 14 shades) | 0 and 2 seen |
| 102 | 154 | `000F`, then zeros | unexplained |
| 256 | | objects, one after another | sure |

Object: name 9 bytes (8 characters + NUL; bytes after the NUL are leftovers, so two files with the same content can differ there);
u16 point count; points, 3 x s16 (x, y, z) in hundredths of a unit; u16 face count; faces, 8 bytes each: u16 a, b, c (point
numbers from 0), u8 edge bits (which sides are drawn as edges; 6 and 3 on a cube's two triangles), u8 shade (the name dialog's
rows: the fourth from the top gave 12, the twelfth gave 4, so lighter = higher).

Object list (File > Object list > Disk): text, `Object name:`, then `Point#  X Y Z` with three decimals, then faces.

Animation (film button > Sequential Image): `testdata/ANIM`, 254 bytes after one recorded frame. Starts `00 02 00 00`, then
colour words; ends `FF`. Not worked out.

Super view picture: DEGAS `.PI3` (mono), 32034 bytes.
