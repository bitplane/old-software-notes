# Richpeace Garment CAD V8.0 Free: what is explored

## For the writer
**Tried to completion:** rectangle, intelligent pen (line, T-square line, 3-point curve), ellipse, circle, point, text, scissors, seam
allowance, notch, drill, button hole, size table, Grade table, colour and line type, Save As, Open after restart, ASTM export, Modify,
Eraser, Snip curve, Shrink dart, Transfer dart, Mirror, Move, Rotate, Size align, Copy grading value, Clear grading, AAMA/ASTM and AutoCAD
DXF import, Plot to HP-GL file, Pleat (structure), Cut apart, Flouncing, Shrinkage; marker: new, load, nest, place by hand, save, reopen.
**Only from the manual / program texts:** everything unticked below. **Open:** V dart and pattern pleat (dialog only / not completed),
printing (no printer), digitizer and camera input, most menu items, cutter and cap nesting.
**Help in English list:** tools-from-help.md. Plain UTF-8 copies of the Chinese help: notes/help-dgs-zh.txt, help-gms-zh.txt.
**From menus / tooltips / help only:** everything else below, unticked.
**Open, most useful first:** other Modify flyout tools; divider, compasses, angle line; pleat, flounce, cut apart; Pattern Info and Style info dialogs; the other grading tools; Import DXF / AAMA (try our exports back);
Print pattern / print measure table / Plot; System setup (units); View and Option menus; the whole marker program (nesting, output).

**Traps (seen):**
- Run in a Wine virtual desktop; canvas starts black until a right-click; dialogs leave black patches (paint faults).
- Intelligent pen: after the first point, **right-click toggles** between T-square (horizontal/vertical/45 degrees) and free line, and the
  choice stays for the next line. T-square gives a "Length" box, free gives "Length and angle". Shift switches polyline/curve (help).
  For a curve: click, right-click (free mode), click, click, right-click.
- A circle is made with the CR arc tool (arc flyout, 3rd) by pressing Shift; without Shift it is an arc.
- Cutting out with scissors already adds a **1 cm seam allowance** (dotted line outside) and a horizontal grainline.
- The default size name is Chinese and shows as `»ùÂë` (GBK 基码, "base size").
- In the size table the radio button marks the base size; set it with the "Base size" button. "Clear empty" drops blank columns.
- The Save button and menu item are grey right after saving.
- The DXF export names pieces Piece1..., not by the typed name, and writes export date/time.

- **Black canvas: cause found and fixed (third session).** It was not the program: Wine 11 draws the DGS canvas with OpenGL, and once EGL
libraries had been installed in the box it used EGL and the canvas stayed black, even in a fresh prefix. Fix: registry
`HKCU\Software\Wine\X11 Driver` `UseEGL`="N" (notes/tools/egl.reg). All drawings reopen.

### Third session (finish)
- [x] Pleat (design, structure lines): box-select all lines, right-click, click top line, right-click, click bottom line, right-click,
  right-click (no spread lines): box "Pleat expand (Design)": Pleates 1, Top value, Bottom value, Type Knife pleat/Box Pleat, Effect
  Back/Front, Use Diagonal (Lines 3, Start 1, Gap 1), Pleat lines 3/5, View pleat length, Connect spread curve. 3/3 box -> 28-pleat.
- [x] Cut apart: box-select, right-click, click fixed line, right-click, click stretch line, right-click, right-click for the fixed side:
  box "Cut apart": Lines 6, Avg. expansion, Total expansion, Mode Divide/Smooth/Keep form. Avg 2 -> 29-cut-apart (fan).
- [x] Flouncing: click blank canvas: box "Flouncing": Gap, Inner length 50 / Outer length, Helix1 (Diameter 5) / Helix2, Start position,
  Create pattern -> 30-flounce (spiral).
- [x] Shrink (pattern toolbar): click blank: box "Shrink(unit:%)" (table per piece; Material, Weft shrink, Warp shrink, Weft scale, Warp
  scale; Only select / All in view / All of style). 5 and 10 -> 30x20 becomes 31.58 x 22.22 (new = old/(1-s)).
