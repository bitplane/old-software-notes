# Explored: RoadEng 3.138 (first explore round, 29 December 2026)

## For the writer

### Writer's session: finish stage (FreeWare mode Terrain, TWOFEAT.TER; shots f07-f21 in the work folder)
- [x] Edit > Select Feature(s): All, By Layer..., By Name..., By Range..., By Boundary..., By Property.... All selects both
  features (magenta).
- [x] Edit > Modify Selected Feature(s) (FreeWare): Properties... Ctrl-E, Labels..., Linetypes... Ctrl-L, Move/Size Ctrl-M,
  Duplicate Ctrl-D, Move/Size/Rotate..., Shuffle Display Order >, Break >, Join Two Features Ctrl-J (greyed), Reverse/Close...,
  Interpolate Points..., Shape..., Intersect with Current Feature. No Buffer item in FreeWare mode.
- [x] Move/Size/Rotate: "Move/Size/Rotate the selected features": Move Distance X Y Z, "Size as percentage of current size"
  X% Y%, Maintain aspect ratio, "Rotation parameters" Degrees, X origin, Y origin (preset to centre of selection, 60/40).
  Degrees 90: turned counterclockwise; end point (120,80) became (20,100).
- [x] Edit > Modify Current Point: Coords..., Comment..., Labels... Ctrl-G, Symbols... Ctrl-W (last two greyed while the
  Status window, not the Plan window, was the active one).
- [x] File > Print Preview Active Window: "Plot multi-page montage? Choose NO to plot current page only." No shows the page
  ("TERRAIN Plan", "Scale 1:5000", "P. 1", file path, date); buttons Print..., Next Page, Prev Page, Two Page, Zoom In,
  Zoom Out, Close. Print... asks the same montage question again (cancelled, so what follows is not seen).
- [ ] Volumes, profile of a drawn line (both demo mode), Location vertical curves and Multi-Plot: left, the stage's call
  limit was reached.
- Guide written (`../guide.md`), its three first jobs followed; see review.md.

### Third round (Terrain demo mode, import; read this first, it overrides older lines below)
**Two Terrain modes.** Normal start is *FreeWare mode* (Mapping and Drafting + Import only; saves .TER). *Demo mode* is
switched on in Module > Setup... > Menus... ("Menu Customization"): click a group marked "(Demo mode only)", tick
"Select function", OK. Prompt: "This configuration will cause the program to revert to Demo Mode.  You will not be able
to save changes. Do you wish to continue?" OK, OK in Setup. No restart needed; the menus change at once. We did not tick
"Save As Default for all Modules": after a restart it was FreeWare mode again.
Groups in list order: Mapping and Drafting (on), Digitizing, Import (on), Export, Mult-Plot Output Sheet Generation,
Profile Window, Profile Drafting and Design, Surface Generation and Contouring, Volume Calculation and Reporting, Cable
Analysis, Enhanced Mapping and Drafting. We turned on all but Digitizing.

| | FreeWare | Demo (all but Digitizing) |
|---|---|---|
| File | no export items | adds Export Feature(s)..., Export Active Window Drawing... |
| Edit | no model/volumes | adds Calculate Terrain Model..., Volumes (Calculate..., Display... greyed); Copy to Clipboard gets a submenu |
| Menu bar | File Edit View Module Window Help | adds Cable Analysis |
| Window > New Window | Plan | Profile, Plan, Status (greyed), Cable Data, Multi-Plot |
| Save | works | "Demonstration mode: save not allowed." |
| Export Feature(s) | absent | "Demonstration mode: save not allowed." |
| Export Active Window Drawing | absent | "Demonstration mode: print/plot not allowed." |

So **neither mode writes any export**, and nothing made in demo mode (model, contours, profile) can be saved. Do the
drawing and import in FreeWare mode and save before switching. There is **no 3D view** in Terrain (none in menus, help
or resources); "(3D)" in a profile window title marks a feature with elevations.

