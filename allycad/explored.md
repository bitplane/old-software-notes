# AllyCAD 3.60 Freeware: what has been explored

## For the writer
(Guide written: ../guide.md; what is checked and open: review.md.)
**Also read "Finish stage" below (snaps, layers, menus, dimensions by mouse).**
**Second explorer (29 Dec): read "Tried by the second explorer" below too.**
New traps, most useful first:
- **Geometry (construction lines) is saved in a separate `.GEO` file** next to the DRG, and opening the DRG does not load it: File > Load > Load Geom. Manual: written at each save only if "Save Geometry with Each Drawing" is ticked (it was on here), else File > Save Options > Save Geometry. A DRG holding only geometry looks empty.
- After Edit > Cut, the Undo icon did not bring the rectangle back (seen twice, redraw included); Paste did. (Undo after Delete selected does work.)
- Keys such as End or Delete pressed in the drawing start a keyboard "jump" ("Move Left and Down: How far ?"), close it with the red cross.
- A symbol file is chosen per drawing: in a new drawing the Symbol icon asks for the file again.
- Still open: plotting (no printer under Wine, no HPGL export: see below), most ToolKit items, Turn, Tools, Objects, Windows, Help, snaps/jumps by mouse, layers, Import.

**Traps, most useful first**
1. **Default coordinates are South African "Surveyor" (southern hemisphere):** first coordinate grows to the LEFT, second grows DOWN. Settings > Drawing Settings > Coordinate System: Cartesian / Surveyor (default). Measure then reads "y Distance" for horizontal. Seen: moving right gives Angle = 270°.
2. **150 KB limit (tried):** a macro drawing 6000 lines stops with "Drawing Overflow: This drawing is larger than the maximum allowed (150 kb) in this version of AllyCAD", and storing gives "Micro system does not allow storing drawings > 150 kbytes. Reduce drawing size." (shots g15, g16).
3. Left and right click on a toolbar icon run different commands (lists below).
4. A point list typed on the command line ends with `[#]`, else the command stays waiting; Space bar ends point entry (prompt "[Space bar to exit]").
5. Ctrl+O etc. are ignored while the command line has the focus.
6. Quit asks "Are you sure you want to exit this program?", then for each changed drawing "Drawing Untitled has changed. Do you wish to save it?". Every opened drawing gets its own window.
7. DXF/DWG export asks "Write everything ? (else just selected)", then version (12, 13, 14, 2000-2002, 2004-2006, 2007), pen mapping, "Survey Coordinates (Southern Hemisphere)": Do nothing (default) / Negate coordinates / Apply 180° twist, then font mapping. With "Do nothing" the drawing comes out turned 180° in a Cartesian program.
8. DWG/DXF import wizard: Paper, Scale Ratio, AutoCAD units (default mm), Centre Drawing on Paper, Coordinate System (default Cartesian), pen mapping, then font mapping. Our metres drawing came back with the dashed line shown continuous.
9. CEX export turns an ellipse into a circle.
10. Saving in another format renames the open drawing to that file.

**Tried:** start, login, command line and macros (EXEC, STORE, IMPORTEXP "M", loops), drawing by macro of each basic entity, rectangle and circle by mouse, text entry, hatch and solid fill by mouse, undo, select, delete selected, measure, save/open DRG, export DWG R12 and 2000, DXF R12, CEX, reopening all of them, several settings dialogs (opened and read only), the limit.
**Only from help/manual:** everything unchecked below. The manuals are the main source: `Manuals/AllyCAD User Guide 36.pdf` (tutorials, chapter "Screen, mouse and keyboard" 3-1) and `AllyCAD Reference 36.pdf` (follows the menu order, so each menu item below has a section there; macro commands ch. 17).
**Open (next explorer):** Edit menu (cut/copy/paste, drag/copy/stretch/rotate handles, selection filters, properties), View (zoom window, pan, magnify), Modify (trim, fillet, chamfer, break, mirror, move, repeat, scale), Geometry menu and the snap bar/jumps, Annotate (dimension types by mouse, arrows, balloons), symbols (insert, make, library), Objects, Tools, Plot and Print (Ctrl+P says "you need to install a printer"; try a virtual printer or HPGL file), Turn (vehicle turning paths), ToolKit, Windows, Help, layers beyond the first dialog, Import HPGL/ASCII/ShapeFile, Export Text/Shape.
**Not right yet:** STARTSOLID/STARTHATCHEX from a macro gave outlines only (the mouse route works; its listing shows `STARTHATCHEX "P160" 2 1 1 1.000` and `STARTSOLID "P160" 0 0 0`, then the perimeter lines, so try that form).

## Finish stage (claude-sonnet, 29 Dec; screenshots shots/f*.png)
- [x] Snaps, all by clicking near a feature and reading the macro export (f02, SNAP1.MAC): Grab All (end), Point (end), Circle centre, Any intersection, Nearest element, Geometry intersection, Freehand, Perpendicular, Tangent all landed exactly. Grid snap with "No Grid" placed no point. A Point is exported as a zero-length LINE.
- [x] Snap toolbar, top to bottom: Freehand, Grab All, Point, Perp, Grid, Geom intersection, Intersection, Circle centre, Nearest element, Tangent. CAD.men keys: Shift+A E F G I J N P Z, Ctrl+T (keys not tried).
- [x] Layers (f04-f17): Settings > Layer Settings; right click a layer name: Add new layer / Make current layer / Delete layer; name typed is upper-cased. Right click in Vis or Lock column toggles. Current layer shows in the box right of line type. Hidden layer vanishes; LOCKED layer: box drag selected nothing, unlocked it selected everything. Set Current Layer and Set Visible Layers boxes opened (Current Only, All, Set Current Layer). Delete layer: manual only.
- [x] Right click on the drawing opens a floating "Screen" toolbar; while it was open typed commands and dialogs did not start. Its green tick closes it.
- [x] Select Nodes (right click arrow icon): click a line, white squares at its ends, drag one (turns black) and the end moves. The mode STAYS on: dimension command did nothing until restart (Select Normal not tried).
- [x] Tools menu (f13, f14, opened): Lock Cursor > (Lock to Line, Jump and Lock Line, Lock Geom Line, Lock Keyboard, Lock Arc, Lock GeomCir, Perpendicular Y, 120 deg ".", Hold "+", Unlock ^K); Jumps > (Grab All A, Geom Intersection I, Grid G, Any Intersection 0, Point J, Circle Center *, Near Element N, Mid Point Line C, Last Fixed X, Ratio Jump O, Move to Coordinates U, Polar Move P); Show Nodes, Dump Data, Grid, Measure, Polygon Area, Add/Edit Data Item, Query Entity, Bill of Materials, Tidy Polygons, Line to Polyline, Arc to Points, Expand, Toggle ID mode (greyed), Bitmap List, Locate Text. Items not run (except Measure).
- [x] Objects menu (f15a, opened): Begin New Object, Group into Object, Explode Object, Show Objects, List Objects, Make Symbol, Edit Object >, Update Objects, Count Named Objects, Select Current Object, Blink Current Object, Create Block, Insert Block. Not run.
- [x] Turn menu (f13d): Setup, Vehicle Dimensions, Line Arc Line, Run Simulation, Add Profile, Delete Run, Display Results are GREYED; only Define Path > and Minimum Envelope > are enabled.
- [x] Dimensions: main toolbar dimension icon pops up Horizontal/Vertical/Slope/Angular/Radial/Ordinate; right click: "Dimension Settings" (mm; Witness Gap 2.5, Overshoot 2.5, Arrowhead 3 x 1, Arrow/Blob/Slash, Mechanical/Architectural style, Number Decimals 1, Text Height 3.52778, Arial). By mouse, typed hdim: "Do you want running, chained or free dimensions [R/C/F]" (answer box "Running", tick), "Enter text position", "Enter next point" (first point, second point; "No snap found, Try again."), "Enter text of dimension" with the measured "400 m", tick.
- One Wine page fault (dcad.dll) after EXEC + hdim on a restart made right after quitting; not repeated.
- Still open: plotting (manual only; no printer set up, call budget), ToolKit items, running Tools/Objects items, Turn submenus.

## Tried by the second explorer
Macro results were checked with Export Macro listings (work folder `drawings/x/M*.MAC`); screenshots `shots/a*`, `shots/b*`. Coordinates are [y,x] as typed. Scripts `notes/tools/mk2.py` (the macros), `reopen2.sh`, `reopen3.sh`.

### Selecting and editing by mouse
- [x] Select (arrow icon), then **drag a box**: everything inside is selected, 8 black handles and a rotate icon by the top right one (b4). Click on an object selects it; click on blank paper deselects (b6).
- [x] Drag the selection by one of its lines to move it (b7).
- [x] Click a corner handle: "Move mouse and click, or type in new X and Y scale factors", boxes "Scale : X= Y= OK" (b8). Escape cancels.
- [x] Copy icon then Paste icon: "Enter paste position", click (b9, b10).
- [x] Cut icon: selection gone; Paste brings it back (b21). Undo after Cut: nothing came back (b15, b20).
- [x] Edit menu as shown: Undo, Redo, Cut, Copy, Paste, Delete, Select, Select by Polygon, Selection Filters..., Clear Selection, Select Normal, Select Nodes, Move to Front, Move to Back (b10).
- [x] Selection Filters: box "Select" with Text tab, Clear, Close, Select All, Filter Reset, "Select by" Polygon..., Object..., Name..., Hatch..., Layer..., and Filters: Allow All, Lines, Arcs, PolyLines, Data Items, BlockInserts, Arrows, Bitmaps, Text, Points, Dims (b11). Select All selected everything.
- [ ] Select Nodes (stretch end points), Select by Polygon, Move to Front/Back, Redo: from the manual only.

