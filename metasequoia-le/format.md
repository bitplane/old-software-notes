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
| color, color_type | object's line colour, 0 |
| patch, segment | 1 Spline Type1, 2 Spline Type2; segment 4. Absent = flat |
| mirror, mirror_axis | 1 Separated, 2 Joined; axis 1 = X. Absent = none |
| lathe, lathe_axis, lathe_seg | 3, 1 (Y), 12: the one setting made |
| vertex n {} | `x y z` per line, Y up; default box is -100..100 |
| face n {} | `count V(i ...) M(material) UV(u v ...)`; M absent without material, UV absent on lines/drawn faces; `2 V(0 1)` is a line |

Blob block: one `sphere { pos, scale, angle (3 each), power }` per element; only spheres made.
Not seen: vertex colour, weights, lattice, other blob shapes, alpha/bump map keys.
The mirror, patch and lathe geometry is not stored: a reader must generate it or show the control mesh.