- [x] **File > Import... (FreeWare mode).** Dialog "Import": list (Softree-Terrain File, Softree-Terrain ASCII
  (ID,Stn,X,Y,Z,Comment), Softree-Map Document, Softree-Traverse Document, DXF Import File, Bitmap Image Files, ASCII
  (X,Y,Z,comment), ... more; all defined in C:\ROADENG\FILEINP.PRM), "Options for current selection": Options...,
  Coordinates..., Import from clipboard; "Save All Options as Default". "ASCII (X,Y,Z,comment)" opens a file box for
  *.ASC; a typed path to PTS25.TXT (lines like `20,0,105`, CR LF) worked. Result: **one unconnected feature "PTS25-0"**
  named after the file, 25 points, Status Length 729.8. Saved as PTS25.TER, reopened after a restart
  (`../testdata/PTS25-reopened.png`). Help: coordinates with more than 6 significant digits must be reduced.
- [x] **View > Active Window (Plan) Options** "Plan Window Options": Scale (default 5000.0), Rotation (deg) 0, Fixed
  Window, Scroll Bars, North arrow, Tin Points, Labels, Grid, Snap to point, Snap to grid, Background, Triangles
  None/All/Boundary, General Options.... Scale 1000 + North arrow + Grid gave grid figures like "20:E", "40:N".
- [x] **Edit > Calculate Terrain Model...** "Terrain Calculation": Calculate triangles, Calculate contours, Remove all
  existing contours, Calculate surface properties (greyed); TRIANGLES Maximum side length 5000.0, Minimum 0.50, Point
  Selection...; CONTOURS Interval 1, Start 100, End 121 (filled from the data), "Calculated range: 100.0 120.0",
  Smoothing (0.1), Labeling: First label space (mm.) 20.0, Next 80.0, "NOTE: Set Plan Window scale to output scale".
  Tick Calculate contours first, the fields are greyed until then. Interval 5 + Labeling drew contours 105, 110, 115
  with labels (`../testdata/demo-contours.png`). View Options > Triangles All shows the TIN dashed
  (`demo-triangles.png`; in that picture some contour segments are not drawn, not investigated).
- [x] **Window > New Window > Profile**: window "PTS25-0 (3D) (Current Feature) - Profile:1", elevation against distance
  along the feature (for unconnected points: dots only). Choosing a profile window from the Window menu and F5 did not
  change which feature it showed; after drawing a 2D line across the hill a profile of *that* line was **not** obtained
  (open).
- [x] Module > Setup... "Edit Symbols...": tabs Symbols / Symbol items / Text items; Description, Existing symbols
  (Square, Cross, Circle, Triangle, Square /w Cross, Circle /w Cross, ...), New, Duplicate, Delete, Shift up/down,
  Save..., Open..., Rotatable, Sizeable. New enables Symbol items (Add, Available symbols, Scale, Perp. Offset (mm),
  Thickness (mm), Filled, New, Edit..., Delete). Built-in ones have Delete greyed. Files: Normal.sym. (Cancelled.)
- [x] "Edit Linetypes...": tabs Line types / Line items / Symbol items / Text items; "0 - solid", "1 - dash", "2 - dot",
  "3 - dash-dot", "4 - dash-dot-dot", "5 - thick (medium)", ...; Duplicate, Delete, Shift, Save..., Open.... File
  Normal.lin. (Cancelled.)
- [x] Edit menu in demo mode (also): Undo shows what it will undo ("Undo Coordinate"); Modify Current Point: Coords...,
  Comment..., Labels... Ctrl-G, Symbols... Ctrl-W.
- [x] TRAV1.DB1 reopened in Survey/Map after a restart: table intact (`../testdata/TRAV1-reopened.png`).
- [ ] Still open: Volumes > Calculate (two tries to click it did not open a dialog; help only), Print to file / Print
  Preview in Terrain (not tried; Export Drawing is refused, printing is expected to be too: help says demo mode disables
  hard copy, FreeWare printing untested), Select/Modify Selected submenus (move, rotate, break, join, buffer), mouse
  drawing modes, Edit Labels, Multi-Plot, Cable Analysis, Magnification; Location vertical curves and Multi-Plot.

