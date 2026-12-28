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