### Modify (as macro commands on lines; the menu items prompt for the same things)
- [x] `MOVE [0,0] [0,10]` moves the selection by that offset.
- [x] `ROTATE [0,0] "Y" 90 [#]` about the point.
- [x] `MIRROR [0,20] "N" "Y"`: mirrored copy across the line through the point, original kept.
- [x] `SCALE [0,0] "N" 2 3`: first and second coordinate times 2 and 3 about the point.
- [x] `REPEAT 3 "Y" [0,0] [0,10]`: 3 more copies 10 apart. `REPEAT 3 "N" [0,0] 30`: copies at 30, 60, 90 degrees.
- [x] `DROP [0,0] [0,10] [0,30] [#]`: copies at those positions.
- [x] `TRIM 2 "Y" [10,0] [30,10] [#]`: two crossing lines cut back to their corner (keeps the sides clicked on).
- [x] `FILLET 2 "Y" 5 [10,2] [2,10] [#]`: both lines shortened by 5, arc added.
- [x] `CHAMFER "D" [10,0] [0,10] 5 10 [#]`: cuts 5 off the first line, 10 off the second, adds the line. `CHAMFER "A" ... 5 30`: 5 off the first, second cut at 2.887 (30 degrees).
- [x] `DIVIDE [20,0] [10,0] [#]`: line split in two at the point. `JOINLINE [5,0] [30,0] [#]` on lines 0-10 and 20-40: the result was ONE line from 40 to 10 (not 0 to 40).
- [x] `SNIP "Y" "Y" "Y" [10,-5] [20,5] [#]`: removes the part inside the box and draws the box; `SNIP "N" "Y" "Y" [20,0] [25,0]` the same with a circle.
- [x] `STRETCH "Y" [30,-5] [#50,25] [40,0] [60,0]`: the rectangle's far side moved from 40 to 60.
- [x] `EL2ARC [-50,-50] [#50,50] [#]`: ellipse became 12 arcs.
- [x] `COPYTOLAYER "COPY"`, `WSNEWLAY "D"`: copy/move of the selection to a layer (made if new).
- [ ] `PARLL1 [20,0] [20,5] [#]` added nothing. Menu items Move Point, Trim Length, Multi Line Trim, Divide/Edit, Cut and Rub, PolySnip, Transform: not tried.

### Geometry
- [x] Shown as dotted lines right across the screen and dotted circles (a8, a9, m4).
- [x] `GCROSS`, `GLINESLP [0,0] 30`, `GLINEPP`, `GLINEPRL "Y" [20,0] 10`, `GCIR`, `GCIRDIA [0,0] "20 40"`, `MAKEGEOM [20,15]`, `GLNPERPB "Y" [0,0] [40,0]` (ran; result not checked), `DELGEOM "YES"`.
- [ ] `GLNTANCC [0,10] [40,5] "N" [#]` stayed at "Line tangent to two circles .. select first" (space exits). Tangent circles, Delete Geometry El, Switch Geometry On/Off, the two Divide macros: from the manual only.
- [x] `STORE` writes NAME.GEO beside NAME.DRG; `LOADGEOM "C:\drawings\T18_GEOM.GEO"` reloads it (a10). The T18 question: not a view problem and not lost.
- [x] `#zoom` is not a macro-file command ("Unrecognized macro command :#ZOOM"); it works typed on the command line.

### Annotate (macro route; pictures T23-T32)
- [x] VDIM, SDIM, ADIM, RDIM, ODIM, SURVEYDM, HDIM "C" (chained), ARROW, BALLOON, ADDRBALN, with the syntax in `mk2.py`. Text is taken from the measured length; "!" accepts it.
- [ ] Dimensions by mouse (prompts, the dimension settings dialogs), Edit Text, Align, Label Coord, Coordinate Table: not tried.

### View
- [x] `#redraw` = Zoom Paper. `#zoom "W"` then two clicks = zoom window (m2). `#zoom "A"` = all. `#zoom "E"` after SELECTNAME with USEHANDLES 0 did not zoom in.

### Symbols
- [x] File > Load Symbol file: dialog "Select new symbol file" on the Symbols folder with preview: subfolders Bathroom, Doors, Elec_Sym, General, Kitchens, Line Types, Piping, Roofs, Windows, and .DRG files such as CRANES, GENERAL1, MECHWELDS, ROAD_SIGNS, VEHICLESYMBOLS (b22). Then "Convert attributes to text during load?" Yes/No.
- [x] Symbol icon (90,338): "Enter position for symbol", bar with name list, View, Snip, AutoR, Rotate, ScaleXY (two boxes), two mirror buttons, return (b25). View opens "Select Symbol", a grid of pictures (GENERAL1: CHAIR, FIRE, GENTS, HANDL, HANDR, LADIES, NOSMOKE, PHONE, RAILING, TICK, UP_DOWN, WHEEL_WC...) (b26). Click places; Escape ended it. Scale boxes: double-click and type (the second box did not always take it).
- [x] Make symbol: `MAKESYM` (first explorer, T17). `NEWSYMFL "file" "N" "Y"` then `INSERT "NOSMOKE" ...` drew nothing (INSERT is for blocks).

### Plotting
- [ ] Not done. Ctrl+P: "you need to install a printer" (first explorer). From the manual (Print): a plot file is made by installing an HP plotter driver on the FILE port and printing to it; pen colours map in the driver. The program imports HPGL but its menu has no HPGL export (Save Bitmap writes a raster; not tried).

### ToolKit
Macros that add jobs on top of the drawing tools, in four submenus (from `CAD.men`): **General** (calculator, batch print, file converter, Excel table, divide angle/line, total line length, arc text, revision cloud, auto number, centrelines, chamfered/filleted rectangle), **Architectural** (walls, roof lines, elevations, roofs, cross sections, stairs, symbols), **Civil** (cut and fill lines, sewer manholes and pipes), **Mechanical** (setup and parts, see the menu list below).
- [x] Draw Filleted Rect (`exec ".\toolkit\general\filletrect"`): "Enter fillet radius" (20), "Indicate position of rectangle 1st corner (spacebar to exit)", two clicks: rounded rectangle (b37).
- [ ] `ARCHDRAWWALLS` typed on the command line did nothing; try it from the menu ToolKit > Architectural > Walls > Draw.

## Tried, with results (first explorer)
Screenshots are in the work folder `shots/`; reopened pictures in `../testdata/`.
- [x] Start: "Login" box, Guest, Enter. Screen: menu bar, command line with Pen, line type "1 CONTINUOUS" and layer "0" boxes, File and Turn toolbars, Main toolbar left, pens 1-31 and Snaps right, Geometry bar bottom, status "Scale = 1:1000  Paper = A0 841x1189mm  No Grid" (s01, s13).
- [x] Command line: `LINE [-50,-20] [50,-20] [50,20] [-50,20] [-50,-20] #` drew, prompt stayed "Enter next point of line" (s02). `EXEC "C:\drawings\t0.mac"`, `STORE`, `DELALL "YES"`, `#zoom "A"` work. STORE always writes DRG, whatever the extension. `WRITEANYFILE` opens Save As ("Filename to Write": AllyCAD DRG, AutoCAD DWG, AutoCAD DXF, Caddie CEX) (s16).
- [x] `OPENDR "file"` typed on the command line did not load the named file reliably; a "File does not exist" box appeared. Use the Open dialog.
- [x] `STARTOBJ` in a macro: "line 64: Unrecognized macro command :STARTOBJ" (the manual shows it; `STARTPAT "name"` works).
- [x] `MAKESYM` in a macro still asks "Enter prompt for symbol attribute 1 (Blank for no attributes)", then "Enter name for new symbol (blank to stop making symbols)".
- [x] Rectangle icon (90,224): two clicks. Circle icon (90,289): centre, then rim point (g6).
- [x] Text icon (90,360; tooltip "Left: Draw text. Right: Set text defaults."): "Enter text position", click, "Text Entry Dialog": Text height 10 points, "Text Defaults >>", "Accept Return / Press Ctrl-Enter to move to next line", OK, Cancel (g7). At 1:1000 10-point text is tiny on an A0 view.
- [x] Hatch icon (90,448): dialog "Hatch/Fill": Hatch / Solid fill, pattern list (No Hatch, angle, ansi31-35, ...), PreView patterns, Override default pen, With Pen, Rotate pattern 0, Scale 1, Take from, Apply, OK, Cancel. Then a "Perim." bar: Accept, Cancel, six ways to give the perimeter (circle, rectangle, ...), eraser, Dotted, Tol. Rectangle icon, two corners, Accept (twice) fills (g1-g5).
- [x] Select (arrow icon), click a circle, "Delete selected" icon (tooltip "Left: Delete selected. Right: Clear selection"): gone; Undo: back, with 8 black handles (g8, g9).
- [x] Measure icon: "Distance .. enter first point [Space bar to exit]", two clicks, box "Slope Distance = 297.6991150 / y Distance = -297.6991150 / x Distance = 0 / Angle = 270°" (g9).
- [ ] Layer Settings (`EDITLAY`), opened only: columns Layer, Vis., Lock, Mag., Pen, Linetype, Width; Visibility All Layers / Current Only; Highlight None / Pen 8 / Rainbow; Operate on All Unlocked / Current only; Sort, Load, Save, OK, Cancel (g10).
- [ ] Settings menu (g11): Drawing Settings, View Settings, Re-Center Paper, Sheet size and scale, Change Magnify Factor; Line Defaults, Polyline Defaults, Parallel Defaults, New Geometry Color; Set Text / Dim / Arrow / Balloon Defaults; DXF/DWG Conversion Settings, AllyCAD DOS Conversion Settings, Virtual Memory, Digitizer, System Settings; Set Current Layer, Set Visible Layers, Layer Settings.
- [ ] Drawing defaults, opened only (g12): Paper Size, Portrait/Landscape; Scale Type "Metric/Custom", Paper Units 1 mm = 1 Drawing Units "meter...", Scale Ratio 1: 1000.000; Coordinate System Cartesian/Surveyor; Number of Decimals 3; Isometric Grids; Surveyor Setup...; Angular Format "dd.dddd...".
- [ ] Set Text Defaults, opened only (g13): font "Times New Roman...", 10 points, Character width 0, Angle 0, Linespacing 1, Pen; Alignment Left/Center/Right; Frame, Background Fill; Text Label origin 0-19; Take From, Apply.
- [ ] LineStyle box (`LINETYPEDLG`), opened only (g14): line type, pen, Width 0 mm; OK, Take From, Apply, Cancel.

