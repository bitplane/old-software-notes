# Imagine 4.0 (Amiga): every menu and command

Marks: `[x]` tried to completion, `[~]` seen or partly tried, `[~]` open, `(help)` = from the program's own docs, `(web)` = from online tutorials.
"A+x" = Right Amiga + x. Menus are pictured in `shots/menus-*.png`.

## For the writer
**Third round (guide written):** see the end of `explored-4.md` and `review.md`. Now closed: Follow Path, stopping Play Loop
(Esc, after Load), all six rendering methods, brush map, reopening of split-picked.iob and dxf-own-2d.iob, the whole worked
example. Still open: posing a limb in the Cycle editor.
Three explore passes on the Detail Editor side; a colleague's notes on Forms, Cycle, Stage, Action and rendering are in
`explored-4.md`.
**Tried:** all menus listed; object picking; every primitive and Add item but Deform Tool and Font Object; Add Lines; Mold
(all four); Conform to Cylinder; Slice; Join; Group; typed Translate/Rotate/Scale; Attributes (name, colour, reflect, one
texture); Save/Load (25 files reopened after a restart); DXF save; DXF load with "2D" ignored and not ignored; picking a
single point by click; Drag Box in Pick Faces then Split.
**Only from the help or the program's strings:** most of Functions, Make, Deformations, States; extrude/bevel.
**Open, most useful first:** Spline Editor (no font loaded yet, so knots, letters, extrude/bevel untried); picking an edge or
face by Click (nothing highlighted); what Split does to a picked part (the saved file holds one object, so no second object is shown by it: `testdata/split-picked.iob`);
point/edge/face adding and Drag Points; Merge, Skin, Fracture, Make Path; Deformations, Make > ..., States, the bottom
Ro/Mv/Sc buttons; brushes; Preferences tabs.

### How to do each thing (menu path; numbers are screen coordinates to ASK the driver for)
Menus are on the right button: press on the title, slide to the entry, release (`drag:3:TITLEX,104:ITEMX,ITEMY`).
Titles x: Project 127, Object 297, Mode 364, Functions 447. **Wait 5-8 s after anything that opens a requester, 10 s or more after
Perform/OK on an operation**: a click made too early is lost. `tools/macros.sh` has `save NAME`, `load NAME`, `$del`, `$prim`.
- Delete everything: Amiga+A (Pick All), Amiga+D. No question asked.
- **Primitive:** Object > Add > Primitive (`297,103 down:3 310,209 460,209 460,241 up:3`) > "Primitive Types": Sphere 435,286,
  Tube 435,318, Cone 435,350, Torus 582,286, Disk 582,318, Plane 582,350, Cancel 582,384. Each has its own requester; OK 435,384
  (Tube 437,386). Click a number, Amiga+X, type, Return. The new object is not picked.
  - Sphere Parameters: Radius 50, Circle Sections 24, Vertical Sections 12, [x] Stagger Points.
  - Tube Parameters: Radius 50, Height 100, Circle 24, Vertical 1, [x] Stagger, [ ] Close Bottom, [ ] Close Top.
  - Cone Parameters: Radius 50, Height 100, Circle 24, Vertical 1, [x] Stagger Points, [ ] Close Bottom.
  - Torus Parameters: Ring Radius 100, Tube Radius 50, Ring Sections 24, Tube Sections 12, [x] Stagger Points.
  - Disk Parameters: Radius 50, Sections 24. The disk stands upright (X-Z plane).
  - Plane Parameters: Width 100, Height 100, Horizontal Sections 10, Vertical Sections 10. Upright (X-Z plane).
- **Other Add entries** (same submenu, y): Axis 209, Sphere 220 (perfect sphere, no requester), Ground 230, Open Path 251,
  Closed Path 262 (no requester for any).
- **Outline to mold:** Add > Axis; Amiga+A; Mode > Add Lines (y 205); click the points in FRONT (each joins the last);
  Mode > Pick Groups (y 119).
