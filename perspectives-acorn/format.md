# The "3Dobject" file (RISC OS type &C0B, `name,c0b` under HostFS)

From the three samples and the BASIC listing. `tools/read3d.py` reads them; its vertex and edge counts equal the program's
Object info for all three (Chair 360/524, Computer 157/184, Lamp 144/204), and no edge points past the vertex list.
Little-endian. The demo cannot save, so no pair of files differing in one thing exists.

| Offset | Contents |
|---|---|
| 0 | `Maked` then zeros |
| 12 | `ObjEdit` |
| 48 | `untitled` (all three; the program shows the file's name instead) |
| 64 | word: offset of the vertex block (128) |
| 68 | word: offset of the edge block (6272) |
| 72, 80, 84 | 0x10000, 3, 3 in all three; meaning not known |
| 128 | word: vertex count; then 12 bytes each: three signed words a, b, c |
| 6272 | word: edge count; then one word each: first vertex in the low 16 bits, second in the high 16 (from 0) |

Every sample is 16384 bytes. The room between 128 and 6272 holds 512 vertices.

Screen axes: X = a, Z (height) = b, Y = -c (listing, line 4430). One unit in the Cursor Coordinates box is 51.2 stored units
(line 4430 with bb=16; the samples' extents match what the views show).
