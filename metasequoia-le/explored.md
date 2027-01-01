# Metasequoia LE 2.1a: what has been explored

## For the writer
Two explore rounds done; **enough to write the guide**. Round 2 was all with basic mode off.

Tried (effect seen): the command panel's Select (Normal, Joined face, Belt), Rect, Rope, Move, Scale, Rot (mouse and typed),
UV, Map, Primitive, Create, Invert, Extrd, Pull, Bevel, Magnet, Wire, Knife, Blob, Paint, View (Zoom); most of Selected;
all of Object except UV-Wrapping; Attribute hide/show and Fit to view; Insert; SUF/DXF/COB brought back; material save/load;
a worked model, built twice (identical files) and reopened after a restart.

From the program's texts only (Japanese `help/`, `Data/English/*.txt`): free LE lacks vertex colour and surface weight
(so no Wgt / V-Clr buttons), four-view display, background-image display, 3DS etc. input, LWO/3DS/VRML/OBJ output,
standard plug-ins and the plug-in SDK: these are in the shareware Metasequoia (`help/shareware.htm`). Paint panel menu items.

Open: Attribute Fix/Unfix (one try: with all selected a drag still moved the "fixed" face; unclear), Fix selection, Store,
Restore, center of rotation; Edit menu's invert/current object/current material/Lock selection; Cut, Copy, Paste, set material
to faces, Symmetry (greyed); Flatten and Align vertices (dialogs seen, not applied); UV-Wrapping; Del, Mat click tools; Wire
"make triangle" and "swap"; View tool Move/Rotate/Perspective/Dolly; the View menu's Show... toggles; Grid and Set View values;
Edit panel, Object panel Misc; Help menu entries; whether a normal Exit keeps the renderer; DXF import orientation fix.

Traps:
- "Now basic mode is set." at first start: File > Basic mode to untick. **A normal File > Exit keeps basic mode off and the
  window maximised** (seen at the next start); ending the program by force does not.
- A new primitive is left selected, so clicking one of its faces *unselects* it: press Ctrl+D first.
- **GDI** (default renderer) draws wireframe only; click GL (or MQR, D3D) in the View panel.
- **Our DXF export comes back inside out** with the DXF Import defaults; ticking "Flip Right and Left" did not cure it (one try).
  SUF and COB come back right.
