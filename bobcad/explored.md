# BobCAD-CAM V16.0 demo (16-bit, 1997): what was explored

First explore pass. `[x]` tried to completion, `[~]` dialog opened and read but not run, `[ ]` not tried.
The full help is the program's BOBCAD.HLP (`tools/hlp.py` reads it, `tools/neres.py` the menus and dialogs).
Pictures: and `../testdata/`.

## For the writer (most useful first; rewritten after the third pass)

The guide is written (`../guide.md`); `review.md` says what was tried, what is from the help only and what is open.
The "Third pass" section at the end overrides older lists. Older `[ ]` marks below are superseded where it says so.

Traps:
- **Nothing can be saved** (Save, Save as, NC editor Save and Send File answer with the box below).
- **Alt+F4 with no dialog open closes BobCAD at once, with no question**, and the drawing is lost.
- **The code is not ready for a machine**: tool centre on the drawn line (no cutter compensation), no header, units code, tool
  change, spindle or end code; no G80 after drilling; feeds F6./F8. stay as they are when units are mm.
- Point Toolbox aside, **drill points are clicked after the Drill box**, one by one (right click ends), although the help says to
  select them first.
- Spiral needs a Point entity as its centre.
- DXF polylines import wrongly (see Opening files); DXF TEXT, SOLID, INSERT, ELLIPSE are dropped; DXF colours ignored.
- The demo needs a 16-bit CTL3D.DLL (see how-to.md). A failed Open leaves an empty drawing.
- BOBCAD.INI and DEFAULT.CFG in the program folder are rewritten although "Saving anything is disabled" (INI holds units,
  DefaultLayer=number three, autosave time). Whether changes survive a restart: not checked.

The refusal box, title "Bobcad for Windows", exact text:
"BOBCAD 16.0 / for the Windows Operating System / This is a demo version... / NC code is limited to 1000 lines. / Saving anything
is disabled. / Copy/paste is limited. / Copyright - BOBCAD-CAM / Dealer Information: Code Generation, 44634 N 14th st PHX AZ 85027,
(602) 465-0357, code@primenet.com" and OK. (The program's resources say "BOBCAD 15.0"; the screen says 16.0.)

## Installing and starting (tried)