Traps (third round): in coordinate fields a double click does **not** select the old text (typing "80" gave X 8040);
press End and Backspace first. A File > recent-files number may not be the file just saved if the program was not exited.

### Earlier rounds
Menu lists below are from the program's resources; descriptions of untried items must come from the help
(`tools/hlp2txt.py`, see how-to.md). `[x]` tried (at least the dialog seen, what it shows is written), `[ ]` open.

**Second round (same day): Location editing, a traverse from start to finish, BOXV1.RD.** Terrain demo groups,
import, contours, the other Terrain Edit/Modify/View commands, Terrain printing and the TWOFEAT.TER reader failure
were **not** tried (the round ran out of tool calls).

**What each program refuses without the key (exact wording)**
- Survey/Map: map print (ctrl+P) "Demonstration mode: print/plot not allowed."; Save As Softree ASCII
  "Demonstration mode: this function not permitted."
- Location: Save "Demonstration mode: save not allowed."; Print Plan, the Print button in Print Preview, Export Plan
  Drawing, Export Profile Drawing, and Export Data to Ascii (to File or Clipboard) all "Demonstration mode:
  print/plot not allowed." Print Preview itself and Save Screen Layout work.
- Terrain: "FreeWare mode": menu items are missing rather than refused (list below). No message was recorded.
- Help (Location): no hard copy, at most 12 stations, no saving of design work. The 12-station limit was not seen:
  the sample with far more stations opens and edits.

**Plan for the guide (one guide, three programs)**
1. What it is, the three programs, Module menu, running without the key (the list above), installing.
2. Survey/Map: type a traverse (Tab order below), side and radial shots, area and closing, map and its options,
   saving (.DB1 set, Ver 1 .RD, .MAP, DXF).
3. Location: new design from a traverse, windows, grade in Profile, alignment in Plan, curves, offsets, templates,
   culverts, preview; say first that a design cannot be saved.
4. Terrain: drawing features by keyboard, formats and labels, .TER; demo groups and import from the help.
5. File formats (format.md), traps. Extract the four .HLP files (tools/hlp2txt.py) for every menu not tried.

Most useful, verified:
- **No hardware key: what works.** Survey/Map saves .DB1 traverses, Ver 1 .RD, maps .MAP and DXF, but "Softree ASCII
  (.ASC)" gives "Demonstration mode: this function not permitted." Terrain runs in **FreeWare mode**: only the groups
  "Mapping and Drafting" and "Import" are on, and it saves .TER. Location loads and shows designs but refuses Save As
  ("Demonstration mode: save not allowed.") and Export Profile Drawing ("... print/plot not allowed.").
- Terrain: typing coordinates (Draw New Feature > Keyboard) gives exact drawings. Saved files reopen after a restart.
- In FreeWare mode the Terrain menus simply lack items: File has no Export Feature(s)/Export Drawing; Edit has no
  Append, Calculate Terrain Model, Volumes; no Options or Cable Analysis menus; Window > New Window offers Plan only.
- Module > Setup > Menus... ("Menu Customization") lists the groups; Digitizing, Export, Multi-Plot, Profile Window,
  Profile Drafting and Design, Surface Generation and Contouring, Volumes, Cable Analysis, Enhanced Mapping are
  "(Demo mode only)". Help: once one is chosen nothing can be saved and you cannot switch back. **Not tried.**

Traps: opening with unsaved changes prompts; changing a feature's format asks "Do you wish to reset point formatting";
Location warns "Station 280.0 turn > 90deg, horz alignment not supported near this hub." for our box traverse; Calculate
Area on an unclosed traverse first warns "area calculated for traverse that is not closed."

Open, in order: Terrain demo groups (terrain model, contours, profile, volumes; back up the INI files first, a copy of
the untouched ones is in the work folder `inibak/`); Import types; Edit > Select/Modify (move, rotate, break, join,
buffer); View options; Terrain printing / print to file; TWOFEAT.TER in the reader; Location Assign ... dialogs,
vertical curves, Multi-Plot, Auto Balance; reopening TRAV1 after a restart.

