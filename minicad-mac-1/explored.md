# MiniCad+ 1.0V1 (Macintosh, 1988, Diehl Graphsoft): what has been explored

## For the writer
**Version and source.** `vers` "1.0V1, 2 Nov 1988 © Diehl Graphsoft, Inc."; splash: "Copyright ©1988 by Diehl Graphsoft, Inc. Published by Graphsoft, Inc.",
Ellicott City, MD. About box (from resources): "Version: 1.0". A `CADP` string says "1.0b4 ... Not for distribution" (leftover). Full program, no serial number.
First launch asks Customer Name, Company, Address, Phone. A master-disk check is in the resources and never appeared. Disk 1's program carries the nVIR virus:
use disk 2's (how-to.md). The READ ME (`emu/mc_readme.txt`) lists changes since the printed manual.

**Screen.** Tool palette at left; title bar = file name; status bar = X, Y (L and Angle while drawing) and, bottom right, the active layer. Default: feet and
inches to 1/16", 1:1, grid on, snaps to grid, objects and locus on. Menus: File Edit Tool == (layers, groups, symbols) Text Page △ (arrange, 3D) Color Fill
// (lines) ⌘ (macros) § (worksheet).

**Tried and working:** save/reopen, Export PICT and Text; line, box, round box, oval, quarter arc, freehand, polyline; select, drag, delete; reshape,
smoothing, rotate, flip, move, duplicate and arrays, scale, send to back, align, group, lock, undo; add/intersect/clip surfaces, convert to lines, fillet,
join; horizontal dimension; layers; symbols; worksheet; extrude, depth by Reshape, sweep, 3D views and rotation, render.

**Seen only (dialog or menu):** Set Grid, Scale, Units, Drawing Size, Preferences, Set Thickness, classes, Font/Size/Style, Color.

**Only from the program's resources (R):** render's progress messages, "Now printing page x of y" (Command-period cancels), diagonal/angular dimension
dialog ("Dimension from: Left/Top, Center, Right/Bottom of FIRST selected object, to: ...").

**Open, most useful first:** Import (PICT, PICT as Picture, Text, MiniCad 3D) and MiniPascal/macros (nothing run); Page Setup and Print (Page Setup froze the
program here); changing units and scale; snap and constraint behaviour; other dimensions; text font/size; assigning classes, naming objects; Enter/Exit Group;
Multiple Extrude, Convert To Mesh, Convert To 3D, 3D Objects menu; Trim (did nothing), Intersect ⌘I, Convert to Polygons; layer scale and colours; worksheet
formats and functions; symbol libraries from files; the palette's three top icons and +.

**3D, in short** (the "+"). Select a 2D shape, △ > 3D Creation > Extrude. No dialog and nothing changes in plan view, which is why it looks as if it failed.
The depth it gets is the shape's width (measured 4"→4", 2"→2", 1/2"→1/2"). Set it with Edit > Reshape (⌘R): "Reshape Extrusion", Height, Width, Depth.
Look at it with △ > 3D View > Front / Left / Rotate…; Top returns to plan. Extruding an extrusion again says "No objects selected!". No layer or view setup needed.

**Traps.**
- Never stop the emulator with a drawing open in MiniCad ("This application is an invalid copy" once; rebuild the disk with build.sh).
- Close and Quit ask "Save changes to X?" even straight after saving.
- **Page Setup froze MiniCad** (watch pointer, blank window, over a minute; one try; no printer chosen in the Chooser). Save first.
- Undo takes back a drag, Move… and Rotate. It did nothing after Duplicate, an array, Send To Back, Align and Add Surface. After Rotate… 45° it gave the shape
  back about 1 1/4" higher than before (seen once).
- Clicking a circle's outline where it lay over an earlier filled box selected the box.
- Polyline: click the points unhurriedly (2 s apart here; faster clicks went wrong), click the first point to close. While drawing, menus take no effect.
- Keys typed with no dialog open (a double-click on a tool that missed) threw the view far off, apparently through the data bar. Close without saving.
- Dialog fields: a double-click did not select the old value; typing "3" beside 2" made 23". Use Tab or delete first.
- After reopening, the first layer is active, so a layer saved Invisible can show again.
- Fill pattern and line weight stay set for later objects. After a "Create ..." dialog left on "Next Click", the next click places the object.

