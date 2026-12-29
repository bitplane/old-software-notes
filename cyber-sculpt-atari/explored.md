# Cyber Sculpt 1.0 (Atari ST): what has been explored

## For the writer

**Tried** (most useful first)
1. Load, Merge, Save 3D File, New; Object > Status.
2. All eight primitives with the offered values (counts in `../testdata/README.md`).
3. **Selecting: CONTROL + click or drag** in the 3D editor (vertex box, line, face, object).
4. 3D editor: Active, zoom, Coords, All / None, Drag, Hdrag, Vdrag, Rotate, Hskew, Vskew, Scale, Hscale, Vscale, Scale3, Mirror,
   Bend, Magnet, Center, Delete, Del-Fc, Flip, 2-Way, Color, Vertex (adds points), Exit.
5. **3D Path Editor and the Variable Twist graph: DOUBLE-click "Use Path" / "Variable Twist"** on the Extrude panel. A path was
   drawn, saved (ZIG.PTH) and used for an extrude.
6. Template editor: placing points, closing with the right button, Poly 5, All, Drag, Clear, Load, Save, OK.
7. Spin: full and 90 degree partial. Extrude: plain, linear twist, along a path. Sectional: making section A, Save.

**Exact clicks** (ST pixels, 640 x 400)
- 3D editor panel, x = 420 / 477 / 534 / 591 for the four columns. y: 47 Active Drag Hdrag Vdrag; 64 Vertex Rotate Hskew Vskew;
  81 Face Bend Mirror Center; 98 Scale Hscale Vscale Scale3; 115 Edge Const. Split 1-Line; 132 Attach Detach Glue Color;
  150 Delete Del-Fc Flip 2-Way; 166 Magnet; 183 depth-axis stepper; 216 All Vertex Line One; 233 None Face Object Many;
  267 Snap Grid Coords Global; 302 zoom (1 515, 2 533, 4 552, 8 571, 16 589); 319 Ft 408, Bk 446, Lf 484, Rt 522, Top 560, Bot 598;
  353 Exit 507.
- Open an object: File (87,8) > Load (118,43), Esc, name, Return; Tools (139,8) > 3D Editor (160,27); Active (420,47), first
  name (47,121), OK (279,328); All (420,216) or Control-drag a box; then the operation, then drag in the view.
- **Bend**: select, Bend (477,81), drag sideways in the view. **Magnet**: select, Magnet (420,166), then drag near the object (the
  pointer is a horseshoe magnet). **Center** (591,81), **Delete** (420,150), **Del-Fc** (477,150), **2-Way** (591,150): act at once on
  the click. **Flip** (534,150): a dialog. **Vskew** (591,64), **Scale3** (591,98): choose, then drag.
- **Path**: Tools > Extrude (160,75) > OK (448,353) > double-click Use Path (143,233). In the editor click points in the box; Save
  (501,174); Exit (501,365); then Do Extrude (179,329).
- **Variable Twist**: on the same panel double-click Variable Twist (143,201); click in the graph to add points; Exit (532,318).

**Traps**
- **Nothing tells you that selecting needs the Control key.** A plain click or right click selects nothing.
- **Nothing tells you that the path editor and the twist graph open with a double-click.** One click only switches the option.
- In the path editor and twist graph, **Return presses Exit** (the heavy button). Reset in the path editor asks nothing.
- The save/load file box keeps the last name in "Filename:". Press Esc first, or typing is ignored and Return saves over the old file.
- Loaded models have no active object: press Active and pick one before editing.
- In the 3D editor "Vertex" at the top is "add a vertex", not "move a vertex", and it is the mode the editor starts in. To move
  vertices: select them with Control, then Drag.
- Drag, Rotate, skews and scales act on the selection; with none, "No vertices selected!".
- Delete removes the selected vertices and their faces without asking; there is no undo button.
- A drawn box only selects (and replaces the old selection); very small boxes may select nothing.
- Making a primitive overwrites the Spin or Extrude template and settings (it asks first).
- Extrude and Spin refuse a name already in memory ("not unique").
- Clicking Spin's or Extrude's OK with an empty template: "Templates must have at least one point!".
- Scripting: the machine was busy, so clicks need a 0.4 s press (`m:X,Y w:.3 down w:.4 up`); a double-click needs presses of
  0.05 s and sometimes several tries; if clicks land elsewhere, move to 639,399 then 0,399 then 0,0 to bring the pointer back in step.