# Checklist of every menu item and toolbar icon
From `CAD.men` (the program's own menu file): label, key, macro command, the program's own help text. `[ ]` = not tried from here (the section above says what was tried by other routes). ToolKit items are macros in `Toolkit\`.

Ticks by the second explorer are on the menu items only (the toolbar lists are unmarked); many were run as typed macro commands, not through the menu.

## Menu: File

- [ ] Clear All `delall` — Clear drawing memory
- [ ] Open... — key Ctrl+O `fileopen` — Load a drawing from disk
- [ ] New... — key Ctrl+N `filenew` — Start a new drawing
- submenu **Load**
  - [ ] Load Drawing... `readanyfile` — Load a drawing on top of current drawing
  - [ ] Load Layers... `loadlay` — Load only specified layers
  - [x] Load Geom... `loadgeom` — Load geometry from a geometry file
  - [ ] Load Bitmap... `loadbitmap` — Load a .BMP file
  - [ ] Batch Load Bitmaps... `bitmapbatch` — Load all bitmaps from a folder
  - [ ] Load Menu... `loadmenu` — Load a new Menu file
  - [ ] Load Title Block `exec ".\macro\loadtitl"` — Load a predrawn title block
- [x] Save... — key Ctrl+S `filesave` — Save this drawing
- [x] Save As... — key F12 `filesaveas` — Save drawing under a new name
- [ ] Save AllyCAD Dos... `writedosally` — Save drawing as a DOS Allycad drawing
- submenu **Save Options**
  - [ ] Save Settings... `autosavedlg` — Set parameters for Saving Drawings
  - [ ] Edit Description... `descrip` — Edit drawing description
  - [ ] Save Selected... `storews` — Save only selected portion of a drawing
  - [ ] Save Layer... `storelay` — Save just specified layers
  - [ ] Save Visible... `storevis` — Save just visible layers
  - [ ] Save Geometry... `storegeom` — Save geometry to a file
  - [ ] Save Bitmap... `storebitmap` — Save current view in raster format
- [x] Load Symbol file `newsymfl` — Load any drawing as a symbol file
- submenu **Import / Export**
  - [ ] Import HPGL `importexp "H"` — Import an HPGL file.
  - [ ] Import ASCII Text `importexp "A"` — Import an ASCII text file.
  - [ ] Import ArcView Shape File `ReadShapeFile` — Import an ArcView SHP file
  - [ ] Export Macro `importexp "M"` — Export entire drawing as a set of macros
  - [ ] Export Text `importexp "T"` — Export text in drawing to an ASCII file
  - [ ] Export ArcView Shape File `WriteShapeFile` — Export ArcView SHP files
- [ ] Print... — key Ctrl+P `hardcopy` — Print or plot the drawing
- [ ] Zoom Print... `zoomplot` — Print or plot a section of the drawing
- [ ] Print Setup... `printsetup` — Setup printer
- [ ] Exec Macro — key B `exec ` — Execute a macro file
- [ ] Compile Macro `compilemac` — Compile a macro
- [ ] Encode Macro `encode ` — Encode a macro so it will only run with a given serial number
- [ ] Edit Macro `edmacro ` — Edit a macro with the system default editor
- [ ] Repair Drg File `repair ` — Attempt to repair a damaged drawing file
- [ ] Purge Duplicates/Redundant `purge ` — Remove duplicate entities, unref. layers & blocks
- submenu **Security**
  - [ ] Authorize `cyauthorize` — Authorize the program
  - [ ] Check Network Dongles... `CheckNetworkSecurity` — Toggle network security on/off
  - [ ] Direct Transfer `cyDirectTrans` — Transfer disk security directly to another system
  - [ ] Floppy Reg Transfer `cyFloppyReg` — Prepare a diskette for disk security transfer
  - [ ] Floppy Transfer Out `cyFloppyOut` — Transfer disk security onto diskette from system
  - [ ] Floppy Transfer In `cyFloppyIn` — Transfer disk security onto system from diskette
- [ ] Exit — key Ctrl+F4 `quit` — Quit CAD

## Menu: Edit

- [x] Undo — key Ctrl+Z `Undo` — Undo last operation
- [ ] Redo `Redo` — Redo last undo
- [x] Cut — key Ctrl+X `Cut` — Cut selected to clipboard
- [x] Copy — key Ctrl+C `Copy` — Copy selected to clipboard
- [x] Paste — key Ctrl+V `paste` — Paste from clipboard
- [x] Delete — key Del `delselect` — Delete selected
- [ ] Select `select` — Select single objects
- [ ] Select by Polygon `selectpoly` — Select by polygon
- [x] Selection Filters... `selectdef` — Set filters for selection
- [ ] Clear Selection `clearsel` — Clear selection set
- [ ] Select Normal `selectnodes 0` — Normal selection mode
- [ ] Select Nodes `selectnodes 1` — Select and drag nodes (end points)
- [ ] Move to Front `movetofront` — Move an object to front of drawing
- [ ] Move to Back `movetoback` — Move an object to back of drawing

## Menu: View

- [ ] Zoom Window `#zoom "W"` — Zoom window
- [ ] Zoom Last `#zoom "L"` — Return to last zoom
- [ ] Zoom Next `#zoom "N"` — Forward in sequence of remembered Zooms
- [ ] Zoom All `#zoom "A"` — Zoom everything drawn
- [ ] Zoom Paper — key R `#redraw` — Zoom to extents of currently selected paper
- [ ] Zoom Scaled `#zoom "S"` — Zoom to a specific scale
- [ ] Zoom Selected `#zoom "E"` — Zoom to a selection set
- [ ] Zoom Real size `#zoom "R"` — Zoom so items screen shows final plotted size
- submenu **Zoom View**
  - [ ] 1 `#zoom "V" "1"` — Zoom to View 1
  - [ ] 2 `#zoom "V" "2"` — Zoom to View 2
  - [ ] 3 `#zoom "V" "3"` — Zoom to View 3
  - [ ] 4 `#zoom "V" "4"` — Zoom to View 4
  - [ ] 5 `#zoom "V" "5"` — Zoom to View 5
  - [ ] 6 `#zoom "V" "6"` — Zoom to View 6
  - [ ] 7 `#zoom "V" "7"` — Zoom to View 7
  - [ ] 8 `#zoom "V" "8"` — Zoom to View 8
  - [ ] 9 `#zoom "V" "9"` — Zoom to View 9
- submenu **Define Zoom View**
  - [ ] 1 `#zoom "D" "1"` — Define Zoom View 1
  - [ ] 2 `#zoom "D" "2"` — Define Zoom View 2
  - [ ] 3 `#zoom "D" "3"` — Define Zoom View 3
  - [ ] 4 `#zoom "D" "4"` — Define Zoom View 4
  - [ ] 5 `#zoom "D" "5"` — Define Zoom View 5
  - [ ] 6 `#zoom "D" "6"` — Define Zoom View 6
  - [ ] 7 `#zoom "D" "7"` — Define Zoom View 7
  - [ ] 8 `#zoom "D" "8"` — Define Zoom View 8
  - [ ] 9 `#zoom "D" "9"` — Define Zoom View 9
- [ ] Toolbars... `#toolbarpopup` — Show toolbars popup memu
- [ ] Magnify — key M `#magnify` — Zoom in at cursor location
- [ ] Demagnify — key D `#demag` — Zoom out at cursor location
- [ ] Pan — key W `#pan` — Pan cursor to center of screen
- [ ] Long Pan — key ; `#longpan` — Pan with pan box
- [ ] Refresh — key S `#refresh` — Refresh screen at current scale

## Menu: Draw

- [ ] Line (Chained) `line` — Draw joined lines
- [ ] Lines (Pt to Pt) `ptline` — Draw a line, lift the pen, draw another line
- [ ] Point `point` — Draw a point
- [ ] Rectangle `rect` — Draw a rectangle
- [ ] Arc 3 Point `arc` — Draw an arc by three points
- [ ] Arc Radius `arcr` — Draw an arc by beginning and end points and radius
- [ ] Circle `cir` — Draw a circle by center point and point on diameter
- [ ] Circle Diameter `cirdia` — Draw up to 5 concentric circles by diameter
- [ ] Circle 2 Point `cir2p` — Draw a circle by two points and diameter
- [ ] Line Arc Line `bentline` — Draw line-arc-line with variable arc radii
- [ ] Parallel Line `parlline` — Draw multiple parallel lines from the selected line
- [ ] 1 Parallel Element `parll1` — Draw a single line or arc parallel to an existing element
- submenu **Geometry Trace-Over**
  - [ ] Fill Geom `fillgeom` — Draw entities by tracing over geometry lines and circles
  - [ ] Fill Geom Cir `fillgcir` — Draw a circle by tracing over a geometry circle
  - [ ] Fill Geom Arc `fillgarc` — Draw an arc by tracing over a portion of a geometry circle. 
- submenu **Ellipses**
  - [ ] Ellipse `ell` — Draw an ellipse by centre point, aspect ratio and angle
  - [ ] Part Ellipse `ellbit` — Draw a full ellipse, then cut out part of it
- submenu **Splines**
  - [ ] Circular Spline `spline` — Draw a circular spline composed of arcs (and lines)
  - [ ] Cubic Spline `curve` — Draw a cubic curve between points composed of many line segments
- [ ] Polyline `pline` — Draw a polyline
- [ ] Bulged Polyline `polybulge` — Draw a polyline with bulges
- [ ] Polygon `exec ".\macro\polygon"` — Draw a polygon
- [x] Symbol... `symbol` — Insert previously loaded symbols into a drawing
- [ ] Sketch `freehand` — Freehand drawing (sketch) mode

## Menu: Modify

- [x] Stretch `stretch` — Stretch all or part of the selected entities
- [x] Move `move` — Move the selected entities
- [ ] Move Point `exec ".\macro\movept"` — Move a point
- [x] Mirror Image `mirror` — Create a mirror image of the selected entities
- [x] Scale `scale` — Scale the entire selected entities along both axes
- [x] Repeat `repeat` — Create a repeated pattern of the selected entities
- [x] Drop `drop` — Drop one or more copies of the selcted entities
- [x] Rotate `rotate` — Rotate the selected entities
- [x] Trim `trim` — Trim a single line
- [ ] Trim Length `trimlinelen` — Trim a single line to a specified length
- [ ] Multi Line Trim `trimmultiline` — Trim multiple lines to a specified line
- [x] Fillet `fillet` — Fillet lines or arcs
- [x] Chamfer `chamfer` — Chamfer lines or arcs
- [x] Divide/Extend `divide` — Divide or extend a line or arc
- [ ] Divide/Edit `exec ".\macro\divedln"` — Divide and edit part of a line
- [x] Join Lines `joinline` — Join two lines into one
- [ ] Cut and Rub `exec ".\macro\cut&rub"` — Cut a line and delete the segment
- [x] Snip `snip` — Snip out a box or circle
- [ ] PolySnip `polysnip` — Snip out a polygon
- [x] Move Selected->New layer... `wsnewlay` — Move the selected entities to a different layer
- [x] Copy Selected->New layer... `copytolayer` — Copy the selected entities to a different layer
- [x] Ellipse2Arcs `el2arc` — Convert ellipse into 12 arcs
- [ ] Transform `Transform` — Apply Helmert transform to drawing
- [ ] Clarke->WGS84 (SA Only) `KNBTransform` — Convert Clarke drawing to WGS84
- [ ] Edit IDs `GISNewID` — Edit ID's assigned to entities

## Menu: Geometry

- [x] Cross `gcross` — Draw a geometry cross
- [x] Slope Line `glineslp` — Draw a slope geometry line through a point at a given angle
- [x] Point-Point Line `glinepp` — Draw a point to point geometry line
- [x] Parallel Line `glineprl` — Draw a geometry line parallel to another line
- [x] Circle `gcir` — Draw a geometry circle by center and point on circumference
- [x] Circle Diameter `gcirdia` — Draw a geometry circle by center and diameter
- [ ] Circle Tan LL `gctanll` — Draw a geometry circle tangent to two lines
- [ ] Circle Tan LC `gctanlc` — Draw a geometry circle tangent to a line and a circle
- [ ] Circle Tan CC `gctancc` — Draw a geometry circle tangent to 2 circles
- [ ] Circle Tan 3L `gctan3l` — Draw a geometry circle tangent to 3 lines
- [ ] Circle Tan LPtRad `gctanlp` — Draw a geometry circle tangent to a line, with a point on the radius
- [ ] Circle Tan CPtRad `gctancpt` — Draw a geometry circle tangent to a circle, with a point on the radius
- [ ] Circle 3 Point `gc3point` — Draw a geometry circle through 3 points
- [ ] Line Tan C `glntanc` — Draw a geometry line tangent to a circle
- [ ] Line Tan CC `glntancc` — Draw a geometry line tangent to 2 circles
- [ ] Perp Bisector `glnperpb` — Draw a perpendicular bisector
- [ ] Divide Line Equally `exec ".\macro\divideline"` — Divide a line equally with geometry lines
- [ ] Divide Arc/Circle Equally `exec ".\macro\dividearc"` — Divide an arc or circle equally with geometry circles
- [x] Make Geometry `makegeom` — Copy an existing entity to geometry
- [ ] Switch Geometry On/Off `toggeom` — toggle display of geometry lines on and off
- [ ] Delete Geometry El `delgeoel` — Delete a Single Geometry Element
- [ ] Delete All Geometry `delgeom` — Delete All Geometry

## Menu: Annotate

- [ ] Add Text... `text` — Add text to the drawing
- submenu **Edit Text**
  - [ ] Edit Text `edtext "E"` — Edit a text object
  - [ ] Move Text `edtext "M"` — Move a text object
  - [ ] Scale Text `edtext "S"` — Scale a text object
  - [ ] Change Text Parameters `edtext "C"` — Change the current text parameters
- [ ] Set Alignment... `setalign` — Set up alignment defaults
- [ ] Align `align` — Align selected objects
- [x] Horizontal Dimension `hdim` — Annotate the horizontal dimension of a line
- [x] Vertical Dimension `vdim` — Annotate the vertical dimension of a line
- [x] Slope Dimension `sdim` — Annotate a line along its slope
- [x] Angular Dimension `adim` — Annotate an angle between two lines
- [x] Radial Dimension `rdim` — Annotate a circle or arc with radius
- [x] Ordinate Dimension `odim` — Enter an ordinate dimension
- [x] Survey Dimension `surveydm` — Annotate a line with distance and bearing
- submenu **Edit Dimension**
  - [ ] Edit Dimension Properties `eddim` — Edit existing dimension text or properties
  - [ ] Cut Dimension Line `cutdimln` — Cut existing dimension witness line
  - [ ] Alter Dimension `dimalter` — Alter entity by changing dimension text
- [x] Add Arrow `arrow` — Draw an arrow
- [x] Add Balloon `balloon` — Enter text in a balloon with an arrow
- [x] Add/Rem Text Bubble `addrbaln` — Add or remove a bubble around existing text
- [ ] Enter Hatch/Solid Fill `hatch` — Choose a hatch pattern and draw it after choosing a hatch perimeter
- [ ] Alter Existing Hatch `addhatch` — Change the hatch pattern for an existing entity
- [ ] Draw All Hatch `plothat` — Redraw, showing all hatch patterns
- [ ] Draw Selected Hatch `plotwhat` — Redraw, showing hatching for selected entities
- [ ] Pick Index from Hatch `pickhatx` — Pick index from existing hatch
- [ ] Hatch -> Lines `hatchtol` — Convert a hatch pattern into individual lines
- [ ] Label Coord `labcoord` — Create coordinate labels point by point or in a table
- [ ] Coordinate Table `coordtable` — Create a coordinate table and/or label coordinates

## Menu: Tools

- submenu **Lock Cursor**
  - [ ] Lock to Line `#lockang "L"` — Choose a line to define the cursor lock angle
  - [ ] Jump and Lock Line `#lockang "J"` — Jump to a line, and use it to define the cursor lock angle
  - [ ] Lock Geom Line `#lockang "G"` — Choose a geometry line to define the cursor lock angle
  - [ ] Lock Keyboard `#lockang "K"` — Lock the cursor to an angle entered from the keyboard
  - [ ] Lock Arc `#lockang "A"` — Lock the cursor to an arc or circle
  - [ ] Lock GeomCir `#lockang "C"` — Lock the cursor to a geometry circle
  - [ ] Perpendicular — key Y `#yperp` — Toggle the lock angle by 90 degrees from the current setting
  - [ ] 120 deg — key . `#iso120` — Set the lock angle to 120 degrees for isometric drawing
  - [ ] Hold — key + `#cursorhold` — Toggle the cursor angle lock state
  - [ ] Unlock — key ^K `#lockang "U"` — Unlock the cursor from the current angle lock
- submenu **Jumps**
  - [ ] Jump to Grab All Cursor — key A `#jumpall` — Jump to the nearest point inside the graball cursor, if any
  - [ ] Geom Intersection — key I `#jumpgeom` — Jump to the nearest geometry intersection
  - [ ] Jump Grid — key G `#jumpgd` — Jump to the nearest grid point
  - [ ] Jump Any Intersection — key 0 `#jumpint` — Jump to the nearest interesction of any type
  - [ ] Jump Point — key J `#jumppt` — Jump to the nearest point of any type
  - [ ] Jump Circle Center — key * `#jumpcen` — Jump to the nearest circle or arc center
  - [ ] Jump Near Element — key N `#jumpnear` — Jump to the nearest element of any type
  - [ ] Jump Mid Point Line — key C `#jumpratio .5 "Y"` — Jump to mid point of line
  - [ ] Last Fixed — key X `#jumpfixed` — Jump to the last fixed point, as indicated by the hedgehog
  - [ ] Ratio Jump — key O `#jumpratio` — Jump a fixed ratio between two points or along a line
  - [ ] Move to Coordinates — key U `#curtocoordenter` — Move to a given coordinate value
  - [ ] Polar Move — key P `#polarenter` — Move a given angle and distance
- [ ] Show Nodes `shownode` — Temporarily display all nodes in the drawing
- [ ] Dump Data... `dumpdata` — Dump out the drawing into an ASCII debug file
- [ ] Grid... `#griddef` — Change grid parameters
- [ ] Measure `#querydist` — Compute the distance between two points
- [ ] Polygon Area `qryarea` — Compute the area and perimeter of a polygon
- [ ] Add Data Item `data` — Add a data item to the drawing
- [ ] Edit Data Item `editdata` — Edit existing data item
- [ ] Query Entity `queryel` — Query an entity for all of its properties
- [ ] Bill of Materials... `bom` — Create a Bill of Materials
- [ ] Tidy Polygons `tidypoly` — Tidy polygons, remove duplicate lines
- [ ] Line to Polyline `linetopoly` — Convert connected line segments to a polyline
- [ ] Arc to Points `arctopnts` — Convert selected arc to points
- [ ] Expand `expand` — Create an expanded detail of a portion of the drawing
- [ ] Toggle ID mode `TogIDMode` — Toggle creation of ID's for new entities
- [ ] Bitmap List `EDITIMAGELIST` — Display a list of bitmaps in this drawing
- [ ] Locate Text `FINDTXT` — Locate a specified text string

## Menu: Objects

- [ ] Begin New Object `startpat` — Place all following entities into a new object
- [ ] Group into Object `linksel` — Group all selected entities into an object
- [ ] Explode Object `explode` — Explode grouped objects
- [ ] Show Objects `showobjs` — Show all objects, one at a time
- [ ] List Objects `listpat` — List, count and measure all objects
- [ ] Make Symbol `makesym` — Group entities together to make a symbol
- submenu **Edit Object**
  - [ ] Change Name `renampat` — Change the name of an object
  - [ ] Change Parent `parent` — Change the parent (owner) of an object
  - [ ] Change Hook Point `chpthook` — Change the insertion point of an object
- [ ] Update Objects `renew` — Update all objects with the same name as the current object
- [ ] Count Named Objects `exec ".\macro\countobjects"` — Count how many object exist with a given name
- [ ] Select Current Object `setcurobj "!"` — Select an object and make it the current one
- [ ] Blink Current Object `blnkcurobj` — Highlight the current object to help locate it
- [ ] Create Block `block` — Convert Selected items into a block
- [ ] Insert Block `insertint` — Insert a previously created block into the drawing

## Menu: Plot

- [ ] Generate `Plot` — Generate a plot
- [ ] Sheet File Editor `SheetEdit` — Create/Edit plot sheets

## Menu: Turn

- [ ] Setup `TurnSetup` — Track options
- [ ] Vehicle Dimensions `TurnVehicleDims` — Set the Vehicle dimensions
- [ ] Line Arc Line `TBENTLINE` — Draw line-arc-line with variable arc radii
- submenu **Define Path**
  - [ ] Manual Tracking `TurnDefinePathManual` — Define a path along wich vehicle must travel
  - [ ] Auto Tracking `TurnDefinePathAuto` — Define a path along wich vehicle must travel
- [ ] Run Simulation `TurnRunSimulation` — Edit intersection road layout
- submenu **Minimum Envelope**
  - [ ] Minimum Envelope Setup `TurnMinCircleSetup` — Minimum Envelope Setup
  - [ ] Create Minimum Envelope `TurnMinCircleRun` — Create a Minimum Envelope
- [ ] Add Profile `TurnAddProfile` — Add the Vehicle profile to the drawing
- [ ] Delete Run `TurnDeleteRun` — Delete the previous Simulation
- [ ] Display Results `TurnShowResults` — Display the Results dialog

## Menu: Settings

- [ ] Drawing Settings... `drawdef` — Set drawing defaults such as scale, coordinate system, and paper size
- [ ] View Settings... `#viewdef` — Set viewing defaults such as background color and annotation settings
- [ ] Re-Center Paper `centerpaper` — Recenter the sheet of paper on the drawing
- [ ] Sheet size and scale `#exec ".\macro\newscale"` — Set sheet size and scale, for ISO 'A' sizes precede with a 1 (eg 13 = A3)
- [ ] Change Magnify Factor `#chmag` — Change the default Magnify Factor
- [ ] Line Defaults... `#linetype` — Change the line defaults
- [ ] Polyline Defaults... `plinedef` — Set polyline defaults
- [ ] Parallel Defaults... `parlldef` — Set defaults for multiple parallel lines
- [ ] New Geometry Color... `geomlinepen` — Change the geometry linetype and color
- [ ] Set Text Defaults... `#textdef` — Set the default text parameters, such as size, font, and color
- submenu **Set Dim Defaults...**
  - [ ] Dim Defaults... `dimdef` — Set the default dimension parameters, such as color, font, and arrow style
  - [ ] Survey Dim Defaults... `surveydimsetup` — Set the defaults for survey dimensions
- [ ] Set Arrow Defaults... `arrowdef` — Set the arrow default parameters
- [ ] Set Balloon Defaults... `fitballn` — Set the balloon default parameters
- [ ] DXF/DWG Conversion Settings... `dxfsettings` — Set font and pen mappings for DXF/DWG conversions
- [ ] AllyCAD DOS Conversion Settings... `doscadsettings` — Set linetype and pen mappings for DOS Cad conversions
- [ ] Virtual Memory Settings... `setvmem` — Set virtual memory stuff
- [ ] Digitizer Settings... `setdigitizer` — Set digitizer comport, scaling etc.
- [ ] System Settings... `systemdef` — Set system defaults (macrocompile, ask logon etc.)
- [ ] Set Current Layer... `newlayer` — Choose which exisitng layer will be the current layer
- [ ] Set Visible Layers... `showlayer` — Choose which layers are visible
- [ ] Layer Settings... `editlay` — Create, scale, and set layers as current and visible

## Menu: ToolKit

- submenu **General...**
  - [ ] Calculator `exec ".\toolkit\general\ap_calc"` — Windows calculator
  - [ ] Batch Print `exec ".\toolkit\general\batch_print"` — Bulk print *.drg files
  - [ ] File Converter `exec ".\toolkit\general\ap_filecon"` — Bulk conversion of files
  - [ ] Read Excel Table `exec ".\toolkit\general\ap_readexcel"` — Read a table from excel and write on drawing
  - [ ] Layer Info on Plot `exec ".\toolkit\general\ap_plotinfo"` — Write date of plot and visible layers on plots
  - [ ] Divide an Angle `exec ".\toolkit\general\ap_equalang"` — Equally divide an angle into multiple parts
  - [ ] Divide a Line `exec ".\toolkit\general\ap_equaldiv"` — Equally divide a line into multiple parts
  - [ ] Total Line Length `exec ".\toolkit\general\ap_linesumlist"` — Total length of lines in a layer.
  - [ ] Hide Layer `exec ".\toolkit\general\ap_hide_layer"` — Select object and hide layer
  - [ ] Line/Pen by Layer `exec ".\toolkit\general\ap_lp_layer"` — Convert line/pen by layer to standard.
  - [ ] Arc Text `exec ".\toolkit\general\arctext"` — Write text on arc
  - [ ] Revision Cloud `exec ".\toolkit\general\ap_cloud"` — Write text inside revision cloud
  - [ ] Auto Number `exec ".\macro\autonum"` — Write autoincrementing text/numbers
  - [ ] Draw Centrelines `exec ".\toolkit\general\centrelines"` — Draw centrelines ('+' lines)
  - [ ] Draw Chamfered Rect `exec ".\toolkit\general\chamferect"` — Draw a chamfered rectangle
  - [ ] Draw Filleted Rect `exec ".\toolkit\general\filletrect"` — Draw a filleted rectangle
  - [ ] Set Layer from Element `exec ".\macro\chlay"` — Set the current layer to that of the indicated element
- submenu **Architectural...**
  - [ ] Setup `ARCHSETUP` — Architectural Setup Dialog
  - submenu **Walls**
    - [ ] Draw `ARCHDRAWWALLS` — Draw walls
    - [ ] Settings `ARCHSETWALLS` — Set walls
  - submenu **Roof Line**
    - [ ] Add to Plan `ARCHROOFLINE` — Add roof line to plan
    - [ ] Settings `ARCHSETROOFLINE` — Set roof line
  - [ ] Place Symbols `ARCHPLACESYM` — Place symbols
  - submenu **Elevations**
    - [ ] Draw `ARCHDRAWELEV` — Draw elevations
    - [ ] Settings `ARCHSETELEV` — Set elevations
  - submenu **Roof**
    - [ ] Add to Elevation `ARCHDRAWROOF` — Add roof to elevation
    - [ ] Settings `ARCHSETROOF` — Set roofs
  - submenu **Cross Sections**
    - [ ] Draw `ARCHDRAWXSECT` — Draw horiz and vert cross sections
    - [ ] Settings `ARCHSETXSECT` — Set cross sections
  - submenu **Stairs**
    - [ ] Draw `ARCHDRAWSTAIRS` — Draw stairs in plan and elevation
    - [ ] Settings `ARCHSETSTAIRS` — Set stairs
- submenu **Civil...**
  - [ ] Cut and Fill Lines `exec ".\toolkit\civil\ap_cut&fill2"` — Draw cut and fill lines
  - [ ] Sewer Capture `exec ".\toolkit\civil\ap_sewer"` — Sewer manholes and pipes.
- submenu **Mechanical...**
  - [ ] Setup `MECHSETUP` — Mechanical Setup dialog
  - submenu **Fasteners**
    - [ ] Bolts `MECHDRAWBOLTS` — Draw bolts, side or plan view
    - [ ] Nuts `MECHDRAWNUTS` — Draw nuts, side or plan view
    - [ ] Socket Screws `MECHDRAWSCREWS` — Draw various socket screws, side or plan view
    - [ ] Rivets `MECHDRAWRIVETS` — Draw rivets
    - [ ] Pins/Dowels `MECHDRAWPINS` — Draw pins and dowels
  - [ ] Drill Holes `MECHDRAWHOLES` — Draw side or plan view of drill hole
  - [ ] Draw Slots `MECHDRAWSLOTS` — Draw slots with optional centrelines
  - [ ] Draw Circles + CL `MECHDRAWCIRCLECL` — Draw concentric circles with centerlines
  - [ ] Add CL to Circle `MECHADDCLTOCIRCLES` — Add centrelines to an existing circle
  - submenu **Annotate**
    - [ ] Annotation Setup `MECHANNOTATIONSETUP` — Set mechanical toolkit annotation defaults
    - [ ] Welds `MECHDRAWWELDS` — Annotate welds
    - [ ] Tolerances `MECHDTOLERANCES` — Create a geometric tolerance annotation
    - [ ] Datum `MECHDTOLDATUM` — Draw a datum symbol
    - [ ] Surface Finish `MECHDSURFACEFINISH` — Create a surface finish annotation
  - submenu **Components**
    - [ ] Draw Springs `MECHDRAWSPRINGS` — Draw helical springs
    - [ ] Draw Shaft `MECHDRAWSHAFTS` — Draw shafts
    - [ ] Draw Gear `MECHDRAWGEARS` — Draw gears
    - [ ] Draw Links `MECHDRAWLINKS` — Draw links
    - [ ] Draw Flanges `MECHDRAWFLANGES` — Draw flanges
    - [ ] Rect to Round Duct `MECHRECTRND` — Draw and develop rect to round duct
  - submenu **Draw Tables**
    - [ ] Coordinate Table `MECHCOORDTABLE` — Create a coordinate table for this drawing
    - [ ] Parts List `MECHPARTLIST` — Create a parts list table for this drawing
    - [ ] User Table `MECHTABBOX` — Create a table of data in this drawing
- submenu **Structural...**
  - [ ] Building Grid `exec ".\toolkit\structural\ap_buildgrid"` — Draw a building grid
  - [ ] Steel Sections `exec ".\toolkit\structural\ap_section.mbf"` — Draw structural sections
- submenu **Survey...**
  - [ ] Street Numbers `exec ".\toolkit\survey\ap_streetnum"` — Insert street numbers
  - [ ] Coordinate Constant `exec ".\toolkit\survey\ap_constant"` — Read add or remove constant
  - [ ] Draw North Sign `exec ".\toolkit\survey\ap_northsign"` — Draw north sign
  - [ ] Draw Grid Crosses `exec ".\toolkit\survey\ap_gridcross"` — Draw grid crosses
  - [ ] Import Points `exec ".\toolkit\survey\loadcrd"` — Import coord points: PtNum, E(Y), N(X), Elev(Z)
  - [ ] Add Point `exec ".\toolkit\survey\addpt"` — Add a point to a drawing
  - [ ] Export Points `exec ".\toolkit\survey\exportpt"` — Export coord points: PtNum,E(Y), N(X), Elev(Z)
  - [ ] Jump to Points `exec ".\toolkit\survey\jump2pt"` — Jump to specific point number
  - [ ] Auto Join Points `exec ".\toolkit\survey\autojoin"` — Join points from point pair file
  - [ ] Connect Points `exec ".\toolkit\survey\connect"` — Connect point numbers
  - [ ] Traverse `exec ".\toolkit\survey\traverse"` — Draw line by entering distance and angle
  - [ ] Tachy Shots `exec ".\toolkit\survey\tachyshot"` — Perform tachy shots for field station
  - [ ] Splays `SURVEYSPLAYS` — Splay calculations
  - submenu **SG Diagram...**
    - [ ] Setup `SGDIAGRAMEDITOR` — Display the SG Diagram Setup dialog
    - [ ] Trace Figure `SGTRACEPOLYAREA` — Trace the consistency
    - [ ] Adjust Drawing `SGADJUSTDRAWING` — Change selected line to the Default line type
  - submenu **General Plan...**
    - [ ] Setup `SGGENPLANEDITOR` — Display the General Plan Setup dialog
    - [ ] Insert Titleblock `SGINSERTBORDER` — Draw the Titleblock onto the drawing
    - [ ] Insert Heading `SGINSERTHEADING` — Insert the General Plan heading
    - [ ] Erf numbering and Area Table `SGAREATABLE` — Add Erf numbers and/or Area Table
    - submenu **Add Dimensions...**
      - [ ] Dimension Erf `SGADDSURVEYDIMS` — Add Survey dimensions for an entire erf
      - [ ] Point-Point Dimension `SGADDSINGLESURVEYDIMS` — Add single survey dimensions
      - [ ] Multiple Dimension `SGADDMULTISURVEYDIMS` — Add survey dimensions for multiple erven
    - [ ] Outside Figure Table `SGTRACEAREA` — Create an Outside Figure table
    - [ ] Block Corners Table `SGBLOCKTABLE` — Create a Block Corners table
    - [ ] Reference Mark Table `SGREFERENCEMARKS` — Create a Reference mark table
    - [ ] Control Coords Table `SGTRIGBEACONS` — Create a Trig Beacon / TSM table
  - submenu **Sectional Plan...**
    - [ ] Setup `SGSECTIONEDITOR` — Display the Sectional Plans setup dialog
    - [ ] Section Manager `SGSECTIONMGR` — Manage section numbers, areas, PQ's etc.
    - [ ] Trace section `SGSECTIONTRACES` — Graphically trace a section.
    - submenu **Generate...**
      - [ ] Sheet 1 `SGSECTIONGENS1` — Generate Sheet 1.
      - [ ] Block Plan `SGSECTIONGENBP` — Trace the outside figure and generate a block plan.
      - [ ] Floor plan `SGSECTIONGENFP` — Generate a floor plan.
      - [ ] PQ sheet `SGSECTIONGENPQ` — Generate PQ sheet.
- [ ] Help `exec ".\toolkit\general\ap_appsHelp"` — Help for applications

## Menu: Windows

- [ ] Cascade `windowcascade` — cascade windows
- [ ] Tile Horizontally `windowtilehorz` — tilewindows horizontally
- [ ] Tile Vertically `windowtilevert` — tilewindows Vertically
- [ ] Close All `windowcloseall` — Close all windows
- [ ] Toggle Legend Window `LegendShow` — Show/hide the Legend window

## Menu: Help

- [ ] Contents `help` — 
- [ ] Index on Help... `helpindex` — 
- [ ] How to Use Help `helphelp` — Display help on help
- [ ] Version Checking `configvercheck` — Configure version checking options
- [ ] About ... `about` — 

## Toolbar: File

- [ ] icon `showtool`: left `#toolbarpopup`, right `` — Show list of toolbars
- [ ] icon `filenew`: left `filenew`, right `delall` — Left: New.   Right: Delete all data
- [ ] icon `fileopen`: left `opendr`, right `readanyfile` — Left: Open.  Right: Insert drawing.
- [ ] icon `filesave`: left `filesave`, right `filesaveas` — Left: Save.  Right: Save as
- [ ] icon `hardcopy`: left `hardcopy`, right `zoomplot` — Left: Print.  Right: Zoom print
- [ ] icon `cut`: left `cut`, right `` — Cut
- [ ] icon `copy`: left `copy`, right `` — Copy
- [ ] icon `paste`: left `paste`, right `` — Paste
- [ ] icon `undo`: left `#undo`, right `` — Undo
- [ ] icon `redo`: left `#redo`, right `` — Redo
- [ ] icon `select`: left `selectnodes 0`, right `selectnodes 1` — Left: Select.  Right: Select nodes.
- [ ] icon `selectde`: left `selectdef`, right `` — Selection filters.
- [ ] icon `delselec`: left `delselect`, right `clearsel` — Left: Delete selected.   Right: Clear selection
- [ ] icon `querydis`: left `#querydist`, right `queryel` — Left: Measure. Right: Query an entity
- [ ] icon `qryarea`: left `qryarea`, right `exec ".\macro\area"` — Left: Area of a polygon. Right: Complex area.
- [ ] icon `showlaye`: left `showlayer`, right `exec ".\macro\showcurrent"` — Left:Visible layers. Right:Current only
- [ ] icon `editlay`: left `editlay`, right `exec ".\macro\chlay"` — Left:Layer editing. Right: From element

## Toolbar: Main

- [ ] icon `ptline`: left `ptline`, right `cir2p` — Left: Point to point lines. Right: Circle by 2 points.
- [ ] icon `line`: left `line`, right `#linetype` — Left: Chained lines. Right: Line defaults.
- [ ] icon `pline`: left `pline`, right `#plinedef` — Left: Polylines. Right: Polyline defaults.
- [ ] icon `rect`: left `rect`, right `exec ".\macro\polygon"` — Left: Rectangle. Right: Polygon
- [ ] icon `parlline`: left `parlline`, right `parlldef` — Left: Multiple parallel lines. Right: Parallel line defaults.
- [ ] icon `parll1`: left `parll1`, right `` — Single parallel line.
- [ ] icon `cir`: left `cir`, right `cirdia` — Left: Circle by center and perimeter point. Right: Circles by diameter.
- [ ] icon `arc`: left `arc`, right `arcr` — Left: Arc by three points. Right: Arc by radius.
- [ ] icon `symbol`: left `symbol`, right `newsymfl` — Left: Add symbols. Right: Load symbol file
- [ ] icon `text`: left `text`, right `#textdef` — Left: Draw text. Right: Set text defaults.
- [ ] icon `addrbaln`: left `addrbaln`, right `#picktxtp` — Left: Add text bubble. Right: Pick text defaults
- [ ] icon `hdim`: left `exec ".\macro\dims"`, right `dimdef` — Left: Dimensions. Right: Set Dimension defaults
- [ ] icon `surveydm`: left `exec ".\macro\surveydm"`, right `surveydimsetup` — Left: Survey dimensions. Right:Set survey dimensions defaults
- [ ] icon `hatch`: left `hatch`, right `addhatch` — Left: Insert hatch. Right: Alter existing hatch
- [ ] icon `arrow`: left `arrow`, right `arrowdef` — Left: Add an arrow. Right: Set arrow defaults
- [ ] icon `balloon`: left `balloon`, right `fitballn` — Left: Add a balloon. Right: Set balloon defaults
- [ ] icon `done`: left `#done`, right `#done` — Done (Quit current operation)

## Toolbar: View

- [ ] icon `Redraw`: left `#refresh`, right `#redraw` — Left: Refresh screen Right: Redraw
- [ ] icon `Zoom`: left `#zoom`, right `#zoom "A"` — Left: Zoom menu. Right: Zoom All
- [ ] icon `zoomw`: left `#zoom "W"`, right `#zoom "E"` — Left: Zoom window. Right: Zoom selection set
- [ ] icon `zoomv`: left `#zoom "v"`, right `#zoom "d"` — Left: Zoom into a pre-defined view (1-9). Right: Define zoom views
- [ ] icon `zooml`: left `#zoom "l"`, right `#zoom "n"` — Left: Step back thro' zooms (* (Num)). Right: Go forward thro' zooms (/ (Num))
- [ ] icon `pan`: left `#pan`, right `#longpan` — Left: Pan across screen (P). Right: Pan using pan box (L)
- [ ] icon `magnify`: left `#magnify`, right `#demag` — Left: Magnify drawing at cursor position (M). Right: Demagnify drawing (D)
- [ ] icon `viewdef`: left `#viewdef`, right `#chmag` — Left: Set view settings, e.g. background colour. Right: Change magnify factor
- [ ] icon `plothat`: left `plothat`, right `` — Refresh, showing all hatch patterns

## Toolbar: Modify

- [ ] icon `trim`: left `trim 2 ! 0`, right `trim 1 ! 0` — Left: Trim 2 lines/arcs. Right: Trim 1 line/arc
- [ ] icon `fillet`: left `fillet 2 !`, right `fillet 1 !` — Left: Fillet 2 lines/arcs Right: Fillet first line/arc)
- [ ] icon `chamfer`: left `chamfer "D"`, right `chamfer "A"` — Left: Chamfer by distance. Right: Chamfer by angle
- [ ] icon `divide`: left `divide`, right `joinline` — Left: Divide/Extend. Right: Join lines
- [ ] icon `divideln`: left `exec ".\macro\divedln"`, right `` — Divide/Edit
- [ ] icon `cut&rub`: left `exec ".\macro\cut&rub1"`, right `exec ".\macro\cut&rub2"` — Left: Cut & rub 1 place. Right: Cut & rub 2 places
- [ ] icon `snip`: left `snip`, right `polysnip` — Left: Snip. Right: Polygon snip
- [ ] icon `movept`: left `exec ".\macro\movept"`, right `` — Move a point and all lines joined to it
- [ ] icon `stretch`: left `stretch "Y"`, right `stretch "N"` — Left: Stretch all. Right: Stretch Selected
- [ ] icon `move`: left `move`, right `` — Move selection set
- [ ] icon `mirror`: left `mirror`, right `` — Mirror selection set
- [ ] icon `scale`: left `scale`, right `` — Resize selection set
- [ ] icon `repeat`: left `repeat`, right `` — Copy selection set in a linear or polar fashion
- [ ] icon `drop`: left `drop`, right `` — Copy selection set
- [ ] icon `rotate`: left `rotate`, right `` — Rotate selection set
- [ ] icon `wsnewlay`: left `wsnewlay`, right `` — Move selection set to another layer
- [ ] icon `copytola`: left `copytolayer`, right `` — Copy selection set to another layer
- [ ] icon `align`: left `align`, right `setalign` — Left: Align selected. Right: Set alignment style