- Paint changes the view, but Paint panel > File > Save to File was greyed: the painted bitmap stayed unchanged on disk.
- "Set background images" takes a path, but LE shows no image (see above).
- "Document has changed..." has Yes as default. SaveAs remembers the last type.
- Ctrl+Z after a move leaves nothing selected. With Move/Scale/Rot, drag on the selected thing; a drag on empty space unselects.
- Extrude faces: "Select side" is ticked at first; the program remembers it off for the rest of the session.
- The status line stays Japanese for some tools (Bevel "L :辺の選択"; Wire's edge removal).
- Patch, mirroring and lathe are display attributes; the mesh changes only on Object > Freeze.

## Worked first model (a square cup, about ten minutes)
Done twice, the second time from these steps: the two files were byte-identical, and cup.mqo opened after a restart
(shots/round2-worked-model.png; testdata/cup.mqo). Positions are for a maximised 1024x768 window.
1. Start Metaseq.exe. If "Now basic mode is set.", press OK, maximise, File > Basic mode (untick). In the View panel click **GL**.
2. File > New. Command panel: **Primitive**. In the Primitive panel click the cube (top row, middle), then **Create**.
3. Command panel: **Select**. Press Ctrl+D, then click the middle of the top face (top right shows F:1).
4. Selected > Extrude faces (Ctrl+E): Type **Normal**, **Offset 0**, untick **Select side**, OK.
5. Command panel: **Scale**, then **Number** in the Scale panel. With **Proportionally** ticked type **0.8** in X, press Tab
   (Y and Z follow; leave Center as offered, 0 / 100 / 0), OK.
6. Ctrl+E again: **Offset -160**, Select side still unticked, OK. The box is now a cup.
7. Ctrl+M (Material panel): **New**, **Prop**. Type **H 200**, **S 70** (V stays 100), OK. Ctrl+M closes the panel.
8. Object > **Attach current material to non-material faces**: the cup turns blue.
9. Object > **Mesh smoothing**, Segment **4**, OK: the cup is rounded.
10. File > SaveAs, name **cup**, type Metasequoia Document (*.mqo). File > Exit.
11. Start again, File > Open, **cup.mqo**.

Checklist from the menus on screen and `Data/English/*.txt`. `[x]` tried to completion, `[ ]` open. Shots in `notes/shots/`.
Sources: "file" = the program's own resource files; everything else was seen on screen.

## A. File menu and System panel (shots: menus-file-attribute-object-panel.png, saveas-types.png)
Menu: New Ctrl+N, Open Ctrl+O, Save Ctrl+S, SaveAs, Insert Ctrl+I (not in basic mode), Configuration, Basic mode, Latest Files, Exit.
- [x] New: empty "[Untitled]" document with one object "obj1". The current tool and view are kept.
- [x] Open: Windows file dialog, type "All supported files" (file: mqo suf dxf lwo 3ds rok cob obj). Only .mqo tried.
- [ ] Save (Ctrl+S)
- [x] SaveAs: types in J. Title becomes "Metasequoia [C:\d\name.mqo]".
- [x] Insert (Ctrl+I): pick a file; if a name clashes, "Overwrite Object" / "obj1 already exists.": Merge, Create as new
      object, Merge all, Create as all new objects. Merge: one object, 18 v 22 f.
- [ ] Configuration (seen tab by tab, nothing changed): Screen (Language, Style, Command Panel left/right/off, Status bar,
      "Show in main window"), View (preview colours, point size), Preview (Direct3D and OpenGL options, max texture 512),
      System (Max Undo 100, Max memory 8.0 MB, Tex/Alpha/Bump folders, drag-and-drop, import size multiply/divide, Relate File
      MQO DXF LWO SUF: don't), Mouse (R = Rotate view, M = Move view, R+L = Zoom, cursor, wheel 1.60), Action (XY/XZ plane,
      unselect on empty click, pick distances vertex 7.2 line 6.4, view speed 100, centre of rotation "Fix", symmetry 5.00),
      Keyboard (F1 Left, F2 Top, F3 Front)
- [x] Basic mode: tick off shows all commands.
- [ ] Latest Files   - [x] Exit: ends the program; basic-mode off and maximised window are remembered.
- [ ] System panel (collapsed bar at top left): Open Save SaveAs Insert Config DocInfo ObjPanel ObjProp MatPanel MatProp (file)

## B. Edit menu (menus-edit-selected-view.png)
- [x] select all Ctrl+A; unselect all Ctrl+D; Undo Ctrl+Z (undid a move, selection cleared).
- [ ] Redo Ctrl+Y, invert selections, "... in a current object" (Ctrl+B), "... in a current material", Lock selection (Space)
- [ ] Edit panel: Sel All, Unsel All, Sel Obj, Sel Mat, Hide, Show, Fix, Unfix, Store 1-4, Restore 1-4 (from resource file)

## C. Attribute menu
- [x] Hide selected faces Ctrl+H: top face of a box disappeared (edges stay); Show hidden faces Ctrl+G brought it back.
- [x] Fit to view Ctrl+F: with the top face selected the view centred on it.
- [ ] Fix / Unfix selected faces and vertices: one try, unclear (see For the writer). Hide unselected Shift+Ctrl+H, Fix
      selection, Store selection >, Restore selection >, Set center of rotation Ctrl+W: not run.

## D. Selected menu (greyed until something is selected)
- [x] Delete (Del): top face removed, its 8 vertices stay (box_delface).
- [x] Invert: vertex order reversed (box_inverted). double side face: 6 to 12 faces (box_doubleside).
- [x] Extrude faces (Ctrl+E): dialog "Extrude faces": Type Normal/Bevel, Offset 10.00, "Select side". Top face, 10: top at
      y=110, 8 to 12 v, 6 to 10 f (box_extrude). Negative offset pushes in. Offset 0 then Scale makes an inset.
- [x] Mirror: dialog "Mirror", buttons YZ / ZX / XY. YZ on a whole centred box: a mirrored copy on top, 16 v 12 f.
- [x] Move faces to a new object: top face: two objects, 8 v/5 f and 4 v/1 f (box_moveface).
- [x] Merge two triangles: two triangles selected (click, Shift+click): one quad.
- [x] Triangulate selected faces: 6 to 12 faces (box_triangulated).
- [x] Join vertices (Ctrl+J): two top vertices picked with Rect: joined at the midpoint at once, no dialog (7 v).
- [x] Round: dialog "Round", "Length" 10.00: all of a box: 24 v, 26 f, chamfered edges (box_round).
- [ ] Align vertices: dialog only: rows X Y Z with Min, Max, Position and Apply tick. Flatten: dialog only: "Weight" 0.50,
      slider Rough - Flat.
- [ ] Cut Ctrl+X, Copy Ctrl+C, Paste Ctrl+V, set material to faces, Symmetry Ctrl+R (was greyed)

## E. Object menu (acts on the current object)
- [x] Freeze: dialog "Freeze", Attribute: Patch, Mirror, a third box. Mirror: box with Joined mirroring 16 v 12 f
      (mirror_frozen). Patch: Spline Type2 box 8 v/6 f to 98 v/96 f (box_spline2_frozen).
- [x] Shift the position: dialog "Shift Position": Bounding Box Min/Max/Size; Action "Move center to 0" / "Move min to 0" /
      "Move max to 0"; Axis X Y Z. "Move min to 0" put the box from 0 to 200.
- [x] Join closed vertices: "Closed distance" 0.00, "Apply selected parts only"; on the mirrored copy:
      "8 vertices have been joined."
- [x] Delete overlapped faces (after that): "6 faces were deleted."
- [x] Unify faces: on a double-sided box "6 faces were deleted."; with none: "No both sides of face exists in current object."
- [x] Align faces: on a box with one inverted face: "1 faces were inverted."
- [x] Reduce polygons: "Vertices after reduction" (slider, 57): sphere 58 v/64 f to 57 v/110 triangles (sphere_reduced).
- [x] Mesh smoothing: "Segment" (4 offered): box 8 v/6 f to 98 v/96 f (box_meshsmooth).
- [x] Attach current material to non-material faces: all got the current material (mat, cup).
- [ ] UV-Wrapping: only opened: tabs Cylindical [sic], Spherical; Center Point X Y Z, Height 100.00

## F. View menu, views, lighting
- [x] Document Information: counts of objects, materials, vertices, faces; ambient colour, light direction.
- [ ] Set View: opened: Head -30.0, Pich 30.0, Bank 0.0, Zoom 0.500 x 1, Pers slider; "Call this menu with shift button, and the
      view will initialize."; Initialize restored a lost view. Values not changed.
- [ ] Grid: opened, "Set Grid": Interval 10, Applied Axis X Y Z; Mesh Size 500, Interval 50, "Auto interval of mesh" (ticked)
- [x] Set background images: "Set Background Image", path field, Load, View (dialog drawn cut off: only the Pers row).
      Loaded check.bmp, OK: no image shown.
- [ ] Show precisely (ticked), Show textures (ticked), Smooth shading, Show only faces in a current object, Show only lines and
      vertices in a current object, Show selected parts only, Lines overwrite faces
- [x] Renderers GDI, MQR, D3D, GL (renderers-gl-mqr-d3d.png). F1 side view, F2 top view (Keyboard tab: F1 Left, F2 Top, F3 Front).
- [ ] YZ ZX XY mesh, Ax, per-view Pt Ln Fc Si Fr Img, Lighting panel, the three view icons; right/middle-button view control (help:
      right drag rotates, middle drag moves, right then left zooms)

## G. Command panel: edit
- [x] Select: side panel Normal / Joined face / Belt / CurObj. Click = one face (F:1), Shift+click adds. Joined face: all 6 (F:6).
      Belt: click an upright edge: the 4 side faces (F:4). CurObj not run.
- [x] Rect: drag a box: V:4 F:1. Status "L=Set range  Shift+L=Add selection  Ctrl+L=Subtract selection".
- [x] Rope: freehand outline: 3 vertices selected.
- [x] Move: panel Rel / Abs, X Y Z, OK. Typed Y 50: box moved up 50. Drag on the selection: moved, fields show the amounts.
- [x] Scale: panel Proportional, Screen, X, Y, Z, Number. Number: "Scale" dialog, Scaling and Center per axis,
      "Proportionally". X 0.5: box_scale_x05. Drag: scaled 1.35 all round. Single-axis buttons not run.
- [x] Rot: panel Trackball, Screen, X-axis, Y-axis, Z-axis, Number. Number: "Rotate" dialog, three axis pictures, Angle, Center.
      Y 45: box_rot_y45. Drag: free (trackball) rotation.
- [x] UV ("UV Edit"): ticks U, V; fields U, V; OK. All selected, U 0.25: every U moved by 0.25 (mat_uv_u025).
- [x] Map ("UV Mapping"): shapes plane, cylinder, sphere; Select face, Move, Rotate, Scale, InvU, InvV, Fit selected, Fit CurObj,
      OK, Property, Realtime. Cylinder, Fit selected, OK: new UVs (mat_map_cyl). Others not run.
- [ ] Edit Option buttons X Y Z W S Pt Ln Fc Rc Rp CObj Grid Sym; "Sel Lock"

## H. Command panel: face, lines, misc
- [x] Primitive (key P; "L=Put primitive"): 9 icons, Property, X Y Z, Create. One Property tab per shape
      (primitive-dialogs.png), all with "UV-Mapping", "Attach current material" (on), "Create as new object" (off).
      Defaults and saved mesh: Flat 200, 1 face. Box 200, "Cube", 6. Sphere U8 V8 R100, 64. Cylinder U8 V1 R100 H200, 24.
      Torus U8 V8 80/100, 64. Tube U8 V1 80/100 H200, 32. Cone U8 V1 R100 H200, 16. Rounded box 182. Rounded cylinder 88
      (dialog says 80). X 150 in the panel puts the box at x=50..250. The new shape is left selected.
- [x] Create: Front/Back/Both, Line/Tri/Face, Undo, X Y Z, Add; "L=Add vertex Ctrl+L=Snap to the nearest vertex R=Cancel".
      Line (profile) and Tri (triangle) made. Face, Both, Undo, Add not run.
- [ ] Del (click tool): not run.
- [x] Invert (click tool, "L=Invert face"): clicked front face turned inside out.
- [x] Extrd: panel Normal / Bevel, "L+left/right=Extrude face". Bevel, drag on top face: raised, narrowed top
      (box_extrude_bevel). Normal drag not run.
- [ ] Mat: not run.
- [x] Pull: "L=Select line", drag from an edge: a new quad grows from it (10 v, 7 f).
- [x] Bevel: click an edge, width field, OK. Front upright edge, 30: flat strip; holes left at the corners (help says so and
      points to Selected > Round) (box_bevel).
- [x] Magnet: 4 falloff shapes, "Only selected", "Joined distance", "Range" 100.00, Set Range. Drag a vertex: at range 100 only
      it moves on a 200 box; at 300 its neighbours follow.
- [x] Wire: 5 picture buttons = (help) make triangle, split rectangle, insert vertex on edge, swap two triangles' edge, remove edge
      to make a rectangle. Run: split (drag the diagonal, 7 f), insert (click an edge: 9 v, 10 f), remove (click diagonal: 6 quads).
- [x] Knife: "Cut with a knife" (drag right across; faces split along the line), "Cut straight faces" (drag from an edge to the
      opposite edge; neighbouring quads cut too), "Erase chained lines" (click a cut line: undoes it).
- [x] Blob (blob-panel.png): sphere blobs merge; Polygonise, "Interval of Grid": new mesh object, blob gone (blob_two,
      blob_polygonised). Other shapes and buttons not run.
- [x] Paint: Paint panel opens (menus File, Edit, View; Brush, Palette, Color, zoom), asks "Are you sure to begin drawing?",
      Yes, drag on the model paints the texture ("L=Paint Shift+L=Spoit color"). File: Reload from File; Save to File, Resize,
      Scroll, Effect greyed. View: "Realtime update".
- [x] BkImg ("Transform background-image"): selectable; nothing to move, as LE shows no background image.
- [x] View tool: Zoom, Move, Rotate, Perspective, Dolly; Zoom drag up zooms in (far enough to fill the screen). Others not run.
- (none) Wgt, V-Clr, Twist, Lattice: in the resource file, no button in LE.

## I. Panels: objects, materials
- [x] Object panel (Ctrl+Q): New, Clone, Delete, Prop, Misc; one row per object (eye, lock, name). Only Prop used.
- [ ] Object panel Misc (file): Show only current, Show all, Lock non-current, Unlock all, Merge all
- [x] Object Property (object-property.png): name, colour swatch, Visible, Lock; Patch Flat / Spline Type1 / Spline Type2,
      Segment 4; Mirroring None / Separated / Joined, Restrict distance (100.00), Axis; Lathe tick, Seg. 12, X/Y/Z;
      Smoothing "E" tick, Angle 59.5; counts Vertices, Faces, Lines, Triangles, Quads, Patches.
      Tried: name, hidden, locked, both splines, both mirrors (axis X), smoothing off, angle 30, lathe on a line (Y).
      Colour, restrict distance, other axes, segment values: open.
- [x] Material panel (Ctrl+M): New made "mat1"; Prop opens Material Property (material-property.png): name, alpha 1.00,
      diffuse 1.00, emission 0.25, specular 0.00, power 5.00, ambient 0.25; colour wheel HSV, "Color library"; tex / alpha /
      bump each with Ref and Show. Tried: S=100 (red), alpha 0.5, tex = check.bmp typed by name.
- [x] Material panel Misc: Delete unused materials, Delete all, Load from file, Save to file (*.mqm), and one unreadable item.
      Saved lib.mqm, New document, Load: mat1 back. Clone, Delete not run.
- [ ] Paint panel (Ctrl+P), Edit panel

## J. Files: import and export dialogs (export-options.png), all from mat_tex.mqo, defaults accepted
Brought back with Open into a new document (from a plain box): SUF ("SUF Import", Axis DoGA CGA System, Flip ticked)
correct; COB ("COB Import", x 2 digit, trueSpace) correct; DXF ("DXF Import", Axis blank, Flip unticked) inside out.
Each import dialog: Size, Multiply, digit, "Move to center", Axis, Swap, Invert, Flip Right and Left, Invert Face.

Every export dialog: Multiply and "x 0 digit", Axis preset, Swap XY/YZ/ZX, Invert X/Y/Z, "Flip Right and Left", "Invert Face".
- [x] .mqo Metasequoia Document
- [x] .suf DoGA CGA System: x1.000; Attribute file (on, also writes .atr), Normal (Smooth) on, UV Mapping on
- [x] .dxf AutoCAD: x1.000; "Object's name is exported as a layer" off, "Triangle have four points" off, Return code LF / CR/LF (on) / CR
- [x] .cob Caligari (binary): x0.0100; Texture folder C:\mq\Texture\ (the program's), Bump folder, Unit cm; "Mappings are saved as link only."
- [x] .x Direct3D Retained Mode: x0.0100; Normal vector off, UV Mapping off
- [x] .sce SoftF/X: x1.000; UV Mapping off, Texture folder
- [x] .rds Ray Dream Studio: x0.100; UV Mapping on
- [x] .pov POV-Ray: x1.000; Object "pov" or "inc" (a run with "inc" chosen wrote a scene file that #includes NAME.inc)
- Not offered by SaveAs: lwo, 3ds, obj (the resource file has option texts for them; full Metasequoia only, presumably)

## K. Help (menu: Index, About, Homepage; none run)
- [ ] HTML help in `help/` (mostly Japanese, some `help/english/`); `help/command/*.htm` explain each tool and were used above.

## Shortcut keys (from Data/shortcut.txt; only P tried)
S Select, R Rect, G Rope, V Move, Q Scale, C Rotate, U UV, P Primitive, F Create, D Delete face, I Invert, E Extrude,
M Material, H Pull, B Magnet, K Knife, W Wire, X view move, Z view zoom, A view rotate.

Seen in the pictures: Separated and Joined mirroring of a box clear of the mirror plane look the same.
