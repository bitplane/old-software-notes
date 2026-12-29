# RiscCAD Professional 8f demo: what was explored

## For the writer
(Updated after the guide was written: what is tried, only documented or open is listed in `review.md`, which replaces the
open marks below. Reference point = Ctrl+Select. Guide: `../guide.md`.)
**Maker** (from the program's README and Messages): David K Buck, (c) 1990-2005. System: Acorn RISC OS. README: "You cannot save anything. You cannot print anything. You cannot plot anything. !NetPlot, !RiscDXF, !RiscDRAW, !Plotters ans !Settings are not supplied." (sic)

**Traps (seen):**
- **Moving: the reference point is paper 0,0**, so a dragged object jumps off the paper; no Undo anywhere.
- **Crashes:** Line "Angle bisect" second pick = "Unknown or missing variable. (Error code 18880)"; Arc "Divide" picking the arc = "Not in a function. (Error code 17850)". Restart needed for the first (Continue does not clear it).
- **Absolute XY snap stays on** and overrides every later click, object picks too: click Grid again.
- Selecting a tool in the Tools window (Line, Circle, ...) repeats the last construction of that group, not the plain one.
- Fillet/chamfer with Trim lines: pick near the corner, or the long parts are thrown away.
- Tool settings (radius, distance, sides) are behind **Menu on the toolbox icon**; defaults are tiny (radius 1mm, parallel circle 0mm = through the clicked point). Escape does not close these boxes.
- **Closing a changed drawing asks nothing**: the window just goes (seen once).
- Library needs RISC OS to have 'seen' !Library (open the folder holding it).
- DXF and Draw files can't be opened in the demo (converters not supplied). Nothing can be saved, printed or plotted.
- Adjust, not Select, on a tool icon opens its toolbox. The small button on a toolbox title bar flips it upright, it does not close it.
- "Utilities > Save defaults" does write to disc (the one thing that does).

Marks: [x] tried to completion, [ ] open. (H) = from the program's strings or documents, not tried. Pictures are in.

## Start and windows
- [x] Icon bar icon: Select = blank drawing `Untitled1 at 100%` (`blank.png`). The icon's help (H): "Click Select to open a blank or default drawing / Click Menu to open the Program menu / Click Adjust to open the CAD Store browser".
- [ ] Menu / Adjust on the icon. (H) Program menu: About RiscCAD, Preferences..., Load from CADStore..., Load template..., Password maintenance..., Quit.
- [x] Windows at start: Tools, Snap, help bar (prompt, snap name, toolbar, layer name). Title gets a `•` once the drawing is changed.
- [x] Open an example: double-click in a Filer window. `COLUMBIA` (space shuttle, coloured lines on black paper) opened with no message (`open-columbia.png`). 15 examples in `Drawings` incl. `Trek` (from trek.zip).
- [x] `Trek` opened at 44%, no message (title `Trek at 44%`). `COLUMBIA` showed `at 50%` once the drawing had the focus.
- [x] Close (icon at top left of the drawing window, c:86,30) on a changed drawing: closed at once, no question.
- [ ] Other examples; whether a newer-version file gives the warning (H) "This file was created on a previous version of RiscCAD and will now be converted. If saved, it will be incompatible with previous versions."

## Main menu (Menu button over the drawing): Drawing, Style, Select, Transform, Windows, Utilities  (`menus.png`, `menu-selected.png`)
### Drawing
- [x] Drawing info... ^F1: box "About this drawing": Filename Untitled1, Modified Yes, Size 1812 bytes, Scale 1:1, Units mm, Paper size A3 (420mm x 297mm), Selection 0 groups 0 objects, Size 0 bytes, Created (time and date), Editing 0hrs 2mins. Button Close; Escape closes. (`dlg1.png`)
- [x] Save drawing... F3 (key and menu): window titled "??": "This demo version / of RiscCAD / is unable to save" (`refusal-save.png`)
- [x] Save to CADStore...: same box. [x] Save symbol... shift-F3 (menu): same box; the key itself showed nothing with objects selected (once). [x] Save template... ^F3 (menu): same box. (`p.png`)
- [x] Drawing setup... shift-F10: "Drawing setup": Paper size A0..A5, User; Width 420mm, Height 297mm; Landscape/Portrait; Colour; Units mm (set), cm, M, in, ft, yd, user [1000]; Scale 1 : 1; Origin X 0mm, Origin Y 0mm; Cancel, Set. Greyed while the drawing is empty. [ ] changing any of it.
- [ ] Protection...: greyed in every state seen. (H) "Drawing protection", "Protect drawing", "Unprotect drawing", "Apply", password 4 to 12 characters.
- [x] Print... (menu): window "print": "This demo version of RiscCAD is unable to print". [x] Plot... (menu): the same words, also titled "print". Both greyed while the drawing is empty.
### Style (all (H) except the list)
- [ ] Text size (shift-F5), Text angle (shift-F6), Text alignment (Left F5, Centre F6, Right F7), Italic ^I, Underline shift-^U, Boxed ^B, Symbol size (shift-F5), Symbol angle (shift-F6), Dimension style ^D (H: Dim text size, Dim arrow size, No places, 1/2/3 places).
### Select (greyed while the drawing is empty)
- [x] Select all ^A: every object gets black handles; circle, arc, text, dimension turn red; lines and rectangle stayed black (`selected.png`). Menu then shows a tick by "Select".
- [ ] Window ^W, Clear ^Z, Cut ^X, Copy ^C, Paste ^V, Delete ^K, Move by, Group ^G, Ungroup ^U, Pull onto grid, Move to layer, Area fill... ^F
- [x] Delete ^K after Select all (on `COLUMBIA`, Select tool chosen): box "About to delete ALL selected objects. This operation cannot be undone. Are you sure ?" Cancel / Delete (`delete-warning.png`); Delete emptied the drawing. On COLUMBIA no handles or colour change were visible after ^A. ^A ^K with another tool or no click in the drawing first did nothing.
  (H) "Are you sure you want to delete this object ?"
### Transform (greyed with no selection)
- [ ] Mirror (X axis, Y axis, XY axis, Use reference point), Rotate, X scale, Y scale, Magnify, Polar array, Rectangular array, Step and repeat. (H) Polar array: Number of copies, Angle between, Pick circle after OK, Keep upright, Full circle, Use original. Rectangular: Rows, Columns, Column offset (X), Row offset (Y), Pick offset after OK, Place box after OK, Centre objects, Use original. Step and repeat: X offset, Y offset, Number of copies, Pick offset after OK, Pick line after OK, Use original.
### Windows
- [x] List with ticks at start: Help, Main tools, Object snap; unticked Point, Line, Circle, Arc, Text, Dimension, Enquire, Construction, Coordinates. [ ] Coordinates window.
### Utilities
- [ ] Scale view... F11 (H: Scale to window, Previous, Scale). [ ] Grid... shift-^G (H: Show, Dotted, Spacing, Divisions). [ ] Cursor style F4 (H: Crosshair, Cross, Box, Pointer, Layer colour, User colour, Search box). [ ] Stretch groups (ticked).
- [x] Save defaults: no message; writes `!RiscCAD.Setup.Prefs` (type ffd, 628 bytes). Copy in `../testdata/`.

## Snap window (keys are printed on the buttons; names (H))
- [x] Grid (G), set at start. [ ] None, Point (P), End (E), Centre (C), Quad (Q), Mid line (M), Distance on line (D), Distance round arc (A), Intersection (I), Absolute XY (X), Relative XY, Polar XY (LØ). The order in the window is by rows: none, G; P, E; C, Q; M, D; A, I; x,y (X), relative x,y; polar.

## Toolboxes (Adjust on the Tools icon; `toolboxes.png`, `line.png`)
Prompts are what the help bar says after clicking the icon (`bars1.png`, `bars2.png`), left to right. A prompt is not a test.
### Line (12)
- [x] 1 Line (At cursor): two clicks; chains. - [ ] 2 Line (Axis) - [ ] 3 Perpendicular: "Pick original line" - [ ] 4 Tangent: "Pick start point" - [ ] 5 Tangent to 2 circles - [ ] 6 Normal to circle/arc - [ ] 7 Divide - [ ] 8 Parallel - [ ] 9 Angle bisect
- [x] 10 Rectangle: "Pick first corner of rectangle", "Pick second corner of rectangle": two opposite corners, axis-parallel (tried 150,140-250,140 gave a flat one, then 250,200-350,260 a 20 x 12 mm box). - [ ] 11 Polygon: "Pick centre of polygon" (H: Radius, Sides) - [ ] 12 Chamfer
### Circle (9)
- [x] 1 At cursor: centre, then a point on the circumference. - [ ] 2 2 points, 3 3 points, 4 Fixed radius, 5 Fixed diameter, 6 Divide, 7 Parallel, 8 By example ("Pick original circle to copy"), 9 Centre mark
### Arc (9)
- [x] 1 At cursor: centre, start, end; drawn anticlockwise from start to end (quarter arc). - [ ] 2 Start, end, centre; 3 Start, centre, end; 4 Fixed angle; 5 Fixed radius; 6 Fixed angle, radius; 7 Divide; 8 Parallel; 9 Fillet (line/line)
### Text (6)
- [x] 1 At cursor: "Type text then pick snap position". Small plotter-style lettering at default size. - [ ] 2 Scaled, 3 Fixed, 4 Increment (boxes 5 and 6 still said "Increment": they are probably setting buttons, a layer picker and a text box; open)
### Point (4)
- [ ] 1 At cursor, 2 Mid point, 3 Corner ("Pick X snap point"), 4 layer picker? (prompt unchanged)
### Dimension (23 + one "?" ruler button)
- [x] 1st tool used by the Tools icon click (the last chosen): pick first point, second point, then place the dimension line (preview follows); gave "20" for a 20 mm side (`dimension.png`). The one used was the linear external (by its look), the toolbox not being open.
- [ ] The kinds (H, from the POINT_DIMS document): Linear internal, Linear external, Linear external left, Linear external right, Horizontal internal, Horizontal external, Vertical internal, Vertical external, Diameter internal, Diameter external 1-3, Radius internal, Radius external 1-4, Pointer style 1-4, Dimension style. All prompts read "Dimension : Pick point for dimension".
### Enquire (3)
- [ ] Distance ("Pick start point"; a window "Enquiry mode: Distance" opens), Object ("Pick a point of required object"), Perimeter. (H) report fields: Start, End, Length, Angle, Object type, Layer, Size, Objects counted, Perimeter.
### Construction (4)
- [ ] Stretch ("Pick first corner of stretch box"), Break ("Pick line to break"), Trim ("Pick end of line to trim"), 4th (H: Join, "Pick required end of first line"; the click left the prompt at Trim, once)
### Edit (Tools icon with the eraser-like picture, 53,145)
- [ ] (H) menu "Edit object": Nearest ^E, Point, Line, Circle, Arc, Text, Symbol, Dimension; then per kind: Trim line (Length by/to/dynamic), Trim circle (Diameter by/to/dynamic, Centre dynamic), Trim arc (Radius, Centre, Start angle, End angle by/to/dynamic, Arc complement).

## Toolbar (help bar)
- [x] Save (disc), Print: not clicked; F3 and the menu gave the refusals. - [ ] Zoom, Grid, Cut, Copy, Paste, layer menu
- [x] Library button: window "Library" with folders Electrical, Logic, Mechanical, a preview pane, buttons Up, Root, Open, Delete, Close, Insert (`library.png`). Without !Library registered: "Error when reading directory. Locate !CADStore, !Library or !Templates and try again." [ ] inserting a symbol.
- [x] Layers: "Layers for 'Untitled1'": columns Layer name, Active, Visible, Colour; Layers arrow, Table, Cancel, Set, name box + Update name. Layers: Drawing_border_light, Drawing_border_heavy, Construction_1, Construction_2, Hidden_lines, Centre_lines, Hatch_boundary, Hatching, Dimensions and notes, Light_outlines (current), Heavy_outlines, Layer_11, Layer_12, ... (`dlg1.png`, `L.png`)
  Clicking the Visible box of Centre_lines cleared its Active tick too. Clicking the Visible box of the current layer did not clear it (once).
- [x] Line style: "Line style for 'Untitled1'": six patterns, layer name box with menu, Thickness 0.3mm with arrows and menu, Cancel, Set. (H) thickness menu: Thin, 0.2, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0mm. [ ] changing it.
- [x] Drawing setup: as in the Drawing menu.

## Opening and importing
- [x] RiscCAD drawing (type 020): opens. See `format.md`.
- [x] DXF (type dea) dragged to the icon bar icon: "To convert DXF files use the !RiscDXF utility supplied." with Continue (`refusal-dxf.png`). Utility not in the demo.
- [x] Draw file (type aff): "To convert DRAW files use the !RiscDRAW utility supplied." (`refusal-draw.png`). Not in the demo.
- [ ] Dragging files into an open drawing window (symbols, Quickboard files (H)).

## Numbers seen
At 100 % zoom in a 1024x768 screen, 100 screen dots = 20 mm. The grid spacing was not measured.

# Second explore agent (29 Dec 2026). Results below replace the open marks above.
Coordinates: A3 paper, origin bottom left, X right, Y up, mm. At 100 % 5 screen dots = 1 mm. All clicks are Select (left) unless said. Prompts are quoted from the help bar.

## Typed coordinates (tried)
- [x] MENU on the Snap button "x,y" opens box "Absolute XY" (X, Y, Cancel, OK; Down arrow moves to Y, Return = OK). OK only sets the snap to "Absolute XY"; **then click anywhere in the drawing** and the point is put at the typed values. Line 20,250-100,250 made this way. Coordinates window (Windows > Coordinates, title "XY") shows X, Y e.g. "40mm", "185.2mm".
- **Trap:** while the snap stays Absolute XY, every click, also a click to pick an object, uses the typed point. Click the Grid button again before picking. (The key G pressed after a toolbox click did not change the snap.)

## Line toolbox (tried; `line-a.png`)
Tools "Line" icon: Select repeats the **last** line construction (e.g. draws more polygons); click the first toolbox icon to get plain lines again.
- [x] At cursor: "Line (At cursor): Pick start of line", "... Pick end of line".
- [x] Axis: same prompts "Line (Axis): ..."; 20,240 then 60,232 gave a horizontal line 20-60 at Y 240.
- [x] Perpendicular: "Line (Perpendicular): Pick original line", "... Pick perpendicular position".
- [x] Tangent: "Line (Tangent): Pick start point", "... Pick approximate position on circle". Works.
- [x] Tangent 2 circles: "Line (Tangent): Pick approximate position on first circle" / "... second circle". Works (outer tangent for two picks on the same side).
- [x] Normal: "Line (Normal) : Pick original circle/arc", "... Pick normal position". MENU on the icon: box "Normal to circle" (length, default 1mm; tick "Fix at snap position"; Cancel, OK). With the 1mm default the line is a tiny tick.
- [x] Divide: "Line (Divide): Pick line to divide". MENU: box "Divide line", number (6). 6 puts 5 point objects along the line.
- [x] Parallel: "Line (Parallel): Pick original line", then (prompt unchanged) click the side. MENU: box "Parallel line", distance default 2mm; tried 2 and 10.
- [x] Angle bisect: "Line (Angle bisect): Pick first line", "... Pick second line". **BUG: the second pick gives an error box "Unknown or missing variable. (Error code 18880)" which Continue does not clear; restart needed. Twice out of twice.**
- [x] Rectangle (first agent).
- [x] Polygon: "Polygon : Pick centre of polygon", "... Pick edge point of polygon". MENU: box "Polygon" (three type icons, first set; tick Radius 0mm; Sides 6 with arrows; Cancel, OK). Default: centre 100,240, edge 120,240 gave a hexagon 40mm across flats, corners top and bottom. Other types and sides: not tried.
- [x] Chamfer: "Chamfer : Pick required end of first line", "... second line", "Chamfer : Pick chamfer position". MENU: box "Chamfer" (Line 1 5mm, Line 2 5mm, tick "Trim lines" off, Cancel, OK). With Trim lines and picks near the corner: normal 5x5 chamfer. Trap (seen once): picks near the free ends removed the long parts and left only the small corner triangle.
## Circle toolbox (tried; `circle.png`)
- [x] At cursor: "Circle (At cursor): Pick centre of circle", "... Pick a point on the circumference".
- [x] 2 points: "Circle (2 points): Pick start point on circumference", "... Pick circumference point opposite". 20,200 and 50,200 gave diameter 30.
- [x] 3 points: "Circle (3 points): Pick first/second/third circumference point". 60,200 80,220 100,200 gave centre 80,200 r20.
- [x] Fixed radius: MENU box "Circle radius" (default 1mm); "Circle (Fixed radius): Pick centre of circle".
- [x] Fixed diameter: MENU box "Circle diameter"; "Circle (Fixed diameter): Pick centre of circle".
- [x] Divide: MENU box "Divide circle" (Start 0°, Number 12); "Circle (Divide): Pick circle to divide"; 12 points appear on it.
- [x] Parallel: MENU box "Parallel circle" (0mm); "Circle (Parallel): Pick original circle", then click a place: with 0mm the new concentric circle goes through that place.
- [x] By example: "Circle (By example) : Pick original circle to copy", "... Pick centre of new circle" (same radius).
- [x] Centre mark: MENU box "Centre mark" (radio Centre / Circumference(set), Distance 5mm, tick "Use specified layer" + layer menu, Cancel, OK); "Circle (centre mark) : Pick original circle/arc".
- The small button on a toolbox title bar flips it upright; MENU/Adjust boxes close with their Cancel/OK (Escape did not close them).
## Arc toolbox (tried)
Arcs run anticlockwise from start to end.
- [x] At cursor (first agent). Start, end, centre: 20,220 60,220 40,210 gave the lower arc. Start, centre, end ("Arc (Start, centre, end): Pick circumference start point of arc"): 70,220 90,220 90,240 worked.
- [x] Fixed angle: MENU "Arc angle" (0°); "Arc (Fixed angle): Pick centre of arc", then start point. 90 gave a quarter arc.
- [x] Fixed radius: MENU "Arc radius" (1mm); picks centre, start angle, end angle.
- [x] Fixed angle, radius: MENU box "Arc" (Radius 1mm, Angle 0°); picks centre, start angle.
- [x] Divide: MENU "Divide arc" (Start 0°, Number 12). "Arc (Divide): Pick arc to divide". **BUG: picking the arc gives "Not in a function. (Error code 17850)"** (twice). Save nothing to lose, but restart.
- [x] Parallel: MENU "Parallel arc" (0mm); "Arc (Parallel): Pick original arc", then click a place: concentric arc through it.
- [x] Fillet (line/line): MENU box "Fillet" (three type icons, first set; Radius 5mm; ticks "Trim lines", "Full circle"; Cancel, OK). Picks: "Fillet (line/line): Pick required end of first line", second, position. With Trim lines: **click near the corner** (the end to be cut back). Clicking near the free ends threw away the long parts and left the corner stubs. Same for Chamfer. Line/circle and 2-circle types: not tried.
## Selecting and editing
- [x] Tools "Select" arrow: "Select : Select object (use adjust for multiple objects)". Click on an object: red with black handles (a rectangle is one object). Adjust for more: from the prompt, not tried.
- [x] Menu > Select with one line selected: Select all ^A, Window ^W, Clear ^Z, Cut ^X, Copy ^C, Paste ^V (grey until copied), Delete ^K, Move by >, Group ^G, Ungroup ^U (grey with one object), Pull onto grid, Move to layer >, Area fill... ^F. (The submenus open from the arrow; sheets `f*.png`.)
- [x] Move by drag: dragging from a selected object gives "Select (Move): Pick destination point of move" with a rubber line; then click. **TRAP: the reference point is the paper origin 0,0 unless set, so the object jumps by the destination's coordinates, usually off the paper** (line and circle each vanished; twice). There is no Undo. How to set the select reference point: **open** (strings: "Select ref pt", "Ensure you have set the select reference point first").
- [x] Move by box: title "Move by", X, Y, Cancel, OK. Opened only; tried with a selection that had already gone (open: use it).
- [ ] Copy ^C / Paste ^V: keys pressed with nothing selected only. Prompt for paste (strings) "Select (Paste): Pick paste position for objects".
- [x] Transform submenu (grey with no selection): Mirror, Rotate, X scale, Y scale, Magnify, Polar array, Rectangular array, Step and repeat, each with an arrow to a box. Rotate box: "Rotation (ACW)" 0°, tick "Use reference point" (set), Cancel, OK. Opened only; none applied (open).
- [ ] Construction tools Stretch, Break, Trim, Join and the Edit tool: not tried by either agent beyond prompts.
## Dimensions (tried: `dims.png`)
Adjust on the Tools dimension icon: box "Dims", 13 icons over 9 plus a "?" ruler. Prompt always "Dimension : Pick point for dimension". Default style: text 2.5, arrow 2, no decimals.
- [x] Linear external (2nd icon): 20,200 60,230, then place 30,230: aligned dimension "50".
- [x] Horizontal external (6th): 75,200 105,230, place 90,240: "30". 
- [x] Vertical (8th): 150,200 165,230, place 175,215: "30".
- [x] Diameter internal (9th): pick 135,190 then 150,190: arrows 120-150, "30" (first pick = centre, second = on circle; no circle needed).
- [ ] Radius, pointer and other variants: not tried.
- [x] "?" icon MENU: box "Dimension style": Leading, Trailing (text before/after), Text size 2.5, Arrow size 2; Style: four decimal-place icons (0 set, 1, 2, 3), three alignment icons (centre set), B (boxed); Calculation: tick "Manual" with a value box; Cancel, OK. Nothing changed.
## Text (partly; `text-enquire-fill.png`)
- [x] At cursor: "Text (At cursor): Type text then pick snap position"; typed "Test 123", clicked: small stroked lettering, size 2. (Tools "Aa".)
- [ ] Adjust on "Aa": box "Text", 6 icons (the first is At cursor, the last looks like "@"). Scaled/Fixed/Increment not tried. Ctrl-T (strings: text entry dialogue) showed nothing right after a toolbox click (once). Style menu boxes (text size, angle, alignment, italic, underline, boxed) not opened.
## Enquire (tried)
- [x] Adjust on "?": box "Enquire" (distance, object, perimeter). Distance: "Enquire (Distance): Pick start point"; window "Enquiry mode: Distance" shows "Start :39mm , 207mm", "End   :44mm , 231mm", "Length:24.515mm", "Angle :78.232°".
- [x] Object: "Enquire (Object): Pick a point of required object"; window title "Object type:Text", "X- 40mm Y- 230mm", "Size :2   Layer :Light_outlines"; empty place: "No object in range". Only tried on text.
- [ ] Perimeter.
## Hatching = Select > Area fill... ^F (tried)
- [x] Select a closed object (a rectangle) with the Select tool, Ctrl-F: window "Area fill": list Single line, Double rule, 3 of 5, 4 of 5, Solid fill (0.2mm), Mesh 1 x 1, Diagonal 60°, Diagonal 45°; layer field "Hatching"; Up, Add, Edit, Delete, Show patterns; preview; Scale, Try, Angle, Indent 0.2mm; ticks 1st Row, 1st Col (grey); Close, Hatch. "Single line" filled in Scale 5, Angle 45°; Hatch drew 45° lines in the rectangle (`area-fill.png`). The window stays until Close. Other patterns, Add/Edit not tried.
- [x] The Tools arrow toggles: clicking it while Select is on turns it off (help bar back to "... Select a drawing tool.").
## Library and symbols (tried; `library.png`)
- [x] Toolbar books button: "Library". Electrical, Logic, Mechanical; double-click opens a folder. Mechanical: MetricNuts, Sections, Symbols; MetricNuts: PlanView, SideView; PlanView: M10, M4panHD, M5, M6, M7, M8 with preview (red + = insertion point). Buttons Up, Root, Open, Delete, Close, Insert; path shown "Mechanical.MetricNuts".
- [x] Select a symbol, Insert: the window closes, prompt "Select (Paste): Pick paste position for objects", each click places a copy (stays in paste mode). Placed two M10.
## View
- [x] F11: window "Scale view": value box % with arrows, buttons 33 50 66 80 100 200 400 800, "Scale to window", "Previous (302%)". Opened only.
- [ ] Toolbar magnifier, Grid settings, cursor style, Coordinates options.
## Not reached (open)
Layer changes and Move to layer; changing line style/thickness and colours; Style menu boxes; Preferences, Program menu (icon bar), Load template; Group/Ungroup/Pull onto grid; Mirror, scale, arrays, Step and repeat (boxes); single-object Delete and Cut/Copy/Paste; Stretch, Break, Trim, Join, Edit-object tool; snaps None/Point/End/Centre/Quad/Mid/Distance/Intersection/Relative/Polar; opening more example drawings (COLUMBIA and Trek were opened by the first agent).