- **Mold:** pick the object; Functions > Mold (y 161, A+E) > "Method:" Extrude 505,300, Replicate 505,323, Spin 505,346,
  Sweep 505,369, Cancel 505,392.
  - Spin: "Spin Data": Spin Angle 360, # of Sections 12, Perform 423,351. Outline around the object's Z axis: surface of revolution.
  - Sweep: "Sweep Data": Sweep Angle 360, # of Sections 12, Perform. Our bent line at 6 sections gave 18 points, 42 edges, 24 faces
    (spin of the same: 8, 18, 12).
  - Extrude: "Extrude Data": [x] To Length, Length 100, [ ] Along Path, Align Y to Path and Keep X Horizontal (greyed), Sections 1,
    [ ] Mirror Ends, Y Rotation 0, X Scaling 1, Z Scaling 1, X Translate 0, Z Translate 0, Perform 398,383. Goes along +Y.
  - Replicate: same requester with "Copies" 5 instead of Sections (field 704,311). Copies 2 gave the original plus 2, 50 apart.
- **Conform:** Functions > Conformations (y 183) > "Conformation Type:" Sphere, Cylinder 516,334, Path, ... Cancel.
  "Cylindrical Conform Data": Cylinder Radius 50, Object Width 160, OK 454,348. Bends a flat plane round.
- **Slice:** two overlapping objects, both picked (Amiga+A), Object > Slice (y 266, A+X). Result: parent PARTS with PART.1..6.
  With faces or edges coinciding: "Error: an edge is too close to an edge, or too near to a face" (OK 471,157); move one first.
- **Join:** both picked, Object > Join (y 233, A+J): one object. **Group:** both picked, States > Group (we pressed Amiga+G): the
  first-loaded became parent. UnGroup A+Y not tried. **Split** (y 287) on a joined object, in Pick Groups, changed nothing for us.
- **Transformation:** Object > Transformation (y 222). Tick the box first (Rotate 373,279, Scale 373,290, Translate 373,302,
  Alignment 373,313, Size 373,324, Position 373,336), then the fields X 597,279, Y 597,294, Z 597,309 (click, Amiga+X, type,
  Return), Perform 437,371. With Translate ticked, World/Local appear, Local ticked. Rotate Z=30, Scale 2/1/0.5 and Translate
  13/7/31 did exactly that (checked in the files).
- **Attributes:** pick, Functions > Attributes (y 119). "Attributes Requester": Obj Name 436,188; sliders Red/Green/Blue (value boxes
  x 311, y 204/219/234); Value; boxes Color 239,273, Reflect 239,285, Filter 239,296, Specular, Hardness, Roughness, Shininess,
  Brightness choose what the sliders edit; Refr.Index 1.00, Fog Length 0.00, [x] Phong, [ ] Light; New 473,341, Info, Dup, Drop,
  Disable, Priority; list "Textures/Brushes"; QRender, [ ] Bounding Box, [ ] Quick Edges; OK 282,481, Load, Save, Cancel.
  Type into the value boxes: a click in the slider bar only steps by 1. Default colour 255,255,255, reflect 0.
  - **Texture:** New > "Add New:" Texture... 516,322, Brush..., Cancel > "Texture Filename": click "(dir) textures" 386,333; File
    436,383 (we typed Checks), OK 365,403 > "Imagine Texture Info": Filename, Txt Label, Subgroup, LockState, Priority 1,
    Mix/Morph Value 1.00, Apply to Children, the texture's numbers (Check Size 32, Color/Reflect/Filter R G B 0), Quick Render,
    Edit Axes, Transform Axes, OK 352,478, Prev, Next, Drop, Cancel.
- **DXF load:** Object > Load DXF (y 323), file requester, "DXF Load Options" OK 438,390, then "Note: Object(s) have been
  rescaled/repositioned" OK 398,160. Object is named 3DFACE and is not picked. Our own.dxf (LINE, CIRCLE, 3DFACE) with the defaults
  (Ignore "2D" data ticked): **only the 3DFACE came in** (4 points, 2 faces; axis placed at -50,75,0). The 3DFACE-format file that
  Imagine saved came back whole (10 points, 24 edges, 16 faces). Box "Ignore 2D" is at 368,360.
