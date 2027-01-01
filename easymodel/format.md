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

## Additions (pairs in ../testdata/fine/; where they differ from the above, these are right)

**Face, 92 bytes.** Three vertices at +0, +24, +48: float32 x, y, z, u, v; +20 byte **point selected** (0/1); +21..23 leftover memory (ignore). Then +72 colour, **+76 int32 = number of the object the face belongs to, from 0** (OBJ3: 0, 1, 2; all 0 after Collect in OBJ1; renumbered after Delete in OBJDEL), +80 face selected, +81 smooth, +82..83 padding, +84 texture, +88 reflection.
Selecting points (PTSEL) flags only those vertices, and sets +80 on every face that has one.

**Object, 84 bytes.** +0 first face, +4 last face, **+8 int32 selected** (BOX 0, BOXSEL/PTSEL/FACESEL 1), +12 min, +24 max, +36 centre (3 x float32 each), +48 12 zero bytes, +60 String[23]. The string is the colour chosen **when the object was made** (BLUEBOX: `COL:R:0 G:0 B:255`). Mirror updates min/max but not the centre (MIRRBOX: centre still x 360, faces at 500-580).

**Texture u,v** (pixels). Flat: u = x - 320, v = y - 300 on our box (from the selection's top left; z ignored). Resize Larger 10 %: u, v x 0.9. Move Right: u - 10; Move Down: v - 10. Wrap around Width && height: u runs round the sides (0..257), top and bottom get u 0..80 with v over the depth (0..40). Width: u runs round every face, top and bottom included. Height: v runs round (0..217). Applying a second material over all faces drops the first from the texture list.

**.obq** = int32 F + F x face. No texture list and no object record. Faces keep +84 = 1 (TEXOBJ) but importing gives a scene with no textures and +84 = 0 (OBQIMP). TWOOBJ keeps +76 = 0 and 1.

**easymodel.cfg** (1 + n + 36 bytes; 40 with path `C:\`). Byte n, n bytes of default search path; then, counting from 1+n: +0 int16 Grid; +2 float32 Degrees; +6 selection colour R,G,B (3 bytes); +9 background R,G,B; +12 float32 survey Y-rotation; +16 X-rotation; +20 Z-rotation; +24 survey Scale; +28 float64, 1.0 in every file, also when "Scale 1 :" showed 2.00 at Save settings. The toolbox "Resize" value is not stored (25 gave the same bytes).

**Not stored in .emd:** Shadow (choosing None changed nothing in the file). Settings "Scale 1 :" 2.00 + Ok left the scene's coordinates unchanged.

**Exports, from the one triangle TRI and box.3ds** (min/max over the scene; .emd y points down):
- VRML: X = x - minx, Y = -(y - miny), Z = z.
- 3DS: X = x - minx, Y = z, Z = maxz - (y - miny) (fits box and triangle; only these two checked).
- DXF: X = x - minx, Y = z, Z = y - miny (not negated, so with Z up the drawing is upside down). Each 3DFACE lists the face's corners in reverse order, 3, 2, 1, with corner 1 repeated as the fourth (checked on TRI.dxf and the two front faces of box.dxf).

**Open:** the float64 in the .cfg; .mdd and .obq beyond the above.

## Found while writing files

- The front view cuts z down to whole units. When two faces are equally near, the first one in the file wins.