## Terrain
Pictures: `../testdata/reopened-terrain-*.png` (saved files); dialog shots stayed in the work folder `shots/`.

### File
- [x] Clear (empties to "untitled")  - [x] Open (ctrl+O, "Terrain model to retrieve:")  - [ ] Save
- [x] Save As ("Terrain model save name:", type "Terrain File (*.TER)"; overwrite asks "file already exists. Do you wish
  to write over it?")  - [ ] Delete File(s)  - [ ] Import (help: Terrain, Terrain ASCII, Map, Traverse, DXF, bitmap,
  ASCII XYZ ...; a traverse import worked in the save test)  - [ ] Retrieve / Save / Delete Screen Layout
- [ ] Print Active Window  - [ ] Print Preview  - [ ] Printer Setup  - [x] Recent files  - [x] Exit (alt+f x)
- [ ] Export Feature(s), Export Active Window Drawing (demo group)

### Edit
- [ ] Undo (ctrl+U; greyed after open)
- [x] Digitize/Draw New Feature (ctrl+F): "New feature properties": Name (default "feature"), Display, Connected,
  Elevations, Breakline (adds Spacing, default 10.00), Negative Area; buttons Draw, Keyboard, Cancel.
  Keyboard opens "Modify Current Point Coordinates": list Pt. X Y Z Comment; fields X Y Z, Comment; Update List, Add,
  Delete, Prev, Next; "Survey Format", "Curves", "# Decimals" 2, "General Options...". Z greyed without Elevations.
  Feature shown as "SQUARE-0" (name-number). Status window shows Station, X, Y, Elev, Area (Ha), Length.
- [ ] Draw with mouse (help: left click twice per point, first captures, second anchors; right click cycles cursor)
- [ ] Select Feature(s): All, By Layer, Name, Range, Boundary, Property  - [ ] Delete Selected Feature(s)
- Modify Selected Feature(s)
  - [x] Properties (ctrl+E): same boxes as New ("Modify feature properties"). Connected off = dots only; Negative Area
    shows Area -0.5.
  - [ ] Labels
  - [x] Linetypes (ctrl+L): "Plan Window Feature Formatting": Color, Line type ("0 - solid", "2 - dot"), Symbols ("None",
    "Cross"), Hatch type ("None", "Vertical"), "Also Set Profile".
  - [ ] Move/Size (ctrl+M)  - [ ] Duplicate (ctrl+D)  - [ ] Move/Size/Rotate  - [ ] Shuffle: To Front, To Back
  - [ ] Break: At Current Point (ctrl+Q), At Current Feature  - [ ] Join Two Features (ctrl+J)  - [ ] Reverse/Close
  - [ ] Interpolate Points  - [ ] Shape  - [ ] Intersect with Current Feature  - [ ] Buffer
- Modify Current Point
  - [x] Coords (click a row, edit, Update List, OK)
  - [x] Comment: "Add Comment Text to Current Point", "Comment Label"; the text is drawn at the point.
  - [x] Labels (ctrl+G): "Label Selection and Formatting": list Azimuth, Comments (at feature points), Contour Labels,
    Culvert Size, DXF Labels, Elevations, ... (some greyed); Display, Offset Left/Right, Offset (mm.) 1, Angle Absolute,
    Degrees 180, Font size 9, Font, Get Defaults, Advanced.
  - [ ] Symbols (ctrl+W did not visibly open a dialog, once)
- [ ] Copy to Clipboard  - [x] Select / Insert Points / Edit Points / Edit Labels / Add Labels with mouse are menu modes
  (only menu seen; [ ] use)

### View
- [ ] Active Window (Plan) Options  - [ ] Next Point (ctrl+N/B)  - [ ] Next Feature (Tab)  - [ ] Current Feature to
Profile (F5, greyed)  - [ ] Magnification: 200%, 50%, Zoom To Window, End Zoom (ctrl+A)  - [ ] Repaint All
- [ ] Toolbar, Status Bar (both ticked)  - [ ] Default Font  - [ ] Background