- [ ] V dart (pattern): click an edge point, box "Point position", OK, click the dart tip: box with W and D per size, Mode Drill,Notch/No/
  Cut, Overlap Non/Clockwise/Anticlockwise, Add Tridimensional Elevate, All EQ., D. EQ. With W 3, D 10, OK no dart showed (two tries).
- [ ] Pleat (pattern): clicking two edges gave no box; not completed.
- [x] Import AutoCAD DXF file: imported the exported 07-graded.dxf: a piece (not structure lines), "Pieces in view =0" until clicked
  in the list; button hole and drill were not seen.
- [x] Marker: place by hand by dragging a size from the list above onto the marker; status "Placed: 1". Toolbar tooltips of rp-gms read
  (see the guide). Ctrl+S on an opened marker saves without a box.

## The maker's help
`RP-DGS.HLP` is in Chinese (not reachable from the English program). `tools/hlp.py FILE gbk` turns it into text; a made copy is in
`~/work/richpeace-garment-cad/txt/dgs-help.txt` (topics start `## `; e.g. 智能笔 = intelligent pen, 剪刀 = scissors,
缝份 = seam, 点放码表 = grade table). `gms-help.txt` is the marker program's. `dgs-res.txt` holds English strings and prompts.

## Top toolbar (y=64; tooltips, sheet shots/t.png)
- [x] New (x22)  - [x] Open (57)  - [x] Save (92)  - [ ] Input pattern / digitizer (135)  - [ ] Camera input pattern (170)
- [x] Plot (214)  - [x] Undo (257)  - [ ] Redo (292)  - [ ] Display/Hide remark (335)  - [ ] Display/Hide design line (370)
- [ ] View pattern (405)  - [ ] Only display one piece (440)  - [ ] Hang up selected pattern (483)  - [ ] View same material (517)
- [x] Grade table (560)  - [ ] Keep shape grade (595)  - [ ] Equal height grade (630)  - [ ] Colour setup (673)
- [ ] Divide count box (710)  - [x] Curve colour (776): arrows from black: Down = blue, Down Down = red  - [x] Curve type (842): dashed
- [ ] Play demo (1020)  - [ ] Help (1055)

## Design toolbar (x=20)
- [x] 107 Modify (A); flyout of 6 (help order: modify, combine adjust, symmetry adjust, dart/pleat-closed adjust, fixed-length, line adjust;
  only the first tried). Click a curve: it turns red with control points and "CL=33.91cm" (curve length); original stays black while editing.
  Click a control point, move, click to drop (38.65 cm after dragging the middle up 5 cm). Hover a point + Enter: box "Offset" (x, y (up is +),
  length, angle in Deg.), OK. Click on the curve where there is no point: adds a point. Hover a point + Delete: removes it. Status:
  "Press Insert key at curve then insert a point at curve; Press Delete key or click right button at control point of curve then delete
  this control point". From help: Shift over a point toggles curve point / turning point; numpad digits set number of control points;
  Ctrl+H shows chord height; box-selecting several points moves them proportionally (dialog for that)
- [x] 137 Intelligent pen (F): line, curve. Other uses (help: rectangle by drag, joins, trim, parallel, compasses, ...) open
- [x] 167 Rectangle (S): two clicks, box "Rectangle" (width, height)
- 197 flyout: [ ] Arc corner  [ ] 3-point arc  [x] CR arc (circle with Shift; "Radius" box: radius 10, perimeter 62.83)  [x] Ellipse (two
  corners, box 20 x 12)
- [ ] 227 Angle line; flyout: tangent line
- 257 [ ] Divider (D); flyout: [x] Point (one click)
- [ ] 287 Compasses (C)
- [x] 317 Snip curve (Z): click the curve, click the place: box "Point position" (Length from end, default e.g. 5.38; Proportion; Ref to
  another point), OK. The curve is then two curves and the longer part is re-fitted with about 10 control points. Status: "1. click left
  button in curve then snip curve, 2. click or crossing selection other curves to join the curves together, click right button to end"
  (joining not tried). The Z key did not switch tool when the Eraser was active; the toolbar icon did. Flyout: relevant/irrelevant [ ]
