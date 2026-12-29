# Anim8or 0.9: what has been explored

## For the writer
**Tried and working:** open/save .an8 (the sphere file from the start test DOES reopen with its sphere; the earlier empty view was a failed load), all primitives, splines, lathe, extrude, fill, convert to mesh / subdivided, group, taper modifier, move a point, extrude a face, a second object, materials (colour, transparency, texture), export 3DS/OBJ/VTX/C, import 3DS/OBJ, bones, attaching objects, joint limits, one animation key, adding a figure to a scene, rendering BMP and AVI.
42 drawings with pictures in `../testdata` (see its README), format in `format.md`, reader `tools/an8.py` (the manual is `anim8or_manual_v09.pdf` in the download; use it for everything not ticked below).

**Second round (done):** joint rotation by mouse (select the bone with the arrow FIRST, then the rotate-joint tool, drag from the bone tip; status shows `Z-Axis 90.0`, stops at the limit; green key button on = key at the current frame), play/stop, sequence attached to a figure in a scene (click the figure with the arrow, Build > Add Sequence), light/camera/target added, scene position key, Camera view, Element/Scene/Environment dialogs, LWO (LWOB) import, point-edit face tools.
Point-edit tools on a 40-cube, all faces selected (points/faces): extrude 32/30, extrude connected 8/6 (no new faces), rotate and scale 8/6, peak 14/24, inset 32/30, cut faces 12/10, slide moves a point along an edge; bevel and bump did nothing with everything selected. Cut Edges 20/6, Connect Edges 20/30 (edge mode), Subdivide Faces in edge mode: no change. The status bar names each in Undo: "Undo peak faces".
Still open: bevel/bump on a partial selection, shell, edge extrude, add points, modifier amounts (list bend/curve/skew/taper/twist), graph editor, attach to path, IK (greyed per manual), weights, morph targets, printing, Browser, Configure dialogs.

**Traps a user should know**
- Bones are locked until given joint limits (double-click bone in the figure editor, tick X/Y/Z, set Min/Max; ticking alone gives 0..0).
- The root bone can't own objects. Add Object needs a selected bone.
- Modifier: drawing the box does NOT bind it (corrected): Select All, then Build > Modifiers > Bind Modifier. Effect Modifier turns the result into a mesh. Amounts: bend angle, curvature, skew skew+angle, taper, twist.
- Geodesic sphere needs a Divisions number or OK says "Bad integer value".
- OBJ export writes no materials (.mtl); OBJ import comes in plain. 3DS keeps material and texture but triangulates.
- Textures are referenced by full path.
- On first Sequence > New no figure is chosen: Settings > Sequence, "..." next to Figure.
- Render > Render to File in BMP form renders every frame as NAME0000.bmp..; AVI then asks for a codec. Afterwards you are in Render Preview (go back with Mode > Scene).

## Second round, on the checklist below (screens in the work folder, not kept)
- [x] joint rotation by mouse, play/stop (26 f/s shown), sequence attached in scene, scene position keys, light/camera/target add, camera view, Scene/Environment/Element dialogs
- [x] point-edit face tools (counts above); [x] Cut Edges, Connect Edges; [ ] the rest of the Edit mesh commands: not reached, from the manual
- [x] modifiers: editors for all five, twist/bend 90, Bind (Ctrl+A first), Effect; [ ] Unbind
- [x] LWO import; [x] JPG render, Range 0 to 0; [ ] graph editor, skinning, morph targets, printing, Browser, Configure

## Checklist
`[x]` tried to completion, `[~]` partly, `[ ]` open (facts from the manual only). The program holds all its dialogs as resources (the About box there says 0.53beta: stale resource).

### Files and windows
- [x] File > Open, Save As (dialog "Pick a File:", type Anim8or *.an8). Replace asks "File already exists. Do you want to replace it?"
- [x] File > New (new project; earlier one stays) - [ ] Close, Save, Save All, Browse, recent files
- [ ] Configure... (project/texture/import/image directories, Start in Previous, Associate .3DS, Undo Buffer MB), Configure GUI... (grid, labels, creases, axis, etc.)
- [ ] Page Setup, Print Preview, Print, Render Preview (from File), Exit; Window > New, Project Info; About menu (Help is grey)