### Module, Window, Help
- [x] To Survey/Map screen, To Location Design  - [x] Setup: Units Distance "Metric (meters)", Slope ratio "Run:Rise
  (where rise=1)", Print Margin (% of narrow page dimension) 5, Menus..., Dialog Background Color "silver", "Right mouse
  menu selection", Edit Symbols..., Edit Linetypes..., "Save As Default for all Modules"
- [x] New Window (Plan; Status greyed)  - [ ] Cascade, Tile Horizontally/Vertically, Arrange Icons
- [ ] Help: Terrain (F1), Survey/Map, Softree on the Web (not to be used), About Terrain

## Survey/Map
No document: File (New ctrl+N, Open, Backup Directory, Delete File(s), Print Setup, Recent, Exit), View, Module, Help.

### A traverse typed from start to finish (TRAV1, second round; `../testdata/TRAV1-map.png`)
- [x] ctrl+N: "New": "Traverse Document", "Map Document".
- [x] The cursor starts on station 0's SSL. Tab order seen: SSL, SSR, GND, (Tab twice) Fore Azim, S.D., Slp.(%), then
  the next station's SSL. Entries stack upward; H.D. is computed and grey. A side slope typed `-20` shows `-20/..`.
- [x] Radial shot: click the Typ cell, type RS, Tab, azimuth, S.D., slope. The station does not advance ("358.8:1").
- [x] Label: click the Label cell. Tab from GND goes to Fore Azim instead, and text there gives "Invalid Azimuth (must
  be from -360 to 360)". After the error the text stays in the cell: erase it.
- [x] Save As `trav1` writes TRAV1.DB1 .DB2 .DB3 .KY1 .KY2.
- [x] Coordinates > Calculate Area: "Warning: area calculated for traverse that is not closed.", then "Area of closed
  traverse 0.80 Ha".
- [x] Coordinates > Close Traverse: "Confirm closing traverse", OK: "Coordinate Adjust Progress": "Deviation to
  ABSOLUTE station 358.8 / 2-D: Deviation 0.97 Error 0.27% / 3-D: Deviation 1.14 Error 0.32% / Escape or Cancel to
  hide further progress messages." Then "Area of closed traverse 0.79 Ha".
- [x] Quick Map (toolbar); View > Change Coordinates "Map Centre Coordinates": X (Easting), Y (Northing), "Center
  using extents"; View > Options (Alt v o) with scale 2000, Section Lines, Radial Shots, North Arrow, Labels, Grid
  ticked: radial shot dashed with a triangle, label CORNER on a leader, north arrow, grid figures. Saved TRAV1.MAP.
- [x] ctrl+P on the map: refused (wording above). ctrl+O did nothing with the map active; the toolbar Open works.
- [x] Open BOXV1.RD: "Data Base is in Version 1 format. Do you wish to convert?" OK opens it (four shots 90/100, 0/80,
  270/100, 180/80, slopes 0, GND OB) and writes BOXV1.DB1-3 and .KY1-2 beside it.

### Traverse window (BOXLINE.DB1)
Columns seen: Station, Typ (FS), Fore Azim, H.D., S.D., Slp.(%), SSL Slp.(%)/S.D., SSR ..., GND. Entries go upward.
- File: [x] New (save test), Open, Save As (types Traverse .DB1, "Ver 1 Traverse (*.RD)", "Softree ASCII(*.ASC)" refused,
  AutoCAD .DXF)  [ ] Close, Save, Backup Directory, Delete File(s), Save/Retrieve Screen Layout, Print Traverse,
  Print Preview, Print Setup
- Edit: [x] Current Field Options (ctrl+O) "Traverse Entry Options": Units for Azimuth, Slope; Station/Distance decimals
  1; Azimuth "Decimal Degs (0 to 360)" 1; Slope "% Slope" 0; Tab/Enter Sequence...; Automatic Extended Entry: Azimuth
  Fore/Back shots, Inst/Target Heights (Slope field), Multiple Side Shots, Ground Layers; Layout: Columns, Widths;
  Horizontal Angle Options; Font; Save As Default
  - [x] Ground Types View/Edit "Ground Types Editor": OB Overburden (Default), GR Gravel, HP Hard Pan, FR Fractured
    Rock, SR Solid Rock; Cut 400.0% (1/4:1), Fill 10.0% (Other), Expansion Factors 1.000; New, Delete, Save, Get
  - [x] Survey Information: Desc., Crew, Unit, Date, Start Station, Station ID, Start Index, Initial Backshot; shows
    Length 420.0, Number of shots 6, Area, Closing Error %
  - [x] Plot Information "Linetypes and Symbols": Color, Line type, Symbols
  - [ ] Assign Ground Types, Entry mode