- [x] 347 Eraser (E): one click on a line deletes it at once (no question); Undo (toolbar, x257) brings it back. From help: drag a box
  to erase a cluster; also erases notches, drills, darts, pleats
- [x] 377 Shrink dart (structure lines only): click the edge line, then the dart centre line: box "Shrink Dart", Width (typed 3), OK;
  move to the side the dart folds to and click; adjust the edge points; right-click. The edge gets the dart "hill". Status: "select dart
  line,then can input width of dart". Flyout: add dart "hill", insert dart [ ]
- [x] 407 Transfer dart: box-select all lines, right-click; status "click or crossing to select new dart lines": click the new dart line
  (drawn from the dart tip to another edge; it turns green), right-click; status "click to select 1st line of merge dart , or click at point
  as center point to rotate of transfer dart": click one dart leg, then the other. The part between turns and the old dart closes. From help:
  Ctrl+click the second leg = partial transfer; type a number first = equal split; right-click instead of left keeps the dart tip
- [ ] 437 Pleat    - [ ] 467 Cut apart
- [ ] 497 Flouncing    - [ ] 527 Compare length (R); flyout: protractor
- [x] 557 Rotate (copies by default): box-select, right-click, click pivot, click a reference point, move, click. Status: "1. click or
  crossing selection to select points or curves, click right button to end select; 2. press Shift key to exchange rotate or rorate and copy"
  - [x] Mirror (K): two clicks for the axis (horizontal/vertical/45; from help right-click frees the angle), box-select, right-click: a
    mirrored copy. Status: "...3.press Shift to copy or nocopy;4.click right button to symmetry the selection curves"
  - [x] Move (G, copies by default): box-select, right-click, click reference point, move, click. From help: Shift copy/move, Ctrl keeps
    horizontal/vertical, Enter gives an offset box, right-click after the reference point mirrors
  - [ ] Join (对接 / "move and join"): help only
- [x] 587 Forfex/scissors (W): click the outline's points, right-click; "Pattern infomation" box (sic) opens: Name, Comment, Code,
  Cut waste, Max Slant Angle, Grainline 1way/2way/4way/Anyway, Orientation, Fold, Allow flip, Material/Copies. Flyout: pick inner contour [ ]
- [ ] 617 Set curve colour and type    - [ ] 647 Pic Lib
- [x] 677 Text: click; box "Text" with String, Dictionary Lib, Hight (sic, 0.32 cm), Angle, Font. Status: click a string to move it,
  right-click or Enter to edit

## Pattern toolbar (x=62)
- [x] 107 Select pattern control point (dragged a box over 2 corners for grading)
- [ ] 137 Sew line; flyout: quilted stitching
- [x] 167 Add seam: click a point; box "Seam of pattern": width, Only select pattern / All at work area / All of style
- [ ] 197 Make interlining
- [x] 227 Notch: click an edge; box "Edit notch": distance per size, Proportion / from prev / from next point, From grading point, Add ctrl
  point, Multi notch Qty/Gap, Notch Attr., Apply, Close. Flyout: sleeve crown/armhole notch [ ]
- [x] 257 Button hole: box: Start Offset, Qty, Type, 1.5 / 0.6 / 0.5, Angle, Differ
- [x] 287 Drill: box: Start Offset, Qty, Attr., Differ
- [ ] 317 Pleat  - [ ] 347 V dart; flyout: tapered dart  - [ ] 377 Compare patch work  - [ ] 407 Grainline  - [ ] 437 Pattern rotate
- [ ] 467 Pattern flip  - [ ] 497 Horz/Vert adjust  - [ ] 527 Resmooth curve; flyout: replace curve  - [ ] 557 Border to assist curve
- [ ] 587 Divide pattern  - [ ] 617 Pattern join  - [ ] 647 Pattern symmetry  - [ ] 677 Shrink

## Grading toolbar (x=20, below; lower ones are off screen)
- [ ] 720 Intersection of two parallel  - [ ] 750 Assist curve parallel grading  - [ ] 780 Grading of assist curve
- [ ] 810 Grading by parallel line and distance  - [x] 840 Size align  - [ ] 870 Arc grading  - [x] 900 Copy grading value
- [ ] 930 Point grading by segment  - [ ] 952 Enable/disable assist curve auto grading

