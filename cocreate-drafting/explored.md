# ME10 11.00: menus and command groups

## For the writer
The finishing pass (Claude, 29 December 2026) is done; `../guide.md` is written and `review.md` says what rests on what. Details of that pass are under "Finishing pass" at the end of this file.

**Tried:** geometry, editing, selection, parts, layers, dimensions, text, files (see below and `explored-2.md`); now also the mouse route through the side menu, all side-menu and menu-bar submenus, hatch settings/change/manual, offset of an open contour, Similar/Transform/Contour/Clean, control-point move, CS_REF_PT, a dimension text change, reference lines, symbol parts, UNSHARE_PART (by a point), macros with READ and WHILE, About, Print dialog, reload of all exports.
**Only from the help or the program's texts:** `../commands.md` (entries without **+**), Parametric, Hidden, Rev Check, Pixmap, Font Editor, Symbols, most CHANGE_DIM_*, ellipse/hyperbola/parabola variants, PLOT options.
**Open:** Isometric to completion (two tries stopped at the selection); Print OK and Help > Contents give a segmentation violation here; Save As crashes; Import/Export of macros, fonts, pictures, HPGL through the menu; Gather; Create Subpart/Detail.
**Traps:** see the guide's section 22. For scripts: move to a flyout entry by hovering (move, wait, move to the submenu, click); after the text editor closes ME10 may take no input (kill the notepad process by id); `STORE DXF`/`DWG` need some seconds before the next command.

## The screen (default UI)
Top: menu bar File Edit Insert View Setup Tools Modules Help; toolbar (new, open, save, print, cut, copy, paste, undo, redo, parts list, calculator, selection box). Middle: black drawing area, `Top` (current part) and `0%` at top left, viewport number 1 at top right. Right: side menu. Bottom row: cursor X Y, colour box, line type box, `ALL`, `COMPANY`, scale `1:1`, `deg`, `mm`, current part `0: Top [~1]`. Last row: prompt (`Enter command`) and command line.

## Top menus (screenshot shots/topmenus.png in the work folder)
- File: New > ; Open... Ctrl+O; Save Ctrl+S; Save As...; Load File...; Store Part...; Import > (Macro, Font, Picture, HPGL); Export > (Macro, Font, Bitmap); Print...; recent files; Close
- Edit: Cut, Copy, Copy Contour, Paste, Paste As Subpart, Undo, Redo
- Insert: Object..., OLE >
- View: Redraw, Fit, New, Last, Zoom, Pan, Center, Store, Recall
- Setup: Edit Environment >, Show..., Viewport >, Grid >, Keys..., Splitting (ticked)
- Tools: Measure >, Properties >, Area Properties..., Font Editor >, Calculator..., Customize >
- Modules: Design Data Mgmt, Dynamic Modeling, Annotation
- Help: Contents, CoCreate on the Web, Readme, Explore ME10, About ME10...

## Side menu flyouts (shots/sidemenus.png)
- Geometry: Point, Line >, Circle >, Arc >, Fillet >, Chamfer >, Equidist, Overdraw, CenterLine >, SymLine >, Projected Reference Point, Ellipse >, Hyperbola >, Parabola >, Interpolation Spline >, Control Spline >, Change >
- Dimension: Linear >, Circular >, Angular >, Text Ext..., Style >, Geo Sense, Scan, Match..., Change..., Modify >, Settings..., Delete
- Hatch: Enter >, Match Point, Change >, Settings..., Delete
- Text, Symbols: (explorer 2)
- Pixmap: Show >, Edit >, Change Color >, Modify >, Pixmap Browser..., Delete
- Infos: Add >, Edit >, Change >, List, Delete >, Namespaces..., Current Layer, Add Layer, Change Layer, URL >
- Modify: [ ] Keep, [ ] Repeat, Move >, Rotate >, Mirror >, Scale >, Similar, Transform, Stretch >, Isometric, Trim/Expand >, Contour, Split, Merge, Clean >
- Parts: Edit >, New >, Create >, Include >, Smash >, Share, Unshare, Symbol >, View >, Show >, Hide >, Set Ref Point, Scale >, Part Browser..., Spotlight (ticked)
- Parametric: Current Constraints..., Generate Constraints..., Generate Rigids..., Solve >, Zone >, Clean >, Inquire >, Modify >, Settings >
- Hidden: Generate Element >, Generate Part >, Generate Face >, Edit >, Change to Hidden >, Hidden Mode >, Show >, Settings..., Options >
- Rev Check: Load Files..., Compare >, View >, Reset Show, Show Difference, Continue >, Color Settings...
- Construct: icon column of construction lines (horizontal, vertical, two points, parallel, horizontal+..., crosses, angle, tangent) and circles (8)
- Fixed buttons: Delete, Cancel, End, Confirm, Undo, Redo; All, Fit, New