## Worked first drawing (made twice in round one, `testdata/plate`)
1. File > New. 2. Double-click the rectangle tool; type `2"` Tab `4"` Tab `-2"` Tab `1"` (Height, Width, X, Y), Return; click the arrow tool.
3. Double-click the oval tool; `1"` Tab `1"` Tab `-1/2"` Tab `1/2"`, Return; click the arrow. 4. Edit > Select All, Tool > Dimension H…; at the SET DIST
cursor click half an inch above the plate: a 4" dimension. 5. Click T, click below the plate, type `PLATE 4 x 2`, click the arrow. 6. File > Save as….
Possible 3D step (tried on a plain box, not on this drawing): select the outline, 3D Creation > Extrude, Edit > Reshape, set Depth, 3D View > Rotate….

`[x]` tried to completion, `[~]` partly, `[ ]` not tried.

## Tool palette (top to bottom)
- [~] two overlapped squares (y=47) highlights when clicked; [ ] two icons under it (y=66, 84)
- [x] arrow: click inside an object to select, drag it (not by a handle) to move (c2, k2) - [ ] marquee, handle resize
- [x] T: click, type, click the arrow - [~] + : double-click "Create Line" - [x] \ line: "Create Line": Width, Height, Cartesian/Polar, X, Y, Next Click
  (width 4" gave a 2" line from (0,0) to (-2,0): meaning of fields open); drag draws a line (v2)
- [x] rectangle "Create Box": Height, Width, X, Y, Next Click, "Align Point To:" 3x3 - [x] round box (adds Corner Diameters X, Y, Proportional, Symmetrical)
- [x] oval "Create Oval" - [x] quarter arc (adds Quadrant) - [~] polygon "R" icon: clicks add segments, double-click ends - [x] freehand: drag
- [x] polyline: click points, click the start (i2-i5)
- [x] × symbol: double-click opens "Symbols" (below); with a symbol chosen, each click places one (C1)
- [x] worksheet: drag a box (C3)

## File
- [x] New, Open… (type name, Return), Close, Save, Save as…, Quit - [ ] Revert - [x] Export > PICT, Text (Text writes MiniPascal)
- [ ] Import: PICT, PICT as Picture, Text, MiniCad 3D
- [~] Page Setup…: froze the program (K3-K6, one try) - [ ] Print…

## Edit
- [x] Undo ⌘Z: see Traps (c3, l2, n2 worked; o0, o1, s2, u3, q3 did nothing) - [~] Cut (nothing on a locked object) - [ ] Copy, Paste
- [x] Clear (Delete key), Select All ⌘A
- [x] Duplicate ⌘D: at once, no dialog, copy 1/2" right and 1/2" up, selected (n3)
- [x] **Option** + Duplicate: dialog "Duplicate": Copies: 5; ( ) Rectangular Array ( ) Circular Array; Alteration [ ] Resize Duplicate(s) [ ] Rotate
  Duplicate(s) (Angle: 45°); Offset X Offset, Y Offset, ( ) Next Mouse (o2). Rectangular shows Rows, Columns; Circular shows Copies, Angle 45°, Center X, Y,
  Rotate ticked (p1, p2). Tried Rows 2, Columns 3, offsets 1", 1", Rotate on: 6 squares, rows upward, each turned 45° further (q2). [ ] circular, resize
- [x] Reshape ⌘R: polygon gets handles on corners and mid-sides, drag a corner, click elsewhere to end (t1-t3); extrusion and swept solid get dialogs (3D)
- [x] Smoothing: Bezier Spline (curve inside the corners), Cubic Spline (through the corners), None (t4, t5)

