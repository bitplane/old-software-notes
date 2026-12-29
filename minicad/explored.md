# MiniCAD 7 demo: what has been explored

## For the writer
**Later (finish and write stages): see `review.md` first.** Symbol placing in 2D and in walls, Set 3D View, roof, Extruded
Rectangle, Walkthrough and the Working Planes palette were tried after the lists below were written and replace
their open marks. A symbol is selected with the **<<** button in Resources.

State after four explore agents (the fourth, last 2D round: records, database worksheet, chamfer, attribute
dialogs, drawing size, save sheet), 29 December 2026. 3D and MiniPascal are in `explored-3d.md`. Workspace:
**7STANDRD**. Screenshots in `screens/` (third agent: `edit-`; fourth: `data-`, `attribute-`, `chamfer-`,
`save-sheet`); import pictures in `../testdata/`. Help topic numbers are the `[n]` in `help.txt`.
Marks: **[x]** tried to completion; **[~]** tried in part, or dialog/menu seen and effect not tried; **[ ]** open.
Later sections **at the end** (third, then fourth agent) replace older open marks above. No further explore
round is planned.

Most useful facts:
- Save, Save As, Save As Stationery, Revert, Print and every Export are grey. Closing a changed drawing says
  "Untitled4.mcd has changed.  This demo version does not allow documents to be saved." (OK / Cancel).
- **Imports work.** DXF (R12, ours) and DWG R12 (AC1009) come in with layers and colours. DWG AC1015 (R2000)
  is refused: "An error was encountered while importing the DXF/DWG file.  Can not continue.
  (AD:8, Unsupported AutoCAD version)". Help [520]: version 13 or lower. R13 itself not tried.
- Import Text Format runs a MiniPascal program from a `.txt` file and draws it.
- Open reads `.mcd` (disc sample opens). Double-clicking the Rectangle or Arc tool gives a "Create ..." dialog.
- **Tools work by click, move, click** (preference "Click Drag Drawing" is off).
- **Undo is one level**: a second Ctrl+Z redoes.
- Tried and working: Trim, Offset, Extend (to selected boundary), Fillet, Mirror, 2D Rotate, Clipping tool,
  Join, Clip / Add / Intersect Surface, Scale Objects, Align, Lock, Convert to Polygons, text and its menu,
  line weight / dash / arrow, hatch as default fill, linear / diametral / angular dimensions, new class.

**Now tried (fourth agent, details in its section):** record format, attaching it, filling it in, database
worksheet with totals, worksheet and row menus, **Chamfer (works)**, all five Edit Attributes dialogs, Drawing
Size, Save Sheet dialog, Set Origin's prompt.

**Still open, most useful first** (quote the help and say so): worksheet formulas and criteria (typing a formula
left the program unresponsive twice); placing a symbol; recalling a saved sheet; adding a layer; class visibility,
rename and remove; Combine Into Surface; Reshape moving a vertex (failed both ways); Set Origin's click; changing
colour/pattern of an existing object; Preferences tabs Display and Session; Resize, Shear, Eyedropper, Duplicate
Along Path, Trim (menu), Smoothing; Protractor, Tape Measure, Center Mark.

### Exact order of clicks
Each is what was done here; "menu > item" means click the menu, hover, click.
- **Constraint settings:** double-click the button on the Constraints palette.
- **A flyout tool:** press and hold the button (small triangle), slide right, release on the icon. The tool
  now on the button comes first in the row, the others follow in a fixed cycle (e.g. Line, Double Line,
  Leader Line; with Leader Line on the button: Leader, Line, Double Line).
- **Line:** click start, click end. (Dragging also places a first segment that then follows the mouse until clicked.)
- **Double Line:** choose it; click the preferences button (right end of the mode bar); type Separation; OK;
  click start, click each next point; double-click to stop.
- **Quarter Arc, Rounded Rectangle, Rectangle, Ellipse:** click one corner, click the opposite corner.
- **Rotated Rectangle:** drag along the first side, release, move across, click.
- **Freehand:** drag.
- **Regular Polygon:** click the centre, click the radius point.
- **Single-/Double-Line Polygon, Polyline:** click each corner, double-click the last.
- **2D Locus:** one click.
- **Add Surface:** draw two overlapping shapes; Edit > Select All; Tool > Add Surface.
- **Move:** select; Ctrl+M (Tool > Move > Move...); click in the X Offset box, type, Y Offset box, type; OK.
- **Duplicate:** select; Ctrl+D. **Duplicate Array:** select; Edit > Duplicate Array...; fill in; OK; if
  "Next Mouse Click" is chosen, click the place.
- **Import DXF/DWG:** File > Import > Import DXF/DWG; type the file name, Open; "DXF Import Options" > OK;
  if asked about Feet and Inches > Convert; if the version is too new, an error instead.
- **Import MiniPascal/text:** File > Import > Import Text Format; pick the `.txt`; it runs at once.
- **Layer visibility:** Organize > Layer Options > one of the five. **Active layer:** arrow beside the layer
  box in the data bar, pick a name. **Class:** the same on the class box.
- **Dimension:** Window > Tools > Dimensioning; pick Constrained Dim; drag from the first point to the second;
  move off; click where the dimension line goes.