- **Spline Editor:** Project menu (`drag:3:127,104:137,171`). Object > Load Font (A+X): requester "Font Name / Size Styles", list,
  "Text" field, OK, Read, Cancel. The list was empty: our system has no outline fonts (no Workbench disks).

### Third explore pass
- [x] All 25 second-set `.iob` files reopened after a restart; pictures `testdata/reopened-*.png`, checked by eye.
- [x] Closed Path (Object > Add > Closed Path), saved, reopened: a circle in TOP. `testdata/closedpath.iob`.
- [x] Texture "Info" (Attributes: click the texture in the list, then Info): `shots/texture-info.png`.
- **Pick by click** (box, object picked with A+A, then the mode chosen from the Mode menu: Faces y 140, Edges y 150, Points y 161;
  title then reads "Detail editor: Pick Edges" etc.; points turn yellow). Pointer moved in small steps, button held:
  **point: picked** (turns red). **Edge** (middle of the left edge in FRONT): nothing highlighted. **Face** (inside a top
  triangle in TOP): nothing highlighted. So edges/faces by Click stay open; use Drag Box or Pick All.

- [~] **Split with a part picked:** Mode > Pick Method (submenu: Click, Drag Box, Lasso, Lock; hold 364,103 > 420,268 >
  560,268 > 560,279) > Drag Box, in Pick Faces mode; a box round the lower left of the box in FRONT turned some edges blue;
  Object > Split (y 289): the title changed to "Pick Objects" and the object was drawn unpicked. Saved after Pick Groups +
  Pick All: TUBE: 3 points, 3 edges, 1 faces.