## Tool
- [x] Dimension H… ⌘H: cursor "SET DIST", click where the line goes - [ ] Dimension V ⌘K, Diagonal, Angular - [~] Witness Lines (ticked)
- [x] Add Surface: two overlapping squares became one polygon (u2)
- [x] Clip Surface: circle on a box cuts it into two polygons with a real hole after deleting the circle (round one, e1-e3)
- [x] Intersect Surface: makes a new polygon of the overlap, originals stay (x2)
- [x] Convert to Lines: outline becomes separate lines (u5) - [ ] Convert to Polygons
- [x] Join ⌘J: two perpendicular lines that did not touch were lengthened into a corner (w1)
- [~] Trim ⌘T: two crossing lines selected, nothing, no message, two tries (v5, w2) - [ ] Intersect ⌘I
- [x] Fillet…: "Fillet", "Fillet Radius". 1/4" on a converted outline rounded every corner (v1); on two crossing lines it added one arc and left the lines (v3)
- [x] Scale Objects…: "Scale Objects", X Scaling Factor 1.0000, Y Scaling Factor; 2 and 0.5 = twice as wide, half as high (u1)

## == (layers, groups, symbols)
- [x] Layers…: "Layers Setup": list (◆ = visible), Move: Top Up Down Bottom, Rename:, Active, Normal / Grayed / Invisible, Scale…, Colors…, Transfer Mode:
  Paint, New, Remove, OK (x3, y1). New adds "Untitled" and makes it active; typing in Rename names it; Invisible hides a layer that is not active (z2-z5).
  [ ] Scale…, Colors…, Move, Remove, Grayed, Transfer Mode
- [x] Set Layer: submenu of layers, switches the active one (z6, z8) - [~] Gray Other Layers ✓ (others drawn faint), Show Other Layers ✓
- [x] Group ⌘G (one set of handles), Ungroup (s3, s7); READ ME: grouped objects go to class None - [ ] Enter Group, Exit Group, Top Level
- [~] Classes…: "Setup Classes": Dimension, None; Normal / Don't Fill / Invisible; Rename…, New…, Remove, OK (A2) - [ ] Assign Class, Name Object
- [x] Create Symbol…: "1. Enter Symbol Name:" (default "Symbol #1"), "2. Create symbol with insertion point at:" Object Center / Origin; Cancel (A3).
  The drawn object leaves the drawing and lives in the library (B1)
- [x] Symbols dialog: "Symbol Lib" pop-up, list with small pictures, Edit Symbol…, Edit Fields…, New Folder, Delete, Move…, Rename…, Open, Library (B2)
- [~] Symbol To Group: ran on a placed symbol, looks the same (C2) - [ ] Select Symbol…, Edit Item Fields…, folders, library files

## Text
- [~] Font (Geneva ticked), Size (Set Size…, 6..144), Style (Plain, Bold, Italic, Underline, Outline, Shadow), Left ✓/Center/Right, Single ✓/1-1/2/Double
  Space, lower case, UPPER CASE, Title Caps (menu seen)

