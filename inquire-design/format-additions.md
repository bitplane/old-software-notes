# Inquire Design 2.05 files

A project is `name.ipf` plus the folder `.name/` beside it (hidden on Unix). Reader: `tools/readproj.py name.ipf`.

- `name.ipf`, `.name/milestones`: text, `InquireDesign-milestones: v1.0` / `1 1` / `1 1 0` (same in all our files).
- `.name/objectCounter` (highest object id), `referenceCounting` (`id count` lines, `-1 -1` ends), `descriptions`, `types`.
- `.name/Projects/N.proj`: the project tree (text, cp1252, LF). Reader: `tools/readproj.py` (checked on the files in `testdata/`).
  A run of records, each: a header line of numbers, attribute lines `TAG value`, a line `0`. Header: `ID children... 0`; an item's is just `ID`.
  Project and model-set records list child ids (`1 2 7 0` = model sets 2 and 7; `2 3 0`); model and group records list `TAG ID` pairs
  (`3 5 5 5 6 0` = model 3 holds items 5 and 6; tag 6 = group, e.g. `3 6 5 0` then `5 5 6 5 7 0`). An empty group is `5 0`.
  Tags: `9` = 12 floats (identity 4x3 in every file, also after Move/Rotate/Scale; on model records), `10 ID` = type (named in `.name/types`),
  `11 text` = name (the 11 is the tag, **not a length**; may be empty), `12 f` = fitness (line absent at the middle setting),
  `13` = save date, ctime form, followed by an empty line, `14 n` = total triangles (0 after everything is deleted).
- `.name/objectCounter`: highest id in use; `types`: header line, then `ID name`; `referenceCounting`: `id count`, ending `-1 -1`.
- Ids: project 1, model set 2, model 3, objects from 5. Grouping and ungrouping give items new ids.
- A name is only in the `.proj`, not in the project's `.iv` (exports add it as a node name). Nothing about the view, display mode or unit is stored.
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

## Data pass (1 Jan 2027, testdata/fine)
- Material fields in `.iv`: ambientColor, diffuseColor, specularColor, emissiveColor (3 floats), shininess, transparency (0..1).
  A palette colour is k/256 (255 -> 0.99609); after OK in Properties the default specular 0.4 becomes 0.398 (102/256).
- Coordinates are float32 metres. Move by 0.001 is kept. A Scale factor typed as -1 was applied as 0.001.
- Saving after Delete keeps the old `.iv`, referenced by the earlier milestone's `.proj`. Deleted before the first save: no trace.
- Glue gives one item with an empty name. Extrusions are items with empty names (`11` line absent: record is just `ID`).
- A 300-character name is stored whole.