## Toolbar: Geometry

- [ ] icon `makegeom`: left `makegeom`, right `glineprl` — Left: Copy existing entity to geom. Right: Offset geom line/circle
- [ ] icon `gcross`: left `gcross`, right `` — Geometry cross
- [ ] icon `glineslp`: left `glineslp`, right `exec ".\macro\geommenu"` — Left: Sloped geom line - any angle. Right: Sloped geom line - preset angle
- [ ] icon `glnperpb`: left `glnperpb`, right `glinepp` — Left: Perpendiculer bisector. Right: Geometry line through two points
- [ ] icon `glntanc`: left `glntanc`, right `glntancc` — Left: Geom line tangent to circle. Right: Geom line tangent to 2 circles
- [ ] icon `gcir`: left `gcir`, right `gcirdia` — Left: Geometry circle. Right: Concentric geometry circles
- [ ] icon `gc3point`: left `gc3point`, right `` — Geometry circle through 3 points
- [ ] icon `gctanlp`: left `gctanlp`, right `gctancpt` — Left: Geom circle tangent to line. Right: Geom circle tangent to circle
- [ ] icon `gctanll`: left `gctanll`, right `gctan3l` — Left: Geom circle tangent to 2 lines. Right: Geom circle tangent to 3 lines
- [ ] icon `gctancc`: left `gctancc`, right `gctanlc` — Left: Geom circle tan to 2 circles. Right: Geom circle tan to line and circle
- [ ] icon `fillgeom`: left `fillgeom`, right `` — Draw lines and arcs by tracing over geometry
- [ ] icon `fillgcir`: left `fillgcir`, right `fillgarc` — Left: Draw circle by tracing geom circle. Right: Draw arc by tracing
- [ ] icon `toggeom`: left `toggeom`, right `geomlinepen` — Left: Turn geometry on/off. Right: Set geometry line and pen
- [ ] icon `delgeoel`: left `delgeoel`, right `delgeom` — Left: Delete a geometry element. Right: Delete all geometry

