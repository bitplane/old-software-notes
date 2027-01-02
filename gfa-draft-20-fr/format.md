# GFA Draft 2.0 files (from the drawings in ../testdata; reader: tools/read_gfa20.py)

Big-endian 16-bit words in records of three (6 bytes), file padded to 512 bytes (only files of 512 bytes seen). Drawings have no extension.

**Header record:** `0000, N, M`. N = words in use, header included (records = N/3). M equals N in a new drawing; in ROUNDED, where lines were shortened, N = 45 and M = 51, so M is probably a high-water mark (guess). Bytes beyond N words are stale.

**Point records:** `code, x, y`. x, y signed, **48 units per mm, zero at the bottom left of the start view**.
Low nibble of code: move 1 / draw 3 (solid), 5/7 type 2, 9/B type 3, D/F type 4. Bits 4-7: width in steps of 0.3 mm (0011 = 0.3 mm, 0051 = 1.5 mm, 0001/0003 = width 0, used for dimension lines and hatching).

**Text:** one record per character: `8000 + 2*char, x, y` (0x8082 = "A"); spaces are stored too only in some cases (DIM holds one before "60"; the spaces of TEXT are not stored). Characters 3 mm apart at the default size; the top three bits are the size, see format-additions.md.

**Shapes:** circles, ellipses, arcs, rounded corners are chains of short straight records (circle and ellipse: 36 draws). CIRCLE, ELLIPSE and the segments start with `0001 0000 0000`. Dimension: width-0 line, two arrow heads of 0.3 mm segments, then the figure as text records. Hatch: width-0 move/draw pairs after the outline. No record marks these as objects.

**Symbols (.SYM):** no header. `0004` + 4 name characters, point records relative to the window's lower left corner (the triangle's left corner is at (5,5) mm, the window began 5 mm left and below it), `0000` + 4 more name characters; TRISYM gives "TRIS" + "YM.0". A loaded symbol is stored in the drawing as the same group.

## Against the later GFA Draft Plus (1.5E, `programs/gfa-draft-plus-15e/new/notes/format.md`)
Same: 6-byte records, the header of counts, move/draw codes, width digit, 48 units/mm, `0004`/`0000` groups, one record per character with twice the code.
Different here: zero is 0 (1.5E: 0x8440 = 33856); header starts `0000` (1.5E: `0040`); circles are not in a `0004` group and have no `0038` centre mark; drawings saved without an extension (1.5E: `.000`); text word is `0x80xx` at the default size.

A left click in line mode followed by the right button leaves a lone move record with no draw (see TRIMIR).

Added by the second round: TEXTRZ (rotation 90, size 2) stores "ABC" as ac82, ac84, ac86 at (30,40), (30,46), (30,52): the high byte carries size and turn (80 = plain), the advance is 6 mm upward. Single sample: the bits are not split apart.