- **Symbol:** select; Organize > Create Symbol...; name; OK; see it in Window > Resources (Ctrl+R).
- **Hatch:** select; Tool > Hatch...; choose a hatch; OK.

### Added by the fourth agent
- **Record format:** Window > Resources (Ctrl+R) > New... > Record Format > Create; type the name; New... for
  each field (name, type, default) > OK; OK.
- **Attach and fill in:** select the object; Obj Info > Data tab; tick the record; click a field, click the box
  below, type, Tab.
- **Database worksheet:** Organize > Create Database Worksheet; title; columns; OK.
- **Save Sheet:** Page > ViewBar > Save Sheet; name; OK.
- **Chamfer:** choose it (flyout on the Fillet button); settings button, click in each box and type; trim mode
  button; click the first line, move, click the second.

- **Editing tools:** select the object (for Trim and Extend the cutter or boundary) first, then pick the tool.
  Fillet: click one line, click the other. Mirror: click both ends of the axis. 2D Rotate: two clicks for a
  handle line, move, click. Clipping: two clicks for the marquee.

### Traps
- Dialogs ignore Escape. Return presses OK; click Cancel to back out. **Click in a box before typing**
  (Move, Chamfer Settings). Return did not close Chamfer Settings after failed typing.
- **Worksheet formulas:** after typing `=...` in a cell, Return, the check box and clicks did nothing and the
  program had to be restarted (twice). May be Wine or the automation; cause not found.
- An open message box ("There is no symbol currently selected.") blocks everything until OK.
- An Offset copy is filled and lies on top of the original, which then seems to be gone.
- Messages from tools used without what they need: "Select object to offset.", "In offset by distance mode, the
  offset distance must be non-zero", "Two or more unlocked objects must be selected." (Fillet, Chamfer).
- A crash ("Runtime Error! ... abnormal program termination") came once during Extend's first mode.
- While a click-click shape is unfinished, moving the mouse outside the drawing window **autoscrolls** it
  far off the page (grey or blank screen), and a click on a palette counts as a point. Finish the shape first.
  To get back: the views bar's page button (bottom left, right of "100"), then "100".
- Clicking "100" (or finishing near off-screen things) can ask "Center on off-screen object?" (Yes / No).
- With no symbol chosen, the 2D Symbol tool answers each click with "There is no symbol currently selected."
- Create Symbol takes the selected object out of the drawing and puts it in the Resources palette.
- Start-up, every Open and New show "Initialization Error ... no default printer selected". Click OK.
- Objects on a layer that is not active are drawn pale or not noticeably at all (default "Gray Others").
- Dragging a floating palette by its title once left the program deaf (seen once, first agent). Moving the
  palette window from outside (`xdotool windowmove`) is safe: `tools/restart.sh`.

## Window
- [x] Screen parts: menu bar; drawing window; data bar (X, Y; while drawing Ratio, A, ...; class list; layer
  list; zoom %); mode bar below it; rulers; views bar at the bottom left (zoom in/out, 100, etc.).
- [~] Palettes: 2D Tools, 3D Tools, Constraints (unnamed small one), Attributes, Obj Info (tabs Shape, Data),
  Resources (open at start; closed with its X). Dimensioning opens with Window > Tools > Dimensioning
 .

## Constraints palette
Buttons in two columns, rows top to bottom; names confirmed by the dialogs where marked. Original place
x 25/53, y 420-486.
- [~] Snap To Grid (left 1): double-click > **Set Grid** (Snap Grid X/Y 1/8", Reference Grid 1/2", Symmetrical,
  Show Grid Lines, Print Grid Lines, Grid Angle: Next Mouse Drag / Enter Angle 0°).
- [ ] Snap To Object (right 1).
- [~] Constrain Angle (left 2): **Angle Snaps**: Angles "30, 60" [on], "45" [on]; Alternate Coordinate System:
  Next Mouse Drag / Enter Angle 0°; Extensions Lines [on].
- [ ] Snap To Intersection (right 2).
- [~] Snap Points (left 3): **Smart Points**: Horizontal/Vertical Extensions [off], Extensions Lines [on], Use
  Floating Datum [on] ("NOTE: Use "G" key to manually set"), Datum Offset 0" [off].
- [~] Snap To Distance (right 3): **Snap Distance**: Multiple Divisions [off]; Snap By Fraction 1/4, Percent 25
  [chosen], Distance 0".