## Toolbar: Dimensions

- [ ] icon `hdim`: left `hdim`, right `` — Horizontal dimensions
- [ ] icon `vdim`: left `vdim`, right `` — Vertical dimensions
- [ ] icon `sdim`: left `sdim`, right `` — Sloped dimensions
- [ ] icon `adim`: left `adim`, right `` — Dimension an angle or arclength
- [ ] icon `rdim`: left `rdim`, right `` — Dimension an arc or a circle
- [ ] icon `odim`: left `odim`, right `` — Ordinate dimensions
- [ ] icon `dimdef`: left `dimdef`, right `eddim` — Left: Set up dimensions (i.e. colour etc.). Right: Edit dimensions
- [ ] icon `surveydm`: left `surveydm`, right `surveydimsetup` — Left: Survey dimensions. Right: Set up survey dimensions

## Toolbar: Screen

- [ ] icon `SetSquar`: left `#cursorhold`, right `#lockang "L"` — Left: Toggle cursor hold. Right: Lock cursor to a line
- [ ] icon `curmodez`: left `#curmode "Z"`, right `#curmode "I"` — Left: Any intersection mode. Right: Geometry intersection mode
- [ ] icon `curmodep`: left `#curmode "P"`, right `#curmode "T"` — Left: Perpendicular mode. Right: Tangent mode
- [ ] icon `arc`: left `arc`, right `arcr` — Left: Arc by three points. Right: Arc by radius.
- [ ] icon `polar`: left `#polarenter`, right `#curtocoordenter` — Left: Polar move. Right: Move to coordinates
- [ ] icon `Pan`: left `#pan`, right `#longpan` — Left: Pan across screen. Right: Long pan
- [ ] icon `cir`: left `cir`, right `cirdia` — Left: Circle by two points. Right: Circles by diameter.
- [ ] icon `Redraw`: left `#refresh`, right `#redraw` — Left: Refresh screen Right:Redraw
- [ ] icon `text`: left `text`, right `#textdef` — Left: Draw text. Right: Set text defaults.
- [ ] icon `rect`: left `rect`, right `exec ".\macro\polygon"` — Left: Rectangle. Right: Polygon
- [ ] icon `curmodea`: left `#curmode "A"`, right `#curmode "F"` — Left: Graball. Right: Freehand
- [ ] icon `delselec`: left `delselect`, right `clearsel` — Left: Delete selected. Right: Clear selected
- [ ] icon `line`: left `line`, right `ptline` — Left: Chained lines. Right: Point to point lines.
- [ ] icon `Zoom`: left `#zoom`, right `#zoom "A"` — Left: Zoom menu. Right: Zoom all
- [ ] icon `magnify`: left `#magnify`, right `#demag` — Left: Magnify. Right: Demagnify
- [ ] icon `done`: left `#done`, right `queryel` — Left: Done (Quit current operation). Right: Query an entity

