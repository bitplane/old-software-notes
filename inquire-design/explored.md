# Inquire Design 2.05: what was explored

## For the writer (most useful first)

Two explore passes (29 Dec 2026, wine 11). Tried: shapes, select, move/rotate/scale, properties, group, save/reopen,
export/import, Extrusion (straight, NURBS, rotational), a feature line, Mirroring, Copy/Paste/Duplicate/Delete/Undo,
Preferences (General), Milestone Manager (opened), Print, trial reminder. Wording of untried things comes from the
program's resources, their behaviour only from the help (`.chm`; `tools/help2txt.py`).

Traps to put in the guide:
1. **Save loses a Mirroring done after Save As** (finish pass, settled). Save As (also the first save of a new project),
   then Mirroring, then Save (Ctrl+S or Project > Save): a new `Projects/N.proj` appears but no new `.iv`; it still points at
   the unmirrored object (and its polygon total reads 0). Reproduced 4 times. Safe: Mirroring in a project that was **opened**
   (Ctrl+S and menu Save both wrote it), Save As instead of Save, or any later change that makes a new object (a Move after
   the mirroring saved the mirrored and moved shape). Move, Scale, Rotate and a colour change after Save As all saved.
2. **Press Tab over the viewer if dragging turns the view instead of drawing** (hand tool / selection tool).
3. In Extrusion click "View the Drawingplane" first, then "Switch" (positioning -> drawing).
4. **Extrusion makes walls only (no end caps), and a second closed loop is joined to the first by an extra wall**: a hole
   could not be made in one go.
5. **Export, Print and the tools are greyed until something is selected** (`Tools > Selection > Select All`). A plain click
   in the viewer did not select (seen once).
6. **IGES export refused**: "Export to igs not supported in this version!". `.rib` wrote an empty file, twice; `.inc` wrote an
   empty `.inc` plus a `.pov`. Export keeps axes and scale (DXF, OBJ, STL checked against the project mesh).
7. A project is `name.ipf` **plus** the folder `.name/`; copy both.
8. Registration Reminder returns every few minutes; its two buttons swap places. "You have 0 days left before the Trial Key
   expires and the program becomes inactive." It kept working. No key entered, clock untouched.
9. Undo is one step (greyed after one undo; help says a second Undo redoes). Delete (Ctrl+D) asks nothing.
10. Under wine the Open box says "File not found." for a full typed path: go to the folder, then give the name.

Finish pass (menus seen): Project, Display, Viewing (+ Views submenu), Windows, Tools and Tools > Manipulation menus, About.
Tools > Manipulation: Combine, Deform by Drawing (Ctrl+I), Interchange, Substitute, Exchange, Snap, Stretch to Fit (Ctrl+J),
Extraction, Glue, Polymesh Manipulation (Ctrl+Y), Simplify Polymesh, Smooth. With Cube1 + Sphere1 selected, Deform,
Exchange, Snap and Stretch are grey; Combine, Interchange, Substitute, Extraction, Glue, Polymesh, Simplify and Smooth
showed **nothing** when chosen (menu and button; twice). Open. Color tab: clicking the tab twice did nothing, wording from
resources only. Print Preview with a selection: nothing appeared. Message History: no window seen (twice).
Hidden Line draws like wireframe without back-face lines (seen once); Grid, Axes, Fog, Multiple Views, Parallel: clicked,
no visible change in this emulator (its view repaints only the upper part), so unverified.

Open: what each manipulation tool does (help only), Views/Display items' effect; Advanced Selection; New Model/Model Set;
Import Model Set/Item; viewer mouse use (help).

Help differs: format table lists Alias `.wire` import, not in the Import list; no help page on Extrusion.

Guide written: `../guide.md`; what it rests on and what to retry: `review.md`.

## Checklist  ([x] tried to completion, [ ] open; "res" = wording from resources)