- [~] Snap To Edge (left 4): **Edge Snaps**: Use 2nd Vector [on], Use Floating Edge [off] ("NOTE: Use "T" key to
  manually set"), Snap to Offset 0" [off], Snap to Bisector [off], Snap to Extension Lines [off].
- [ ] Constrain Tangent (right 4). Help [374]: lines tangent to arcs, ovals, circles.
- SmartCursor cues seen beside the pointer: "Point", "Corner", "Bottom Right", "Angle", "Datum". Help [48, 384].
- [~] Line tool double-click: **Create Line**: Size Cartesian (±X, ±Y) or Polar (L, A); Location Next Click or
  X Pos, Y Pos; OK, Cancel. (It came up once by itself during testing; how is assumed from the other tools.)

## 2D tools (names from the program's TOOL resources)
Buttons in two columns, x 25 and 56, rows y 81, 103, 125, 147, 169, 191, 213, 235, 257, 279, 301.
The mode bar under the data bar names the tool and holds its modes.
- [ ] Pan / Move Page (81 left)
- [x] 2D Selection (81 right): click selects, handles shown; Obj Info fills in
- [ ] Zoom In, Zoom Out (103)
- [x] Text (125 left): click, type, pick the arrow to end. Obj Info "Text": Class, Layer, Width, Rot
- [x] Line (125 right): mode bar "Constrained/Unconstrained single line" (2 buttons)
- [x] Double Line: mode bar "Constrained double line.": constrained / unconstrained, 4 control modes,
  preferences. **Double Line Preferences**: Separation 0", Control Offset 0", Create Lines [chosen] / Create
  Polygons / Create Lines and Polygons, Cavity Lines..., OK, Cancel. With Separation 0 the dialog opens by
  itself when you try to draw. With 1/2": two parallel lines 1/2" apart.
- [~] Leader Line: mode bar "Constrained leader line." (2 modes). Two clicks gave one plain line, no
  arrowhead seen. Help [210]: press, drag, release for the first part.
- [~] Arc (147 left): double-click > **Create Arc** (Width/Height, Start Angle 0°, Arc Angle 45°, Use Next
  Click or X/Y, Align Point To). Drawing: mode bar "Arc by Radius" and 5 mode buttons; a drag sets radius and
  start angle (StartA/ArcA shown in the data bar). Never completed.
- [x] Quarter Arc: two clicks > quarter of an ellipse, filled white
- [x] Rectangle (147 right): two clicks. Double-click > **Create Rectangle**
- [x] Round Rect: "Rounded Rectangle Tool", two clicks; a preferences button on the mode bar (not opened)
- [x] Rotated Rect: "Rotated Rectangle Tool": drag first side, then click the other side. Help [224]: Obj Info
  calls it a polyline
- [x] Polyline (169 left): clicks, double-click to end; drawn open
- [x] Freehand: "Freehand Tool": drag
- [x] Ellipse (169 right): two corners of a box; a square box gives a circle
- [x] Single Line Polygon (191 left): "Single-Line Polygon Tool": clicks, double-click; filled polygon
- [x] Double Line Polygon: "Double-Line Polygon": 4 control modes + preferences; used the 1/2" separation;
  ended with double-click: two nested outlines, left open where not clicked back to the start
- [x] Regular Polygon: "Inscribed Polygon. Ctrl key toggles to Circumscribed.": 3 modes and a "#" (sides)
  button; click centre, click radius: a hexagon by default
- [~] 2D Symbol (191 right): with none chosen, "There is no symbol currently selected."
- [ ] Symbol Paint
- [x] 2D Locus: "2D Locus Tool": one click leaves a small boxed cross
- [ ] Trim, Offset, Extend (213 left)
- [ ] 2D Reshape, Resize, Shear, Clipping (213 right)
- [ ] Fillet, Chamfer (235 left)   - [ ] Eyedropper (235 right)
- [ ] Duplicate Along Path, Mirror (257 left)   - [ ] 2D Rotate (257 right)
- [ ] PropertyBounds, Parking Space; Straight Stair, FancyDoor, Shutter (row 279)
- [ ] Number Stamp, RevisionCloud; Wall, Duplicate Symbol In Wall, ButtJoin, YJoin (row 301)
- [ ] 3D Tools (third agent)

## Dimensioning palette (Window > Tools > Dimensioning)
A small 2 x 3 palette: unconstrained | constrained; angular | circular (and centre mark, order from resources);
protractor | tape measure.
- [x] Constrained Dim: "Constrained Linear Dimension", 5 mode buttons; drag between two points, click to place.
  A dimension with its value (3/4") was drawn, in class Dimension. Help [333-335]: linear, chain, base-line.
- [~] Protractor: "Protractor Tool. Drag between two segments to define angle." (2 modes); not used
- [ ] Unconstrained Dim, Angular Dim, Center Mark, Circular Dimension, Tape Measure

## Menus (as shown on screen, `screens/menus-7standrd.png`)
Menu x positions at y=11 (full window): File 15, Edit 46, Tool 79, Organize 125, Page 175, Text 213,
Model 252, View 293, Window 338, Help 382.

### File
- [x] New... (Ctrl+N): at once an `Untitled2.mcd` window (after the printer message)   - [x] Open... (Ctrl+O): Windows file box "Open MiniCad File"
- [ ] Close (Ctrl+W) (Window > Close All gives the demo message, see top)
- [x] Save (Ctrl+S), Save As..., Save As Stationery..., Revert To Saved, Print... (Ctrl+P): grey
- [~] Overlays >: 7STANDRD, AEC, ELECTRIC, LG_MON, MC6_STD, MECH, SM_MON, TERRAIN, TOOLKIT
- [~] Import >: DXF/DWG, Metafile, Metafile as Picture, PICT, PICT as Picture, EPSF, Text Format, Worksheet
  - [x] DXF/DWG: file box "Import AutoCAD File", "AutoCAD Files (*.dxf;*.dwg)"; then **DXF Import Options**:
    "Try to center drawing on page" [on], "Try to convert 3D objects to 2D" [on]; then "This DXF/DWG file was
    not created in Feet and Inches.  Do you want to convert the file to Feet and Inches or cancel?" (Convert /
    Cancel). Results in `../testdata/README.md`. 1 drawing unit came in as 1".
  - [x] Text Format: file box "Select Program File", "Text Files (*.txt)"; runs as MiniPascal. A mistake gives
    "A MiniPascal error has occurred.  Refer to the file "Error Output" for a further explanation."; the file is
    `ErrorOut.txt` in the program folder (line number, caret, "{ Error: Identifier not declared. }").
  - [ ] Metafile, PICT, EPSF, Worksheet
- [x] Export >: DXF/DWG, Metafile, PICT, QuickDraw 3D, EPSF, Database, Worksheet, Text Format, MiniCad 6: all grey
- [ ] Print Setup...   - [ ] Document Preferences...   - [ ] MiniCad Preferences...
- [~] Recent files (1-4)   - [ ] Exit (Ctrl+Q)

### Edit
- [x] Undo (Ctrl+Z): took back Add / Clip / Intersect Surface
- [ ] Cut (Ctrl+X), Copy (Ctrl+C), Paste (Ctrl+V), Paste In Place, Paste As Picture, Clear
- [ ] Purge Unused Objects...
- [ ] Edit Attributes >: Arrow Heads..., Color Palette..., Dash Styles..., Line Thickness..., Patterns...
- [x] Duplicate (Ctrl+D): copy 1/2" right and 1/2" up, the copy selected. The Line tool was current
  afterwards (seen once)
- [~] Duplicate Array... (defaults: Linear, Number 1, Manual X 0" Y 0", Resize 1.0000, Rotate 45°; OK with
  these put a copy on the original): dialog "Duplicate": Linear Array (Number) / Rectangular Array (Rows, Columns) /
  Circular Array (Number, Angle 45°); Offset: Next Mouse Click or Manual X, Y; Resize (X Scale, Y Scale);
  Rotate (Angle)
- [x] Select All (Ctrl+A): selects all, handles on every object
- [ ] Smoothing >: No, Bezier Spline, Cubic Spline, Arc   - [ ] Lock, Unlock

### Tool (items below Scale Objects are grey with nothing selected)
- [x] Move >: Move... (Ctrl+M): the selection moved. Typing straight away does not go into X Offset (typed
  2", Tab, 1" moved 1" right only): click in the box first. It opens **Move Selection**: Cartesian (X Offset, Y Offset) or Polar (Distance,
  Angle). [ ] Move 3D..., Nudge (Ctrl+,)
- [ ] Send >: Forward, Backward, to Front (Ctrl+F), to Back (Ctrl+B)
- [ ] Align >: Align Objects... (Ctrl+=), Align to Grid (Ctrl+-)
- [~] Rotate >: Rotate..., Rotate 3D... (grey in plan view), Rotate Left 90° (Ctrl+L), Rotate Right 90°, Flip
  Horizontal, Flip Vertical (menu seen)
- [~] Scale Objects...: X Factor 1.0000, Y Factor 1.0000; Scale text; Entire drawing
- [~] Hatch...: **Select Hatch**: list ("Default Hatch"), "100 % of actual size" preview, OK, Cancel, New...,
  Edit..., Duplicate, Remove. Not applied to anything you can see.
- [x] Add Surface: rectangle + circle selected > one outline round both
- [~] Clip Surface: both selected; no visible change (the circle still lay on top; move it to see)
- [~] Intersect Surface: a new shape of the overlap appeared, both originals stayed
- [ ] Join (Ctrl+J), Trim (Ctrl+T), Convert to Lines / Polygons, Combine Into Surface
- [ ] TrueType To Polyline, Trace Bitmap..., Engineering Properties..., Structural Shapes..., Cam Construction...

### Organize
- [~] Layers...: **Layers Setup**: Name, layer list, Top/Up/Down/Bottom, Active Layer, Normal / Grayed /
  Invisible, Z, ±Z, Transfer Mode (Paint), Description, OK, New, Remove, Colors..., Scale... No Cancel seen
 
- [x] Layer Options > Active Only (other layers vanish), Gray Others (ticked by default, others pale), Show
  Others (looked like Gray Others here), Show/Snap Others, Show/Snap/Modify Others (all drawn in their own
  colours)   - [ ] Align Layer Views
- [x] Data bar lists: layer arrow > "Layers..." and the layers, the active
  one ticked; class arrow > "Classes..." and the classes. The class box shows "?" with mixed classes selected.
- [ ] Group (Ctrl+G), Ungroup (Ctrl+U), Edit Group (Ctrl+[), Exit Group (Ctrl+]), Top Level
- [~] Classes... (dialog; nothing added or hidden): list (Dimension, None), Normal / Invisible, Rename..., New..., Remove
- [x] Create Symbol...: **Create Symbol**: Name "Symbol #1"; Insertion Point: Plan Projection Center [chosen] /
  Next Mouse Click. OK: the object leaves the drawing and "Symbol #1" with a preview is in Resources
 
- [ ] Symbol to Group, Symbol Edit..., Link Text to Record, Create Database Worksheet
- [ ] Custom Selection..., Custom Tool/Attribute..., Custom Visibility...

### Page
- [~] Scale...: **Layer Scale**: Architectural 1/16"...3", 1"=10'...1"=100'; Engineering 1:1, 1:2, 1:4, 1:5,
  1:10, 1:25, 1:50, 1:100, 1:200, 1:500; Enlargement 2x...200x; Paper Scale 1:n; All Layers, Scale Text
- [~] Units...: **Set Units**: Set Units For (Display and Primary Dimensions), Unit Name (Feet & Inches),
  Decimal or Fractions, Display Precision 1/8, Dimension Precision 1/8, Angular Precision 0°
- [ ] Drawing Size...
- [~] Set Grid... (Ctrl+8): Snap Grid X/Y 1/8", Reference Grid 1/2", Symmetrical, Show Grid Lines, Print
  Grid Lines, Grid Angle (Next Mouse Drag / Enter Angle 0°)
- [ ] Set Origin... (Ctrl+9), Grid Creator, Guides >, ViewBar > (Normal Scale Ctrl+3, Fit to Window Ctrl+4,
  Fit To Objects Ctrl+6, Save Sheet...), Tablet

### Text
- [ ] Font >, Size > (Set Size...), Style >   - [~] Left (ticked), Center, Right
- [~] Single Space (ticked), 1-1/2 Space, Double Space, Other...   - [ ] lower case, UPPER CASE, Title Caps

### Model (second agent)
- [ ] Add Solids, Subtract Solids..., Intersect Solids, Extrude (Ctrl+E), Multiple Extrude, Sweep,
  Convert to Mesh, Convert to 3D Polys, Terrain Modeler >, Floor..., Column..., Roof..., Wall Framer,
  Cut 2D Section, Cut 3D Section, Rotate to Zero

### View (second agent)
- [ ] Standard Views >, Projection >, Rendering >, Perspective >, Lighting > (Set Layer Ambient..., Sun
  Position), Create Layer Link..., Move Working Plane..., Rotate Working Plane..., Set 3D View (Ctrl+0),
  Rotate 3D View...

### Window
- [x] Tools > Dimensioning, 3D Tools (ticked), 2D Tools (ticked)
- [~] Constraints (ticked), Attributes, Object Info (Ctrl+I), Working Planes, Resources (Ctrl+R)
  - [~] Resources: folder list starting at MC7Demo (files and folders), buttons Run, Find..., New..., Rename...,
    Delete, a row of 5 filter buttons, symbol previews below
  - [~] Attributes: fill style "Solid", fill colour, pen style "Solid", pen colour, line weight, arrow boxes
- [x] Close All (demo message); the menu ends with the open drawings, click one to bring it up
- [ ] Tile, Cascade, Arrange Icons, Use Full Screen

### Help
- [ ] Contents..., Keys..., How to Use Help..., About MiniCad...

## Third explore agent: editing, text, attributes, data (29 December 2026)

Set-up: `steps`-free restart with `tools/restart.sh`, then Ctrl+I and Obj Info moved to 870,450. At 100 %, 72 px = 1".
**Press-drag-release is click, move, click here** (Fillet, Extend, Mirror axis): click the first point, click the second.

### 2D editing tools (rows 213 to 257 of the 2D palette)
- [x] **Trim Tool** (213 left). Select the cutting object(s) first (a rectangle), pick Trim, click the other object
  on the part that is to go. The line across the rectangle lost its part right of the edge; Obj Info: Line ±X 2 1/8".
  `screens/edit-trim.png`
- [x] **Offset Tool** (flyout on the same button). Mode bar: "Offset by distance mode." | point mode | settings
  (x 83, y 84) > **Offset Tool**: Offset 0", Multiple Objects, Cancel, OK. Select object, set 1/4", click outside:
  rectangle 2 1/8 x 1 1/2 gave 2 5/8 x 2; a second click, 3 1/8 x 2 1/2 (each from the last copy). The copy is
  filled and lies on top, so the smaller original is hidden under it. With 0: "In offset by distance mode, the
  offset distance must be non-zero". With nothing selected: "Select object to offset." `screens/edit-offset.png`
  [ ] Offset by point mode (help [252]).
- [x] **Extend Tool** (same flyout). Select the boundary (vertical line), pick Extend, second mode button
  (44,84) "Extend to selected boundary object(s).  Click on object to extend.", click the line: it grew to the
  boundary. First mode "Extend object to boundary object. Click on the object to extend.": see crash below, did
  not work here. `screens/edit-extend.png`
- [x] **Fillet Tool** (235 left). Modes (y 84): x 23 "Places fillet without affecting other objects.", x 48 split
  (help [264]), x 73 "Trims or extends lines/arcs to meet the fillet endpoints."; settings button x 107 >
  **Fillet Settings**: Fillet Radius 0", OK, Cancel. Click first line, click second line. Radius 1/2" on two
  lines meeting at a right angle: an Arc (Obj Info: Ctr X -1 5/8", Ctr Y 1 1/8", Radius 1/2", Dia.); in trim mode
  the 2 1/8" line became 1 5/8". `screens/edit-fillet.png`
- [~] **Chamfer Tool** (flyout on the Fillet button). "Places chamfer without affecting other objects.";
  settings (118,84) > **Chamfer Settings**: Entry Options: First and Second Lines / First Line and Angle
  [default]; Chamfer Values: First Line 0", Angle 0° (or Second Line). Trim mode "Trims or extends lines to meet
  the chamfer endpoints." with 1/2" and 1/4", clicking the two lines, twice gave "Two or more unlocked objects
  must be selected." and no chamfer. Not got further.
- [x] **Mirror Tool** (257 left). Modes: "Mirror Tool" (x 20) / "Mirror and Duplicate" (x 44). Select, click the two
  ends of the axis. A rectangle 1 x 3/4 gave a second object of the same size, which Obj Info calls **Polygon**.
  `screens/edit-mirror.png`
- **Crash seen once:** after Extend's first mode with nothing selected ("Click on bounday object.", sic) and a
  click on the arrow tool and drawing: "Microsoft Visual C++ Runtime Library ... Runtime Error! Program:
  C:\MC7Demo\MINICAD.EXE abnormal program termination". Cause not established.
- [x] **2D Rotate** ("Rotate Selection Tool", 257 right): select, click two points (a handle line), move, click.
  A rectangle 2 x 1 became a **Polygon**, box 2.2" x 2". `screens/edit-rotate.png`
- [x] **Clipping Tool** (flyout on 213 right). Modes (y 84) x 20 "Removes area inside of marquee from selected
  object(s).", x 44 outside, x 70 "Splits selected object(s) at the marquee boundary." Select, click two corners of
  the marquee. Inside: rectangle 2 x 2 lost a corner, now Polygon; split: two Polygons. `screens/edit-clip-tool.png`
- [~] **2D Reshape** (same flyout). "Moves handles of polygons."; mode bar (y 84): move x 19, "Change vertex to
  corner point." x 46, "Add a corner vertex to the object." x 70, delete x 96, hide edges x 122, vertex types
  x 158-234, settings x 269. Rectangles are not reshaped (help [253]); after Tool > Convert to Polygons handles
  show on corners and mid-sides, but moving one was not achieved here (drag or two clicks).
- [ ] Resize, Shear (same flyout), Eyedropper, Duplicate Along Path (flyout with Mirror)

### Tool menu, Edit menu (items: Tool x 114, Edit x 90)
Tool y: Move 30, Send 47, Align 65, Rotate 82, Scale Objects 109, Hatch 138, Join 162, Trim 178, Add 196, Clip 214,
Intersect 230, Convert to Lines 247, to Polygons 263, Combine 280. Edit y: Undo 30, Edit Attributes 184,
Duplicate 210, Duplicate Array 227, Select All 245, Smoothing 261, Lock 288, Unlock 304.
- [x] Rotate Left 90° (Ctrl+L): rectangle 2 x 1 became 1 x 2, still Rectangle.
- [x] Scale Objects: X Factor, Y Factor, [ ] Scale text, [ ] Entire drawing. 2 and 0.5 turned 1 x 2 into 2 x 1.
  `screens/edit-scale-undo-join.png`
- [x] **Undo is one level**: Ctrl+Z took back the scale; a second Ctrl+Z put it back.
- [x] Join (Ctrl+J): two lines that did not meet were extended to a corner; they stay two "Lines".
- [x] Clip Surface: square behind, circle in front, both selected: the square gets the circle's bite (move the
  circle away to see it); result "Polyline", 2 x 2. `screens/edit-clip-surface.png`
- [x] Convert to Polygons: rectangle's Obj Info then says Polygon.
- [ ] Combine Into Surface (help [448]; grey for one object), Convert to Lines, Trim (Ctrl+T)
- [x] Align Objects (Ctrl+=): **Align Objects**: X: Left Sides [chosen] / L/R Centers / Right Sides; Y: Tops /
  T/B Centers / Bottoms. Three squares lined up on the leftmost side. `screens/edit-align-group.png`
- [~] Group (Ctrl+G): Obj Info says Group. Ctrl+U Ungroup not seen.
- [x] Lock (Edit > Lock): Obj Info fields grey; Delete and Select All + Delete leave the locked object.
  `screens/edit-lock-array.png`
- [x] Duplicate Array > **Duplicate**: Linear Array (Number) / Rectangular Array (Rows, Columns) / Circular Array
  (Number, Angle 45°); Offset: Next Mouse Click / Manual X, Y; Resize (X Scale, Y Scale); Rotate (Angle).
  Rectangular 2 x 3 with X, Y 3/4" on a 1/2" square: squares at 3/4" pitch, original at lower left, copies to the
  right and **upward**. The picture also has larger outlines that were not explained:
  retry on an empty drawing before quoting it.

### Text
- [x] Text tool: click, type, click the arrow. Obj Info: Text, Width, Rot.
- [x] Text menu (items x 227 when text is selected): Font > (the PC's installed fonts), Size > Set Size..., 6, 9,
  10, **12** (ticked), 14, 18, 20, 24, 28, 36, 48, 72, 96, 144; Style > **Plain Text**, Bold, Italic, Underline;
  **Left** / Center / Right; **Single Space** / 1-1/2 Space / Double Space / Other...; lower case / UPPER CASE (y 243,
  turned "Plain text 123" into "PLAIN TEXT 123") / Title Caps. `screens/edit-text-menus.png`

### Attributes palette (Window > Attributes; here moved to 870,30)
Top to bottom: fill style (914,64), fill colour (918,91), pen style (914,113), pen colour (918,136), line weight
(912,154), start arrow box (890,170), end arrow box (906,170), arrow style list (924,170).
- [x] Fill style: **None, Solid, Pattern, Hatch**. Hatch then shows a second box, "Default" (the hatch's name).
- [x] Line weight list: **Set Thickness..., 0, 1** (ticked), **28, 42, 70, 98**, then a "XX" line sample, then the
  solid line (ticked) and about ten dash and dot-dash styles.
- [x] Arrow list: filled, open, "< >", filled dot, open dot, slash, X, **Edit...**. The boxes switch the ends on.
- [x] A selected line given the second dash style, weight 42 and the start box: thick dashed line with an arrow
  at its first point.
- [x] **With nothing selected the palette sets the default** for new objects: after choosing Hatch, the next
  circle was drawn with the "Default" hatch (diagonal lines). That is "applying a hatch" as tried here.
- [ ] Changing the fill of an existing object, colours, Pattern, Set Thickness..., Tool > Hatch... on an object.
- [~] Edit > Edit Attributes > (items x 285): **Arrow Heads..., Color Palette..., Dash Styles..., Line
  Thickness..., Patterns...** (submenu seen, dialogs not opened). No Eyedropper test.

### Dimensioning palette, the other kinds
This time the palette opened at the left edge: buttons x 21 / 51, y 299, 320, 342 (and the drawing window
moved about 38 px right). Layout: unconstrained | constrained; angular | circular; protractor | tape.
- [x] **Unconstrained Linear Dimension** (3 modes): click one end, click the other, move off, click. A diagonal
  line of 1 5/8" x 1 5/8" read 2 1/4".
- [x] **Circular**: "Interior Diametral Dimension" (4 modes and 2 more buttons; help [338-342] diameter and radius,
  inside and outside): click the circle, click where the leader ends. A 2" circle read ⌀ 2".
- [x] **Angular**: "Angular Dimension Tool:  Angle between two objects." (2 modes): click one line, the other,
  then place. Read 45°.
- [ ] Protractor, Tape Measure, Center Mark, the other modes.

### Classes, preferences, other dialogs
- [x] Organize (items x 138, Classes y 176) > Classes... > New...: **Assign Name** "Give a name to this class:"
  (filled with "Dimension"), OK, Cancel. "Notes" was added to the list; Remove is then lit.
- [~] File > **MiniCad Preferences...** (40,295): tabs Edit, Display, Session, 3D. Edit tab: **Click Drag
  Drawing** [off], Screen Hints [on], Use Floating Datum [on], Eight Selection Handles [off], Offset Duplications
  [on], Snap To Loci [off], Full Screen Cursor [off]; Constrain Angle 0°, Snap Radius 6 pixels, 2D
  Conversion Res: Low; Dimension Standard: Arch, Custom...; Description box; OK, Cancel. Other tabs not opened.
  Click Drag Drawing being off is why drawing is click, move, click (inference, not tested by ticking it).
- [~] File > **Document Preferences...** (40,278): tabs Display, Render. Display: Black And White Only [off],
  Use Layer Colors [off].
- [~] Organize > **Custom Visibility...**: Command: Show / Show Only / Hide; Option: Execute Command / Create
  Command Macro; buttons Criteria, Cancel.
- [~] Page menu: Scale..., Units..., Drawing Size... (y about 65), Set Grid..., Set Origin..., Grid Creator,
  Guides >, ViewBar >, Tablet. Drawing Size and Set Origin not opened.
- [ ] Worksheets, Organize > Create Database Worksheet (y about 270), record formats, Link Text to Record,
  Save Sheet, saved views, symbol placing (help [146-157], [465], [585]).

## Fourth explore agent: records, worksheets, chamfer, dialogs, sheets (29 December 2026)

Scripts: `tools/lib4.sh` (`res` opens Resources below the drawing at 300,545; `dlgx` closes a dialog by its X).

### Record formats
- [x] Resources > New...: **Resource Types**: Symbol Folder, Record Format, Command Palette, MiniPascal Command,
  Worksheet, Hatch; Cancel, Create.
- [x] **Create Record Format**: Name "Format #1"; list Field Name / Type / Default Value; New..., Edit...,
  Remove, Up, Down, OK, Cancel. New... > **Edit Field**: Name; Type: Integer, Boolean, Text [chosen], Number,
  Format...; Default.
- [x] **Number Format** (Format...): General, Boolean (TRUE, FALSE), Fractional (Round to 1/ 2), Angle (Accuracy
  0°), Dimension, Decimal (Dec. Places 0, Use Commas), Scientific (Dec. Places), Date (Format mdy); Leader,
  Trailer.
- [x] Made "Parts": Item (Text, default Panel), Cost (Number, Decimal 2 places, Leader $, default 5). After OK the
  Resources list shows the drawing (Untitled1.mcd): Parts, Default Hatch; buttons Edit..., Find..., New...,
  Rename..., Delete.
- [x] Obj Info > **Data**: name box, list of formats with a tick box, field list, edit box. Ticking "Parts"
  attached it at once (no confirmation, although help [156] speaks of one). Fields read "Item: Panel",
  "Cost: 5.00" (the $ leader is not shown there). Second rectangle set to Door / 20: it read "oor" (first letter
  lost in our typing, not investigated).

### Database worksheet
- [x] Organize > **Create Database Worksheet**: Title "Untitled Worksheet"; List all: Objects with a record /
  Symbols; Listing objects with record: Parts; Possible Columns, Add >, Add All >, < Remove, < Remove All,
  Worksheet Columns (Item, Cost were already there), Up, Down; [ ] Summarize items with the same: Item;
  Options..., OK, Cancel. Options: Database Placement: New worksheet / Append to existing worksheet; [ ] Search
  in symbols.
- [x] OK: printer message, then a small worksheet window (drag its lower right corner to enlarge). Row 1:
  Item, Cost. Row 2 (diamond = database row): **2** under Item (the count), **32.5** under Cost (the sum).
  Sub-rows 2.1 Panel 12.5, 2.2 oor 20. A line under the menu bar shows the cell address and contents.
- [~] Worksheet menu (arrow button, top left): Recalculate, Paste Criteria..., Paste Function..., Database
  Headers [ticked], Number..., Alignment..., Border..., Column Width..., Preferences..., Insert..., Delete...,
  Print Setup... and Print... (grey). Items not opened.
- [~] Click a database row's number: Spreadsheet, Database, Set Criteria..., Edit Criteria, Select Data Items.
  Clicking a column letter selects the column.
- [x] Resources then lists the worksheet, with an **Open** button and an "On Dwg" tick box (not tried).
- [~] Independent worksheet: Resources > New... > Worksheet > **Create Worksheet**: Name "Untitled", Rows 10,
  Columns, OK, Cancel. It opened.
- [ ] **Formulas**: typed `=B2*2` (database sheet) and `=A1*2` (independent sheet); the text showed with a cross
  and a check box, but nothing entered it and the program stopped responding. Help [142-191]: formulas begin
  with =, functions `sum(a,b,...)`, `Count(criteria)`, `Area(criteria)`, ...; criteria codes N name, C class,
  L layer, FP fill pattern, LW line weight, LS line style, T type, S symbol, Sel selected, R record, PP pen pattern.

### Chamfer and Reshape
- [x] **Chamfer**: **Chamfer Settings**: Entry Options: First and Second Lines / First Line and Angle [chosen];
  Chamfer Values: First Line, Angle. With 1/2 and 45, mode "Trims or extends lines to meet the chamfer
  endpoints.", click one line, move, click the other: both lines shortened and a new Line across the corner
  (Obj Info ±X 1/2"). Press-drag-release only counts as the first click (a dashed line then follows the mouse).
- [ ] **2D Reshape, move vertex** ("Moves handles of polygons.", polygon from Convert to Polygons): dragging a
  corner and click-move-click both left it unchanged.

### Edit > Edit Attributes; all opened and closed, nothing changed
- [~] Arrow Heads... > **Set Arrow Attributes**: preview, Style list, Arrow # 1, Angle 15°, Length 0.125 Inches,
  OK, Cancel, Revert.
- [~] Color Palette... > **Edit Color Palette**: 256 colour squares; OK, Cancel, Pick Color..., Import...,
  Lighten, Darken; RGB Blend, HSV Blend, Undo grey.
- [~] Dash Styles... > **Edit Dash**: Dash Style #1 (list); Select Units: Inches / mm; ruler 0-4 with sliders;
  Scale with line thickness [on]; Revert this Style, Add, Delete..., OK, Cancel.
- [~] Line Thickness... > **Preferred Line Thicknesses**: #1 to #5 = 1, 28, 42, 70, 98 (Current / New); Units:
  Points / Mils [chosen] / mm.
- [~] Patterns... > **Edit Pattern**: Pattern #36 (list), 8 x 8 dot editor, preview, OK, Cancel, Revert.

### Page menu, sheets, symbols
- [~] **Drawing Size...**: Pages (grid of page cells); Printable Area: Size "One Page", inch / mm, Width 8,
  Height 10; [x] Show page breaks; OK, Cancel.
- [~] **Set Origin...**: no dialog; the mode bar says "Click to select point." The click was not tried.
- [~] ViewBar > **Save Sheet**: Sheet Name "New Sheet"; [x] Save View; [x] Save Class
  Visibility (Active Class None; list Dimension, None); [x] Save Layer Visibility (Layer Options "Gray Others",
  Active Layer Layer-1; list Layer-1); marks Visible, Invisible, Gray, Don't Save; OK, Cancel. Return pressed
  OK. Recalling the sheet not tried (help [585]).
- [~] 2D Symbol tool ("2D Symbol Insertion Tool") just after Create Symbol: still "There is no symbol currently
  selected." The Resources list was showing the program folder, not the drawing; pick the drawing in its
  drop-down and click the symbol (not tried; help [149], [465]).
- [ ] Combine Into Surface: not tried (a message box was in the way).
