# Easymodel .emd (worked out from our own drawings; reader `tools/emd.py`)

Little-endian. All 19+ test scenes parse with 0 bytes left.

| Part | Layout |
|---|---|
| int32 M | number of textures + 1 (1 = none; also in an empty scene) |
| (M-1) x 255 bytes | Pascal string[254]: texture path, e.g. `C:\em\wood16t[1].jpg` (the image is not embedded) |
| int32 F | faces |
| F x 92 bytes | face |
| int32 O | objects |
| O x 84 bytes | object |

**Face:** three vertices of 24 bytes: float32 x, y, z, u, v, then 4 bytes that look like leftover memory. Then +72 int32 colour (Windows TColor: R, G, B, 0); +76 int32, 0 in all seen; +80 byte selected; +81 byte smooth (1 by default, 0 after Unsmooth); +82 2 bytes 0; +84 int32 texture number (0 none, 1 first); +88 int32 reflection (Options > Reflection selected faces: 0 Max, the value of new faces; 1 Normal; 2 Min; 3 None). u,v are in pixels (0..50 or 0..60 on a box).

**Object:** int32 first face, int32 last face (inclusive), int32 (0 or 1; unknown), float32 x3 minimum, x3 maximum, x3 centre, 12 bytes 0, then 24 bytes Pascal string `COL:R:255 G:0 B:0` (stayed so after recolouring the faces blue; one object imported from 3DS had it empty). Bytes after the string's length can hold leftovers.

**Coordinates:** x right, y down (screen sense), z depth; view pixel + 220. A shape drawn in the Front view starts at z 370 and extends to smaller z.

**Exports:** DXF is 3DFACE entities only (with colour code 62), its Y is depth and Z height; VRML is IndexedFaceSet per object, y negated; coordinates are shifted relative to the scene. Both DXF and VRML come back as one object; 3DS keeps two.

Open: the unused vertex bytes, +76, the third int of an object, `easymodel.cfg` (40 bytes, begins string `c:\`), `.obq`.

# Object file .obq
int32 F; F x 92-byte face, as in .emd (1108 bytes for our box; nothing left over). No texture list or object record seen.

# Modeller file .mdd
int32 P; P x (int32 x, y, z) points in the modeller's pane coordinates; int32 F; F x (int32 a, b, c) zero-based point numbers. Checked on our 9-point, 8-face grid (212 bytes, nothing left over).