## Size table and grading (tried)
Ctrl+E "Edit size table": click a header cell and type the name; buttons Open, Save, Delete, Insert, Base size, Calculate, Import,
Clear empty, Group, unit box (cm). Grade: Grade table button, select points, type dX for L = 1, press the "X equal" button (||||, 2nd row,
3rd) and S becomes -1. Nested sizes are drawn in their colours.

## Export ASTM (tried)
File > Export ASTM file, name box, then "Export ASTM file": Only basesize / Include rul file / No rul file; Export notch, Insert ctrl
point at notch position, Export annotation, Export chars text.

## Marker program rp-gms.exe
Title "RICHPEACE Garment CAD GMS 2000"; menus File, Piece, Marker, Options, Nesting, Cutter, Calculate, Cap Nesting, System Setup, About.
New (2nd icon, x54 y61) > "Marker Definitions" (width 160 cm, length 15 m, plies, single/faced, borders) > "Select Pattern Files" Load... >
.dgs > "Order for Marker Making" (pieces, sizes, sets) > OK, OK: 3 pieces listed. Ctrl+S (opened two Save As boxes; save one, close the
other) wrote marker.mkr; after a restart Ctrl+O opens it: Total 3, Placed 0. See below for nesting.

### Grading tools tried (second agent, on 07-graded)
- Opening a graded piece shows all sizes nested.
- Size align: click a corner: the sizes shift to meet there; right-click restores.
- Copy grading value: a small window "Copy Grading Value" (XY / X / Y / X->-X / Y->-Y) stays at the top left and hides what is under it
  (top corners could not be clicked). Click the graded point, then the target: the same dx is applied. Status: "Click or crossing select
  Source-Grading-Point and Destination-Grading-Point,if press CTRL key,you can paste the select Grading-Value many times."
- [ ] Point grading by segment (930) and Intersection of two parallel (720): clicked, no visible effect on a plain rectangle; open.
- [x] Clear pattern grading (Ctrl+G): box with Select pattern only / All pattern of work area / All pattern of style, OK.

### Import, plot, setup (second agent)
- [x] File > Import AAMA/ASTM file: dialog "Open", type "AAMA/ASTM File (*.dxf,*.aam,*.rul)" with options below (cut off; Text, scale).
  Importing 07-graded.dxf gave piece "Piece1" in the piece list, "Pieces in view =0": click it in the list to show it. Sizes, seam, notch,
  grainline came back; the button hole became a drill. The title bar then reads C:\t\07-graded.dgs (not yet saved).
- [ ] Import AutoCAD DXF / TIIP: not tried.
- [x] Plot (toolbar): box "Plot": Size Actual (1:1) / Plot Scale %, Plot Mode Overlap / Separate, list of sizes, Setup(S). Setup: Current
  Plotter (default "New Graphtec CE2000-12.."), Paper Size (A0 roll paper / User-defined; empty at first and OK does nothing until chosen),
  margins, Portrait/Landscape, Outline font, Pause each page, Optimize order, "Export to File" + name, Work data path, Error. With Export
  to File ticked, OK in both boxes writes HP-GL (testdata/27-plot.plt).
- [ ] Print pattern / Print measure table / Printer setup: not tried (no printer).
- [x] Option > System setup (opened only): tabs UI Setup, Length Unit, Default Parameter, Plot Parameter, Auto save, Switch Setup,
  Grainline setup. UI Setup: Pattern listbox Left/Right/Up/Down, Screen Size (Horz. width 402.0 mm), Language (English), Line thickness,
  Use Smooth Curve, Theme, Def_Toolbar, Set color. Other tabs: see dgs-res.txt / dgs-help (系统设置).

### Marker: nesting (second agent)
- [x] New > Marker Definitions: typed width 90 (cm), length 15 m, 1 ply, Single. Select Pattern Files > Load... : in that file box click the
  "File name" field before typing. "Order for Marker Making" lists piece, quantity, sizes S/M/L with Sets 1 each. OK, OK.