- Station: [x] Jump to Station (ctrl+J, "Station number:")  [ ] Delete (ctrl+D), Insert (ctrl+I), Insert File
- Coordinates: [x] Set/Get XYZ: "Coordinates at Station 0.0": Easting X 0.0, Northing Y 0.0, Elevation Z 100.0, Set
  Absolute, Clear Absolute, Report Calculation Progress
  - [x] Calculate Area: "Area of closed traverse 0.80 Ha" (after the not-closed warning)
  - [x] Close Traverse: "Confirm closing traverse" (cancelled)  - [x] Join To Existing Traverse: "Join" dialog, "Join to
    Traverse", "at Station Number", Change Dir (cancelled)  [ ] Adjust XYZ, Remove Absolutes, Remove Relative TA's
- View: [x] Quick Map  [ ] Toolbar, Status Bar

### Map window
- [x] View > Quick Map makes "Untitled Map 1" (`../testdata/reopened-survey-map.png`)
- [x] View > Options "Map View Options": Scale 1:5000, Rotation (deg) 0, Section Lines, Creeks (ticked), Radial Shots,
  Coordinates (hardcopy), North Arrow, Labels, Grid, Save as default, Change Default Font
- [x] Edit > Add/Remove Traverses "Map Traverses": Add Traverse, Remove Traverse
- [x] File > Title Block Setup "Print/Plot Title Block": Title Block at Top, Border (ticked), Border Thickness (mm/10) 0,
  Area Labels (ticked), title, Comment 1-4
- [x] File > Save As: "Choose Map save name:", Map File (.MAP) or Autocad Format (*.DXF); DXF opens "Select layers for DXF
  export" (Select All/None, Edit Layer, Rotate/Translate, Section Extension, Text Viewing Scale 500, Save as default)
- [ ] Undo Coord Adjustment, Coord Adjustment, Edit Labels, Change Coordinates, Magnification (ctrl+Z / ctrl+A), Print

## Location (nothing can be saved)
Menus per window (Profile, Plan, Section, Data, Multi-Plot) are alike; get the full list with `tools/neres.py
LOCATION.EXE menu`. Tried:
- [x] File > New: "Select P-Line traverse for use in new design:" (.DB1), then Section, Data, Plan and Profile windows.
  Section shows P-Stn, Grd.Nxt %, Grd.Lst %, V.Offset, Ssl, Ssr; Data columns P-Stn, Cut Dp., Grade, V.Brk.
- [x] File > Open: "Select design for retrieval:" (*.DSN). Sample `C:\ROADENG\Data\SAMPLES\METRIC.DSN` loads (40 s):
  profile with ground layers, culvert "800 DIA", Mass Haul (cu.m.) curve; section adds L-stn, Super L/R, F Slope L/R.
- [x] Edit > Auto Generate "Auto Generate/Delete": Fixed Intervals, Survey Stations, Assignment Intervals, Remove Existing
  Points, Station Range From -0.1 To 1937.1, Point Types Report/Profile/Plan
- [x] Edit > Templates: BR8 Bridge (8m Deck), CW1 Curve widening small radius, CW2 ... large radius, DF DEFAULT TEMPLATE,
  TOL Turnout Left, TOR Turnout Right; Edit, Del, Add; Defaults Save/Get
- [x] Edit > Culverts (ctrl+D) "Culvert Editor": P-Line Station list, type "Creek Crossing", Description, Diameter/Height
  800 (mm), Width, Length Autocalc, Orientation Cut Depth (to structure bottom) / Fill Depth (to finished grade), Depth,
  Default Skew, Default Gradient, Jump To Current Station, Add report points at each culvert; Add, Delete