### Project menu
- [x] New > Project (Ctrl+N): asks "Do you want to save the project?" (title "Building a new Project", Yes/No/Cancel).
- [ ] New > Model Set, New > Model (res; help: creates a new model)
- [x] Open... (Ctrl+O): type "InquireDesign Projects(*.ipf)". The project opens in the view; title becomes `C:\t\name.ipf - Inquire Design`.
- [x] Save (Ctrl+S): saves without asking. See trap 1: a changed object's mesh was not rewritten.
- [x] Save As... (Ctrl+A): name field, `.ipf` added. Writes `.ipf` and `.name/`.
- [ ] Import > Model Set... / Item... (res). [x] Import > Model...: dialog "Import File" with "Surface Import Options":
      "Surface Triangulation" Coarse–Fine, check "Create one Item for each Patch". Types, in order:
      InquireDesign (*.idi), OpenInventor (*.iv), IGES 5.3 (*.igs), Simple Polygons (*.raw), Pov-Ray (*.pov),
      Pov-Ray (*.inc), TrueSpace Caligari (*.cob), AutoCad (*.dxf), 3D-Studio (*.3ds), Stereolitography (*.stl),
      Alias|Wavefront ASCII object files (*.obj), Haines NFF (*.nff), VRML 1 & 2 (*.wrl), All files (*.*).
      A cube exported by the program came back from idi, iv, raw, pov, cob, dxf, 3ds, stl, obj, nff, VRML 1, VRML 2
      (`testdata/pictures/import_*.png`). `.inc` failed (empty file). `.igs` not tried (no file).
      A missing file gives "Inventor Read Error: Can't open file ... for reading."
- [x] Export... (Ctrl+E): needs a selection. Dialog "Export File": group "Geometry" (Polymesh, Surfaces (Nurbs),
      Cloud of points, Feature Lines, Slices), group "Curves" (Slicing axis X/Y/Z, Number of slices (10),
      "Control points per line" Coarse–Fine). For .idi all greyed (Polymesh ticked); for .iv Polymesh, Cloud of points,
      Feature Lines, Slices can be ticked, Surfaces (Nurbs) greyed. Types, in order: InquireDesign (*.idi),
      OpenInventor (*.iv), IGES 5.3 (*.igs), Simple Polygons (*.raw), Pov-Ray (*.pov), Pov-Ray (*.inc),
      TrueSpace Caligari (*.cob), AutoCad (*.dxf), 3D-Studio (*.3ds), Stereolitography (*.stl),
      Alias|Wavefront ASCII object files (*.obj), Haines NFF (*.nff), RenderMan Interface Bytestream (*.rib),
      Ascii Point Cloud (*.txt), Windows Bitmap (2D) files (*.bmp), VRML 1 (*.wrl), VRML 2 (*.wrl), All files (*.*).
      Existing file: "The File: "..." already exists! Overwrite it?" Only default Geometry settings were exported.
      The name box keeps the previous name. Help: right-click an object > Export does the same (not tried).
- [x] Print... (Ctrl+P), with a selection, no printer installed: "Before you can perform printer-related tasks such as page
      setup or printing a document, you need to install a printer. Please install one and retry." (`shots/v3.png`)
- [ ] Print Preview, Print Setup... (not run)
- [x] Milestones... (Ctrl+M): window "Milestone Manager": Name ("unnamed Project"), Date, a tree of boxes (two after one
      extra save), a text area, buttons Open, Delete, Close (`shots/v5.png`). [ ] Open/Delete not tried. Help: with "Use
      Milestones" on, each save makes a milestone; the first and the open one can't be deleted.
- [x] Preferences... (Ctrl+R), tabs General and Color, buttons OK, Cancel, Apply (`shots/v4.png`). General, as installed:
      "Automatically load last project on startup" (off); "Default Directory" `..\..\..\samples` with "..." button;
      "Use Milestones" (**on**); "Size of grid" 1; "Unit of" METERS; "Surface" slider Coarse-Fine (middle). Nothing changed.
      [ ] Color tab (help: Background, Default Material; Model/Group/Item selection; feature line colours).
      Help lists units mm, cm, m, km, inch, foot, yard, mile, point, nautical mile; they only label.
- [x] Recent File list: at the foot of Project, up to 4 seen ("1 mirrored_x.ipf" ...).
- [x] Exit (Ctrl+Q): asks to save when changed.

### Edit menu (all res/help)
- [x] Undo (Ctrl+Z): undid a Duplicate and a Delete; greyed after one undo.  - [ ] Cut
- [x] Copy (Ctrl+C) then Paste (Ctrl+V): no visible change (pasted in the same place, not selected); two objects were later
      written on save.  - [x] Duplicate (Ctrl+B): copy set slightly off and selected (`shots/u1.png`).