- [x] Nesting menu: Stop, Start AutoNesting, Group AutoNest, Setup Parameters, Time Nest, Duplicate ALL / Reverse All / Selected,
  Rotate 180 degree for all pieces of a set (F4), Report, SuperNest, Nest in queue (greyed ones need placed pieces).
- [x] Start AutoNesting: pieces placed at once; box "Check Solution": complete whole sets 3, Plies 1, Efficiency 54.57%; status bar
  Total 3, Placed 3, Length 0.43m, Width 90(64)cm.
- [x] Ctrl+S, name, Save (one box this time): marker-nested.mkr; reopened after a restart (testdata/marker-nested.png).
- [ ] Placing by hand (drag from the top list), marker printing/plot, DXF export (File > 输出DXF in help), other menus: not tried.

## Menus of RP-DGS (from DGS_En.LAN)
[x] = used. Ctrl keys as printed there.
```
File
  New	Ctrl+N
  Open...	Ctrl+O
  Save	Ctrl+S
  Save As...
  Save Picture Lib
  Safety restore...
  Unite File...
  Auto Design...
  Cancel File Encrypt
  Import AAMA/ASTM file
  Import TIIP file
  Import AutoCAD DXF file
  Import Gerber File
  Export ASTM file
  Print Measure Table
    Print
    Preview
  Print pattern Info...
  Print Style info...
  Print pattern...
  Printer setup...
  Degitizer setup...
  Recent File
  Exit
Edit
  Cut pattern	Ctrl+X
  Copy pattern	Ctrl+C
  Paste pattern	Ctrl+V
  Assist curve control point to grading
  Assist curve control point to nongrading
  Auto arrange patterns
  Save patterns position
  Load patterns position
  Copy bitmap
Pattern
  Style info
  Pattern Info
  Global data
  Delete select patterns	Ctrl+D
  Delete all pattern in working area
  Clear select patterns
  Clear pattern grading	Ctrl+G
  Clear assist curve grading
  Clear corner notch
  Clear text of patterns
  Delete all assist cuves in pattern
  Delete all temp assist curve in pattern
  All patterns hang up
  All patterns down
  Redef Grainline...
  Assist curve auto grading with outline
  Disjoin border and assist curve
  Make pattern
  Create shadow
  Delete shadow
  Show/hide shadow
  Move pattern to design pos
  Create design lines by pattern
  Guideline Parallel
Size
  Edit Size  measurement	Ctrl+E
  Measurement Var
View
  Status Bar
  Style Image
  Ruler bar
  Pattern Listbox
  Tool bar
  Design toolbar
  Pattern toolbar
  Grading toolbar
  Custom toolbar1
  Custom toolbar2
  Custom toolbar3
  Custom toolbar4
  Custom toolbar5
  Pattern assist curve
  Pattern temp assist curve
  Seam stitch
  Quilted stitching
  Guide line
  Grade data label
Option
  System setup...
  Use default set
  Open length Dialog
  Open offset dialog
  Font...
Help
  About Richpeace DGS...

```
Ticked: File New, Open, Save As, Export ASTM file; Size > Edit Size && measurement (by Ctrl+E). All other menu items are open.
File > Import Gerber File and Save Picture Lib were grey. Recent files are listed above Exit.

## Right-click and hidden menus (resources, not tried)
```
Hide Menu
  Select min curve segment
  change divie count
  Match one size only
  1:1 view
  Calculator
  View all size or only base size
  View/Hide GPoint
  View/Hide NGPoint
  Fill pattern
  View/Hide seam border
  View/Hide subtense height
  Seam and Border Interchangeable
  Switch shadow and pattern
  View length of 2GP at border
  Redef SelPattern Grainline
  Curve Extend
  Delete all G-Line
  Set temp assist curve
  Set all temp assist curve to non temp assist curve
  View seam value
  View plot paper border
  View paper border of print in 1 page
AutoCAD DXF file
  mm
  cm
  Inch

RButtonMenu
  Intelligent pen
  Modify
  Select pattern contrl point
  Cancel
  Undo

Edit Size
  Insert
  Append
  Delete
  Base Size

```
