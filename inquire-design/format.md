# Inquire Design 2.05 files

A project is `name.ipf` plus the folder `.name/` beside it (hidden on Unix). Reader: `tools/readproj.py name.ipf`.

- `name.ipf`, `.name/milestones`: text, `InquireDesign-milestones: v1.0` / `1 1` / `1 1 0` (same in all our files).
- `.name/objectCounter` (highest object id), `referenceCounting` (`id count` lines, `-1 -1` ends), `descriptions`, `types`.
- `.name/Projects/1.proj`: text tree of the project. Line 2 is the save date
  (`13 Tue Dec 29 ... 2026`); strings are `length text` (`11 unnamed Project`, `5`/`11 Cube1` = id, name);
  `14 48` carries the polygon total (96 for two 48-face shapes); a `9` line holds 12 floats (identity 4x3 here).
  The other numbers are not decoded.
- `.name/Graphics/ID.iv`: Open Inventor V2.1 **binary**, one per object: `Material`, `PickStyle`, `Coordinate3 point`,
  `IndexedFaceSet coordIndex` (faces end with -1). Big-endian; strings are int32 length + bytes padded to 4;
  a multi-value field is name, int32 count, values. Move, rotate and scale are written into the point coordinates.
  The material's diffuseColor is (0.371, 0.371, 0.371) by default.

Exports: `.idi` and `.iv` are the same bytes (binary Inventor, top node `DEF InqExportSeparator`); the others are the
usual formats (`testdata/exports/`). `.cob` is binary `Caligari V00.01BLH`.

## Feature lines, milestones, rewriting (second pass)
- A feature line is stored inside the object's `.iv`, after the faces: `DEF InqAttributeSep` > `DEF InqFeatureLineSep` >
  `Label` (field `label` = the line's name, `belt` in `feature_line`), `Material` (`transparency`), `IndexedLineSet`
  whose `coordIndex` indexes the mesh's own `Coordinate3`. `readproj.py` lists them.
- With milestones, `Projects/N.proj` can be several (`1`, `7`, `10`...); `milestones`: `1 N` (N = current), then
  `id 1 child 0` per milestone, the last one `id 1 0`... (from two files; not decoded further). `.ipf` has the same text.
- An object's `.iv` seems to be written only once: Save after mirroring left the old `.iv` in place (see explored.md).
- Exports keep axes and scale: `exports/lshape.{dxf,obj,stl}` have the same coordinates as the project mesh
  (X right, Y up on the drawing plane, Z = extrusion, metres). DXF: only `3DFACE` in `ENTITIES`, layer `unnamed0`,
  colour 62=250, no header variables. STL is ASCII. OBJ has `v` and faces.
