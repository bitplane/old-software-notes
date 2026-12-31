# PolyWog 1.94 drawing formats

The Amiga build of Ben Discoe's PolyWog 1.94 (1995) writes five text formats. The files under [testdata](../testdata/README.md) came from its Project menu. The reader [read_polywog.py](read_polywog.py) is a dependency-free Python reference implementation for those exports. For example, run `python3 read_polywog.py ../testdata/objects.nff` from this directory to get two indexed meshes as JSON.

The export coordinates are decimal XYZ values with no unit declaration. Indices are zero-based within each object and polygon vertex order carries winding. The program's default Top view is an XZ plane with Y at zero for new points. The GUI offers several drawing-axis conventions. The cube and triangle exports agree in coordinate order across the four mesh formats. The four formats use shared vertex lists and can retain an unreferenced point.

## Sense8 NFF 2.1

The header is `nff`, then `version 2.1`. The program adds a `//` comment. The file that Save All produced has two successive object sections with no global count. For each object read its name on a line, the vertex count, that many vertex records, then the face count and that many polygon records. An empty editor object was skipped by Save All. A Save to NFF writes the current object. Loading adds the named object or objects to the editor.

| Record | Fields |
| --- | --- |
| Vertex | `x y z` followed by optional `norm nx ny nz` and `uv u v` |
| Face | `n i1 … in 0xRRGGBB` followed by optional `both` |

The `norm` field was confirmed by comparing the same saved triangle before and after **Autogenerate vertex norms**. All three vertices have (0, −1, 0) in the generated file. The `both` token is present on the face drawn with **Bothsides** and absent from the default cube faces. The Amiga colour requester reported RGB (0, 0, 5) when palette slot 5 was chosen even though its swatch was green. The file records the reported value as `0x000005`.

A separate compatibility probe added UV pairs (0.125, 0.25), (0.75, 0.375) and (0.5, 0.875) to the three original triangle vertices after their `norm` fields. Opening that probe in PolyWog and saving NFF reproduced all six UV values and all normals. The probe was edited outside PolyWog and is outside the public fixture set. No editor control to assign UV coordinates was identified. The executable also contains references to viewpoint, shading and other NFF properties. Broader Sense8 NFF syntax and other NFF dialects are outside the checked reader scope.

The additional line from the lower-right triangle vertex to (35, 0, 0) was omitted by all four mesh writers. The fourth vertex itself was saved by all four. Compare the editor screenshot before saving with the reopened files.

## VideoScape GEO

The header is `3DG1`. A vertex count and that many `x y z` rows follow. Each remaining row has the number of vertices, the vertex indices and a decimal colour code. There is no face count or object name in the tested exports. The last field was 15 on the white cube and 0 on the RGB (0, 0, 5) triangle. The reader retains the code. The comparison does not establish the full palette or the detail-polygon records mentioned in the executable.

## VR386 PLG

After `#` comments, the first row has the object name, vertex count and face count. Vertices are written with decimal whole-number coordinates. Each face row has a hexadecimal descriptor, the corner count and indices. The white cube used `0x0fff` and the two-sided dark-blue triangle used `0x0b05`. The reader preserves the whole descriptor, since these two exports cannot distinguish its colour, shading and side flags. The output contains neither NFF vertex normals nor NFF UV pairs.

## Slim / ED3 .3d

The magic comment is `#simple 3D file`. The next lines are `points N` and `polys M`. The `point x y z` records come before `poly n i1 … in R G B` records. Comments and blank lines separate the sections. RGB channels are decimal bytes. For the triangle the file contains RGB (0, 0, 5). The face fields end after the colour in both test exports.

## POV-Ray

`// Persistence Of Vision raytracer file` is followed by one `triangle` block per triangular face, with three XYZ triples and a pigment in normalised RGB. Coordinates are repeated at each triangle. The output contains no camera, light or view state. The original six-quad cube produced the header alone, while the same cube after **Subdivide Quads** gave 12 triangle blocks. A separate POV-Ray 3.7 scene included each export unchanged and rendered zero and twelve finite objects respectively. The reader accepts the restricted syntax written by PolyWog. Use POV-Ray to render a complete scene.

## Shared drawing model

Study the Sense8 NFF attributes as additions to the mesh cases in [the format survey](../../../../shared/notes/survey.md). In the survey's model list, point 66 already covers vertex references and point 45 covers surface materials. There is room for three independent attributes that those points do not describe.

- A shared vertex has an optional shading normal separate from the face normal calculated from its ordered corners. `triangle-both.nff` and `triangle-normal.nff` isolate the presence of the vertex values.
- A mesh vertex has an optional UV pair for texture placement. PolyWog retained these pairs alongside normals through a load and save. Survey point 53 describes UV on surface trimming curves, where the coordinates have a different job.
- A polygon can have its own two-sided rendering flag. NFF stores it independently of winding and colour. Treat a two-sided face as one indexed polygon that draws from either side.

The observed output has finished meshes. The operational history of operations such as tessellation and subdivision remains in the editor.

## Additions (29 Dec 2026, from the files in ../testdata/fine)