## Toolbar: Snaps

- [ ] icon `curmodef`: left `#curmode "F"`, right `#togglebigcursor` — Left: Change snap mode to Freehand. Right: Big cursor
- [ ] icon `curmodea`: left `#curmode "A"`, right `#curmode "A"` — Snap mode Graball.
- [ ] icon `curmodej`: left `#curmode "J"`, right `#curmode "J"` — snap mode nearest Point
- [ ] icon `curmodep`: left `#curmode "P"`, right `#curmode "P"` — snap mode Perp
- [ ] icon `curmodeg`: left `#curmode "G"`, right `#curmode "G"` — snap mode Grid
- [ ] icon `curmodei`: left `#curmode "I"`, right `#curmode "I"` — snap mode Geometry Intersection
- [ ] icon `curmodez`: left `#curmode "Z"`, right `#curmode "Z"` — snap mode Intersection
- [ ] icon `curmodee`: left `#curmode "E"`, right `#curmode "E"` — snap mode Circle center
- [ ] icon `curmoden`: left `#curmode "N"`, right `#curmode "N"` — snap mode Nearest Element
- [ ] icon `curmodet`: left `#curmode "T"`, right `#curmode "T"` — snap mode Tangent
- [ ] icon `SetSquar`: left `#cursorhold`, right `#exec ".\macro\ang_lock"` — Left: Toggle cursor hold. Right: Lock cursor angle
- [ ] icon `polar`: left `#polarenter`, right `#curtocoordenter` — Left: Polar move. Right: Move to coordinates

