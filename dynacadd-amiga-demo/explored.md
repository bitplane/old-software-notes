# DynaCADD 2.04 demo (Amiga): what has been tried

## For the writer
Two rounds. Round 2 (below, "Round 2 findings") tried the typed commands of the Atari guide on the Amiga demo.
**Read "Round 2 findings" first; it overrides the `[ ]` marks in the long list further down, which is from round 1.**
Pictures of each group (before / after, labelled) are in beside this file. Manual material: the built-in
help (`Config/Help.HLP`, `tools/help2txt.py`; writes `help.txt` into the current folder), `ReadMe!`, `DEF300`,
and `programs/dynacadd-atari/new/guide.md` as a map only: copy nothing from it that is not marked tried here or
found in the Amiga help.

**Still open, most useful first:** PostScript output; point file and printer output to disk (one try each, exact
words); the other export buttons (Imagine, Sculpt, LightWave, VideoScape, Caligari, DXF out) for refusal wording;
FontEdit and MakePlot; revolve, sweep, hidden lines, making views and work planes; layer commands beyond round 1;
figures, groups, macros, curves, hatching, INFORM reports, UNDO, F-keys, Quit.
**Traps for the guide:** text size settings also size dimensions; `ARCCIRCUM` order; Ctrl+Return ends text; linear
dimensions need `;`; transforms need `;` twice; the 3D tutorial looks empty until a view command redraws; type a
command, then wait a moment before clicking.

## Round 2 findings
Coordinates are drawing inches. "`;`" can be the right mouse button. All tried on the demo unless marked.

### Driving, differences from round 1's account
- New part: `Activate Part`, type the name, **Return alone** closes the selector; wait about 8 s (hourglass) before
  the next click; `Activate Drawing`, name, Return, wait, `OK`. `OK` without a part: "No Part currently active.
  Please activate a Part." (`Ok`).
- After typing a command wait 1-2 s: a click or value sent at once can be lost and the command then does nothing.
- `DZALL` zooms slightly differently from the view a new drawing opens with.

### Box, circle, arc (`box.png`, `circle.png`, `circle2.png`, `arc.png`, `arccirc.png`)
- [x] `INSERT BOX`: prompt "Select a 2D Location...", two opposite corners.
- [x] Circle, pad icons in order: `C2POINT` (default: centre, rim), `CIRRAD` (radius, centre), `CIRDIA` (diameter,
  centre), `CIRCIRCUM` (3 points), `CBETWEEN` (ends of a diameter), `CIRRADLOC` (radius, 2 rim points; radius 1,
  (5,4),(6.5,4) gave the circle whose centre is above the chord). Numbers go in a window titled "Calculator".
- [x] Arc: `ARC` (centre, start, end), `ARCRAD`, `ARCDIA`, `ARCCIRCUM`, `ABETWEEN`, `ARCRADLOC`. All run
  **anticlockwise** from the first end to the second.
- [x] **`ARCCIRCUM` draws anticlockwise from point 1 to point 3 and ignores which side point 2 is on**:
  (2,4),(3,5),(4,4) gave the lower half circle; (8,4),(7,5),(6,4) the upper. Give the points anticlockwise.

### Text (`text.png`, `text2.png`)
- [x] `INSERT TEXT TEXTLOC`: window "Text Editor" with `OK` / `Cancel`. **Return = new line** (a pilcrow shows),
  **Ctrl+Return accepts** (the Atari uses keypad Enter); then give the position. `%%c` `%%d` `%%p` worked.
- [x] `TEXTHEI` (0.5 made tall narrow letters: width does not follow), `TEXTWID`, `TEXTROT` 30, `TEXTSLANT` -15,
  `TEXTCENT`, `TEXT2ROT` (two points: start and direction), `TEXTDIGI` (three corners of a box, text fitted).
- **`TEXTWID`/`TEXTHEI` also size dimension text, and the arrowheads grew with them** (`dim.png`: height 0.5,
  width 0.3 gave huge arrows and figures; `dim2.png`: height 0.125 with width still 0.3, very wide figures;
  `dim3.png`: width 0.1, normal).