## Page
- [ ] Normal Scale ⌘3, Fit To Window ⌘4, Go to View, Save View…, Delete View…, Set Origin ⌘9, Tablet, Thin Lines
- [~] Snap to Grid ⌘5 ✓ (typed and clicked points land on 1/16"), Snap to Objects ⌘6 ✓, Snap to Locus ⌘7 ✓
- [~] Set Grid… ⌘8: Current Pen Grid 1/16"; Reference Grid [x] Show Grid Lines [ ] Print Grid Lines 1/2"; Double Line Separation [x] Create Lines [ ] Create
  Polygons 1/4"
- [~] Scale… "Drawing Scale": Architectural 1/16"..3"=1', 1"=10'..100'; Engineering 1:1 (set)..1:500; Enlargement 2x..200x; Paper Scale; All Layers, Scale Text
- [~] Units… "Set Units": Unit Name (Fractional Feet & Inches; R: mm, cm, inches, meters, Decimal Feet & Inches), Display Accuracy 1/16, Min. Display Unit,
  Angular Accuracy, Custom… - [~] Drawing Size…: grid of pages to shade, "10 x 8"

## △ (arrange and 3D)
- [x] Rotate > Rotate… ("Amount of rotation:", positive = anticlockwise), Left 90° ⌘L, Right 90°, Flip Horizontal, Flip Vertical: about the object's own
  centre (l1-l5, m1)
- [x] Move…: "Move Selection", X Offset, Y Offset, Cartesian / Polar; 3", -1" moved it right 3 and down 1 (n1)
- [~] Send: To Back worked (n4); [ ] To Front, Forward, Backward - [ ] Align to Grid ⌘-
- [x] Align Objects… ⌘=: Left Sides, L/R Centers, Right Sides, Tops, T/B Centers, Bottoms; Bottoms worked (r1, s1)
- [x] Lock / Unlock: no visible mark; a locked object ignored Move… and Cut, with no message (s4-s7)
- [x] 3D View > Front, Left, Top (E2, H2): wireframe, height = depth. [ ] Back, Right, Bottom, On Screen
- [x] 3D View > Rotate…: "3D Rotation": - + for X, Y, Z round a preview, Increment 15, Absolute, Set by Value, Rotation on X/Y/Z. X - four times, Z + twice,
  OK: the wireframe turned (G2, G3). [ ] Set by Value (typed values did not replace the old)
- [x] 3D Creation > Extrude (see "3D, in short"; E1, J1); Reshape Extrusion: Height, Width, Depth (I2, J1)
- [x] 3D Creation > Sweep: no dialog; turns the shape right round (triangle 2" x 1": in Front view a circle of 2" radius about its left edge, 36 spokes)
  (J4, K2). Reshape: "Reshape Swept Solid": Height 1", Diameter 2", Connect Sides, Start Angle 0°, Arc Angle 360°, Segment Angle 10°, Pitch 0' (K1). Seen once
- [x] 3D Creation > Render: "Render": [ ] Perspective %: 75; Render selected objects as: [x] Hidden Surface [x] Hidden Lines. Gives a grey-filled picture
  (G1) which stays on the screen over later views until redrawn
- [ ] 3D Creation > Multiple Extrude, Convert To Mesh, Convert To 3D; 3D Objects (Rotate…, On Screen, Topple, Swing)
- [~] Preferences…: Rounded Rectangles radii, Proportional Corners, Symmetrical; Dimension Offset 0 points; Constrain Angle 0°; Snap Radius 10 pixels;
  Conversion Res 36 segs/circle; Auto-rotate dimension text

## § (worksheet)
- [x] The worksheet tool makes a sheet with columns A-C, rows 1-8 and opens it for entry (bar at top). Return goes down. `=A1+A2` gave 30;
  `=SUM(A1..A2)` gave `#FAC?` (other range spelling open) (D1, D2). Close Spreadsheet leaves the table on the drawing without headings (D4)
- [~] Menu: Open Spreadsheet, Close Spreadsheet, Paste Reference, Paste Function…, Number…, Alignment…, Border…, Column Width…, Recalculate (D3)

## Color, Fill, //, ⌘
- [ ] Color: Fill/Pen Foreground/Background, Put Down / Pick Up / Show Colors, Use Layer Colors, Use B & W Only, Add/Delete Named Color
- [x] Fill: "None" and patterns, for the selection and new objects - [x] //: line weights; [~] Set Thickness… (Points / Mils / Millimeters), arrows, dashes
- [ ] ⌘: empty (no macros loaded). Template 1 disk has a Macro Folder: AngleInfoTool, ColumnCopyTool, DoubleLineTool, OutlineTool, PolyByLineTool,
  ReportTool, RotateRevertTool, Origin Setup, Scale drawing

## What is on the disks (read from the files, not opened in the program)
- Startup Files (`inches-.000-1x1`, `mm-.00-1x.5`, `cm-`, `Meters-`, `Fract-1/16-1x48`, `Elect-.000-Sym`): plain TEXT in MiniPascal: `DrwSize`, `Units`,
  `GridLines`, `PenGrid`, `DoubLines`, `SetOrigin`, `Snap`, `Layer`, `SetScale`; some (inches, Elect) also define symbol libraries (`BeginSym('AND Gate')`).
  Presumably loaded with File > Import > Text into a new drawing (not tried).
- `Minicad+ Tutorial`: a drawing of one layer, mostly lines (about 920), one group, three texts. `MiniCad Startup`: resource fork only.
- `MiscToolsA.Symb`: a drawing holding 34 symbol definitions (bathroom fittings, cupboards, ...). Sample A: electronic schematic symbols and a circuit;
  Sample B: has a `4-40 THD` symbol; Sample E: a site plan on 8 layers (Base, Blocks, Buildings, Contours, River, Rail, Trace...).