- [~] **Spline Editor font:** Object > Load Font (A+X) > Read (515,408) opens "Select Any File In Your Font Directory". The
  program wants **PostScript Type 1** fonts (its strings: "PostScript font directory", "font not a PostScript file", "font header
  wrong type - eexec section"; `imagine.config` PSDR = "Postscript font directory"). The three disks hold none. We made a tiny
  ASCII `.pfa` of our own (`tools/mkfont.py`), chose it in `Results:fonts`: the font list stayed empty, no error, and OK said
  "No Font Selected". Not known whether it wants another file name (.pfb?), a binary PFB, or the font is at fault.
- Save: in one run the requester was still on screen 8 s after clicking OK with no Return typed; later steps then typed
  into it. The file was there afterwards. Type Return in the File field, then OK, and look before going on.

**Traps**
- Once, after a long session (25 loads, the Attributes requester), choosing Pick Edges (menu or A+4) left the title at
  "Pick Groups" and a click on an axis did not pick. After a restart the same steps worked. Cause unknown.
- "Can't open object file" came twice in that session when Return was typed in the File field before OK; typing the name and
  clicking OK without Return worked each time.
- Edges and faces: **a single click picked nothing** in Pick Edges or Pick Faces (TOP, FRONT, RIGHT, on the exact middle, short and
  long press, with Shift, object picked first). Use Pick Method > Drag Box, or Pick All. Points pick fine by clicking.
- Save (A+S) does nothing, silently, unless an object is picked. A+1 then A+A, then A+S. Saving over a file asks "Overwrite existing file ?".
- To pick an object click exactly on its axis point.
- Number fields hold the old value and typing inserts into it: Right Amiga+X first.
- After a restart the file requester's Drawer is empty (it lists the Imagine drawer): otherwise "Can't open object file".
- Keyboard shortcuts were sometimes ignored (A+4, A+E right after a save); the menu worked.
- Save DXF drops loose lines in both formats. Load DXF ignores "2D" data (lines, circles) by default.
- Digit keys: in the Detail Editor they are modes; A+2..A+7 switch editors only from the Project Editor.

## Tried in the Detail Editor
**Picking and selecting** (colours seen: orange = not picked object, violet = picked object; in point modes red point = picked point, blue line = picked edge)
- Pick Groups: one click on the axis point of a new Tube (any view) turned the whole object violet = picked. After Save the views showed it black; Redraw and A+A brought the violet back.
- A+A (Pick All): picks all objects in Pick Groups; in Pick Faces mode all edges turned blue and points red.
- A+D deletes the picked objects (no question asked).
- Pick Points (A+3), method Click: click = pick that point; Shift+click adds; a plain click on another point unpicks the others; clicking a picked point again leaves it picked.
  Points lying behind each other in a view (top/bottom of the box in TOP) show as one.
- Pick Edges (A+4) and Pick Faces (A+5), method Click: single clicks on edge midpoints and inside triangles highlighted nothing (several tries, two views). Open: how Click picks them.
- Pick Method > Drag Box: drag with the left button. In Edges mode a box round the left side of the FRONT view picked that edge (blue, both ends red). In Faces and Points mode a similar box
  picked fewer items than expected (one edge highlighted / one point); whether a box toggles earlier picks is open. Lasso and Lock not tried.
- (web, Imagine 2.0 tutorial, colours differ) Point/edge/face modes work only on objects picked before entering them; Select Next + Pick Select is the other way to pick; Shift multi-picks;
  to drag picked points, hold Shift, pick, move to another view, hold the button, then release Shift.

**Adding**
- Object > Add > Primitive: requester "Primitive Types": Sphere, Tube, Cone, Torus, Disk, Plane, Cancel.
- Tube: "Tube Parameters": Radius 50.0000, Height 100.0000, Circle Sections 24, Vertical Sections 1, [x] Stagger Points, [ ] Close Bottom, [ ] Close Top, OK, Cancel (shots/tube-parameters.png).
  The new object stands on Z=0 with its axis at the origin and is not picked (orange). Other primitives' parameters open (the Spec strings in the program: radius, sections etc.).
- Object > Add > Axis added a lone axis at the origin.
- Mode > Add Lines (A+9) with the box picked: two clicks in TOP added 2 points and 1 edge to that object; positions are not snapped to the grid (-78, 114.3333 and -78, 35).

**Transformation box** (Object > Transformation; shots/transformation-requester.png)
- "Transformation Requester": Rotate, Scale, Translate, Alignment, Size, Position; fields X Y Z; World / Local; Transform Axes Only; Perform, Cancel; "Rotation order is: Z,X,Y".
- Translate X=100 (field cleared first), Perform: axis and all points moved +100 in X (read from the saved file). Others not tried. A+T did nothing once when the object showed black.

**Files**
- Save: "Object Filename (Save)": Drawer, list, File, OK, Disks, Parent, Cancel. Saves the name as typed (no extension added).
- Load (A+L): "Object Filename (Load)"; a loaded object is not picked. All three test files reopened after an emulator restart (testdata/reopened-*.png).
- Save DXF: "DXF Save Options": Use default layer / Layer name = object name / Specify layer name, Layer Name; Don't use color numbers / One color per object / Specify color number,
  (Starting) Color number; "PolyFace Mesh" format (default) / "3D Face" format; OK. Then the file requester. 3D Face of box+line: 16 3DFACE on layer 0, line dropped.
- Load DXF: file requester, then "DXF Load Options": [x] One object, New entity -> new object, One object per layer, Layer change -> new object, One object per color,
  Color change -> new object, [x] Ignore "2D" data, [~] Ignore "3D" data (shots/dxf-load-options.png).
  Loading our notes/own.dxf (one LINE, one CIRCLE, one 3DFACE) with the defaults answered "Note: Object(s) have been rescaled/repositioned"; what came in was not seen.
  [x] With Ignore "2D" data unticked (box at 368,360, then OK): it loads, no hang. Same "rescaled/repositioned" note. One object
  named LINE: the line, the circle as a filled 36-sided disk, and the 3DFACE (`testdata/dxf-own-2d.iob`: 43 points, 78 edges, 38 faces).
- (help, docs/DXF.TXT) Loads 3DFACE, POLYLINE, CIRCLE, SOLID and most other entities; "Too many points in object" means: split by layer, colour or entity.
  "Entity change -> new object" suits PolyFace Mesh files, not 3D Face files.

**Other**
- Functions > Make > Make Sharp Edges outside Pick Edges mode: a requester ending "... in Pick Edges mode", OK.
- Spline Editor: opened from the Detail Editor's Project menu; title "Spline editor: Pick Group", views FRONT large with PERSP/RIGHT/TOP tabs, bottom Rot Mov Scl Loc X Y Z OK Can Shift. Nothing else tried.
- Project Editor: Project > New asked "Project Name (New)"; Results: + proj1 made drawer proj1.imp (with staging, objects) and an icon; New/Open of Subproject became active.
  (A+N from the keyboard did not open it for us; the menu did.)
- What the program's own docs add to the Detail Editor (help, docs/MANUAL.TXT): Delete File really deletes any file; Pick More grows a face pick by one row; Hide Unpicked / Unhide All
  work in point, edge and face modes; Set Edge Line + Fill to Edge Line join two objects seamlessly; Apply Stage F/X; Smoothing Tool (iterations, lock perimeter); pasted objects are picked automatically.
- (web) sources: discmaster.textfiles.com, "Danny Amor's Online Library - Volume 1", /html/computer/d2i/detail.{ii,iii,vii,ix}.html (Imagine Detail Editor tutorials, early 1990s);
  "Multimedia Toolkit 2", imagine/imaginetutorial/detail.tutorial.pp; Imagine Mailing List FAQ 11 on "EnigmA AMIGA RUN 17" (gfx/3d/iml_faq11.lzh). Old versions: check against the program.

## Editors (seven) and how to switch
- Project Editor menu **Editor**: Detail Editor A+2, Forms A+3, Cycle A+4, Stage A+5, Action A+6, Spline A+7, Quit A+Q, Preferences, Memory, About.
  These A+2..A+7 keys switch editors **only from the Project Editor**; in the other editors the digits are mode keys (tried: A+7 in Detail does not open Spline).
- Every other editor has menu **Project** with the names of the other editors (Project, Detail, Forms, Cycle, Stage, Action, Spline; itself left out).
- Stage and Action editors need an open project; Detail, Forms, Cycle, Spline opened without one (Cycle: tried without; Stage/Action: tried with one).

## Menus by editor (all photographed)

### Project Editor (menus-prj.png)
- Editor: see above.  Project: New A+N, Open A+O, Close A+C (greyed with none open).  Show: Show Pic, Show ANIM.
- Window: "Rendering Subproject" New, Open, Delete, Modify; "Stills" Generate, Show, Delete, Range, Info, Import; checkboxes "Generate New Cells Only", "Auto Dither",
  "Use Firecracker24"; "Movie" Load, Play Once, Play Loop, Drop, Edit, Make.

### Detail Editor (menus-detail.png, menus-sub.png)
**Project**
- [ ] Project/Forms/Cycle/Stage/Action/Spline Editor  [ ] Quit A+Q  [ ] Undo A+U  [~] Preferences  [ ] Quick Render  [ ] Show Pic  [ ] Show ANIM  [ ] Memory  [ ] Delete File
**Display**
- [ ] Coordinates  [ ] Grid On/Off A+=  [ ] Grid Size A+-  [x] Redraw A+R  [ ] Zoom In A+I  [ ] Zoom Out A+O  [ ] Set Zoom A+/  [ ] Re-Center A+.
- [ ] Wireframe A+W  [ ] Solid A+H  [ ] Shaded  [ ] NewMode  [ ] Perspective  [ ] Set Zone  [ ] Clear Zone  [ ] Load Backdrop  [ ] Clear Backdrop  [ ] Reset Views
**Object**
- [x] Load A+L  [x] Save A+S  [ ] Convert IFF/ILBM  [ ] Check Obj  [ ] Cut A+K  [ ] Copy A+C  [ ] Paste A+P  [x] Delete A+D
- Add > [x] Axis  [x] Sphere  [x] Ground  [x] Primitive  [x] Open Path  [x] Closed Path  [ ] Deform Tool  [ ] Font Object
- [x] Transformation A+T  [x] Join A+J  [ ] Merge  [ ] Skin  [x] Slice A+X  [ ] Fracture  [~] Split  [ ] Make Path  [ ] Make Closed Path  [x] Load DXF  [x] Save DXF
- Blobs > [ ] Generate Mesh  [ ] Blob Attribs  [ ] Persp Mesh Den  (names from the program file)
**Mode**
- [x] Pick Groups A+1  [ ] Pick Objects A+2  [~] Pick Faces A+5  [~] Pick Edges A+4  [x] Pick Points A+3
- [ ] Add Faces A+8  [ ] Add Edges A+7  [ ] Add Points A+6  [x] Add Lines A+9  [ ] Drag Points A+0  [ ] Hide Points (greyed outside point modes)  [ ] Edit Path
- Magnetism > [ ] On/Off A+M  [ ] Setup
- Pick Method > [x] Click (default)  [ ] Drag Box  [ ] Lasso  [ ] Lock
**Functions**
- [x] Attributes  [ ] Particles  [ ] Apply  [x] Mold A+E  [ ] Deformations  [x] Conformations  [ ] Applique  [ ] Wave  [ ] Latticize  [ ] Deform Tool  [ ] Snap to Grid  [ ] Taut
- Make > [ ] Make Sharp Edges  [ ] Make Soft Edges  [ ] Make Quick Edges  [ ] Unmake Quick Edges  [ ] Make Subgroup  [ ] UnMake Subgroup  [ ] Mk. Big Bone Subgrp  [ ] Mk. Sm. Bone Subgrp
- [ ] Set Edge Line  [ ] Fill to Edge Line  [ ] Smooth Edge Line  [ ] Quickdraw All/Toggle/None  [ ] Cycle Setup  [ ] Cycle Shuffle  [ ] Cycle Tranforms (sic)
- [ ] Quick Attributes  [ ] Smooth Fracture  [ ] Randomize Face Clrs  [ ] Apply Stage F/X  [ ] Smoothing Tool
**Pick/Select**
- [x] Pick All A+A  [ ] Home A+Z  [ ] Select Next A+N  [ ] Select Prev A+B  [ ] Pick Select  [ ] UnPick Select  [ ] UnPick Last  [ ] Sort  [ ] Find By Name A+V  [ ] Find Requester A+F
- [ ] Pick Subgroup  [ ] Unpick Subgroup  [ ] Pick Range  [ ] Unpick Range  [ ] Edge Filter  [ ] Pick Sharp  [ ] Pick More  [ ] Hide Unpicked  [ ] Unhide All  [ ] Unhide Subgroup
**States**
- [ ] States  [x] Group A+G  [ ] UnGroup A+Y  [ ] UnHook  [ ] ReHook  [ ] Freeze  [ ] Release  [ ] Release All  [ ] Constrain  [ ] Bones Subgrps  [ ] Bones Update  [ ] Strip Obj.  [ ] Cascade Group
- State Anim > [ ] Make  [ ] Free RAM  [ ] Play Once  [ ] Play Loop  [ ] Play Big  (names from the program file)
**Bottom buttons**: Ro Mv Sc Tw Sh Tp Pi Bn St Loc X Y Z Smo OK Can Shft | Coords ZI ZO Mag MS Hld Zone || NewMd Wire | Attrib Deform Strip | Rand | QRend Show

### Spline Editor (menus-spl.png)
- Project: editors, Quit, Undo, Preferences, Quick Render, Memory.
- Display: Coordinates, Grid On/Off, Grid Size, Redraw, Zoom In/Out, Set Zoom, Re-Center, Wireframe, Solid, Shaded, Perspective, Set Zone, Clear Zone, Load Backdrop, Clear Backdrop, Reset Views.
- Object: [ ] Load A+L  [ ] Save A+S  [x] Group A+G  [ ] UnGroup A+Y  [ ] Cut A+K  [ ] Copy A+C  [ ] Paste A+P  [ ] Add Axis  [ ] Load Font A+X  [ ] Add Points  [ ] Remove Points  [ ] Save Points
- Mode: [ ] Pick Group A+1  [ ] Pick Object A+2  [ ] Pick Knots A+3  [ ] Add Knots A+4  [ ] Knot Control A+5  [ ] Pick Method
- Functions: [ ] Delete A+D  [ ] Join  [ ] Fracture  [ ] Break  [ ] Make Line  [ ] Make Continuous  [~] Make Discontinuous
- Pick/Select: Pick All A+A, Home A+Z, Select Next A+N, Select Prev A+B, Pick Select, UnPick Select, UnPick Last, Pick More, Pick Fwrd, Pick Bkwd, Sort
- Bottom buttons: Rot Mov Scl Loc X Y Z OK Can Shift. Extrude/bevel requester strings in the program: Extrude Depth, Bevel Width, Extra Width, Bevel Depth, Extrude It, Front/Back Faces, No Bevel, Round, Route, Raise, Round2.

### Forms Editor (menus-fc.png, top row) -- second agent
- Project: Project, Detail, Cycle, Stage, Action, Spline Editor, Quit, Undo, Preferences, Quick Render, Memory.  Display: as Detail without NewMode.
- Object: New A+N, Load A+L, Save A+S, Snap to Grid.  Mode: Edit A+E, Add A+A, Delete A+D.
- Symmetry: Off A+0, Front view A+X, Right view A+Y, Both A+B, 90 degree A+C.  Select.  CrossSection: Select, Make Key, Unmake Key, Copy From, Cancel.

### Cycle Editor (menus-fc.png, bottom row) -- second agent
- Project (as above, with Forms).  Display (without backdrop and Reset Views).  Object: New, Load A+L, Save A+S.  Pick: Group A+1, Object A+2.
- Mode (not photographed; bottom buttons Add, Pivot, Twist, Move).
- Cell: First A+F, Last A+E, Next Key A+N, Prev Key A+B, Goto A+C, Next, Prev, Make Key A+K, UnMake Key A+J, Copy From, Remove, Snapshot, Load Pose.
- Animate: Make, Free RAM, Play Once, Play Loop, Play Big.  Bottom: Coords ZI ZO Grp Obj Add Pivot Twist Move.

### Stage Editor (menus-stg.png) -- second agent
- Project: editors, Save Changes A+S, Quit, Undo, Preferences, Quick Render, Memory.
- Display: as Detail plus Camera View, Lightsource View, View from Object, Camera lines, Light Lines, Quick Stage, Bluing, Specify Layers, Add/Remove Layer(s), Auto Load Backdrp.
- Object: Load A+L, Add, Rename, Delete A+D, Clone, Show Path Length A+P, Transformation A+T, Snapshot, Position Bar A+7, Alignment Bar A+8, Size Bar A+9, Camera (Re)track A+K, Reset Relative, Quickdraw All/Toggle/None, Attributes.
- Mode: Pick Groups A+1, Edit Path A+2.  Pick/Select: Home A+Z, Select Next A+N, Select Prev A+B, Pick Select, UnPick Select, UnPick Last, Find By Name A+V, Find Requester A+F.
- Path: Save Path, Split Segment, Delete Point.  Frame: First, Last A+E, Next, Prev, Goto A+C, Next Brk, Prev Brk.  Animate: Make, Free RAM, Play Once, Play Loop, Play Big.
- Bottom: Rot Mov Scl Loc X Y Z OK Can Shift | Coords ZI ZO CView Goto.

### Action Editor (menus-act.png) -- second agent
- Project: editors, Save Changes A+S, Quit A+Q, Undo A+U, Preferences.  Functions: Add A+A, Delete A+D, Info A+I, Cut A+K, Copy A+C, Paste A+P, Find A+F, Sort A+O, Cancel A+X.
- Window: Highest Frame #, Looping, rows CAMERA, GLOBALS, (new); tracks Actor, Posn., Align, Size, Assoc, F/X 1-4; buttons Add, Delete, Info, Cancel.

## Preferences editor (from any editor's Project menu; Editor menu in Project)
- [~] "Work on ..." tabs: Misc. Stuff, Rendering Presets, Function Keys, User Gadgets; "Editor:" Detail Forms Cycle Stage Action Spline; buttons Use, Cancel, Reset, Save, Last Saved, Save As, Load From.
- Misc. Stuff is a list of mnemonic / type / value / comment (PPTH, EDIT, QUIK, ... WARN, WRNO ...). All comments are in the program file: paths, flags, colours, ground size, grid size, startup editor, default attributes of new objects, "Number of points used for scanline perfect sphere" etc. Settings file: `imagine.config` beside the program.