## Checklist, explorer 1
`[x]` tried (details below), `[~]` partly, (help) = from the help only.
- [x] screen: side menu clicks vs typed commands
- [x] points, catch, rulers/grid  - [~] construction geometry (typed C_LINE/C_CIRCLE; Construct icon column not clicked)
- [x] line, circle, arc, ellipse, spline, fillet, chamfer  - [~] offset (closed contour only)  - [~] hatch (AUTO, angle, distance)
- [x] colours, line types
- [~] selection (pick, box, all, kind, subtract)
- [~] move, copy, rotate, mirror, scale, stretch, trim, split, merge, delete, undo/redo (all typed, x; Similar, Transform, Isometric, Contour, Clean open)
- [x] zoom and windows (typed)  - [x] measuring

# Explorer 1 results

Shots are in `~/work/cocreate-drafting/shots/`. Coordinates in mm; view set with `WINDOW TWO_PTS -10,-10 390,262` then `END` (pixel -> mm there: X=(px-36)/2.94, Y=(863-py)/2.94; the status bar's X Y follow the mouse in mm).
Typed lines take options and points in one go (`CIRCLE CENTER 30,90 50,90`); the command stays active (prompt such as `Indicate first point of line or enter option`) until `END` or another command; idle prompt `Enter command`. `DELETE ALL CONFIRM` then `END` empties the drawing.

## Lines (g1, g2) [x]
`LINE TWO_PTS 0,0 40,30`; `LINE HORIZONTAL 60,0 100,20` (second point gives only the length in X: line at y=0); `LINE VERTICAL 120,0 130,40`; `LINE POLYGON p1 p2 p3 p4` (chain of independent lines); `LINE RECTANGLE c1 c2` (four independent lines); `LINE PT_ANG_DIST 270,0 30 50` (30 deg, 50 long); `LINE PARALLEL 10 <pick elem> <pick side>` (parallel at 10 mm); `LINE PERPENDICULAR <pick elem> 15,45`; `LINE TAN2 30,110 90,110` (picks near the tangent points of two circles); `LINE TAN_PT 150,70 250,60` (pick on circle, then end point). `LINE POLAR` is not an option.

## Circles (g2) [x]
`CIRCLE CENTER c p` (p = point on circle) or `CIRCLE CENTER c 20` (radius); `CIRCLE DIAMETER p1 p2`; `CIRCLE THREE_PTS p1 p2 p3`; `CIRCLE PARALLEL <point on circle> 5` (concentric, positive = outside: r20 -> r25). From help, open: TAN2_PT (two elements + radius or position), ASSIST.

## Arcs (g2) [x]
All arcs run counter-clockwise from begin to end. `ARC THREE_PTS end1 end2 arcpoint`; `ARC DIAMETER beg end` (half circle: 60,140 to 100,140 bulges down); `ARC CEN_BEG_END c beg end`; `ARC CEN_RAD_ANG c radius beg-angle end-angle`; `ARC SMOOTH <end of element> newend` (tangent continuation). From help, open: PER_RAD_ANG, PARALLEL.

## Fillet, chamfer (g3) [x]
`FILLET 10 60,40` (pick the corner vertex) or `FILLET 8 110,40 140,20` (pick the two lines). Lines are trimmed to the arc. `CHAMFER VERTEX 8 220,40` (8 along both); `CHAMFER DIST_ANG 10 30 <line1> <line2>` (10 along line1 from the corner, 30 deg to line1); `CHAMFER DIST_DIST 15 5 <line1> <line2>`. Chamfers are plain lines (help). Open: CHAMFER TWO_PTS, FILLET LITERAL.

## Ellipse, spline, points (g3, g5) [x]
`Ell_car 40,90 0 30 15` (centre, major-axis angle, major radius, minor radius); it is a macro and draws splines (help). Help: Ell_vvp, Ell_cpp, Ell_ffp, Ell_faem.
`SPLINE NATURAL p1 p2 p3 p4 END` (curve through the points); `SPLINE CYCLIC p1..p4 END` (closed, smooth). Each spline ends with `END` inside the command. Help: TANGENTIAL a1 a2, PERIODIC, DAMP, UNDO.
`POINT p1 p2 ...`, shown as small triangles (the symbol of line type solid); `POINT MIX 270,90 290,90 0.5` gives the midpoint.
`Par_cf 250,100 250,120` (parabola from "center" and focus) and `Hyp_cfp 340,100 355,100 370,130` (centre, focus, end) work; both also leave point elements at the centre and focus. The parabola runs far beyond the focus points. Help: Par_fdp, Hyp_ctf.

## Hatch (g3) [x] basic
`HATCH AUTO 10,170` (point in the face) hatched a 60x40 rectangle and left the inner circle (r10) empty; 45 deg lines. Angle and distance: see the hatch section below.

## Construction geometry (g4) [x]
`C_LINE HORIZONTAL 0,200`, `C_LINE VERTICAL 30,0`, `C_LINE TWO_PTS p1 p2`, `C_CIRCLE CENTER c p`: drawn dotted red, lines run over the whole screen. Side menu Construct = icon column for the same. `CENTERLINE <pick circle>` adds a yellow dash-dot cross that belongs to the circle (help).

## Colours and line types (g4-g6) [x]
Type the name to set the current one: `WHITE RED YELLOW GREEN CYAN BLUE MAGENTA BLACK`, `COLOR RED`; `SOLID DASHED LONG_DASHED DOT_CENTER DASH_CENTER PHANTOM CENTER_DASH_DASH DOTTED`, `LINETYPE DASHED`. Or the two boxes in the bottom row: colour popup (black, white, red, yellow, green, cyan, magenta, blue, `?`), line-type popup with symbols triangle solid, square dashed, circle long dashed, x dot-center, star dash-center, diamond phantom, small circle center-dash-dash, + dotted, `?`.

## Test drawings and format [x]
23 drawings (compressed and plain MI, some DXF/DWG/IGES) in `../testdata` with README; all loaded again after a restart. Format in `format.md`, reader `tools/mi_elements.py`.
`LOAD "C:\work\line1c.mi"` then `END` adds the file to the drawing (empty it first). `STORE MI ALL "file"` plain, `STORE ALL "file"` compressed, `STORE DXF ALL`, `STORE DWG ALL`, `STORE IGES ALL` (file names typed in quotes).

## Screen and side menus (g1, fly.png, u1-u2) [x]
- A side-menu entry just issues the typed command: Geometry > Line > 2 Pts gave the prompt `Indicate begin point of line`, two clicks drew a line. The command stays on until End or another command.
- Flyouts have a corner mark at the top: they can be torn off as small windows (`Hatch~1` with an X; happened by itself once after a click on the corner).
- Next to the cursor X Y in the status bar a word tells what the last pick caught (`Pick`, `Vertex` seen). Hovering a button shows its command as tooltip (`M_UNDO`, `WINDOW FIT`, `DELETE`).
- Second-level flyouts: Line: 2 Pts, Horizontal, Vertical, Parallel, Perpendicular, Angle & Length, Tangential Arc & Point, Tangential Arc & Arc, Rectangle, Polygon, Poly Element >. Circle: Center & Point or Radius, 3 Points, Tangential, Concentric, Diameter. Arc: 3 Points, Center & Radius & Angle, Center & Radius & Ends, Concentric, Point & Radius & Angles, Diameter, Smooth. Chamfer: [ ] Keep Corner, Vertex, 2 Points, Dist. Dist., Dist. Ang.. Ellipse: Axis Ends & Peripheral Point, Center & Angle & Radius, Center & 2 Peripheral Points, 2 Focal Points & Circumference Point, Focal Point & Angle & Ex_value & Radius. Geometry > Change: Create, [ ] Closed, Order, Modify Point >, Modify Tangent, [x] Trimming, Convert >, Subdivide... (cut off). Move: 2 Points, Horizontal, Vertical, Multiple. Rotate: 2 Points, Center. Stretch: Free, Horizontal, Vertical. Select: All, Box, Poly, Global, Subtree, PreSelected (grey), Advanced....
  Not captured: Fillet, CenterLine, SymLine, Hyperbola, Parabola, the two Spline, Mirror, Scale, Trim/Expand, Clean.

## Points, catch, rulers, grid (meas2.png, v8-v10, d7) [x]
- Points: typed `x,y` (absolute mm), or a click. A measured value can be used as input.
- Default catch `ALL` (help: vertex, then intersection, grid, element). Click 4 px off a line end (10.123,10.456) gave exactly `10.123,10.456`; after `CATCH OFF` the same click gave `11.41...,11.64...`; `CATCH VERTEX` as ALL; `CATCH CENTER` then `MEASURE_COORDINATE`, click on a circle: `150,60` (its centre). Catch words are typed; `CATCH CENTER` typed after `MEASURE_COORDINATE` gave nothing (also ELEM, once). Help: a catch mode lasts for one pick unless `CATCH PERMANENT ...`; modes VERTEX, ELEM, INTERSECTION, CENTER, OFF, GRID, RANGE n. ELEM and INTERSECTION: open.
- `GRID_FACTOR 10` sets the spacing; `RULER ON`: green axes with ticks; `DOT_GRID ON`: dots; `CATCH GRID`, click at (51.7,40.5): `50,40`. `RULER OFF`, `DOT_GRID OFF`.
- Setup > Grid > Settings...: dialog `Grid Settings`: Grid None/Dot/Line; Ruler None/Ruler/Origin; Spacing 10; Angle Axis X 0, Y 90 (grey), [x] Keep fixed; Origin X 0, Y 0.

## Selection (e1, u6-u9, d10) [x] mostly
- A command that needs elements takes picks one after the other: a point on an element, `BOX p1 p2` (typed, or BOX and two clicks), `ALL`, or a kind (`CIRCLES ALL`; help: POINTS LINES ARCS FILLETS CIRCLES TEXTS SPLINES BSPLINES C_LINES C_CIRCLES PARTS HATCHING DIMENSIONS GEO C_GEO ..., GLOBAL, SUBTREE, INFOS "text").
- `DELETE SELECT CIRCLES ALL SUBTRACT 170,20 CONFIRM`: deleted the other circle, kept the picked one. Help: AND OR EXOR NOT ADD SUBTRACT CONTOURS, UNDO.
- Select > Advanced...: dialog `Select` with buttons Select, Confirm, Add, Subtract, And, Or, Exor, Not, Vertex, Contours, All, Box, Poly, Global, Subtree, PreSelected, filters (Color, Line Type, Line Size, Pen Size, Font), element kinds, PRPs, Text, Hatch, CLine, CCircle, Info, URL, Layer, and Back, Load, Store, Execute, OK, Close. (Opened only; read at small size.)

## Modify (e1, meas.png) [x]
All checked by eye and by measuring:
- `MODIFY COPY 3 MOVE TWO_PTS 0,0 40,0 BOX -5,-5 35,25`: original plus 3 copies, 40 apart.
- `MODIFY COPY ROTATE CENTER 0,50 60 <pick>` (angle in degrees, counter-clockwise); `MODIFY COPY MIRROR VERTICAL 50,0 <pick>` (mirror line x=50); `MODIFY COPY SCALE CENTER 120,70 2 <pick>` (r10 gave a second circle, measured radius 20). Without COPY the element itself moves. Order: transformation first, then the elements. `END` leaves.
- `TRIM_ONE 200,90 220,60`: first pick = line to cut (the picked side stays), second = the edge. `TRIM_TWO 260,60 300,80`: both lines extended to their corner (300,60).
- `SPLIT 330,60 350,60` (element, split point), then `DELETE 370,60` removed one half. `MERGE 10,110 50,110 30,110` (two collinear lines and the joint): one line, measured length 60.
- `STRETCH 130,140 MOVE TWO_PTS 130,140 150,160` moved a corner (both lines follow). `STRETCH 215,105 225,145 MOVE TWO_PTS 220,110 240,110` (two box corners) moved the whole right side of a rectangle.
- `CHANGE_COLOR RED <pick>`, `CHANGE_LINETYPE DASHED <pick>`.
- Open: Keep and Repeat tick boxes, Similar, Transform, Isometric, Contour, Clean >, MODIFY TWO_PTS forms, Overdraw.

## Delete, undo, redo (u6-u9, v1-v4) [x]
- `DELETE <picks>`, `DELETE ALL CONFIRM`; side-menu Delete: prompt `Identify elements to delete`.
- Undo = toolbar arrows, side-menu Undo/Redo, or `M_UNDO` / `M_REDO` (undid and redid a new circle). Help: not every command is supported, and an unsupported one clears the undo stack.
- Typed `REDO`: error box `*** The macro Redo is not defined`. Typed `UNDO` at the idle prompt did nothing visible: UNDO is a step-back word inside some commands (help: DELETE, HATCH, SPLINE, EQUIDISTANCE, selection...).

## Zoom and windows (v5-v7) [x]
Side menu Fit (= `WINDOW FIT`); `WINDOW 0,0 50,40` then `END` (two corners); `WINDOW LAST_WINDOWS` (previous view; help also STORE_WINDOWS, RECALL_WINDOWS, DYNAMIC); `WINDOW TWO_PTS p1 p2`. View menu: Redraw, Fit, New, Last, Zoom, Pan, Center, Store, Recall (menu items not tried: clicking them from a script failed once). Side All / New: open. The `n%` under `Top` changes with the view.

## Measuring (meas.png) [x]
The result appears in the command line, not at the prompt.
`MEASURE_LENGTH 10,110` -> `60`; `MEASURE_DISTANCE 0,0 30,20` -> `36.0555127546399`; `MEASURE_ANGLE 20,0 0,10` -> `90`; `MEASURE_COORDINATE 130,70` -> `130,70`; `MEASURE_RADIUS 140,70` -> `20`; `MEASURE_AREA 70,40` (on a circle r20; only curved elements) -> `1256.637...`. Tools > Area Properties...: prompt `Enter DENSITY of first face or identify face` (not finished). Open: horizontal/vertical distance.

## Hatch, offset, symmetry line, splines, tangent circle (w.png, q.png) [x]
- `HATCH_ANGLE 135`, `HATCH_DIST 10` set values for new hatches (defaults evidently 45 and 5). Help: `CHANGE_HATCH_ANGLE n <pick>`, CHANGE_HATCH_DIST/COLOR/LINETYPE/PATTERN/REF_PT, HATCH MANUAL / EQUIDISTANT. Side Hatch: Enter >, Match Point, Change >, Settings..., Delete (Settings dialog: not opened, open).
- Offset (`EQUIDISTANCE`, menu Equidist): prompts `Enter distance` / `Identify start point of contour` / `Identify element` / `Identify element or click UNDO or click END` / `Indicate which side of last element contour is to be drawn` / `Enter new distance or identify start point of contour`. For a rectangle: `5`, corner `10,10`, then the four sides; after the fourth it asks for the side by itself (an extra END spoils it). The side is judged against the LAST element taken as an endless line: `40,0`, right of the left side, gave the inner contour. Open contour (two lines, typed with END) drew nothing: retry.
- `SYMLINE <line1> <line2>`: yellow phantom line halfway, linked to both.
- `BSPLINE p1..p4 END`: control spline (stored order 4).
- `CIRCLE TAN2_PT <pick line> <pick line> 20`: circle r20 touching both; lines and circle come out split at the tangent points (Setup > Splitting is ticked; effect of switching it off not tried).

## Dialogs seen
Setup > Edit Environment > Geometry...? (first entry under it opened `Geometry Settings`): Line Type, Color White, Size 0 / Width, Pens...; Spline [x] Feedback [ ] Conversion; Vertex Color: Vertex Green, Center Cyan, Multiple Yellow, Multiple Center Magenta. `Grid Settings`, `Select` (above). `Dimension Settings` (explorer 2's): tabs Line, Text, Text Ext, Units, Filter, Style, Options, System.

## Finishing pass
Screenshots and step scripts: `f/` in the work folder. Each [x] was done in the program.
- [x] Mouse route: Geometry > Line > Rectangle, Circle > Center & Point, Hatch > Enter > Automatic, Modify > Move > 2 Points with Keep ticked (elements first, then from, to; no End before the from point). Prompts are in the guide.
- [x] Submenus: every side-menu group and menu-bar submenu captured by hovering (sheets U, V2, W2 in f/). Geometry > Change is Line Type/Color/Pen Width/Line Width: the spline editing entries noted above belong to Interpolation Spline and Control Spline.
- [x] BSPLINE is an interpolation spline (curve goes through the points; tooltip Wui_create_i_spline for Interpolation Spline > Create), not a control spline as noted above. BSPL_MOVE_C_PNT picks spline, control point, new place.
- [x] Hatch: AUTO by clicks; `Hatch Settings` dialog; CHANGE_HATCH_ANGLE 135; HATCH MANUAL closed by clicking the start point again, then END.
- [x] Offset of an open L contour: side prompt comes by itself after the second element.
- [x] MODIFY SIMILAR, AFFINE, CONTOUR; CLEAN_DRAWING CLEAN_DUPLICATE_GEOMETRY GLOBAL 0.01 CONFIRM. [ ] ISOMETRIC: not completed.
- [x] CS_REF_PT; CHANGE_DIM_TEXTS DIM_ALL ABSOLUTE 7; REFLINE; SYMBOL_PART; UNSHARE_PART with a point on the copy (+ CONFIRM) works, by name it did not.
- [x] CATCH CENTER inside a typed DIM_LINE line: ignored (measured between the picked points).
- [x] Side button All is the selection word, New asks for two corners of a new window.
- [x] Help > About (CoCreate, 1985-2001); Help > Contents: segmentation violation (browser disabled here). File > Print...: dialog; OK with ME10_HPGL_GENERIC: segmentation violation.
- [x] Exports loaded back (testdata/reload-*.png). First spl1.dxf/dwg held no curve; re-exported, both load.
- [x] New text came out red (colour 1) with the colour box on white, in two fresh sessions; explorer 2's text is white.
- [x] Worked example (guide section 21) run exactly as written after two corrections (sheet reference point is its centre; store MI last), restart, LOAD: all there. testdata/plate.*.
- [x] Macro script of guide section 20 run: both macros work.
