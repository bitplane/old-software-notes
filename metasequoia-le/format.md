# .mqo as written by Metasequoia LE 2.1a ("Format Text Ver 1.0")

ASCII text, CRLF, tab indented, blocks in braces. Reader: `tools/mqo.py`. From our files in `../testdata/`.
Order: header lines `Metasequoia Document`, `Format Text Ver 1.0`; `Scene {}`; `Material n {}` (only if any); `Object "name" {}`
(one per object); `Blob name n {}` (only if any); `Eof`.

Scene: `pos` x y z, `lookat` x y z, `head`, `pich` (radians), `ortho` 0/1, `zoom2`, `amb` r g b.
Material line: `"mat1" col(r g b a) dif() amb() emi() spc() power()` and `tex("check.bmp")` if set (name as typed, no path).

Object keys:

| key | meaning (seen by changing one thing) |
|---|---|
| visible | 15 shown, 0 hidden |
| locking | 0 / 1 |
| shading | 1 smoothing on, 0 off |
| facet | smoothing angle, degrees (59.5 default) |
| color, color_type | object's line colour r g b; type 0 default, 1 set by the user |
| patch, segment | 1 Spline Type1, 2 Spline Type2; segment 4 default, 8 seen. Absent = flat |
| mirror, mirror_axis, mirror_dis | 1 Separated, 2 Joined; axis is a bit mask, 1 X, 2 Y, 4 Z (7 = all); `mirror_dis 25.000` = Restrict distance. Absent = none |
| lathe, lathe_axis, lathe_seg | `lathe 3`; axis 0 X, 1 Y, 2 Z; segments (12 default, 24 seen) |
| vertex n {} | `x y z` per line, Y up; default box is -100..100 |
| face n {} | `count V(i ...) M(material) UV(u v ...)`; M absent without material, UV absent on lines/drawn faces; `2 V(0 1)` is a line |

Blob block: one `SHAPE { pos, scale, angle (3 each), power }` per element; SHAPE is sphere, cylinder, box, torus, cone, pyramid,
tube, roundcube or roundcylinder; torus and tube also have `weight 0.250`.
Not seen: vertex colour, weights, lattice.
The mirror, patch and lathe geometry is not stored: a reader must generate it or show the control mesh.

## From the fine set (`../testdata/fine/`, 94 drawings; all read by `tools/mqo.py`)
- Front faces are clockwise seen from their front. Create side Front on a square typed anticlockwise gives `V(3 2 1 0)`,
  Back `V(0 1 2 3)`, Both = two faces. A line is `2 V(0 1)`; a polyline is a chain of them; closing it repeats the point.
- An object with nothing in it has `vertex 0 {}` and `face 0 {}`. A deleted object is gone; the others keep their names.
- Coordinates have 4 decimals; typed fields stop at 10000.
- Material: `tex("f")`, `aplane("f")` (alpha map), `bump("f")`.
- Names are bytes in the Windows ANSI code page of the machine that saved (cp932 on Japanese systems; `é` = E9 under a
  Western one). The file doesn't say which. `mqo.py` assumes cp932, so it reads fine/name-accent as `騁ude`.
- Scene: Set View Head 45, Pich 15 degrees = `head 0.7854`, `pich 0.2618`; Zoom 1 = `zoom2 10` (default 5). Bank and the
  F2 top view are not stored.

## Exports compared with the .mqo (fine set)
| file | vertex order of axes | notes |
|---|---|---|
| .dxf | (-x, y, z) | ASCII, ENTITIES only, `3DFACE` on `layer1`; no lines (73 bytes when nothing has a face) |
| .suf | `z x y nx ny nz u v` per vertex of a `prim uvshade` | text; coordinates rounded to whole numbers; materials in `.atr` (`colormap`) |
| .rds | `Posn z,x,y` / 10 | Ray Dream 3DC text; keeps line vertices |
| .x | (x, y, -z) / 100 | DirectX text 0302, `Mesh {}` |
| .pov | (x, y, -z) | POV-Ray text, `smooth_triangle` |
| .cob | not decoded | trueSpace binary V00.01; with a texture holds `C:\mq\Texture\NAME` (the program's folder) |
| .sce | not decoded | binary, `FORM` chunks (`VERT`, `SFCE`, `VTEX`) |
Hidden objects are exported; mirror, lathe and patch are exported as the generated mesh.

## What the program makes of patches, lathes and mirrors

Worked out from the DXF export of cages with one corner moved, and the same as the program to its three decimals.

- The order is lathe, joined mirror, patch, separate mirror.
- **Lathe:** only 2-cornered faces turn. The rings start on an axis and not where the line is: on Y for X, and on X for
  Y and Z. The quads have no material, and are exported looking both ways.
- **Joined mirror:** every open edge off the mirror plane gets a quad to its copy, if both its ends are within
  `mirror_dis` of the plane. Without `mirror_dis` there's no limit. X is done first, then Y, then Z.
- **Patch:** each 4-cornered face is a uniform bicubic B-spline patch, `segment` by `segment`. Triangles don't show and
  aren't exported. The 16 control points are the face's corners and those of the faces around it.
  - Over an open edge the missing point is P for type 1, and 2P - (the one inside) for type 2. Beyond a corner with one
    face it's P, or 3P - E1 - E2.
  - Where three faces meet at P, with edges to A and B in this face and C outside it, the point over PA is
    `(2+d)/3 C + (1-d)/3 A`, the one over PB is `(2-d)/3 C + (1+d)/3 B`, and the one beyond is the mean of A, B and C.
  - Where five or more meet, the point over PA is `(1+d)/2 E + (1-d)/2 D`, where E is the next edge's end over PA, and D
    the far corner of the face after that one. The one over PB is the same the other way round with -d, and the one
    beyond is the mean of the two Ds.
  - `d = (f(s) - f(t)) / (1 - f(s) f(t))` with `f(x) = 1 - (2(1-x)/(2-x))^3`, where s is how far along PA the point is
    and t how far along PB.
  - Corners and edges of a face are the mean of what the faces that share them say.
  - Not worked out: a corner with three or more faces that isn't closed, such as the inside of a notch.
- **Blobs** aren't exported. Each is about its `scale` wide and high, and a torus or tube is half its `weight` thick
  either way. Cones and pyramids go from 0.2 above the middle to 0.75 below.