**Finish and write stage** (Claude Sonnet, 29 December; shots `fNN_*`, `w*`, `c*`, `d*` in `run/shots`). Tried since:
- Sectional: two sections by dragging "?" (positions 0 and 100), DOUBLE-click a letter opens "Section A Template" (`f38_dbl`); Create made
  SECTION, 12 v / 20 f (`f62_status`); .CS1 saved, restarted, loaded, outlines back (`f62_cs1`, `f62_A`).
- Template editor: Spline 5/10 with All redraws with 5/10 points, nothing without selection (`f07_spl`, `f09_all10`); CONTROL-click on an edge
  selects a line or, in Polygons, the polygon (inside does nothing); box in Points (`f12_box`); in Lines a box takes any line with an end
  inside (`c6_two`); Clone (in place), Mirror (mirrored copy), Align, Delete, Rotate, Magnet, Snap+Coords, Hide/Unhide, Export dialog
  (`f14`..`f30`). Keys: pointer becomes a key, a click on a point shows nothing (`f40_keyset`). Glue: always "Must select two non-
  intersecting line segments!" (four tries: single clicks replace the selection, boxes took more than two).
- 3D editor: Split (new vertex mid-line, `f66_split`), Edge / Const. (selected lines solid / dashed, `f70_edge`, `f70_const`), 1-Line and
  Glue (messages only, `f70_1line`, `f72_glue`), Attach and Detach (dialogs only, `f70_attach`, `f66_detach`), Face (three clicks, nothing
  visible), depth stepper (`c1_vertex`), Vertex, Hide/Unhide (`c2_hide`), 3D button (nothing visible).
- Menus: File (New, Merge, Save greyed when empty), Config Tablet dialog, Quit dialog (OK is default, returns to desktop), Load warning,
  Object > View, Kill ("Kill Objects:" picker), Status.
- ZIG.PTH and EXPATH.3D2 reopened after a restart (`f44_zig`, `f44_expath`).
- The guide's first model followed from a fresh start through restart and reload (`w1`..`w13`). The Spin panel starts at **10** segments
  (the 20 seen before was left over from a toroid); Extrude starts as EXTRUDED, 1 segment, 1000.

**Open**: Save Config; a digitizing tablet; completed Glue (both editors), 1-Line, Attach, Detach, Kill; the effect of Keys, Use Keys, Global,
3D, M/S, One/Many; Import; template Hskew/Vskew/Hdrag/Vdrag/Scales and Merge; path Linear, Delete, Fixed, Template Scale; twist graph
Delete, Reset, Linear; Sectional Reset, Use Path, "*", "-" "+"; Palette (greyed in mono); medium resolution.

The checkboxes further down are the earlier agents' list; where they differ, this summary is the newer.

**Trap for scripts:** these dialogs are modal; Escape does not close "Detach Selected Faces" or "Attach objects:" - click Cancel.

Sources: **tried** = done in the running program (Hatari, mono ST, EmuTOS), shots named `run/shots/NAME.png` in the work folder
(not published). **RSC** = wording and layout read from CSCULPT1.RSC / CSCULPT2.RSC, not tried. There is no manual and no help in the
program. **No manual was found online** (second agent, see "Outside sources"); the only text on the disk is the short README.DOC (saves .3D2 "CAD-3D 2.0 (THE CYBER STUDIO)" files, converters planned, a Wavefront one
"in November 1988", "Antic Software, (800) 234-7001"). Version screen: "Cyber Sculpt 3D Modeling Package", "VERSION 1.0",
"Copyright 1988 by Tom Hudson", "Produced for Exclusive Distribution by Antic Publishing".

## Outside sources (searched 29 December 2026; no manual, no review with instructions found)
- https://doudoroff.com/atari/cybersculpt.html (history, (c) 2002 Martin Doudoroff): companion to CAD-3D 2.0; Spin, Extrude,
  cross-sections, a vertex/face editor with move, rotate, scale, delete and "magnet"; templates may nest to make holes but lines may
  not cross; "keys" are numbers tagged on points to say which points of different templates correspond; cross-sections are joined,
  not interpolated; extrude and spin can follow a spline path with spline-controlled twist. https://doudoroff.com/atari/timeline.html:
  released 1988 at $89.95, version 1.1 in January 1989 (ours is 1.0).