### Other 2D objects (`lines.png`, `obj.png`, `fillet.png`, `fillet2.png`)
- [x] `POINT` (small crosses), `LINE ORTHO`, `VERTICAL`, `HORIZONT`, `PERPEND` and `PARALLEL` (click the reference
  line, then two positions), `TANTO` (click two circles; the side clicked is the side touched).
- [ ] `LINE TANPOINT`: position, then click a circle: nothing drawn, two tries.
- [x] `ELLIPSE` (centre, major end, minor point), `ELLARC` (then start, end), `POLYGON` (six sides),
  `POLYGON POLYSIDES` 4, `SOLID` (four corners in order, `;`: filled black).
- [x] `FILLET FILRAD` 0.5 on lines stopping one radius short of the corner: clean quarter circle.
- Fillet on two lines that already meet: the lines came out broken up with a short slanting piece; **no error
  box** was seen (Atari shows one). Once only, and not repainted before the picture.
- [ ] `SECTION`, `HATCH`, `SUBFIG`, `POLYFIG`, `LINANG`, `LINLEN`.

### Delete and selecting
- [x] `DELETE BYWIN` corner corner `;` and `DELETE BYALL` `;` (selected objects turn dotted). A window (0,0)-(11,8.5)
  once left a tall text behind (not explained).
- Selection pad: pick, `ALL`, inside window, outside window, view, polygon, `LST` (last), layer, colour, style,
  weight, chain, filter.

