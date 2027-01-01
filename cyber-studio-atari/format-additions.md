# .3D2, Stereo CAD-3D 2.02

Big-endian. Read from our own files; checked with `tools/read3d2.py` on all of `testdata/` and `testdata/fine/` (no bytes left over). The
points and faces of the drawings in `fine/` match the program's object lists (current group only) to 0.01.

| Offset | Size | What | How sure |
|---|---|---|---|
| 0 | 2 | `3D 02` | sure (1.0 files start `3D 3D`) |
| 2 | 2 | number of objects | sure (1 to 15 seen) |
| 4 | 6 | u16 x 3: lights A, B, C on (1) or off | sure (`fine/light-b-on`, `light-c-on`) |
| 10 | 6 | u16 x 3: strength 0-7 of A, B, C (7, 4, 3 at start) | sure (`light-a-strength1`) |
| 16 | 2 | ambient strength 0-7 (0 at start) | sure (`light-ambient5`) |
| 18 | 6 | s16 x 3: height of A, B, C, -50..50 (50, -50, 0) | sure for A (FRONT box) |
| 24 | 6 | s16 x 3: depth of A, B, C (0, 50, -50); down in the TOP box = negative | sure for A (`light-a-moved-top`) |
| 30 | 6 | s16 x 3: left-right of A, B, C (50, -50, 0) | sure for A |
| 36 | 2 | 0 in all | unexplained |
| 38 | 32 | 16 ST colour words 0RGB; a face's shade byte counts from 1 into this table. 7 shades: 7 of colour #2, 7 of colour #1 (dark to light), white, black; shade byte 1 = first word, 15 = white | sure |
| 70 | 30 | u16 x 15: for each palette entry, the 1-based first entry of its colour set (1.., 8.., 15) | fits 7 and 14 shades |
| 100 | 2 | 0 = 7 shades, 2 = Customized (1 probably 14 shades). Mono files mostly have 2: the Colors menu shows Customized ticked in grey | 0 and 2 seen |
| 102 | 154 | `000F`, then zeros | unexplained |
| 256 | | objects, one after another | sure |

Not in the file: the scale from Establish scale (`fine/cube-scale-2ft` is byte for byte the scene before it), and which
group an object is in (no field found; Save group writes only the current group's objects).

Object: name 9 bytes (8 characters + NUL; bytes after the NUL are leftovers, so two files with the same content can differ there);
u16 point count; points, 3 x s16 (x, y, z) in hundredths of a unit; u16 face count; faces, 8 bytes each: u16 a, b, c (point
numbers from 0), u8 edge bits (which sides are drawn as edges; 6 and 3 on a cube's two triangles), u8 shade (the name dialog's
rows: the fourth from the top gave 12, the twelfth gave 4, so lighter = higher).

Templates: `.XTR` (Extrude) is u16 point count, u16 segments, then s16 x, y per point; `.SPN` (Spin) is u16 count, u16 segments,
u16 1 (meaning not known), then the points. x, y are tenths of a unit from the screen's centre (on a spin: from the axis), y
downwards, so z = -y/10. Loading one and saving it again gave the same bytes. The Extrude loader refused a point with y = 160
(`Invalid template file!`); within -150..150 all loaded.

Object list (File > Object list > Disk, current group only): text, `Object name:`, then `Point#  X Y Z` with three decimals, then faces.

Animation (film button > Sequential Image): `testdata/ANIM` (1 frame, 254 bytes) and `testdata/fine/anim-3frames` (3
frames, 688 bytes: 38 bytes of header, then about 217 per frame). Starts `00 02 00 00`, then colour words. Not worked out.

`config.cnf` (File > Save config): 20 bytes, `00 03 00 03` then zeros. Not worked out.

Super view picture: DEGAS `.PI3` (mono), 32034 bytes.