- Antic's catalog, June 1988 insert, https://archive.org/stream/antic-magazine-catalog-1988-06/Antic_Vol_7-02_1988-06_Insert_The_Catalog_djvu.txt
  and 1990 catalog, https://archive.org/details/Antic_The_Catalog_1990_O4 (by Tom Hudson). Features claimed: skew, bend to any angle,
  twist along a user-defined axis, vertex pulling, "magnet" (stretch selected vertices based on distance from the magnet),
  cross-sectional modeling, spline path extrude and spin, variable magnification, manual data entry, digitizing tablets.

## Start-up
- [x] First question "Reserve stereo buffers?" [No] [Yes] (tried: No). Then a grey screen with the menu bar only (`main.png`).
- [ ] RSC: "Run in medium or high resolution.", "Can't find resource files!"

## Menus (from RSC; greyed state as seen)
- Desk
  - [x] About Cyber Sculpt (save test)
- File
  - [x] New: alert "WARNING: You are about to erase all objects in memory!" [Continue] [Cancel]
  - [x] Load 3D File: file selector "Load 3D file:", *.3D?. With nothing in memory it loads without a question (RSC has "Loading this file
        will overwrite all objects in memory!")
  - [x] Merge 3D File: added CUBE to the object in memory (2 objects, counts added up).
  - [x] Save 3D File: file selector "Save 3D objects as:". **The Filename field keeps the last name: press Esc before typing**, or the
        typing is ignored and the old file is overwritten without a question.
  - [ ] Use Mouse (ticked) / Use Tablet; Config Tablet (dialog seen); Save Config (open)
  - [x] Quit (RSC: "Are you sure you want to quit?" [OK] [Cancel])
- Tools
  - [x] 3D Editor (below)
  - [x] Spin (below)
  - [x] Extrude (below)
  - [x] Sectional (below, partly)
  - [x] Primitives
  - [ ] Palette (greyed in mono)
- Object (View and Kill greyed with no object)
  - [x] View
  - [x] Kill
  - [x] Status: box "Cyber Sculpt Status": Maximum vertices 15000, Maximum faces 30000 (4 MB ST, no stereo buffers), Objects/Vertices/
        Faces in use, then Object number, Vertex count, Face count, Object Name (editable), buttons [-] [+] [Kill] [OK].

## Primitives (Tools > Primitives: box "3D Primitives")
Buttons Spheres, Hemispheres, Tubes, Cones, Prisms, Cubes, Discs, Toroids, Cancel. Each opens a "... Parameters" box with Object Name
(prefilled), numbers, and [Create] [Setup] [Cancel]. Create asks "This will replace the spin template and settings!" (cube, prism:
"extrude template") [OK] [Cancel], so a primitive is made through the Spin or Extrude tool and leaves its template there.
[Setup] = load the template and settings without making the object (from the button and the warning; not tried).
Defaults and results (Status box) are in the table in `../testdata/README.md`.

## 3D Editor panel (RSC; positions 8x16 px cells, panel tree 20)
Operations
- [ ] Active, Drag, Hdrag, Vdrag
- [ ] Vertex, Rotate, Hskew, Vskew
- [ ] Face, Bend, Mirror, Center
- [ ] Scale, Hscale, Vscale, Scale3
- [ ] Edge, Const., Split, 1-Line
- [ ] Attach, Detach, Glue, Color
- [ ] Delete, Del-Fc, Flip, 2-Way
- [ ] Magnet (with a +99 stepper); Y-Axis (with a +9999 stepper)

Select
- [ ] All, Vertex, Line, One / None, Face, Object, Many

Options
- [ ] Snap, Grid, Coords, Global

3D View
- [ ] zoom + - 1 2 4 8 16 32
- [ ] Ft. Bk. Lf. Rt. Top Bot, 3D, M, S
- [ ] Hide, Unhide, Exit

Dialogs it uses (RSC)
- [ ] New Vertex Position: X-, Y-, Z-Coordinate, [Enter] [Done]
- [ ] Face Color (16 swatches), Object Rendering Color Palette (Set colors, Color sets, Wire color, Edge color, R G B)
- [ ] "Setting ?-Axis Position" [OK]
- [ ] "Make Faces Point:" [Toward Viewer] [Away From Viewer] [Opposite of Current Direction] [Cancel]
- [ ] "Detach Selected Faces", "Create Object:", [Detach] [Cancel]
- [ ] "Copy's Name:" [Copy] [Cancel]
- [ ] "Object Name Conflict!" Old Name / New Name [Ok] [Abandon]
- [ ] "Active object:" picker with "Create:" name field

### Tried in the 3D editor by the second agent (each on a fresh CUBE, zoom 4, Ft. view; 8 units = 1 pixel)
Selection used unless said: Control-drag box round the right-hand side (4 vertices, x = 500). "Drag" = a drag in the view from
(300,160), screen pixels. Coordinates in the saved files are exact (`../testdata/`).
- [x] Hdrag: drag +40,+40: only x changes, +320 (`HDRAG.png`, file HDRAG).
- [x] Vdrag: drag +40,+40: only z changes, -216 (not the full 320; reason not looked into) (`VDRAG.png`, file VDRAG).
- [x] Vscale: drag +40 right, 40 up: selected z from +-500 to +-600, about the selection's centre (file VSCALE).
- [x] Scale: drag 40 right: x and z of the selection scaled 1.4 about its centre (500 -> 700), y unchanged (file SCALE).
- [x] Hskew: drag 40 right: the selection's top went +400 in x, its bottom -400 (file HSKEW).
- [x] Mirror: pointer becomes a mirror sign; **one click at a place makes a mirrored COPY of the selected faces about the vertical
      line through the click**: clicked at x = 824, 4 new vertices at x = 1148 (12 in the object); the original stays (file MIRROR).
- [ ] Bend on this selection (one flat side), diagonal drag: "Can't bend that group in the current direction!" [Sorry] (worked on a
      whole object, below).

### Tried in the 3D editor
- [x] Tools > 3D Editor (`ed.png`): one view with a dot grid and centre lines, the panel on the right, title line "X Y  Active: name".
  Start state: Vertex operation, Vertex + Many selection, Grid, zoom 1, Ft. view, M. At zoom 1 a 1000-unit cube is tiny.
- [x] Zoom 4: a 1000 cube is 125 pixels wide, **one screen pixel = 8 units**; X right, Y up are positive in the front view.
- [x] Active: box "Active object:" lists the object names; click one, or type in "Create:" for a new one; [OK] [Cancel]. Needed after
      Load: the editor showed "Active: --------" until one was picked (`a1.png`).
- [x] Coords: the title line shows the pointer's position in object units ("00816 00808").
- [x] After restarting, all 17 saved files loaded and showed in the editor (`../testdata/pictures/`).
- [x] Vertex (operation): **each left click adds a loose vertex** (Status counted 8 -> 11 after three clicks); they show as dots.
      It does not move or select a vertex.
- [x] Select All: every vertex gets a small box, edges drawn solid (`all.png`).
- [x] Drag: hand pointer; dragging anywhere in the view moves the selection by the drag distance. With nothing selected a click says
      "No vertices selected!" [Sorry].
- [x] Rotate: round-arrow pointer; dragging turns the selection (`rot1.png`).
- [x] Hscale: left-right pointer; dragging sideways stretches the selection horizontally (`hs.png`).
- [x] Color: with faces selected (All), box "Face Color", 15 grey swatches in mono (16 in the RSC), "<" marks the current one, [OK] [Cancel].
- [x] Exit: back to the empty screen; the objects stay in memory.
- [x] **Selecting: hold CONTROL and click or drag in the view.** (Found by the second agent from the program's input routine, then
      tried.) Right button and Shift do nothing. The pointer must be in the drawing; works in any operation.
  - Select = Vertex: Control + drag a box (start top left, drag down and right) marks the vertices inside, in all depths, with small squares
    (`c2.png`). A new box replaces the old selection. Control-click without dragging on a vertex selected nothing (tried twice). Small
    20-pixel boxes round a cube's right-hand corners often marked nothing; a 45-pixel box always did: draw boxes generously.
  - Select = Line: Control-click selects the nearest edge, both ends marked, edge solid (`l1.png`).
  - Select = Face: Control-click inside a triangle fills it black (`f1.png`).
  - Select = Object: Control-click selects the whole object (`o1.png`).
  - None clears, All selects everything. One / Many: not compared.
  - Without Control, a click in Drag mode with nothing selected gives "No vertices selected!" [Sorry].
- [ ] 3D button: one click changed nothing.

### Tried in the 3D editor by the third agent (Top view, zoom 4: screen right = x, up = y; 8 units = 1 pixel)
Each on a freshly loaded object. COL = Prism with 4 sides, diameter 500, height 2000, 8 vertical segments (36 vertices, 68 faces).
- [x] Bend (All of COL, drag from 300,200 to 340,200; `col_top.png`, `bend1.png`): pointer shows arrows. The vertices with x = -250
      stayed; each of the nine rings turned about 20 degrees round its x = -250 corner, its width growing to 2.35 times at the
      y = -1000 end, 0.98 in the middle and passing through to -0.39 at y = +1000. Faces unchanged (file BEND).
- [x] Magnet (All of COL; stepper at 99): pointer is a horseshoe magnet. A click alone changes nothing. Drag from 300,140 to 340,140:
      all 36 vertices moved towards the magnet, those nearer to it further (x +178 to +460; y towards the magnet too) (`mag2.png`,
      file MAGNET).
- [x] Center (All of CUBEMOVE, one click, no dialog): the object's middle went to 0 (x and z both -320) (file CENTER).
- [x] Vskew (All of CUBE, drag 300,160 to 340,200): the x = +500 side moved -118 in y, the x = -500 side +118 (file VSKEW).
- [x] Scale3 (All of CUBE, drag 40 right): the cube grew in all directions (`sc3b.png`, file SCALE3).
- [x] Delete (Control-box round the right side, then Delete): no question; 8 -> 4 vertices, 12 -> 2 faces (file DELETE).
- [x] Del-Fc (same selection): only faces whose three corners are selected go: 12 -> 10, vertices stay (file DELFC). With a single
      corner (two vertices, one behind the other) selected it did nothing.
- [x] Flip (All): box "Make Faces Point:" [Toward Viewer] (default) [Away From Viewer] [Opposite of Current Direction] [Cancel].
      Toward Viewer reversed the two faces that pointed away from the view (file FLIP).
- [x] 2-Way (All): no dialog; 12 -> 24 faces, each with a second copy facing the other way (file 2WAY).

## Template editor (Extrude and Spin; panel tree 2)
Reopened after a restart by the second agent: BOXLINE ("Polys: 002 Pts: 007"), PENTA and PENTAMV ("Polys: 001 Pts: 005"),
loaded into the Spin template editor (`t_*.png`). Control-selecting was not tried here.
Operations
- [ ] Point, Drag, Hdrag, Vdrag
- [ ] Mirror, Rotate, Hskew, Vskew
- [ ] Keys, Scale, Hscale, Vscale
- [ ] Glue, Align, Clone, Delete
- [ ] Magnet (+99); Spline 3 4 5 6 7 8 9 10 N (99); Poly 3 4 5 6 7 8 9 10 N (99)

Select
- [ ] All, Points, Lines, One / None, Polygons, Many

Options
- [ ] Snap, Grid, Coords, Global

Template
- [ ] zoom + - 1 2 4 8 16 32
- [ ] Hide, Unhide, Import, Export
- [ ] Load, Merge, Save, Clear
- [ ] OK, Abort

### Tried in the template editor
- [x] Panel title "Spin Template" or "Extrude Template"; top line "X Y  Polys: 001  Pts: 020". The template left by the last primitive is there.
- [x] Scale: zoom 1 = 32 units per screen pixel.
- [x] Clear: "Clear template?" [Yes] [No].
- [x] Poly 5: one click on the "5" makes a pentagon filling the view (radius 4608) at once.
- [x] Point: long click places a point; **right button closes the polygon** (three clicks + right button = a triangle, "Polys: 001 Pts: 003").
- [x] All, then Drag: moves the whole template (pentagon moved by +1280, +1280).
- [x] Save: "Save template file:" *.TMP. Load: "Load template file:", loaded TRIANGLE (saved as ZIGZAG.TMP here) into Extrude.
- [ ] Spline 5 / "Spline" with All selected: nothing visible.
- [x] OK: opens the tool's control panel. "Template" on the panel goes back.

## Extrude control panel (tree 3)
- [x] Tried: starts with Cap Start and Cap End on, Twist Off, # of Segments 001, Extrude length 1000, name from the last primitive. Arrows
      step by 1; a click in the bar right of the number steps by 10 (Degrees). Do Extrude of a triangle: 6 vertices, 8 faces; with 4
      segments and Linear Twist 90 degrees Clockwise: 15 vertices, 26 faces (`twp.png`).
- [ ] Cap Start, Cap End; Linear Twist Control: Turns, Degrees, Clockwise / Counter-CW
- [ ] Twist Off, Linear Twist, Variable Twist (graph: Position/Turns/Degrees, Reset, Delete, Spline, Linear, Exit)
- [x] Use Path (see "3D Path Editor"); the name field takes Esc and new text. Do Extrude.
- [ ] # of Segments, Extrude length steppers beyond what is above

## Spin control panel (tree 5)
- [x] Tried: starts as Full Spin, Turns 01, Degrees 000, caps on, # of Segments 020. Full spin of a triangle: 60 vertices, 120 faces.
      Partial Spin with Turns 00, Degrees 090: 63 vertices, 122 faces (`p90.png`).
- [ ] Partial Spin Control: Turns, Degrees; Full Spin / Partial Spin; Cap Start, Cap End; Use Path
- [ ] # of Segments; Name; Do Spin, Cancel, Template

## Cross-Sectional Object Definition (Tools > Sectional; tree 6)
- [x] Tried: box with a strip, "?" at its left, "*" at its right, scroll bar with - and +. **Drag "?" onto the strip** to make section "A"
      with its position above it ("0"). "+" shrank the scroll bar's slider. Length 1000, Name SECTION. Save: "Save cross-section file:" *.CS1.
- [ ] slots A to T and *, position scroller with - and +
- [ ] Load, Save, Reset, Cap Start, Cap End, Use Path, Use Keys, Length, Name, Create, Cancel

## 3D Path Editor (tree 10): DOUBLE-click "Use Path" on the Extrude panel (Spin panel presumably the same, not tried)
(Found in the disassembly: the program looks for GEM's double-click bit; then tried. `r2.png` to `r5.png`.)
- [x] Box "3D Path Editor": a drawing square with centre lines; buttons [Top] [Left] [Front] / [Bottom] [Right] [Back]; [Linear]
      [Spline] [Delete]; [Load] [Save] [Reset]; [Fixed] [Contour] (Contour on at start); "X: 0000 Y: 0000" readout; a stepper (the
      third coordinate); "Template Scale %" 100 with a stepper; [Exit] (default).
- [x] Each click in the square adds a point; points are joined by lines, the last has an arrowhead and a box. Four clicks made a
      zigzag. The readout shows the current point ("X: 3618 Y: 2133").
- [x] Left view: the readout becomes "Y: 2133 Z: 0000" and the stepper shows that point's x (3618): the third coordinate is set
      with the stepper.
- [x] Spline on the four-point path: no visible change. Reset: clears the path, no question. Exit: back to the Extrude panel.
- [x] Save: file selector, saved ZIG.PTH (42 bytes).
- [x] Do Extrude with Use Path on (and Variable Twist on with a flat graph), 8 segments, name PATHEX: made the object with no
      further question (file EXPATH).
- [ ] Linear, Delete, Load, Fixed, Template Scale.

## Variable Twist graph: DOUBLE-click "Variable Twist" on the Extrude panel (`vg1.png`, `vg2.png`)
- [x] Box with "Position: 000  Turns: 00  Degrees: 000", a graph 0..100 along (positions 0 25 50 75 100), "CCW" above the zero
      line and "CW" below; [Reset] [Delete] [Spline] [Linear] [Exit].
- [x] It starts as a flat line with a point at each end. A click in the graph adds a point: at 250,180 the top read "Position: 036
      Turns: 00 Degrees:-315".
- [ ] Spline (clicked), Delete, Reset, Linear.

## Digitizing tablet (RSC only)
- [ ] "Digitizing Tablet Setup": Tablet Baud Rate 4800 / 9600, [Initialize Digitizing Area] ("Click in the upper-left corner of the active
      tablet area.", then lower-right), [OK]; "Tablet not set!"

## Messages (all from the RSC; the writer can quote them)
- "Can't copy from separate objects!" [Sorry]
- "Vertex not part of the active object!" [Sorry]
- "Lines on two separate objects!" [Sorry]
- "You must pick two line segments with one vertex in common!" [Sorry]
- "You have already used that vertex in this face!" [Sorry]
- "Already 80 objects in memory!" [Sorry]
- "No active object selected!" [Sorry]
- "Vertex workspace full!" [Sorry]
- "Face workspace full!" [Sorry]
- "Not enough workspace for that operation!" [Sorry]
- "Select two separate lines for that operation!" [Sorry]
- "No vertices selected!" [Sorry]
- "Can't bend that group in the current direction!" [Sorry]
- "Templates ? and ? have multiple occurrences of the same key!" [Sorry]
- "Templates ? and ? have unmatched polygons!" [Sorry]
- "Template ? has an ambiguous key setting.  Please re-edit." [Sorry]
- "The keys between templates ?  and ? are ambiguous.  Please re-edit." [Sorry]
- "WARNING:  You are about to erase the cross-sectional information!" [OK] [Cancel]
- "All cross-sections must have the same number of polygons!" [Sorry]
- "No cross-section defined!" [Sorry]
- "Delete this section?" [OK] [Cancel]
- "Object too large for available memory!" [Sorry]
- "Template ? is blank!  Please re-edit this template." [Sorry]
- "WARNING:  This object extends outside CAD-3D's universe!" [Save] [Cancel]
- "WARNING:  Loading this file will overwrite all objects in memory!" [OK] [Cancel]
- "That is not a valid 3D object file!" [Sorry]
- "Partial file read!" [OK]
- "Invalid file!" [Sorry]
- "File too large to merge!" [Sorry]
- "Can't create that file!" [Sorry]
- "Write error on file!" [Sorry]
- "Can't open that file!" [Sorry]
- "Clear template?" [Yes] [No]
- "Select one entire polygon!" [Sorry]
- "Operation would create too many template points!" [Sorry]
- "Can't copy from disconnected point groups!" [Sorry]
- "Can't spline disconnected point groups!" [Sorry]
- "Can't align disconnected point groups!" [Sorry]
- "Can't align whole polygon!" [Sorry]
- "Must have at least two points!" [Sorry]
- "Must select two non- intersecting line segments!" [Sorry]
- "Bad numeric value!  Try again." [Sorry]
- "This will replace the extrude template and settings!" [OK] [Cancel]
- "This will replace the spin template and settings!" [OK] [Cancel]
- "Parameters out of allowable range!" [Sorry]
- "Please enter a number of segments divisible by ?!" [OK]
- "Invalid corner selection!" [Sorry]
- "Tablet not set!" [OK]
- "This spin requires at least two segments!" [Sorry]
- "This spin requires at least three segments!" [Sorry]
- "WARNING: Multiple turns with no path will result in an object which self-intersects!" [Continue] [Cancel]
- "Importing will destroy the current template!" [OK] [Cancel]
- "Exporting will destroy the target template!" [OK] [Cancel]
- "Import template from which?" [Extrude] [Spin] [Cancel]
- "Export template to which?" [Extrude] [Spin] [Cancel]
- "The name you have chosen for this object is not unique. Please re-enter." [Sorry]
- "WARNING: A fixed template alignment with the current path will result in an odd object!" [Continue] [Cancel]
- "WARNING: Some polygons are hidden and will not be used!" [Continue] [Unhide] [Re-edit]
- "No path defined!" [Sorry]
- "WARNING: Aborting will abandon the changes made to this template!" [OK] [Cancel]
- "Run-time error # SS2" [Sorry]
- "Templates must have at least one point!" [Sorry]
- "Can't have self-intersecting templates!" [Sorry]
- "Object too large for memory! Vertices: 000000 Faces: 000000 V-max:     00000 F-max:  00000" [Sorry]
- "You must provide a name for this object!" [OK]
- "Run-time error # SS1" [Sorry]
- "Run-time error # ST1" [Sorry]
- "WARNING: You are about to erase all objects in memory!" [Continue] [Cancel]
- "Run in medium or high resolution." [OK]
- "Can't find resource files!" [Sorry]
- "Are you sure you want to quit?" [OK] [Cancel]
- "Can't allocate RAM!" [Sorry]
- "Once an object is killed, it is gone forever!  Are you sure you want to do this?" [OK] [Cancel]
- "WARNING: Configuration file corrupted!" [OK]
- "Reserve stereo buffers?" [No] [Yes]
- "Your printer is not ready to receive data.  Ready the printer before retrying." [Retry] [Cancel]