## Toolbar: Turn

- [ ] icon `turnsetup`: left `TurnSetup`, right `TurnSetup` — Display the Turn Setup dialog
- [ ] icon `TURNBENTLINE`: left `tbentline`, right `tbentline` — Draw line-arc-line with variable arc radii
- [ ] icon `turndefpath`: left `TurnDefinePathManual`, right `TurnDefinePathAuto` — LEFT: Manual define Turn path. RIGHT: Auto define Turn path
- [ ] icon `turndims`: left `TurnVehicleDims`, right `TurnVehicleDims` — Display the Vehicle dimension dialog
- [ ] icon `turnrun`: left `TurnRunSimulation`, right `TurnRunSimulation` — Run Simulation
- [ ] icon `turnprofile`: left `TurnAddProfile`, right `TurnAddProfile` — Add Vehicle profile
- [ ] icon `turndelrun`: left `TurnDeleteRun`, right `TurnDeleteRun` — Delete previous simulation
- [ ] icon `turnoutput`: left `TurnShowResults`, right `TurnShowResults` — Display the Results dialog
- [ ] icon `turnmin`: left `TurnMinCircleSetup`, right `TurnMinCircleRun` — LEFT: Display minimum Envelope setup. RIGHT: Create minimum Envelope
- [ ] icon `TURNDYNAMIC`: left `TurnRunDynamic`, right `TurnRunDynamic` — Run Dynamic simulation