### Object editor: making things
- [x] Sphere (drag in view; editor: Diameter, Geodesic/Lon-Lat, Divisions, Name, Material, Location).
- [x] Cube (Size X Y Z, Divisions), Cylinder (two diameters, Lon/Lat, Length, Start/End caps; drag gives the axis)
- [x] Solids: default dodecahedron-like; Build > Primitives picks tetrahedron (833), icosahedron (837) tried; cube, octahedron, dodecahedron, truncated icosa, great ones, N-Gon [ ]
- [x] N-Gon tool (hexagon spline); Text tool (click, type; editor: Font Arial, Size 100, Bold, Italic)
- [x] Line and curve spline tools (drag each segment; spline stays "extendable")  - [ ] knot and segment editors, Join Splines, Convert to Spline
- [x] Build > Fill; Extrude (Axis X/Y/Z/Path, Length 20, Segs 10, Caps Start/End, Texture Coords, Don't Tesselate Caps); Lathe (Sections 12, Axis X, Start/End Closed/Point/Open)
- [x] Convert to Mesh; Convert to Subdivided (editor: Divisions Working 2 / Final 3, Smooth Angle 45)
- [x] Build > Group (g) - [ ] Ungroup, Join Solids, Mirror, Subdivide Faces, Reference Image
- [x] Modifier tool: list is bend, curvature, skew, taper, twist. Added one taper (saved with amount 0) - [ ] amounts, others, Unbind, Effect
- [ ] Morph Targets > New
- [x] Object > New (object02), Import, Export  - [ ] Settings > Object

### Object editor: changing things
- [x] Select by click; double-click opens the component editor; Edit > Select All; Undo
- [~] Point edit: move one corner (drag with Move tool), extrude a face (extrude tool). Other tools, edge mode: [ ]
- [ ] Move/rotate/scale tools, pivot mode, axis locks, coordinate systems, arc rotate, grid snap
- [ ] Edit: Cut/Copy/Paste, Hide/Show All, Invert/Grow/Connected/by Material/Face Edges/Loop/Ring select, Delete Object, Rotate, Scale, Locate, Flip/Fix Normals, Merge Points, Edge Properties, Fill Holes, Detach, Bridge, Flatten, Merge Faces, Connect/Cut Edges, Loop Cut
- [ ] View: Wire, Full, Preferences, Front/Back/Left/Right/Top/Bottom/Ortho/Perspective (All = 4 views), Frame (f), Reset. Options: Backside, Grid, Info, Tool Tips (no tip appeared here), Debug

### Materials
- [x] Options > Materials (Ctrl+M): bar with File/Object, Apply, New. Double-click New or a swatch = Material Editor (Name, Ambient .3, Diffuse .7, Specular .2, Emissive 0, Rough 32, Brilliance 1, Trans 1 (=opaque), Two Sided, RGB/HSL).
- [x] Apply to selected object; Textures button > "..." > Texture Selector > Load Texture (BMP) > choose > OK. A list entry "CHECKS" is built in.
- [ ] specular/emissive/bump/environment maps, blend modes, two sided front/back, Advanced, Settings > Component > Texture UV (dialog: Scale U V, Offset, Axis, Angle, Apply Interactively), uv tool

### Figure editor (Mode > Figure)
- [x] Root bone exists; Build > Insert Bone (Name, Length 20, between current and Parent/Children[default])
- [x] Bone Editor (double-click): Free X/Y/Z, Min/Default/Max, Lckd, Length, Dia., Locked
- [x] Add Object (807, selector), Add Sphere (809, diameter 10)  - [ ] Add Cylinder, Joint Limits menu, Weight Brush, Figure settings, figure import/export

### Sequence editor (Mode > Sequence)
- [x] Sequence > New; Settings > Sequence (Name, Figure, Frames 40, Current)
- [x] Click the time ruler to go to a frame (0 at x=155, 24 at x=348, y=741); Bones > Key Selected Bones; track window opens with [+] at bottom left; double-click a key = Key Joint Editor (Value, Frame No, Add/Delete Key)
- [ ] mouse rotation of joints (left and right drags did nothing visible), IK, play buttons, Key All Bones, Frames Insert/Delete, Loop, Ghost Settings, import/export

### Scene editor (Mode > Scene)
- [x] Add Figure (811, Figure Selector); default camera01 and 72 frames
- [~] Add Sequence: selector appears, then "Must select one figure"
- [ ] Add Object/Light/Camera/Target, Attach to Path, Face Target, Environment, Element, Grid, Stereo, Camera view (Num-1), Graph Editor, keys, AA Filter, Render Preview menu

### Rendering and files out
- [x] Render > Render to File: Movie Spec (AVI/BMP/JPG, Width, Height, Image/Alpha/both, Antialiased, All/Range, Quality). BMP 160x120 and AVI frames 0-5 written. Render Preview window then shows Pg. Setup, Print, Image, Save, Color/Alpha/Depth channel. `[ ]` JPG, those buttons
- [x] Object > Export: 3D Studio *.3ds, Wavefront *.obj, Vertex *.vtx, C source *.c (chosen in "Files of type").
- [x] Object > Import: list shows 3ds, Lightwave *.lwo, Wavefront *.obj, Anim8or *.an8, Any. 3DS and OBJ tried; [ ] LWO, .an8

### Object Browser (Mode > Browser)
- [~] shows four views and a Project/Disk list of objects; nothing else tried
