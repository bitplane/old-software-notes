# Draw4D-Pro 1.0 drawing (.4d), partial notes

Big-endian. Worked out from `testdata/box.4d`, `linebox.4d`, `extrude.4d`, `lathe.4d` (one space, no paths, lights,
textures, text or animation). Reader: `tools/read4d.py` (stops with an error on `texture.4d`: textures are not handled).

| Offset | Size | What |
|---|---|---|
| 0x000 | 4 | `APRO` |
| 0x004 | 4 | 0001 0001 in all files (meaning unknown) |
| 0x008 | 64 | 32 colour words, 12-bit Amiga RGB (starts 0444 0000 0100 0200) |
| 0x048 | 64 | a second, identical set of 32 |
| 0x088 | 72 | nine IEEE doubles (0.2, 0.8, 0.8, -0.9, 0.9, 0.9, 0.9, -0.9, 0.9 in box.4d): probably light directions; a guess |
| 0x0d0 | | settings, not decoded (contains the text `_NWSP` at 0x186) |
| 0x1c7 | 2 | number of polygons (1 box, 2 linebox, 6 extrude) |
| 0x1d1 | | first polygon record |

Polygon record:

| Rel. | Size | What |
|---|---|---|
| 0 | 2 | number of points (a line is a 2-point polygon) |
| 2 | 4 | zero |
| 6 | 4 | `c8 c8 c8 c8` (200,200,200,200) in all: perhaps colour or reflectivity, not tested |
| 10 | 5 | zero |
| 15 | 12 x n | points: signed 32-bit X, Y, Z in program units |

The next record's point count follows 4 bytes after the last point. Those bytes start `03` (`0300 0000`, `0300 0002`,
`0300 0003` seen); meaning unknown. After the last record there are 1 or 2 bytes (`0000` or `00`); trailing data of
lathe.4d was not examined.

Coordinates: Z is the vertical axis in the program's perspective view (red axis). The rectangle made with the default
settings has corners (+-5000, 0, +-5000). The line in linebox.4d is (0,0,0)-(8000,8000,8000).

## Other files
- `.4d.info`: an Amiga icon (416 bytes), written when Preferences > Save Icons is ticked.
- `.pic` (render screen > Save IFF): IFF ILBM; ffmpeg reads it.
- `.clip` (Save PDraw Clip): IFF-like, starts `DPPF` (Professional Draw).
- `extrude-24bit-empty.24` (Save 24 Bit): 80 bytes, `FORM` ILBM 736x482, 24 planes, `ANNO Written by Draw4D-Pro...`,
  and a `BODY` of length 0. The requester "Draw Display?" was answered NO; what YES does is open.

## More (explore agent 2; base, red, light, text, rotate, scale, clone in testdata)
- Header: u16 at **0x1c3 = number of lights**, u16 at 0x1c7 = number of other polygons. u16 at 0x1cd varies (1, 3, 9,
  11): meaning unknown. Records start at 0x1d1: **lights first**, then polygons.
- Polygon record, rel. 6: `Ref` (200), rel. 7, 8, 9: **Red, Grn, Blu** (base against red.4d changes exactly these,
  and 0x1cd). Rel. 10, 11 are probably Trn and Hrd (0; not tested). This replaces the "c8 c8 c8 c8" line above.
- A light is a polygon record followed by **38 more bytes**, before the usual 4-byte gap. Defaults:
  `00 29 75 68 00 00 00 00 | ff ff ff | ff ff ff | ff ff ff 00 | 3f800000 3f800000 3f800000 | 00000000 | 000186a0 | 02 00`
  Read by the reader: rel. 8 start colour, rel. 11 end colour (assumed from the dialog, all white), floats at rel. 18
  (start and end strength 1.0, assumed), u32 at rel. 32 = Range 100000. The rest is not decoded.
- Text is not stored as text: each letter outline and hole is an ordinary polygon.
- Rotation results are whole numbers, one short in places (4999 for 5000).
- 24-bit save: the header (`FORM` size 0, BMHD 320x200, 24 planes, `ANNO`, `BODY` size 0) is written first, 80 bytes.

## Paths (agent 3; one file, `anim.4d` = linebox.4d with the 2-point line made a path, Movement Status On)
The path comes before the polygon: a settings block 0x1d1-0x27b (171 bytes; 1.0 floats in it, Path Defaults values),
u16 point count at 0x27c, then the points (from 0x27e) (i32 x,y,z; no colour block), 4 bytes (`01000000`), then the polygons.
u16 0x1c7 does not count the path (1 here). Where the path count is kept is not known; the reader guesses.
## Animation (`anim.anim`)
Tools > Preview Animation with Save On writes an IFF ANIM file and an icon.

## Added by the writer's stage
- Polygon record rel. 2..5 (the "zero" above) is the **assigned path number** (u32): `anim.4d` against `follow.4d` has 0
  against 1 at the polygon; the path settings block also changes (bytes that look like memory addresses).
- Render settings (Fill Defaults) and the view are stored in the file (kept over a restart); offsets not decoded.
- Textures are referenced, not embedded (`texture.4d`, 1405 bytes).
- `walk.24`: ILBM, 24 planes, uncompressed, ffmpeg reads it.