All five formats are text, so places are given as line and field rather than byte offset. In a mesh face line the colour is: NFF field n+2 after the corner count n; GEO the last field; PLG the first field; .3d the last three fields. Where these points differ from the sections above, these are the later evidence (above, `0x0b05` was read as possibly holding side flags: it does not).

**Colour** (`col.*`: 20 triangles, one colour each)

| RGB | GEO code | PLG descriptor |
| --- | --- | --- |
| 000000 | 0 | 0x0000 |
| 000001, 000005, 00000f | 0 | 0x0b01, 0x0b05, 0x0b0f |
| 000080 / 0000ff | 1 / 9 | 0x0b80 / 0x0bff |
| 008000 / 00ff00 | 2 / 10 | 0x0880 / 0x08ff |
| 800000 / ff0000 | 4 / 12 | 0x0180 / 0x01ff |
| 808080 | 7 | 0x0f80 |
| ffff00 | 14 | 0x06ff |
| ffffff | 15 | 0x0fff |
| 00ffff, ff00ff | 22030 | 0x09ff, 0x0dff |
| 123456 | 22030 (one-sided face), 0 (two-sided face) | 0x0a56 |

- PLG is `0x0HBB`: BB = the largest of R, G, B; H = hue (0 black, 1 red, 6 yellow, 8 green, 9 cyan, a for 123456, b blue, d magenta, f grey and white).
- GEO 22030 is not a palette index. It appeared for colours with no table entry; the 0 for the two-sided 123456, which was the first face written, suggests a value left over in memory. Treat anything outside 0..15 as unknown.
- NFF, .3d and POV keep 24-bit RGB exactly. Only NFF keeps `both` (two-sided). GEO, PLG, .3d and POV files of `tri` and `tri2s` show no difference in sides.
- The editor's default colour (orange swatch) is saved as ffffff.

**What the loaders do** (`codes.*`, `desc.*`, `colgeo`, `colplg`, `col3d`, `col2`)

- GEO loader: 1→000080, 2→008000, 4→800000, 6→806040, 7→808080, 9→0000f0; 0, 3, 5, 8 → black. Codes 10..16 loaded like their last digit (11→000080, 12→008000, 14→800000, 16→806040; 10, 13, 15 → black), 255 → black. So the program's own GEO files do not round trip: ffffff (15) comes back black and ff0000 (12) dark green.
- PLG loader: brightness comes back slightly low (ff→ef, 80→78, 05→04, 01→00); 123456's 0x0a56 → 002b50; typed 0x9abc → 005eb0; 0x0001..0x00ff and 0x1000 and above → black.
- .3d and NFF colours round trip.

**Geometry**

- NFF, GEO and .3d write coordinates with six decimals. PLG truncates toward zero (`frac`: -12.5→-12, 0.6→0, -1.5→-1, 7.75→7, -7.75→-7).
- Loading and saving reverses the order of the faces (`col`). Vertex order and the corner order within a face are kept.
- Clockwise clicking (`tricw`) changes only the corner order: `0 2 1` for `0 1 2`.
- An object with no faces (`pts`, `line`) is written to NFF as the three header lines only: its points are lost. GEO, PLG and .3d keep the points. No format wrote the line, although the GEO loader has code for two-corner faces.
- POV-Ray export omits faces with four or five corners (`quad`, `pent`, `box`), leaving a header only.

**Names**: the NFF loader reads an object name as one word. A typed file naming it `My Part 2` gave "Line 4: Object attribute unknown", error 2005, and loaded nothing. A 40-character name was kept in NFF and PLG. Project > Clear renames the object `untitled`.

**Still open** (updated 31 Dec): GEO detail polygons and NFF `shading` (words found in the program) have no drawing. UV, vertex normals, `viewpos`/`viewdir` and ±100000 coordinates now do (below).

## More from the second set (31 Dec 2026, files in ../testdata/fine)

- **Constructors and operations leave no trace.** A box, a sphere or an extruded face is only its points and faces; there is no record of the radius, the divisions or the operation.
- **View > axes are not saved.** The box saved under WorldToolKit, AutoCAD and VR386 axes gives byte-identical files (`box`, `boxacad`, `boxvr`).
- **Object names** are whatever the editor has: `newobject`, `untitled` after Project > Clear, `dual_untitled` for a dual, or the name read from a loaded NFF. Only NFF and PLG store it.
- **PLG truncates toward zero**, also values a hair below a whole number: the sphere of radius 50 writes `49 0 0` where NFF has 50.000000 rounded from a computed value.
- **Vertex normals** are per point (`norm nx ny nz` after X Y Z), and one file can mix points with and without them: a cylinder made with "Create vertex normals" has 16 side points with radial normals and 16 more points at the same places, without, for the end polygons (`cylnorm`).
- **Unused points are kept**: they are written like any other (`frac`). Erasing a selection removes its points and faces and renumbers the rest (`two` and `two-erased`); nothing marked as deleted stays.
- **NFF `viewpos` and `viewdir`** header lines are accepted by the loader and not written back (`view`).
- **Large numbers** are written in full, fixed point: `-100000.000000` (`big`).
- **POV** holds the three-corner faces only: faces with four or more corners are left out, so a mixed mesh exports in part (`globe`: 16 of 32; `conep`: 8 of 9).
- **An object with no points** cannot be saved in any of the five formats ("There was nothing in that file").