- [x] Delete (Ctrl+D): deletes the selection, no question.
- [x] Properties... (Ctrl+T): "Selection properties": Name (e.g. Cube1), Type (empty list), Fitness slider, Material:
      Ambient, Diffuse, Specular, "Emmisive" Color (drop-down palette and "Other..."), Shininess, Transparency;
      "Number of polygon: 48" (coarse Cube1), "Bounding box dimension: X: 1.000 Y: 1.000 Z: 1.000".
      Changed Diffuse Color to red, OK (`testdata/cube_red`). Other fields not changed.

### Tools menu
- Selection: [ ] Select Model, Select Group, Select Item (ticked by default)  - [ ] Unselect All  - [x] Select All
  (selection drawn red; grouped selection drawn orange)  - [ ] Advanced Selection... (res: From/To, "By Name", "By Type", Fitness)
  - [x] Group (two shapes > Group, then saved: `two_grouped`)  - [ ] Ungroup
- Manipulation: toolbox buttons, names from the status bar, left to right:
      row 1 "Combine selected objects", "Deform an object by drawing", "Create objects with Interchange", "Substitute objects";
      row 2 "Exchange objects", "Snap the selected item to another item", "Stretch objects to fit together", "Extract items
      from the selected object"; row 3 "Glue selected objects together", "Manipulate selected object's polymesh",
      "Simplify selected objects", "Smooth selected objects"; row 4 Move, Rotate, Scale, "Mirroring selected objects";
      row 5 "Build and manipulate Feature lines", "Insert simple shape", "Extrude objects from drawings".
      [ ] all but those below. Smooth opened only: toolbar slider rough-smooth with a green button.
- [x] Move: bar with X Y Z and "Units: METERS"; status "Drag and drop dragger for moving. Press Enter to accept or ESC
      to cancel." Typed X 2 + Tab moves at once; accept with the green Enter arrow on the toolbar.
- [x] Rotate: X Y Z, "Units: DEGREES", "Center Pt." X Y Z (0.500 for Cube1). Rotated Z 45.
- [x] Scale: X Y Z (1.000), METERS, check "Relative Scale", Center Pt. Scaled X 2.
- [x] Mirroring: select, button; "Select a plane to use as mirror"; three planes through the middle of the selection are
      drawn (change to Isometric to tell them apart); click one, it mirrors at once, no Enter. Facing the XY plane, a click
      picks that one (no visible change for an extrusion). `mirrored`, `mirrored_x`.
- [x] Feature Lines (Ctrl+F), with a selection: wireframe and a toolbar: "Select an existing feature line", "Create a new
      feature line by picking", "Draw a feature line", "Draw a mapped to mesh feature line", "Edit selected feature line",
      "Close feature line in progress", "Delete selected feature line", "Reverse direction of selected feature line",
      "Create feature lines by intersecting objects", box "Name:", slider "Edge detection angle", check "Work only with
      detected edges". Tried: picking (click mesh edges; the path fills in along the mesh), Close ("The feature line is
      closed."), name `belt` typed in Name + Enter, Return, Select (line turns red, name shown), Reverse (no visible change
      on a closed line), Esc to leave. Saved in the object's `.iv` (`feature_line`). Display > Feature Lines (Ctrl+L) shows
      it green. [ ] Draw, Mapped, Edit, Delete, Intersections, edge detection; matching mode (help).
- [x] Insert Simple Shape: dialog with list, preview, "Surface Triangulation" Coarse–Fine, OK/Cancel. List:
      Cone: InventorCone, Cone1-3, Trunc_Cone1-3; Cube: InventorCube, Cube1-3; Cylinder: InventorCylinder,
      Cylinder1-3; Ellipsoid: 1, 1_1, 1_2, 2, 2_1, 2_2, 3, 3_1, 3_2; Sphere: InventorSphere, Sphere1-2;
      Torus: 1, 1_1, 1_2 ... 3_2; Tube1-6. The shape goes into the current model. Cube1 spans 0..1; a sphere is centred
      on the origin (cube+sphere bounding box 1.5).