SETUP.EXE: "BobCad-Cam V16.0 Demo / For Windows 3.1 and Windows 95"; Welcome (Install / Don't Install / Help); Demonstration
Agreement ("for EVALUATION only! There are no time limits"; Continue); User Information (User name, Company name); Target
Directory (default c:\BobCad16); Program Group (default "BobCad-Cam V16.0 demo"). Samples go to SAMPLES, CADDRAW, CNCCODE.

Main window "Bobcad - New File": menus File Edit Point Line Arc Other 3-D Dimensions Views NC-Cam Help; toolbar (open, save,
print, calculator, glasses, trash, undo, redo, five zoom buttons; names not checked); black drawing area with dashed axes, ticks;
status bar X, Y, Z, Entities, Scale, message. Units are inches by default. Lines are drawn blue, selected ones red.
Menu letters: Alt+F/E/P/L/A/O/N work as expected (Alt+N = NC-Cam, Alt+D Dimensions).

## File

- [x] New (Ctrl+N): cleared the drawing with no question (after nothing could be saved). The NC window stays open.
- [x] Open... (Ctrl+O): dialog "Open": File Name, Directories, Drives, Preview box, List Files of Type: "BobCad-Files (*.CAD)",
  "Bobcad(DOS)-Files (*.DGN)", "DXF-Files (*.DXF)", "IGES-Files (*.IGS)".. Preview: from help, click a name
  once; not seen.
- [ ] Merge...
- [x] Save (Ctrl+S; the menu prints "Ctlr+S"), Save as...: refused with the box above, no file dialog.
- [x] Print... (Ctrl+P): dialog "Print": Printer (here "Apple LaserWriter II NT on FILE:", the workshop's Windows driver), Print Scale
  (Drawing scale / Scale 1:1 / Fit all), Print Quality 300 dpi, Copies 1, Print to File, OK, Cancel, Setup....
  OK -> "Sending New File to print spooler" and Windows' "Print To File" box; wrote `../testdata/POCKET.PS`. Printing works in the
  demo. The page has the screen's black background and colours. Only "Drawing scale" tried.
- [ ] Print setup...
- [x] Environment...: "Environment Settings": Coordinate Axis Display [x], Button tooltips [x], ENTER = TAB [x],
  # of decimals for coordinate Display 4; Units mm / inch (on) / dm / cm, "1 Unit is 25.4 mm"; Autosave: Auto Save [x], Time Interval
  15 minutes; Accuracy: Chain Gap 0.001, General 0.001, Smash Text 0.01. Changes not tried. The help also mentions a hardware lock on
  LPT2 (full version).
- [ ] Exit

## Edit

- [x] Select Entities > All (Ctrl+A): everything turns red. [ ] Single (Ctrl+G), Chain, Region, Layer..., Color..., Pick and Match Layer.
  Help: Chain takes first entity, direction, last entity (or the "]" key); Region is two clicks.
- [ ] Deselect All
- [x] Undo (Ctrl+Z): removed the last arc drawn (Entities 6 -> 5). [ ] Redo (Ctrl+Y). [ ] Delete (Del; grey with nothing selected).
- [~] Mirror...: "Mirror Around": Existing Line (on) / Coords. / Sketch / X-Axis / Y-Axis / Z-Axis, Start and End Point X Y Z,
  Make Copy, OK, Cancel.. With Existing Line the status said "Pick the line to mirror in".
- [~] Rotate...: "Rotate": Rotation Point Coordinate / Sketch (on) / Existing with X Y Z; Angle Around Axis Z (X, Y grey); Scale 1,
  Make Copy, Copies..
- [~] Translate...: "Translate": Sketch (on) / By Points / Increment / Coords., Start Point, End Point; Scale 1, Make Copy, Copies; OK,
  Drag, Cancel.. Help: Copies = total wanted minus 1.
- [ ] Blank (Ctrl+B); Unblank > Layer..., Region, All
- [ ] Trim/Extend > Screen, One Entity, Two Entities, Modal, Strings (help: pick the part you want to KEEP)
- [ ] Break > Screen, Point, Angle, Break Many, Divide
- [ ] Layer...
- [~] Color/Style...: "Color Settings": 16 colour buttons; Styles Solid / Dashed1 / Dashed2; Assignment: Active Color/Style, Modify Color,
  Modify Style, Active Dimension Color, Picking Color, Axis Color, Background; OK, Cancel, Edit Color..
- [x] Verify Data > Single Entity...: click an entity, box "Arc Data" (X-Center, Y-Center, Z-Center, Radius, Start Angle, End Angle,
  X-Rotation, Y-Rotation, Layer) or "Line Data" (X/Y/Z-Start, X/Y/Z-End, Angle, Length, Layer). Status "Verify Data - Single
  Entity - Pick Next Entity". [ ] Show Entity Layer, Two Entities, Area/Circumference.

## Point, Line, Arc (all from help except where marked)

- [ ] Point: Sketch, Coordinates..., Incremental..., End, Intersecting, Arc Center, Perpendicular, On Entity..., Point Toolbox
- [ ] Line: Sketch, Coordinates..., Join, Tangent, Parallel..., Angle..., Chamfer..., Continuous..., Line Toolbox
- [x] Arc > Coordinate Center...: "Arc : Enter Data": X-Coord 0, Y-Coord 0, Radius 1, Start Angle 0, End Angle 360; Continue (draws, stays),
  OK, Cancel. Circle (2,1.5) r 0.5 and half circle (5,1.5) r 1 0-180 came out as typed, counter-clockwise.
- [ ] Arc: Sketch Center..., Point Center..., Fillet..., 3 Entities, Ellipse..., Arc Toolbox

## Other

- [x] Rectangle...: "Rectangle": 1st Corner Sketch / Abs X,Y; 2nd Corner Sketch / Inc X,Y / Abs X,Y; Corners Radius; Continue, OK, Cancel.
  (0,0)-(4,3) gave 4 lines; (0,0)-(3,2) radius 0.5 gave 8 entities (4 lines, 4 arcs).
- [ ] Offset > Single..., Chain..., Connect; Hatch...
- [x] Hole Pattern > Bolt Center...: Bolt Center Screen / Coord. / Point; BC Dia 4, Hole Dia 0.5, Start Ang 0, End Ang 360, # Holes 16
  (defaults). Center (2,1.5), BC 2, hole 0.25, 4 holes -> 4 circles.
- [~] Hole Pattern > Grid Patern... (sic): "Hole Pattern Grid": 1st corner Screen / Coord. / Point, 2nd also Inc. X,Y; Hole Diameter 0.5,
  # X Holes 5, # Y Holes 5.
- [x] Pocket > Auto...: status "Pocket : Indicate Outside S..." -> click the shape (turns red) -> box "Selection OK" (OK / No / Cancel)
  -> "Auto Pocket Parameters": Tool Diameter 0.25, Step 0.15, Stock Distance 0.05, Pocket Type Horizontal (on) / Spiral -> "Pocket : Indicate Island": right click = no islands -> roughing path drawn (Entities 8 -> 51), with
  green text "Start Here". Spiral tried; Horizontal and islands not.
- [ ] Pocket > Manual... (Distance between cuts, Horizontal / Spiral); Clean Circle...; Spiral...; Gear...; Simulate... (box with Slower,
  Faster, Cancel); Smash Text (turns text into lines that can be machined)

## 3-D, Dimensions, Views

- [ ] 3-D: Turn 3D ON, Turn Inc Mode ON, Move to Z, Z From Point.Y, Cross Section, Interpolate, Surface (Skin, Ruled, Auto Ruled,
  Follow Curve, Radial, Revolved). A supplied 3-D sample shows shaded.
- [ ] Dimensions: Horizontal, Vertical, Other Dist, Angle, Radius, Attributes..., Move/Align, Dimension Toolbox
- [~] Dimensions > Text...: "Enter Text" with a text box (held "Start Here" after a pocket); "To change Fonts, Height, etc. go to
  Dimensions:Attributes / Turn into machinable text with function Other: Smash Text"; Continue, OK, Cancel.
- [x] Views > View All. [ ] View Region (Z), Shift Center, Repaint, Previous Scale, Reduce Half, Increase, New Scale..., Select 3D View...
- [ ] Help: Contents (F1), Using Help, About Bobcad

## Opening files (tried)

- [x] `samples\brake1.cad`: 4521 entities, shaded 3-D view, status Z -1.5003. `samples\spiralpk.cad`: 203 entities, blue outline and grey tool path.
  Listed, not opened: b&ocom, cyl, deere, slider, test2, winskin .cad; `caddraw\test.cad`; the tool drawings (125mill.cad ...) in the program folder.
- [x] DXF `../testdata/BASIC.DXF`: Entities 3 (LINE on the X axis, CIRCLE, ARC): right coordinates, layers kept (circle: Layer 2),
  all blue whatever the DXF colour; TEXT missing. `../testdata/basic-dxf-in-bobcad.png`
- [x] `PLINE.DXF` (closed POLYLINE (1,1) (3,1) (3,2)): Entities 2 instead of 3. One line (1,1)-(3,1) (by the picture); the other,
  by Verify: start (76.2, 25.4), end (3, 2), length 76.8492. 76.2, 25.4 = 25.4 x vertex (3,1). No closing side.
- [x] `MORE.DXF` (POINT, that polyline, SOLID, INSERT of a block, ELLIPSE): Entities 3 = the point and the two polyline lines.
- [x] IGES `samples\apdwg1.igs`: asks "Do you want to read the 2D or 3D-model?" (3D / 2D / Cancel), then "Iges file (version 5.3)
  read": Number of lines read 330, Entities not read 82, Total Number of entities 107, messages "Entity not processed, type 214
  (also 106, 212, 216, 404), directory #n" (dimensions, notes, drawing). Status then Entities 18, outline drawn red.
- [~] DGN `samples\columbia.dgn` (BobCAD for DOS): from a fresh start, Entities 749 but nothing visible after View All. Opened while
  brake1.cad was loaded: "Problems opening C:\BOBCAD16\SAMPLES\COLUMBIA.DGN file !" and Entities 0.

## NC-Cam window

Opens at the right half, titled "New File": menus File, Edit, Machine, Tools, Custom, Setup...; icon row and a "3D" button;
code text; status "Z: 1" and "Rapid".
- File: [x] Save: refused. [x] Send File... (Ctrl+M): refused. [ ] New, Open..., Merge..., Save As..., Receive File..., Print...,
  Print Setup..., Exit. Send/Receive dialogs: NFILESEND, NFILERECEIVE. Help: .CNC is BobCAD's own,
  "not an ASCII file"; choose *.TAP for plain text.
- [ ] Edit: Undo, Cut, Copy, Paste, Delete, Select All, Find... (Ctrl+F), Replace... (Ctrl+R), Renumber..., Font...
- Machine: [x] All. [~] Drill...: "Drilling Parameters": list G73 Peck Drilling Cycle 1, G80 Canned Cycle Cancel, G81 Drilling Cycle
  Spot Boring, G82 Drilling Cycle Counter..., G83 Peck Drilling Cycle 1, G84 Tapping Cycle, G85 Boring Cycle 1, G87 Back Boring
  Cycle (more below); Clearance R 0.1, Feed F 1.1, Peck Q 0.1. After OK the status says "Pick point to
  drill"; no point was picked, so no drill code yet. [ ] Move to Point, Single (Ctrl+G), Auto, New Zero At.
- [~] Setup...: box titled "default.CFG": Coordinate Values Absolute/Incremental; Coordinate Output Modal/
  Non-Modal; G-Code Non-Modal/Modal/No Codes; Spacing On/Off; G02 G03 Circular Incremental I J/Absolute I J/X Y R; Circular Movement
  Full/Half/Quarter; Lathe Output (X,Y -> Z,X); Y = Y*2 (Diameter programming); /X and /Y for rapid move; OK, Cancel, Coordinates,
  Tools, Custom, Load..., Save as... (first choice of each pair was on except G-Code: Modal).
  Coordinates -> "Coordinate Format": Leading Zeroes, Trailing zeroes, No + sign [x], Field width 5, Decimal digits 4, Initial
  position 0,0,1, Scale Factors 1,1,1. Tools -> "Change Tool Menu" (list has Tool change, End Mills 1/8 ... 1.00). Custom ->
  "Change Custom Menu" (feeds "45 IPM" ..., Tool Change, Program End). Both: Menu Text/Rename, Top, Up, Down, Bottom, Edit...,
  Delete, Duplicate, Has submenu, Is Toplevel menu. Supplied .CFG: DEFAULT, CUSTOM, FANUC, FANUC18T, YASNAC.
- [ ] Tools and Custom menus themselves

## The code, checked by hand

Plate: rectangle (0,0)-(4,3), circle centre (2,1.5) r 0.5, default setup, Machine > All:

    G00 Z0.1
    G01 Z-1.F6.
    X4.F8.
    Y3.
    X0.
    Y0.
    G00 Z0.1
    X2.5 Y1.5
    G01 Z-1.
    G02 X2.5 Y1.5 I-0.5 J0.
    G00 Z0.1
    X0. Y0.

Correct against the drawing: four sides from (0,0); circle starts at 0 degrees (2.5,1.5), I -0.5 J 0 points to the centre. On the
line, depth 1, no header, tool change or end code. Entities turn red as they are cut; rapids are dashed on the drawing.

Pocket (3x2, corner r 0.5, spiral, tool 0.25, step 0.15, stock 0.05): innermost ring first; moves such as `G02 X2.5 Y0.475 I-0.025 J0.`,
ends with the outer ring at 0.175 (= 0.125 + 0.05) from the wall: `X2.5 Y1.825 / G01 Z-1.F6. / X0.5F8. / G03 X0.175 Y1.5 I0. J-0.325 /
G01 Y0.5 / G03 X0.5 Y0.175 I0.325 J0. / G00 Z0.1 / X0. Y0.` The 0.175 offset and radius 0.325 (= 0.5 - 0.175) are right. The first lines of this program were not read.

## Second pass (29 Dec 2026): drawing and editing commands

Where this differs from the first-pass lists above, this section wins. Screenshot names are sheets in the workshop's work
folder; the telling ones are copied to. Coordinates are inches. Prompts are the status bar's exact words.

**Keys that worked:** Alt+letter opens a menu, then the underlined letter: Point Alt+P (S Sketch, C Coordinates, I Incremental,
E End, T Intersecting, A Arc Center, P Perpendicular, O On Entity); Line Alt+L (S, C, J Join, T Tangent, R Parallel, A Angle,
F Chamfer, O Continuous); Arc Alt+A (S Sketch Center, C Coordinate Center, P Point Center, F Fillet, E 3 Entities, L Ellipse);
Other Alt+O (R Rectangle; O Offset then S Single / C Chain; A Hatch; H Hole Pattern then G Grid; C Clean Circle; S Spiral; G Gear);
Edit Alt+E (T Trim/Extend then O One Entity; K Break then S Screen; N Translate; O Rotate; M Mirror; Y Layer; V Verify then S).
In dialogs Enter moves to the next field (the "ENTER = TAB" setting), so it does not press OK; Tab to the button and press
Space, or click it. A command stays active, asking for the next pick, until Escape or another command.

**Trap: Alt+F4 with no dialog open closes BobCAD at once, without asking about the unsaved drawing** (seen 4 times).

### Point (all tried)
- [x] Sketch: "Draw point : Indicate location"; click. A label "Point" follows the cursor.
- [x] Coordinates: box "Draw point : Enter coordinates": X-Coord., Y-Coord.; Continue (draws, stays open), OK, Cancel.
- [x] Incremental: "Increment point: Indicate existing point"; click a line end -> box "Point : Enter increments": Current Position
  X, Y; Increments X Increment 1, Y Increment 1; Continue, OK, Cancel. From (8,0) gave (9,1).
- [x] End: "Draw point at end : Indicate line or arc"; click near an end.
- [x] Intersecting: "Intersct. point: Indicate first entity", "Intersct. point: Indicate second entity" (sic).
- [x] Arc Center: "Draw point : Indicate an arc".
- [x] Perpendicular: "Draw normal point : Indicate a point", "Draw normal point : Indicate line or arc". From (1,1) to the line
  (2,5)-(8,2): Verify gave (2.8, 4.6), exact.
- [x] On Entity: "Draw point : Indicate a line or arc"(resource string); box "Point on line, Enter ratio": Value 0.5; 0.25 on the line
  (0,0)-(8,0) picked near (1.5,0) gave (2,0), measured from the picked end. Arc (angle) version not tried.
- [ ] Point Toolbox

### Line (all but the toolbox tried)
- [x] Sketch: "Draw line : Indicate start position", click, click; if nearly level a box "Horizontal line?" (Y-Coord., OK, Cancel).
- [x] Coordinates: box "Line : Enter start and end coordinates": XS, YS, XE, YE Coord.; Continue, OK, Cancel.
- [x] Join: "Line join : Pick first entity", pick two ends; line drawn between them.
- [x] Tangent: "Line tangent : Pick first entity (point or arc)", "... second entity (point or arc)"; tangent on the sides clicked.
- [x] Parallel: "Line Parallel : Pick existing line or arc", "Indicate on which side", box "Line : Parallel": Distance, OK, Cancel.
  Distance 2 gave a line 2 above.
- [x] Angle: "Line at angle : Pick Entity"; box "Line Angle": Relate to X-Axis (on) / Line; Line Attributes Angle, Length;
  Continue, OK, Cancel. 45, 5 on the line (0,0)-(8,0) picked near its right end drew from (8,0) at 45 degrees.
- [x] Chamfer: "Chamfer : Pick First Line", "Chamfer : Pick Second Line"; box "Chamfer": Chamfer Type Distance / Distance (on),
  Distance / Angle, Length; Trim Entities Both (on), First, Second, None; Distances 1st Dist., 2nd Dist.; Continue, OK, Cancel.
  1 and 2 on the lines along X then Y made a line (1,0)-(0,2), Verify: angle 116.5651, length 2.2361; both lines trimmed.
- [x] Continuous: box "Line Continuous", Start Point: Sketch / Coordinate / Join; status "Line Continuous: indicate next part";
  after the start point a second box, Next Point: Sketch / Absolute / Incremental / Join / Sketch H/V. No segment was drawn.
- [ ] Line Toolbox

### Arc
- [x] Sketch Center: box "Arc : Indicate Center": Radius, Start Angle 0, End Angle 360; OK, then click the centre. r 2 came out right.
- [x] Fillet: "Fillet : Pick Second Entity" (first prompt the same way); box "Fillet": Radius; Trim Entities Both (on), First,
  Second, None; Continue, OK, Cancel. r 1 on the two axis lines: quarter arc, both lines trimmed.
- [x] 3 Entities: "Arc 3 entities: pick 1st entity (F3 = Sketch)"; three lines x=0, y=6, y=0 gave the arc of radius 3 touching them.
- [x] Ellipse: box "Ellipse : Enter Data": X-Center 0, Y-Center 0, X-Length 2, Y-Length 1, Slope 0, Number of Arcs 10; OK, Cancel.
  6 x 3 drew 10 arcs; X-Length and Y-Length are the full width and height.
- [ ] Point Center (from resources: "Arc : Pick Point Center"), Arc Toolbox

### Other
- [x] Offset > Single: box "Enter Offset Distance" (Distance), then "Offset : Pick Existing Line or Arc", "Offset : Indicate on
  which side"; 0.5 gave a parallel line 0.5 away, same length.
- [x] Offset > Chain: same box; "Pick contour to be offset", "Indicate Direction And Side Of Tool" (a green arrow appears),
  "Pick Next/Last Entity .. Or Hit ] or F3"; press ] -> box "Selection OK" (OK, No, Cancel); OK draws the offset, then box
  "Continue next offset?" (OK, Cancel), "Offset : Pick start of contour". Rectangle 8 x 5 offset 1 inward: inner rectangle.
- [ ] Offset > Connect
- [~] Hatch: box "Cross Hatch": Area Selection Chain (on) / Region; Hatch Attributes Hatch Distance 0.1, Hatch Angle 45; Layer
  Name (list, "number three"); OK, Cancel. Chain asks like Offset Chain and ends at "Selection OK"; no hatch was produced yet.
- [x] Hole Pattern > Grid: box "Hole Pattern Grid": 1st Corner Screen / Coord. / Point, 2nd Corner also Inc. X,Y; Hole Diameter
  0.5, # X Holes 5, # Y Holes 5; Continue, OK, Cancel. Two clicks after OK: 25 circles filling the rectangle.
- [~] Clean Circle: box "Enter Distance Between Cuts" (Distance 1), then pick the circle. On a circle of radius 2 nothing was added.
- [x] Spiral: box "Spiral Thread Generator": Start Radius 1, End Radius 2, Z-Depth 0, Nr Turns 1, Lines Per Turn 16; OK, "Pick A
  Point As Center Of Spiral". **It needs a Point entity**: a click on empty screen draws nothing. 2 turns of 16 -> 32 lines.
- [x] Gear: box "Involue Gear : Enter Values" (sic): Nr. Teeth 10, Pitch Diameter 1, Press. Angle 20, Out Diameter 1.1, Res.
  Angle 5. With 12, 4, 20, 4.6, 5 it drew only one tooth outline (23 entities) at the top of the pitch circle, centre at (0,0).

### Selecting and editing
- [x] Ctrl+G (Select Single): "Pick an entity"; the picked one turns red; Del removes it (Entities 2 -> 1).
- [x] Ctrl+A, then Translate with Increment: the fields are then headed "Delta" X, Y; Make Copy, Copies 1: 2 lines -> 4, originals
  stay selected. Box "Translate": Translation Method Sketch / By Points / Increment / Coords.; Scale 1; OK, Drag, Cancel.
- [x] Ctrl+Z, Ctrl+Y: undo and redo of that.
- [x] Rotate: box "Rotate": Rotation Point Coordinate / Sketch / Existing, X Y Z; Angle Around Axis Z; Scale, Make Copy, Copies.
  90 about (0,0): counter-clockwise, selection stays.
- [x] Mirror, Y-Axis with Make Copy: 4 -> 8, mirrored in the Y axis.
- [x] Trim/Extend > One Entity: "Trim/Extend : Pick Entity To Trim/Extend To" is what shows after the FIRST pick, then "Pick Entity To
  Trim (On Side To Keep)". In practice: click the line to cut on the part to keep, then the line to cut against:
  (0,2)-(10,2) picked near x=2, then the line x=6, left (0,2)-(6,2).
- [~] Break > Screen: prompts "Break Entity : Indicate break position" and "Indicate Entity to be broken"; two clicks on a line
  did not split it (Entities stayed 2). Open.
- [x] Layer...: box "Layer Settings": Layer (combo, default "number three"); Assignment Active Layer (on) / Modify Layer (grey with
  nothing selected); OK, Cancel. New entities are on layer "number three" (Verify shows it). Layers have names.

### Dimensions and text (second pass;)
- [x] Horizontal, Vertical: "Dimension: Indicate  FIRST entity...", second entity, "Dimension: Indicate TEXT position...". Lines
  8 and 5 long were dimensioned "8" and "5".
- [x] Angle: first line, second line, position: an arc labelled "90" between the two axes' lines.
- [x] Radius: "Radius : Select Arc", "Dimension: Indicate TEXT position...": leader from the centre, "2" for radius 2.
- [x] Attributes: box "Text / Dimension": Dimension Value Enter Dimension / Actual Dimension (on), Decimals 4, Scale 1,
  Trailing zeroes (off); Italic, Underline, Strikeout, Bold (on); Textangle 0; Textheight 0.5 (inch mode); Font "Bobcad"
  (default is BOBCAD), Example; OK, Cancel. (Keys Alt+D then U.)
- [x] Text: box "Enter Text" (Continue, OK, Cancel); type, OK, then click where it goes; the box then comes back.
- [ ] Other Dist, Move/Align, Dimension Toolbox

### 3-D and views
- [x] 3-D > Turn 3D ON (Alt+3, D): the status bar's Z starts to change with the pointer.
- [x] Views > Select 3D View (Alt+V, L): box "3D-Views": Top, Front, Right, Left, Bottom, Back, Default, Iso; Orient, Rotate
  Model..., Rotate Screen...; Sort surfaces; Cancel. Iso showed the flat drawing tilted.
- [~] 3-D > Move to Z > Single: pick, box "Move to Z" (Z-Coord. 0; OK, Cancel).
- [~] 3-D > Surface > Auto Ruled: box "Enter Nr Divisons Per Entity" (sic), Divisions 10; then chains are picked (resources:
  "Pick First Curve (Chain)", "Select next chain (right mouse button to end)"). Not run.
- [~] Views > New Scale (Alt+V, N): box "New Scale": New Scale 4; Indicate Screen Center (on) / Coord. of Screen Center X, Y;
  status "Zoom : Enter New Scale". New drawings start at Scale 4.

### Units (File > Environment, Alt+F E)
Box "Environment Settings": Units mm / inch / dm / cm and "1 Unit is 25.4 mm". Choosing mm makes typed numbers millimetres;
NC depth then reads Z-25.4 and clearance Z2.54 (the inch defaults converted), pocket defaults 6.35, 3.81, 1.27.

### Machining a 100 x 60 plate with a pocket and two holes (checked by hand)
Drawing in mm: outline (0,0)-(100,60), inner rectangle (30,15)-(70,45), Points (10,30) and (90,30) (Entities 10); View All.
1. Other > Pocket > Auto, click the inner rectangle: "Pocket : Indicate Outside Shape", box "Selection OK"; box "Auto Pocket
   Parameters": Tool Diameter 6, Step 4, Stock Distance 0.5, Horizontal; "Pocket : Indicate Island", right click. 13 zig-zag
   lines added (Entities 23).
2. NC-Cam (Alt+N), Views > View All, click in the NC window, Machine > Drill (Alt+M, D): box "Drilling Parameters": G81,
   Clearance R 2, Feed F 100 (the box also has Peck Q), OK: "Pick point to drill": click each point, right click.
3. Machine > All (Alt+M, L). Whole program:

    G81 X10. Y30. Z-25.4 R2. F100.      drill (10,30)
    X90.                                drill (90,30)
    G00 Z2.54
    X0. Y0.
    G01 Z-25.4F6.                       outline, clockwise, on the line
    Y60.F8.
    X100.
    Y0.
    X0.
    G00 Z2.54
    X30. Y15.
    G01 Z-25.4F6.                       the pocket's own wall, on the line
    Y45.F8.
    X70.
    Y15.
    X30.
    G00 Z2.54
    X33.5 Y18.5127
    G01 Z-25.4F6.                       zig-zag
    X66.5F8.
    Y22.5127
    X33.5
    Y26.5127
    X66.5
    Y30.5127
    X33.5
    Y34.5127
    X66.5
    Y38.5127
    X33.5
    Y41.5
    X66.5
    G00 Z2.54
    X0. Y0.

(The notes on the right are ours.) Hand check: holes and corners are the drawn ones. Zig-zag X runs 33.5 to 66.5 = wall 30/70
+ tool radius 3 + stock 0.5, right; last pass Y41.5 = 45 - 3.5, right. First pass should be Y18.5 and is 18.5127 (0.0005 inch
off); the steps are 4 up to 38.5127, then 2.9873. There is no finishing pass round the stock, and Machine > All also cuts the
two rectangles with the tool centre on them, so a real part would be 3 mm over on each pocket wall. Order: nearest next shape.

### NC editor and DNC fields (from the program's resources unless marked)
- Setup... box "default.CFG" and drilling list: see File / NC-Cam above (tried earlier).
- Send File (refused in the demo): COM Options: Port, Baud Rate, Data Bits, Parity, Stop Bits, Flow (XON/XOFF, DTR/DSR,
  RTS/CTS); Timing (msec): Line Delay; Add at end of line; First Lines; Last Lines; OK, Cancel.
- Receive File (not opened): the same port fields; Timeout parameters: File is complete after ... milliseconds of silence after
  last receive; Strip at end of line.
- Edit > Renumber "Line Numbering": Start number, Increment, Number Format (Start text, End text, Field width), Leading zeroes,
  No number. Find: Find What, Match Whole Word Only, Match Case, Direction Up/Down. Replace: also Replace With, Replace All.

## Third pass (29 Dec 2026): the open items (mm mode; pictures in shots/)

- [x] Scale: Translate, Increment, Delta 0 0, Scale 2: circle r5 at (20,10) became r10 at (40,20) (`scale.png`).
- [x] Color/Style: Modify Color and Modify Style (Dashed1) on a selection (`colour-style.png`).
- [x] Select Chain ("Pick first curve of chain", direction click, `]`), Region (wholly inside), Layer ("Layer Selection"
  list), Color ("Color Selection" bars; status "dummy"); Deselect All; Escape does not deselect (`chain-select.png`).
- [x] Blank (Ctrl+B), Unblank > All.
- [x] Trim Screen, Two, Modal, Strings (`trim-kinds.png`). [x] Break Screen, Point, Angle, Many, Divide
  (`break-kinds-dimension-move.png`). Many and Divide first show a box "Select Cross-section" (Single/Chain/Region/Layer/All).
  Screen break worked here (position click, then entity); the earlier "open" is withdrawn.
- [x] Hatch with Region (two corners): 5 -> 25 entities, circle left blank (`hatch-region.png`).
- [x] Clean Circle: distance box starts at 0; with 4 on r20 it drew 8 arcs from the centre (`clean-circle.png`).
- [x] Move to Z > Single; Surface > Auto Ruled (2 lines, divisions 10); Radial with defaults, 1230 entities
  (`z-autoruled-radial.png`).
- [x] Pocket > Manual, horizontal; Simulate (Tool Diameter, chain, Slower/Faster/Cancel then OK) (`simulate-manual-pocket.png`).
- [x] Smash Text ("HI": 1 entity -> 5 lines). [x] Other Dist, Move dimension.
- [x] Setup Incremental, output compared (`nc-incremental-editor.png`); the change survived a restart. Units too.
- [x] Renumber, Replace (modeless: Escape did not close it), Receive File boxes; Tools 1-20 and End Mills; Custom list;
  Program Start > Info+Modal line inserted (`receive-tools-custom.png`, `custom-program-start.png`).
- [x] Worked plate followed in a fresh start: outline and pocket wall came out counter-clockwise (the listing above, from
  the first run, is clockwise). Drill box starts at Clearance 0.1, Feed 1.1 even in mm.
- CTL3D.DLL works from C:\BOBCAD16.