### Dimensions (`dim2.png`, `dim3.png`); typed `DIMENSION <word>` (the pad appears with the command)
- [x] `DIMHORI`, `DIMVERT`, `DIMLOC` (two points, line position): small x marks until **`;` / right button**, then
  drawn. Three decimals. [x] `DIMRAD`, `DIMDIA` (click circle, then position), `DIMANGLE` (two lines, position;
  "30.964"), `DIMCLINE` (click circle), `DIMCCLINE` (centre position, click a circle, `;`: dashed circle through
  that circle's centre), `DIMHCHAIN` (1.000 1.500 1.500), `DIMHBASE` (1.000 2.500 4.000).
- [ ] `DIMLEADER`: the Text Editor opens first; "Hole", Ctrl+Return, two points, `;`: nothing visible, two tries.
- [ ] `DIMLINE`, `DIMVCHAIN`, `DIMVBASE`, `CHCHAIN`, `CVCHAIN`.

### Transform (`trans.png`, `trans2.png`, `trans3.png`, `trans4.png`); typed `TRANSFORM <words>`
Pick, `;`, positions, `;` again.
- [x] `TRANSLATE TRANMOVE` (from, to), `TRANSLATE TRANCOPY`, `ROTATE` (centre only: 90 degrees anticlockwise; pad
  has angle increment and # of copies; a dimension turns as one group), `MIRROR` (two points; original moves),
  `SCALE` (circle at (9,1.5), from (9.5,2) to (10,2.5): radius doubled), `STRETCH` (line (1,4)-(3,4), from (3,4)
  to (4,4): became (0,4)-(4,4)).
- [x] `OFFSET DISTANCE` 0.5 (pick, `;`, point on the wanted side), `TRIM TRIMCORNR` (two lines made to meet),
  `TRIM TRIMINC` 1 (clicked near the right end of (7,4)-(9,4): became (7,4)-(10,4)).
- [ ] `ARRAY` (`NX` 3, `INCX` 1, pick, `;`, `;`): **nothing happened, two tries**. Pad: IX NX IY NY IZ NZ.
- [ ] `TRANMCOPY`, `ALIGN`, `DIVIDE`, `MODIFY`, `MASK`, `EQUIDIST`, `ROTANG`, other `TRIM`/`OFFSET` words.

### Set dialogs (`set1.png`, `set2.png`); Escape closes them
- [x] **Dimension** (Right Amiga+D) "Dimension Parameters": Arrowhead Type Arrow/Circle/Slash, Arrows In*/Out,
  Arrow Fill/Open; Auto Tolerancing On/Off*/Set Limits, Limits/Variation1/Variation2; Arch/Decimal*, In Line/Above/
  Below, Unidirect*/Angled/Align, Lead Zero(s), Trail Zero(s), D.M.S./Deg.*, Abb'r, 000,00/000.00*; Suppress
  Arrow 1, Arrow 2, Extnsn 1, Extnsn 2, Text; Prec 0-9 (3); View Echo 1 2 3 4 (all on); Set Globals; OK.
- [x] **Pen Indexes** (Right Amiga+P) "Current Pen Parameters": pens 1-9, A-F, `Set`; Weight 1 2 3, `Set`; line style
  arrows `CONTINUOUS`, `Set`; OK.
- [x] **Layers** (Right Amiga+L) "Layer Attributes": Layer, Name, S, A, L, C, W, Style; eight rows (0-7) and a scroll
  bar; OK, Cancel.
- [x] **Pen Style** "Define Pen Style": name arrows, "Line Index : 00", "Global Line Scale : 1.00000000",
  "Local Line Scale : 1.00000000", Load, Save, OK, Cancel.
- [x] **Hatch Pattern** "Select Hatch Pattern": preview, two arrows, OK.
- [x] **Hidden Line** "Hidden Line Parameters": Generate Entities, Display All Entities, Blended Planes, Hide View
  1 2 3 4, OK, Cancel.
- [ ] Track/Grid/Axis, Preferences, Color Palette, Paper Color, Drawing beyond its first box.

### 3D (`three.png`, `three2.png`, `three3.png`)
- [x] Tutorial: `Activate Part` Tutor3D, `Activate Drawing` Tutor (scale D:2 A:1), OK: **the sheet looks empty**,
  also after `REGEN`; the four views (top, side, front, isometric) appeared when `EDITVIEW DEFVIEW CVIEWGCP` was
  typed.
- [x] `INIT3D`: the `2D` button reads `3D`, prompt "Select a 3D Location..."; `INSERT LINE` with `x,y,z` shows in all views.
- [x] Extrude: `TRANSFORM PROJECT PROJDEPTH` 2, `PROJFACES BYALL`, `;` (selection dotted), `;`: the model was copied
  2 up and joined (`three3.png`, last panel; seen once).
- [ ] `EDITVIEW HIDEFACE` then a click in the isometric view: no change (once). Revolve, sweep, GCP, new views:
  not done (revolve was typed while the extrude was still waiting for its second `;`, so it says nothing).

### Import, output, companion programs (`impout.png`)
- [x] **DEF import** (File Transfer > `DEF`, type `basic.def`, Return) in a new drawing: our DEF 3.0 file's line,
  circle, arc and text all came in; no question asked. `../testdata/pictures/basic-def-import.png`.
- [x] **DXF 3D import** (`DXF 3D`, `basic.dxf`): asks "DXF Background Color" `Dark` / `Light` / `NONE`. Commands typed
  while that box is up are ignored. Escape was pressed at the box and the file was loaded all the same (whether
  Escape or a later key answered it is not known). The mode button then reads `3D`, and line, circle, arc and text
  show in a slanted (isometric-looking) view with axis arrows. `basic-dxf3d-import.png`.
- [x] `OUTPUT PRINTER` opens "Current Printer Parameters": "Printer : No Printer Active", "No. 1"; Print Extents
  Drawing* / View / Dbase; Print Orientation Horiz* / Vert / Multi; Print Scale Best Fit* / Drawing / Maximum; Output
  To Parallel* / Serial / Disk; Execute Save / Config / FormFeed; Sheet Size 9.0, 10.0*, 11.0, 12.0, 13.0, 14.0;
  Abort; PRINT. Nothing printed (not pressed).
- [ ] `OUTPUT POINTFILE`: only got as far as its prompt ("Select a 3D Entity...", in 3D mode). No file written.
- [ ] `OUTPUT POSTSCRPT`: **not seen** (typed while the DXF box was up).
- Companion programs on the disk: `FontEdit`, `MakePlot` (Amiga programs, **not started**); `SetupWork` (a script)
  and `Networks` (a text: `DynaCADD:` and `DynaWORK:` assigns for network use), from reading the files.

**What the demo refuses.** Box with one button `Ok`: "The selected command is not available in the Demo version."
- `File > Save Part...`: first asks "Saving the current Part will overwrite any existing files. Do you wish to
  continue with saving the current Part?" (SAVE / Cancel), then refuses. Nothing is written.
- `File Transfer > DEF 3.0` export: shows the file selector, refuses after a name is given. Nothing is written.
- Not tried: the other exports (ReadMe: "all save and export related functions have been disabled"), Save Part As,
  Save Default, Save buttons in dialogs.
- **Plotting to disk is not refused** and writes a real HP-GL file (see testdata).
- No dongle or key message appeared.

**What it opens.**
- Its own `.PRT` part with `.DWG` sheet (and `.DPT` beside it): tried with `Parts/Tutor2D`. Versions not tested.
- File Transfer, Import into DynaCADD: `DEF`, `DXF 2D`, `DXF 3D`; `IFF CADD` is greyed.
- DXF 2D tried with `testdata/basic.dxf` (ENTITIES section only, no header): LINE, CIRCLE, ARC, TEXT all came in at
  the right places. It asks "DXF Background Color" `Dark` / `Light` / `NONE` (NONE used). DXF colours 1 3 5 7
  came out on pens 1 3 5 7 in the plot.
- ReadMe: DEF import detects 2.0 and 3.0; DXF in is upgraded to AutoCAD Release 10.

**Traps (seen)**
- The screen follows the Workbench mode: it needs a laced screen (at least 640x400), or half of it is cut off.
- Right Amiga+N (shown in the menu for `Set > Drawing...`) brought the Workbench screen forward instead
  (the Amiga's own shortcut); Right Amiga+M brought DynaCADD back. Use the menu.
- Menus open only with the pointer in the title bar; elsewhere the right button means `;`.
- `SELLAYER` makes the layer active **and switches all others off**: the drawing seems to vanish. `LAYERON` 0, redraw.
- In file selectors the `File` field takes a bare name: `Results:t.hpgl` made a file literally named that
  (`.PFL` added) in the part's folder. Change folder with the path bar, Parent or Drives.
- After activating another part: "No Drawing currently active. Please activate a Drawing."

**Differences from the Atari 2.04.06 (its notes), seen here**
- Menu titles `DynaCADD File Set Tools Images GCP` (Atari: `Set-Up`); shortcuts are Right Amiga, not Alt.
- File menu has no `Save Macro` or `List Ascii`; Set menu has `Preferences...`.
- Export list is longer: DEF 3.0, DXF 2D, DXF 3D, Imagine, Sculpt, LightWave, VideoScape, Caligari (IFF 2D greyed).
- The plot-to-disk file was `NAME.PFL`.

## Start, dialogs, files
- [x] Start: `Current Drawing Parameters` box: `Activate Part`, `Activate Drawing`; units Inches (default), mm, Feet,
  cm, Yards, m, Miles, km; size A-E, AA-AE, A4-A0, W 11.00000, H 8.500000; scale `D:` 1 / `A:` 1 with
  In Ft Yd Mi mm cm m km; `OK`. (`s7.png`)
- [x] `Select Part` / `Select Drawing` / `Select File`: list, path bar, `Parent`, `Drives`, `Sort`, `Path`, `File`, `OK`,
  `Cancel`. Parts are in `DynaCADD/Parts`, transfers in `DynaCADD/Transfer`. A new name typed in File makes a new one.
- [x] "Activating a new Part will abort any changes to the current Part which have not been saved." (OK / Cancel);
  the same for a Drawing.
- [x] `File Transfer` box (Right Amiga+X): `file-transfer.png`.
- [x] Status line: prompt ("Select a 2D Location...") and `X:+ ... Y:+ ...`.

## Menus
- [ ] DynaCADD: Information...
- File: [x] Save Part... S (refused), [ ] Save Part As..., [ ] Save Default..., [ ] Merge Drawing... M,
  [x] File Transfer... X, [ ] Clear..., [ ] Restore..., [ ] Database Sort..., [ ] Memory Status...,
  [ ] Background Output..., [ ] Quit... Q
- Set: [x] Drawing... N (menu), [ ] Dimension... D, [ ] Track/Grid/Axis..., [ ] Pen Indexes... P, [ ] Pen Style...,
  [ ] Layers... L, [ ] Hatch Pattern..., [ ] Hidden Line..., [ ] Preferences..., [ ] Color Palette...,
  [ ] Paper Color... Z
- [ ] Tools (ticked by default *): Frame* F, GCP* J, Drawing Origin* O, Grid G, Axis A, Graphics Y, Tracking* T,
  Help Messages* H, Close Curve W, View Clipping* V, Rubber Band* R, Full Crosshairs* C, Text Boxed B,
  Printer Echo E, Inheritance* I
- [ ] Images: 16 entries `Empty`.
- [ ] GCP: Top (ticked), Front, Right, Bottom, Rear, Left, Iso, then `Empty`.

## Typing commands
Type command words, each followed by a space; the icon pad at the left shows the command and its options.
Seen: `INSERT LINE`, then Return, `1,2`, Return (first point), Return, `9,2`, Return (second); right button ends
the chain. The plot confirms the line at (1,2)-(9,2) inches. Command words are not case sensitive (ReadMe).

## Output
- [x] `OUTPUT PLOTTER`: box `Current Plotter Parameters`, at first "Plotter : No Plotter Active". Plot Extent
  Drawing / View / Window / Dbase; Plot Scale None / Drawing / User / Best Fit; Paper Size A-E, MAX, AA-AE, A4-A0;
  Save, Config, Mirror, Rotate, Inquire, Disk; Pen / Speed 1-F at 16; Serial / Parallel; Abort, PLOT.
  `Config` opens `Select Plotter Driver` (`DynaCADD/Drivers/*.PLT`); `HP-7580.PLT` shows "HP 7580" and the box then
  had paper D and scale Drawing. `Disk` + `PLOT` asks `Select File Name` and writes `NAME.PFL`. While it runs:
  "Plotter Statistics / Sending Output to Plotter / Color : .. View : .. Entity : .." with `Abort`.
- [ ] Printer, PostScript (`ps` icon), point file (the other three icons in the pad).

## Keys (from help, none tried)
F1 LOC, F2 END, F3 ORG, F4 INT, F5 BYDIG, F6 BYWIN, F7 BYPWIN, F8 DZALL, F9 DZWINDOW, F10 REPAINT.
Right button or `;` ends a selection; `,` separates data (ReadMe).

## Commands, by the program's own status-line names (`Config/HelpMsg.DAT`)
`[ ]` = not tried. The typed words are in the help.

### Insert
- [ ] Insert Point(s)
- [x] Insert Line(s)
- [ ] Insert Circle(s)
- [ ] Insert Arc(s)
- [ ] Insert Fillet(s)
- [ ] Insert Ellipse(s)
- [ ] Insert Elliptical Arc(s)
- [ ] Insert Sfigure(s)
- [ ] Insert Pfigure(s)
- [ ] Insert Text
- [ ] Insert Polygon(s)
- [ ] Insert Box(s)

### Line, circle, arc, ellipse, text, polygon, figure options
- [x] Line Point to Point
- [ ] Line Ortho
- [ ] Vertical Line
- [ ] Horizontal Line
- [ ] Insert Line Perpendicular
- [ ] Line Parallel
- [ ] Line Tangent Between Arcs
- [ ] Line Tangent (Point & Arc)
- [ ] Set Absolute Line Angle
- [ ] Set Absolute Line Length
- [ ] Circle 2 Points
- [ ] Set Circle Radius
- [ ] Set Circle Diameter
- [ ] Circle 3 Point Circumference
- [ ] Circle Between 2 Points
- [ ] Arc 3 Points
- [ ] Set Arc Radius
- [ ] Set Arc Diameter
- [ ] Arc 3 Point Circumference
- [ ] Set Arc Start Angle
- [ ] Set Arc End Angle
- [ ] Arc Between 2 Points
- [ ] Set Fillet Radius
- [ ] Set Fillet Diameter
- [ ] Set Fillet Corner Radius
- [ ] Set Fillet Corner Diameter
- [ ] Set Ellipse Major Axis
- [ ] Set Ellipse Minor Axis
- [ ] Set Ellipse Major Diameter
- [ ] Set Ellipse Minor Diameter
- [ ] Set Ellipse Rotation
- [ ] Set Elliptical Arc Major Axis
- [ ] Set Elliptical Arc Minor Axis
- [ ] Set Elliptical Arc Major Dia.
- [ ] Set Elliptical Arc Minor Dia.
- [ ] Set Elliptical Arc Rotation
- [ ] Set Elliptical Arc Start Angle
- [ ] Set Elliptical Arc End Angle
- [ ] Set Text Character Width
- [ ] Set Text Character Height
- [ ] Set Text Rotation
- [ ] Set Text Slant
- [ ] Set Text Left Justified
- [ ] Set Text Right Justified
- [ ] Set Text Centered
- [ ] Fit Text Between Points
- [ ] Assume Existing Text Attribute
- [ ] Set Number of Polygon Sides
- [ ] Set Polygon Rotation
- [ ] Set Polygon Radius
- [ ] Set Polygon Diameter
- [ ] Set Polygon Dist. Across Flats
- [ ] Set Subfigure X-Scale
- [ ] Set Subfigure Rotation
- [ ] Set Polyfigure X-Scale
- [ ] Set Polyfigure Rotation
- [ ] Insert Text Using 2 Locations
- [ ] Set Section Distance
- [ ] Insert Text at Location
- [ ] Set Subfigure Y-Scale
- [ ] Set Polyfigure Y-Scale
- [ ] Set Subfigure Z-Scale
- [ ] Set Polyfigure Z-Scale

### Dimension
- [ ] Dimension Locations
- [ ] Dimension Line
- [ ] Dimension Horizontal Distance (started, not placed)
- [ ] Dimension Vertical Distance
- [ ] Dimension Arc Radius
- [ ] Dimension Arc Diameter
- [ ] Horizontal Chain Dimension
- [ ] Vertical Chain Dimension
- [ ] Horizontal Baseline Dimension
- [ ] Vertical Baseline Dimension
- [ ] Center Line
- [ ] Circular Center Line
- [ ] Leader
- [ ] Dimension Angle Between Lines

### Transform and selection
- [ ] Select Entities by Weight
- [ ] Delete Entities
- [ ] Trim Lines or Arcs
- [ ] Divide Lines or Arcs
- [ ] Translate Entities
- [ ] Rotate Entities
- [ ] Mirror Entities
- [ ] Modify Entity Attributes
- [ ] Stretch Entities
- [ ] Scale Entities
- [ ] Generate Points on Entities
- [ ] Project 3D Entities Along AZ
- [ ] Revolve Entities about Vector
- [ ] Sweep Entities along Vector
- [ ] Create Array of Entities
- [ ] Mask Entities
- [ ] Unmask Entities
- [ ] Copy 3D Entities to 2D
- [ ] Change Text Character Spacing
- [ ] Select Layer Transparent
- [ ] Set Section Angle

### Modes, output, views, 3D
- [ ] Undo Last Major Command
- [ ] Change From 2D Mode to 3D Mode
- [ ] Change From 3D Mode to 2D Mode
- [ ] Set Rotation Angular Increment
- [ ] Set # of Copies in Circ. Array
- [x] Send Drawing to Plotter
- [ ] Send Drawing to Printer
- [ ] Delete an Active View
- [ ] Create a View
- [ ] Change View Rotation to GCP
- [ ] Rotate View to Absolute Value
- [ ] Revise an Active View Clip
- [ ] Revise an Active View Origin
- [ ] Revise an Active View Scale
- [ ] Reset Active View Rotation
- [ ] Dynamic Rotation of View
- [ ] Zoom an Active View In
- [ ] Zoom an Active View Out
- [ ] Adjust View to Dbase Extents
- [ ] Scroll an Active View
- [ ] Set View's Primary GCP
- [ ] Set View's Primary Scale
- [ ] Absolute Rotation About X-Axis
- [ ] Absolute Rotation About Y-Axis
- [ ] Absolute Rotation About Z-Axis
- [ ] Set Absolute Projection Depth
- [ ] Set Projection Scale
- [ ] Set Total Angular Revolution
- [ ] Set # Copies in Revolution
- [ ] Set Revolve # Supporting Mesh
- [ ] Select Font Definition
- [ ] Remove Font Definition
- [ ] Load a Font Definition
- [ ] Set Character Spacing
- [ ] Remove a GCP Definition
- [ ] Create a GCP Definition
- [ ] Remove an Image Definition
- [ ] Create an Image Definition
- [ ] Create a Figure
- [ ] Section Area
- [ ] Divide Entity by Location
- [ ] Divide Entity into Equal Div.
- [ ] Set Increment along the X-Axis
- [ ] Set Number of X-Columns
- [ ] Set Increment along the Y-Axis
- [ ] Set Number of Y-Columns
- [ ] Set Increment along the Z-Axis
- [ ] Set Number of Z-Columns
- [ ] Change an Arc Radius
- [ ] Change an Arc Diameter
- [ ] Change an Entity Location
- [ ] Change an Entity's Style
- [ ] Change an Entity's Layer
- [ ] Change an Entity's Pen Attrib.
- [ ] Change Text Width
- [ ] Change Text Height
- [ ] Change Text Rotation
- [ ] Change Text Slant
- [ ] Change Text Font
- [ ] Hide Entity(s) in View
- [ ] Unhide Entity(s) in View

### GCP, text edit, groups
- [ ] Create GCP using 3 Point Plane
- [ ] Create GCP using 2 Point Normal
- [ ] Create GCP using View Def.
- [ ] Create GCP using Arc Def.
- [ ] Define Page Origin (0, 0)
- [ ] Edit Text
- [ ] Group Entities into Subfigure
- [ ] Release Subfigure

### Layers, lists, measure, macro
- [x] Select the Active Layer
- [ ] Copy Entities to New Layer
- [x] Turn Layer(s) On
- [ ] Turn Layer(s) Off
- [ ] Name the Current Layer
- [ ] Lock Layer(s)
- [ ] Unlock Layer(s)
- [ ] Select Layer Transparent
- [ ] List Attributes
- [ ] List Drawing
- [ ] List Defined Images
- [ ] List Defined GCP's
- [ ] List Defined Views
- [ ] List Layers in Use
- [ ] List 2D and 3D Extents
- [ ] List User Macro's
- [ ] Count All Entities
- [ ] Verify Entities
- [ ] Measure Attributes
- [ ] Measure Angle Between Lines
- [ ] Measure Distance
- [ ] Measure Perimeter
- [ ] Create a Macro Definition

### Locations, snaps, selectors, trim, curves, zoom, hatch, offsets
- [ ] Set Absolute X Location
- [ ] Set Absolute Y Location
- [ ] Set Absolute Z Location
- [ ] Set Relative Angle Increment
- [ ] Set Relative X Increment
- [ ] Set Relative Y Increment
- [ ] Set Relative Z Increment
- [ ] Set Relative Polar Distance
- [ ] Turn Entity Snap Off
- [ ] Location on Line or Arc End
- [ ] Location on Line or Arc Origin
- [ ] Location at Intersection
- [ ] Location On Entity
- [ ] Set Location for Displacement
- [ ] Activate Entity Filters
- [ ] Delimiter Between Locations
- [ ] Select Entities Manually
- [ ] Select All Valid Entities
- [ ] Select Entities In Window
- [ ] Select Entities Out of Window
- [ ] Select Entities In View
- [ ] Select Last Entity
- [ ] Select Entities by Layer
- [ ] Select Entities by Color
- [ ] Select Entities by Style
- [ ] Select Chained Entities
- [ ] Activate Entity Filters
- [ ] Trim Entity to Location
- [ ] Trim Entities to Corner
- [ ] Trim Multiple Entities to Loc.
- [ ] Trim Entities by Increment
- [ ] Insert Curves
- [ ] Insert B-splines
- [ ] Insert Bézier Curves
- [ ] Convert Curve Type
- [ ] Convert B-Spline to Bézier
- [ ] Convert Bézier to B-spline
- [ ] Break Curve at Control Point
- [ ] Join Curves
- [ ] Modify Curve
- [ ] Move Control Point
- [ ] Delete Control Point
- [ ] Insert Control Point Before
- [ ] Insert Control Point After
- [ ] Trim Entities to Absolute Dist.
- [ ] Construct an Entity Offset
- [ ] Reverse Curve Direction
- [ ] Output PostScript
- [ ] Zoom Drawing Last
- [ ] Zoom Drawing In
- [ ] Zoom Drawing Out
- [x] Zoom Drawing All
- [ ] Zoom Drawing using Window
- [ ] Scroll Drawing
- [ ] Center Drawing on Location
- [ ] Repaint Graphics
- [ ] Regenerate Graphics
- [ ] Toggle Transformation Copy
- [ ] Show Command History Window
- [ ] Zoom Drawing Extents
- [ ] Hatch Area
- [ ] Scale Hatch along X-Axis
- [ ] Scale Hatch along Y-Axis
- [ ] Set Hatch Pattern Rotation
- [ ] Insert Solid Fill
- [ ] Measure Area
- [ ] Translate the Current GCP
- [ ] Change Text Origin & Rotation
- [ ] Select Entities In PolyWindow
- [ ] Constant Horizontal Chain
- [ ] Constant Vertical Chain
- [ ] Offset Through Location
- [ ] Offset/Thicken Path
- [ ] Offset Absolute Distance
- [ ] Offset/Trace Path
- [ ] Offset/Trace Path w/Division
- [ ] Activate Transformation Copy
- [ ] Deactivate Transformation Copy
- [ ] Adjust Alignment of Entities
- [ ] Circle Radius 2 Points
- [ ] Arc Radius 2 Points
- [ ] Output Point File
- [ ] Toggle Color by Layer
- [ ] Toggle Style by Layer
- [ ] Toggle Weight by Layer
- [ ] Insert 3D Face(s)
- [ ] Remove Hidden Lines (pad opened on an empty drawing only)
- [ ] Trim Entity to Intersection
- [ ] Move Entities
- [ ] Copy Entities
- [ ] Copy Entities Mult. Instances
- [ ] Project using 3D Faces
- [ ] Revolve using 3D Faces
- [ ] Sweep using 3D Faces
- [ ] Translate using 3D Faces

## Round 3 (writer's finish stage), tried on the demo
- [x] ARRAY works: `NX` 3 (calculator), `BYALL`, one `;` gave 3 circles 1 apart. Round 2's failure not reproduced.
- [ ] LINE TANPOINT: typed point, clicked circle: nothing drawn (third try).
- [ ] DIMLEADER: text editor, "Hole", two clicked or typed points, `;`: nothing drawn (third and fourth tries).
- [x] OUTPUT PLOTTER (HP-7580, Disk) -> NAME.PFL; OUTPUT POSTSCRPT (Disk already on) -> NAME.PS, no %!PS line.
- [x] OUTPUT PRINTER: PRINT without driver: "No Printer Driver has been selected. Please select a Printer Driver
  using `Config' and retry."; ILBM072.PNT + Disk -> NAME.IFF, turned 90 degrees.
- [x] OUTPUT POINTFILE: point entities only -> "Select Point File" -> "8.00000000, 2.00000000" lines. None refused.
- [x] CREATE POINTFILE (help's name): pad appeared, no file asked (once).
- [x] EDITVIEW DEFVIEW CVIEWGCP: "Select Geometric Co-ordinate Plane"; a new 3D drawing shows nothing without it.
- [x] Extrude with PROJFACES, HIDEFACE (hidden edges and axes went), REVOLVE (REVNCOPY 4, pick, `;`, 2 points, `;`).
- [ ] SWEEP: asks NCOPY; circle + upright line, `;` twice: nothing made.
- [ ] DELETE BYALL in 3D left an earlier box (once).
- [x] Information box (2.04.02, Ditek, 1988-1992). Quit dialog; `Quit` returns to the Shell.
- [x] Activating a second Drawing warns "Activating a new Drawing will abort..."; activation takes 10-20 s and
  clicks during the busy pointer are lost.
- [x] MakePlot 1.12 and FontEdit 1.18 start from the Shell.