## Toolbar: General

- [ ] icon `maccalc`: left `exec ".\toolkit\general\ap_calc"`, right `` — Windows calculator
- [ ] icon `batchprint`: left `exec ".\toolkit\general\batch_print"`, right `` — Bulk print *.drg files
- [ ] icon `convert`: left `exec ".\toolkit\general\ap_filecon"`, right `` — Bulk conversion of files
- [ ] icon `excel`: left `exec ".\toolkit\general\ap_readexcel"`, right `` — Read a table from exel and write on drawing
- [ ] icon `plotdata`: left `exec ".\toolkit\general\ap_plotinfo"`, right `` — Write date of plot and visible layers on plots
- [ ] icon `anglediv`: left `exec ".\toolkit\general\ap_equalang"`, right `` — Equally divide an angle into multiple parts
- [ ] icon `linedivide`: left `exec ".\toolkit\general\ap_equaldiv"`, right `` — Equally divide a line into multiple parts
- [ ] icon `totalline`: left `exec ".\toolkit\general\ap_linesumlist"`, right `` — Total length of lines in a layer
- [ ] icon `hidelay`: left `exec ".\toolkit\general\ap_hide_layer"`, right `` — Select object and hide layer
- [ ] icon `lplayer`: left `exec ".\toolkit\general\ap_lp_layer"`, right `` — Convert line/pen by layer to standard
- [ ] icon `arctext`: left `exec ".\toolkit\general\arctext"`, right `` — Write text on arc
- [ ] icon `cloud`: left `exec ".\toolkit\general\ap_cloud"`, right `` — Write text inside revision cloud

## Toolbar: Civil

- [ ] icon `cut&fill`: left `exec ".\toolkit\civil\ap_cut&fill2"`, right `` — Draw cut and fill lines
- [ ] icon `sewer`: left `exec ".\toolkit\civil\ap_sewer"`, right `` — Draw manholes and sewer pipes

## Toolbar: Structural

- [ ] icon `macgrid`: left `exec ".\toolkit\structural\ap_buildgrid"`, right `` — Draw a building grid
- [ ] icon `macsec`: left `exec ".\toolkit\structural\ap_section.mbf"`, right `` — Draw structural sections

## Toolbar: Survey

- [ ] icon `strnum`: left `exec ".\toolkit\survey\ap_streetnum"`, right `` — Insert street numbers
- [ ] icon `constant`: left `exec ".\toolkit\survey\ap_constant"`, right `` — Add or remove constants from X Y values
- [ ] icon `northsign`: left `exec ".\toolkit\survey\ap_northsign"`, right `` — Draw north sign
- [ ] icon `macgrid`: left `exec ".\toolkit\survey\ap_gridcross"`, right `` — Draw grid crosses
- [ ] icon `importpoints`: left `exec ".\toolkit\survey\loadcrd"`, right `` — Import coord points: PtNum, E(Y), N(X), Elev(Z)
- [ ] icon `addpoint`: left `exec ".\toolkit\survey\addpt"`, right `` — Add a point to a drawing
- [ ] icon `exportpoints`: left `exec ".\toolkit\survey\exportpt"`, right `` — Export coord points: PtNum,E(Y), N(X), Elev(Z)
- [ ] icon `jumptopt`: left `exec ".\toolkit\survey\jump2pt"`, right `` — Jump to specific point number
- [ ] icon `autojoin`: left `exec ".\toolkit\survey\autojoin"`, right `` — Join points from point pair file
- [ ] icon `cntpoint`: left `exec ".\toolkit\survey\connect"`, right `` — Connect point numbers
- [ ] icon `traverse`: left `exec ".\toolkit\survey\traverse"`, right `` — Draw line by entering distance and angle
- [ ] icon `tachyshot`: left `exec ".\toolkit\survey\tachyshot"`, right `` — Perform tachy shots for field station

## Toolbar: Architectural

- [ ] icon `setpaper`: left `ARCHSETUP`, right `` — Set defaults
- [ ] icon `extdswall`: left `ARCHDRAWWALLS`, right `ARCHSETWALLS` — Left: Draw walls, Right: Wall settings
- [ ] icon `roofline`: left `ARCHROOFLINE`, right `ARCHSETROOFLINE` — Left: Add roof line to plan, Right: Roofline settings
- [ ] icon `symbol`: left `ARCHPLACESYM`, right `` — Place symbols
- [ ] icon `elevations`: left `ARCHDRAWELEV`, right `ARCHSETELEV` — Left: Draw elevations, Right: Elevation settings
- [ ] icon `roof`: left `ARCHDRAWROOF`, right `ARCHSETROOF` — Left: Add roof to elevation, Right: Roof settings
- [ ] icon `cross_section`: left `ARCHDRAWXSECT`, right `ARCHSETXSECT` — Left: Draw cross section, Right: Cross section settings
- [ ] icon `stairs`: left `ARCHDRAWSTAIRS`, right `ARCHSETSTAIRS` — Left: Draw stairs, Right: Stair settings

## Toolbar: Mechanical

- [ ] icon `TURNSETUP`: left `MECHSETUP`, right `` — Set mechanical defaults
- [ ] icon `macbolt`: left `MECHDRAWBOLTS`, right `` — Draw bolts, side or plan view
- [ ] icon `macnut`: left `MECHDRAWNUTS`, right `` — Draw nuts, side or plan view
- [ ] icon `macpin`: left `MECHDRAWPINS`, right `` — Draw pins and dowels
- [ ] icon `capscrew`: left `MECHDRAWSCREWS`, right `` — Draw cap screws, side or plan view
- [ ] icon `drillhole`: left `MECHDRAWHOLES`, right `MECHDRAWSLOTS` — Left: Draw side or plan view of hole, Right: Draw a slot
- [ ] icon `concircles`: left `MECHDRAWCIRCLECL`, right `MECHADDCLTOCIRCLES` — Left: Concentric circles with CL, Right: Add CL to existing circle
- [ ] icon `RIVET`: left `MECHDRAWRIVETS`, right `` — Draw side or plan view of rivets
- [ ] icon `WELD_SYM`: left `MECHDRAWWELDS`, right `` — Draw welding spec annotation
- [ ] icon `MACTOL`: left `MECHDTOLERANCES`, right `` — Draw geometric tolerance annotation
- [ ] icon `MACDATUM`: left `MECHDTOLDATUM`, right `` — Draw datum symbol
- [ ] icon `MACHSURF`: left `MECHDSURFACEFINISH`, right `` — Draw surface finish annotation
- [ ] icon `SHAFT`: left `MECHDRAWSHAFTS`, right `` — Draw shafts
- [ ] icon `LINK`: left `MECHDRAWLINKS`, right `` — Draw links
- [ ] icon `FLANGE`: left `MECHDRAWFLANGES`, right `` — Draw flanges
- [ ] icon `GEAR`: left `MECHDRAWGEARS`, right `` — Draw spur gears
- [ ] icon `rectrnd`: left `MECHRECTRND`, right `` — Draw rectangle to round duct

## Toolbar: SG Diagram

- [ ] icon `turnsetup`: left `SGDIAGRAMEDITOR`, right `` — Display the SG Diagram setup dialog
- [ ] icon `SGTraceArea`: left `SGTRACEPOLYAREA`, right `` — Trace the consistency and generate a SG Diagram
- [ ] icon `SGAdjDrg`: left `SGADJUSTDRAWING`, right `` — Change selected line to the Default line type

## Toolbar: General Plan

- [ ] icon `turnsetup`: left `SGGENPLANEDITOR`, right `` — Display the General Plan Setup dialog
- [ ] icon `GPInsTBlock`: left `SGINSERTBORDER`, right `` — Draw the Titleblock onto the drawing
- [ ] icon `GPInsHead`: left `SGINSERTHEADING`, right `` — Insert the General Plan heading
- [ ] icon `ErfNum`: left `SGAREATABLE`, right `` — Add Erf numbers and/or Area Table
- [ ] icon `SDim`: left `SGADDSINGLESURVEYDIMS`, right `SGADDSURVEYDIMS` — Left: Add single survey dimensions, Right: Survey dimension an erf
- [ ] icon `GPSDimAll`: left `SGADDMULTISURVEYDIMS`, right `` — Add Survey dimensions multiple erven
- [ ] icon `GPFigTable`: left `SGTRACEAREA`, right `SGBLOCKTABLE` — Left: Create an Outside Figure table, Right: Create a Block Corners table
- [ ] icon `GPTrig`: left `SGTRIGBEACONS`, right `SGREFERENCEMARKS` — Left: Create a Trig Beacon / TSM table, Right: Create a Reference mark table

## Toolbar: Sectional Plan

- [ ] icon `turnsetup`: left `SGSECTIONEDITOR`, right `` — Display the Sectional Plans setup dialog
- [ ] icon `sgsectionmgr`: left `SGSECTIONMGR`, right `` — Manage section numbers, areas, PQ's etc.
- [ ] icon `SGTraceArea`: left `SGSECTIONTRACES`, right `` — Graphically trace a section.
- [ ] icon `sgsects1`: left `SGSECTIONGENS1`, right `` — Generate Sheet 1.
- [ ] icon `sgsectbp`: left `SGSECTIONGENBP`, right `` — Trace the outside figure and generate a block plan.
- [ ] icon `sgsectfp`: left `SGSECTIONGENFP`, right `` — Generate a floor plan.
- [ ] icon `sgsectpq`: left `SGSECTIONGENPQ`, right `` — Generate PQ sheet.
- [ ] icon `1`: left `#enterpt`, right `` — 
- [ ] icon `2`: left `line`, right `` — 
- [ ] icon `3`: left `done`, right `` — 
- [ ] icon `4`: left `#jumppt`, right `` — 