- [x] Extrusion (Ctrl+G). A grid plane appears, "Drawing plane positioning mode active.". Toolbar, left to right:
      "Switch between positioning and drawing mode", "Draw a freehand lineset", "Draw a NURBS curve", "Move vertices from
      drawing", "Insert vertex into drawing", "Delete vertex from drawing", "Connect end vertices from drawing", "Select and
      manipulate drawing", "View the Drawingplane", slider "Manipulation Range", "Toggle between translational and rotational
      sweep". Steps: View the Drawingplane, Switch, (Tab if a drag turns the view), draw.
      Freehand lineset: **each drag is one straight segment**; segments starting at the last end join; status shows
      "X: 0.500 Y: -0.505 (METERS)"; grid cell 0.1 m. NURBS: click the control points (4 tried).
      Return (lines turn green), Return (preview, "Extrude items.", slider "coarce"-"fine" [sic] "Surface Triangulation",
      status "Size: X: 0.503 Y: 0.503 Z: 0.101 METERS": X and Y read half the real size), Return (object made).
      Depth: change to Isometric, drag either red cone; each moves its own end. Default about 0.1 each way.
      Rotational: red axis at the plane's right edge; preview "Extrusion: 90.0 Degrees" with an angle dragger (not dragged).
      Result: walls only, no caps; two loops get joined by a wall. `extrude_loops`, `revolve_nurbs`, `boxline`.
      [ ] Move/Insert/Delete/Connect vertex, Select drawing, Manipulation Range, positioning the plane, axis.
      three times; gave a thin wall (`new/try/`). Rest open.

### Display menu (res)
- [x] Surfaces (Ctrl+U), [x] Wireframe (Ctrl+W); a freshly started program shows surfaces.  - [ ] Hidden Line (Ctrl+H)
- [x] Feature Lines (Ctrl+L)  - [ ] Fog  - [ ] Grid  - [ ] Axes

### Viewing menu
- [ ] Parallel  - [ ] 2-Point Perspective  - [x] 3-Point Perspective (default)  - [x] Isometric
- [ ] Views: Home, Top, Bottom, Front, Back, Left, Right  - [ ] Model Set  - [ ] Model (ticked)  - [ ] Multiple Views

### Windows menu (res)
- [ ] Toolbar [ ] Status Bar [ ] Message History (dialog "History": Clear, Close) [ ] Project Browser
- [ ] Selection Functions [ ] Manipulation Functions [ ] Create Bar

### Help menu
- [ ] Help Topics  - [ ] About Inquire Design... (save test: "v2.0.4.0, Copyright '97 - '99 Inquire Software Technologies AG")

### Pop-up menus (res)
- [ ] Viewer: Select..., Selection Mode (Models/Groups/Items), Cut, Copy, Paste, Duplicate, Delete, Import, Export,
      View -> Home, Properties
- [ ] Project browser: Select, Cut, Copy, Paste, Duplicate, Delete, New, Import, Export, View, Properties

### Other
- [ ] Left toolbox buttons (selection and manipulation icons; same commands as the menus)
- [ ] Create box: "Create new models", "Number of models", "Use Auto Scaling" (on), "Use Feature Lines", "Subdivide Mesh" (on)
- [ ] License Manager.exe (not run)

## Third pass (29 Dec): window 900x480, GrabPointer=N
- [x] Export of a red, moved cube in all 17 types; import of the 13 usable ones (testdata README). `.inc` is good when typed with extension.
- [x] Drag handles: Move X 0.430; Scale X 7.406 (saved); Rotate 19.7/4.6/7.4 (cancelled). Isometric view.
- [x] Toolbox 16-19 by status text: Mirroring, Build and manipulate Feature lines, Insert simple shape, Extrude objects from drawings.
- [x] Smooth, slider at "smooth", green button, green arrow, save: cube1_coarse points within 0.49..0.51. (At "rough": mesh unchanged.)
- [x] Simplify at "coarse" on cube1_fine: 11532 -> 9250 triangles, 1-3 min.
- [x] Windows > Message History: window "History", Clear / Close.
- [ ] Polymesh: after clicking Move Vertex status "Select vertex to move !"; click on a corner vertex and drags: mesh unchanged.