- [x] Window: New Window, Cascade, Tile, Arrange, 1 Profile, 2 Plan:1, 3 Section, 4 Data:1 (menu only; Multi-Plot not
  opened)
### Editing METRIC.DSN (second round)
- [x] Edit menu: New Point / Existing Point (right mouse toggles), Enter Offsets ctrl+E, L-line Points, Reporting
  Points, Curvatures, Edit Labels with Mouse, Auto Generate, Auto Balance, Recalculate All, Copy Profile Window to
  Clipboard ctrl+C, Edit Templates / Ground Types / Culverts, Assign Templates / Fill Types / Site Prep / Sub
  Horizons / Mass Haul Borrow/Waste.
- [x] Grade, Profile window, New Point: a click inserts a point. One put 0.1 m from another (511.6 beside 511.7) gave
  Grade -1204.7 %, V.Brk -1209.8.
- [x] Grade, Existing Point: click a point to capture it, Delete removes it; or move and click to anchor. Moving the
  596 point changed Cut Dp. -1.7 to 1.1, grades to 6.0 / 20.6, and the mass haul curve redrew.
- [x] Enter Offsets (ctrl+E): "Station 596.2: Define P-Line offsets": Profile Point + Vertical Offset, Plan Point +
  Horizontal Offset (greyed at this profile point). Vertical -1.08 to 5.00 gave Cut Dp. -5.0.
- [x] Alignment, Plan window (maximise it): right click for the pencil, click, move, click: a new plan point off the
  P-line, and the road is redrawn through it. The view recentres.
- [x] Curvatures, click an L-line vertex: "Curve Parameters": Radius, "Maximum value: 311.9", Circle; Parabola (given
  radius at vertex) and (given K parameter) greyed in Plan. Radius 50 drew the curve with BC/EC labels. On a vertex
  turning well over 90 degrees nothing happened and no message came (help: use two curves).
- [x] Edit Templates > DF > Edit: "Template Editor: DF - DEFAULT TEMPLATE": Road Left/Right Width (5.0), Ditches
  Width 0.3 / Depth 0.5, Slopes Left/Right Final % (Auto), Disable Cut/Fill, section picture, "Stn". "+" under Road:
  "Template - Road Parameters": Slope % L/R 0.00, Daylighting Distance 5.00, Surfacing Layer 1-3 Depth (0.25), Fill
  Slope % (50.0), Shoulder L/R. Widths set to 8.0 / 6.0 (Road Parameters cancelled), OK, OK: "Recalculate road
  alignment?" Yes. (The new width was not looked at in the Section window.)
- [x] File menu: New, Open, Close, Save, Save As, Backup Directory, Delete File(s), Retrieve/Save/Delete Screen
  Layout, then by window "Print Plan", "Export Plan Drawing", "Print Preview Plan" (Data window: "Print Data Window",
  "Export Data to Ascii", "Print Preview Data"), Print Setup, Exit.
- [x] Print Preview Plan: "Plot multi-page montage? Choose NO to plot current page only." No shows the page with
  "ROADENG Plan", "Scale 1:2000", "P. 1", the file path and date. Buttons Print, Next/Prev Page, Two Page, Zoom, Close.
- [x] Export Data to Ascii: "Ascii Data Export": Destination File or Clipboard, Delimiter "Tab", Start 0., End 1937.,
  "Include title row(s)". File asks for a *.txt name, then refuses; no file is written.
- [x] Save Screen Layout: wrote C:\ROADENG\MYLAYOUT.DLT (6125 bytes). *.DLT supplied: fedaid_b, horz, normal, plan,
  profile, report.
- [x] File > Exit after all these changes closed Location **without asking** to save.
- [ ] Reporting points, Auto Balance, Recalculate All, Edit Ground Types, the Assign ... dialogs, vertical curve,
  Copy to Clipboard, View Options (ctrl+W), Jump (ctrl+J), Next Station, Magnification, Multi-Plot
