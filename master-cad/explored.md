# Master CAD 1.00 (Atari ST): explored


## For the writer
**Tried:** all drawing tools; New, Open, Save as, Save Screen (both), Append, Import; Select Points/Elements/Objects/All, Deselect All;
Group, Move, Copy, Rotate, Copy Rotate, Copy n, C Rotate n, H/V-Flip, Proportion, Export (clipboard, disk), Delete, Show Area; keyboard
input; grid/snap; zoom 1:50; rulers, reverse; Planes > Normal (CUT, HI-CONTAIN) and Front Angled (LOW-CONTAIN); 360 and CounterCW SPIN;
3-D Autoview, Lens (wide), Combined, Filled Planes, Parallel; OUTPUT.PRG preview, HPGL plot, FX80 print. 18 drawings reopened.

**Findings of the finish stage (screenshots f1-f21, o_*)**
- Process > Export: dialog "Export Setting": EXPORT TO CLIPBOARD (writes `CLIPB.OBJ`, not the manual's CONTAINER.OBJ) / EXPORT TO DISK.
- File > Import: no dialog; adds CLIPB.OBJ at its ORIGINAL coordinates and NOT selected (manual: selected, at screen centre).
- File > Append: item selector; appended drawing is selected (manual agrees).
- Group: all selected get one new object number.
- Show Area: select the polygon's points (we used All), shows `AREA:  12.00 Mts2` in the status bar (4 x 3 rectangle, HI-CONTAIN),
  "LEFT BUTTON TO CONTINUE, OR RIGHT BUTTON TO GO". On a CUT rectangle nothing showed.
- Select Points: "SELECT POINTS AND PRESS RIGHT BUTTON TO CONTINUE", click two corners of a box; Elements: click a side. Move then moves only those.
- Zoom: chose 1=50 -> "SET NEW SCREEN CENTER" with a dashed frame, click; status `Zm: 50`.
- Planes > Front Angled from Plan: view goes to Front, two clicks per plane, then the CUT/HI/LOW dialog. Status then shows `#/DW:`
  and the UP value follows the pointer along the slope.
- Mode > Planes while in Front view: dialog CUT / BACK-CONTAIN / FRONT-CONTAIN.
- CounterCW SPIN: "SET REVOLUTION CENTER BY CURSOR", "SET INITIAL ANGULAR POSITION", "SET FINAL ANGULAR POSITION" + Angle Selection
  (type degrees), then Front view; draw the profile.
- 3-D VIEWPOINT: Horizontal, Vertical, Combined, Autoview, Lens. Lens dialog "Lens Selection": NARROW ANGLE, WIDE ANGLE, NORMAL.
  Autoview left a small box partly above the top of the screen; Wide angle showed it whole.
- OUTPUT.PRG: "Insert New Paper" CONTINUE/CANCEL after a page. PRINTER: "Select Printer": 80 COLUMN, SLM804. PAGE SIZE: "Select Paper Size":
  ANSI A 8.5x11, B 11x17, C 17x22, D 22x34, ARCH C 18x24, ARCH D 24x36. SCALE: "Set Output Scale", Default 1:100, New Scale field, OK.
  In its file box press Esc before typing a name.

**Found while checking the guide (v1-v8)**
- Plane dialog buttons are toggles: CUT stays lit unless clicked off. Status `#` = walls, `/` = contain polygon on that plane (not "angled").
- Open does not reset limit planes / contain mode. Save writes at once. Quit gives the New warning, then the GEM desktop.
- 3-D Combined: eye height about 2 m, else the small model is off screen. Filled Planes is slow and the menu is ignored meanwhile.
- Reselect by Element with one element selected: no visible change. Origin: `SET NEW ORIGIN` seen, effect not read back.
- `start.sh` does not stop a Hatari that is still on the desktop: run `stop.sh` or `restart.sh`.

**Most important to tell the reader**
1. It is a 2-D-drafting-to-3-D program: every line drawn in Plan is really a **wall** between two limit planes (`# UP: 3.00  # DW: 0.00`
   in the status bar). A rectangle is a box in 3-D. Set other heights with Planes > Normal.
2. Default unit is **meters** and zoom 1:100 (`Zm:100`), 20 pixels = 1 m. `Mm:100%` is free memory, not millimetres
   (our earlier `try.md` says mm: wrong).
3. Menu bar hides while drawing: push the pointer to the top. Click-click drawing; right button ends/cancels.
4. Name box for Save as keeps the **last** name: press Esc to empty it and type the whole path (`C:\NAME.OBJ`). A bare name
   typed without `C:\` gave "Drive was not ready. I/O Failed.".
5. Processes act only on selected items (triangles mark selected points). After Copy the copy, not the original, is selected.
6. While it redraws (status bar blank) it ignores input.
7. Hatari only: move `CONTROL.ACC` away (start hangs under EmuTOS). In OUTPUT.PRG hold the button on the **picture** of the icon.

**Only from the manual, not tried:** Save (without "as"), Draft Print, Quit; Units other than meters; Origin; Screen Center; Color (greyed
in mono); Views Back/Left/Right; Side Angled, Plan Angled; Clockwise SPIN; Deselect Points/Elements/Objects; Reselect by Element;
3-D Horizontal/Vertical; plotter choice, pen speed; Desk accessories.
**Open:** dim types 1 and 3; textures' effect; colour (medium resolution); right button during an arc.
Screenshots are in `~/work/master-cad/shots/`; `msheet.png` (all menus) and `s1`-`sN` hold several.
The printed manual (Michtron, 1987, 292 pages; info.json "reference") is in that work folder as `manual/manual.pdf`,
text `manual/clean.txt` with `=== pN` PDF page markers (printed page = N - 14).

## Screen
- [x] Menu bar hides while drawing; returns when the pointer touches the top row.
- [x] Status bar: `VIEW:Plan  X: Y:` pointer, `DX: DY:`, `# UP: 3.00  # DW: 0.00` (the two limit planes), `D:` distance, `A:` angle,
  `Mm:100%` = unit (Mm) and free memory (drops as you draw: 97% after ~10 objects), `Zm:100` zoom, `M`/`T` letters at the right edge. `TOOL:` shows Line, Pline, Pgon, Circ., CW.A., CC.A., Text, Dim.
- [x] At zoom 100, mm: 20 pixels = 1 mm, screen centre (320,200) = 0,0; X right, Y up. Grid 1 mm.

## Tools menu (first tool at start: Line). Sheets s1-s4
- [x] Line: click, click. (save test) Right button cancels a pending point.
- [x] Rectangle: click corner, click opposite corner. (save test)
- [x] Polyline (`Pline`): click points; right click ends (stays open).
- [x] Polygon (`Pgon`): like Polyline; right click closes back to the first point.
- [x] Regular Polygon(circle) (`Circ.`): click centre, move (DX, DY = the two radii, D, A), click. 3 x 3 radius gave an 18-sided circle. Different radii give an oval (help).
- [x] Clockwise Arc (`CW.A.`): click first point, click centre -> dialog "Angle Selection": CLOCKWISE / COUNTERCLOCKWISE, a degrees field
  `:000`, GRAPHIC MODE, OK, CANCEL. BackSpace x3, typed 90, Return: quarter arc clockwise from the first point. The arc is drawn as
  straight pieces at the Spin Step (20 degrees at step 18). Afterwards the tool is `Pline`, attached to the arc's end; right click stops.
- [x] Counterclockwise Arc (`CC.A.`): same; pressed GRAPHIC MODE: a rubber arc follows the pointer, click sets the end. Semicircle from (-6,-1) about (-3,-1).
- [ ] Right button during an arc swaps direction (help, README addendum).
- [x] Text: prompt "ENTER TEXT LINE AND PRESS RETURN", box `TEXT:` + OK at the bottom (35 characters); typed `TEST 123`, Return;
  "SET BASEPOINT" with full-screen cross hair; click. The text starts at that point and runs right (the manual says "lower right corner": wrong).
  Stroke lettering, small: about 2 mm wide, 0.3 mm high at zoom 100; no size setting seen. Tool is `Pline` afterwards.
- [x] Dim: dialog "Dim Type", three picture buttons (1 end ticks; 2 arrows, the default; 3 crosses + arrows), OK, Cancel.
  With 2: click first point, "SET SECOND DIM POINT", click: arrows and `3.00` over them, on the line between the two points. Stays in Dim for the next one; right click drops a pending point.
- [ ] Dim types 1 and 3; vertical and slanted dims.

## File menu
- [x] New (help: if work is in memory, WARNING "This Operation Will REMOVE YOUR CURRENT WORK FROM MEMORY", CONTINUE / CANCEL).
- [x] Save as: box "Please type the new filename." `C:\FILENAME.OBJ`, OK / Cancel (no file list). Saving shows `SAVE COUNTER:nnn  SAVING...`.
- [x] Open (save test): file list, `.OBJ`.
- [x] Save Screen: dialog "SAVE SCREEN CONTENTS AS :" DEGAS FORMAT / MASTERCAD PRINT FILE (default), OK, CANCEL, then the name box.
  DEGAS -> `.PI3` 32034 bytes (standard uncompressed high-res Degas). Print file -> `.PRF`: after the name, "SELECT PRINTFILE AREA": a dashed
  page frame follows the pointer; click.
- [x] Append, Import: see For the writer.
- [ ] Draft Print, Quit (help: Append/Import add a file or the buffer file CONTAINER.OBJ as selected items; on disk A it is
  `CLIPB.OBJ`; importing an empty buffer gives a TOS error. Draft Print = screen dump, Alt+Help cancels).

## Desk menu
- [x] ABOUT MASTERCAD (save test): "MasterCAD Version 1.00".

## Control menu (sheets s17; grid: grid.png)
- [x] Grid: dialog "Grid Setting.": GRID ON/OFF, SNAP ON/OFF (buttons), `H: 1.0000`, `V: 1.0000`, OK, CANCEL. Defaults: grid on, snap off.
  We turned snap on; readout then moves in whole units while drawing. (Help: Shift toggles snap while drawing.) The manual's
  drag-a-square "SET GRID" differs from this version.
- [x] Units: "Units Selection": METERS (default), INCHES, cm., mm. Opened, default kept.
- [x] Zoom: "Zoom Selection.": 1=5 1=10 1=20 1=25 1=50 1=100 (default) 1=200 1=500, `ZOOM 1:____`, OK, CANCEL. Opened only.
  (Help: 1 to 1000; you then place the new screen with the pointer.)
- [x] Spin Step: "Step Selection": `SPIN STEP:18`, `POLIGON STEP:32`, STANDARD = 18 ELEMENTS, TRIANGLE, RECTANGLE, PENTAGON, HEXAGON,
  HEPTAGON, OCTAGON. Opened only. Our circles had 18 sides. (Help: 3 to 99. What POLIGON STEP does: unknown.)
- [x] Rulers on/off: rulers along top and left, with a dash-dot cross through the origin. Choose again to remove.
- [x] Reverse Screen: white on black, again to restore.
- [ ] Origin ("SET NEW ORIGIN", click), Screen Center ("SET NEW SCREEN CENTER", click), Color (greyed).
- [x] Keyboard input by **Control-click** (s15, s16): panel at the bottom `X: Y:` (prefilled with the clicked point), `DX: DY:`, arrows,
  `DI:` (distance) `AN:` (angle), OK, GRAPHIC. Click a field, Esc, type, OK. First point: X, Y. Second point: X,Y greyed, DX/DY
  (relative) active. X=2 Y=3 then DX=5 DY=2 gave the line (2,3)-(7,5) exactly.
- [ ] Control > Keyboard Input menu item (help: makes keyboard entry the input mode).

## View menu
- [x] Plan (default), Front: status shows `VIEW:Front  X: Z:`, `DZ:`, `# FR: # BK:`; the drawing is seen from the front (a plan rectangle
  shows as a 3 high rectangle).
- [ ] Back, Left, Right.

## Planes menu (s21, s22)
- [x] Normal (in Plan view): switches to Front view, "SET CUT PLANES", arrow and a dashed level line; click plane 1, click plane 2;
  dialog "Planes Mode Selection": CUT (default, solid walls), HI-CONTAIN, LOW-CONTAIN, OK, CANCEL; OK returns to Plan.
  Drawing after it: faces between z 9.85 and 12 (PLANES.OBJ). The status bar still read `UP: 3.00 DW: 0.00` afterwards. New resets to 0..3.
- [x] Front Angled (see above). 
- [ ] Plan Angled (greyed in Plan view), Side Angled (help: two points of a slanted line per plane; Plan Angled only from
  Front/Back/Left/Right, Front Angled from Plan/Left/Right, Side Angled from Plan/Front/Back).

## Mode menu (s22, s23)
- [x] Planes (ticked, default).
- [x] Spin: "Spin Selection": 360 SPIN, Clockwise SPIN, CounterCW SPIN, OK, CANCEL. 360: "SET REVOLUTION CENTER BY CURSOR", click in Plan;
  the view changes to Front with a dash-dot vertical axis. A rectangle drawn there becomes a ring of 4 x 18 = 72 faces (SPIN.OBJ);
  Open shows it in Plan as a washer.
- [x] CounterCW SPIN (see above).
- [ ] Clockwise SPIN, Spin with other tools (help: centre, initial angle, angle dialog), Spin with other tools.

## Select menu (s7, s10)
- [x] All: marks everything at once.
- [x] Objects: "SELECT OBJECTS AND PRESS RIGHT BUTTON TO CONTINUE", cross hair; click on a side; right click leaves. Triangles mark points.
- [x] Points, Elements, Deselect All (see above).
- [ ] Deselect Points/Elements/Objects/All, Reselect by Element.

## Process menu (s7-s15, s24; saved as BOX*, TRI*)
- [x] Move: "SET INITIAL BASEPOINT", click, "SET FINAL BASEPOINT", click.
- [x] Copy: same two points; the copy is left selected.
- [x] Rotate: click the centre; "Angle Selection" (CLOCKWISE/COUNTERCLOCKWISE, degrees, remembers 90, GRAPHIC MODE, OK, CANCEL); 90 CW about (-5,2) checked in the file.
- [x] Copy Rotate: same, original stays; CCW 90 about (0,0) checked.
- [x] H-Flip / V-Flip: "SET FLIPPING AXIS", a dashed vertical / horizontal line follows the pointer; click.
- [x] Proportion: "SET PROPORTION CENTER", "SET INITIAL PROPORTION", "SET FINAL PROPORTION": X and Y scale separately by the ratio of
  the distances from the centre (final twice as far in X, same Y: twice as wide).
- [x] Copy n: two basepoints (the step), then "Copy N Comand" (sic): `Number:001`, DW, OK, CANCEL. Click field, Esc, type 003, click OK
  (Return did nothing for us). Three copies, 4 apart, last one selected. DW (help: spacing also perpendicular to the view) not tried.
- [x] C Rotate n: centre, angle dialog, "Copy Rotation N" `Number:`, DW, OK. 2 copies at successive 90 degree steps (crn2.png; the save of it failed, no file).
- [x] Delete: WARNING "This Operation Will DELETE the selected items", CONTINUE, CANCEL.
- [x] Texture: "Shade Selection", eight patterns from white to black and MASTER SHADE. Opened only.
- [x] Show Area: works on a CONTAIN polygon (see above). Earlier: chosen on a selected CUT-mode rectangle, nothing visible appeared (help: needs a polygon that exists in Filled Planes,
  e.g. drawn in a Contain mode; "PRESS LEFT BUTTON TO CONTINUE, RIGHT BUTTON TO EXIT").
- [x] Group, Export (see above; dialog "Export Setting": EXPORT TO CLIPBOARD / EXPORT TO DISK; disk tried in the save test); Color (greyed).

## 3-D (title `3-D`, item OPEN; s18-s21)
- [x] OPEN: menus become Desk, FILE, VIEWPOINT, VIEWMODE, PROJECTION, 2-D; a perspective of the drawing from above (hidden-line
  none: wire frame). The menu bar appears when the pointer goes to the top.
- [x] VIEWPOINT > Combined: in Plan "SET HORIZONTAL VIEW POINT", click, "SET HORIZONTAL VIEW ANGLE", click; in Front "SET VERTICAL VIEW
  POINT", click, then the vertical angle, click. Zoom read 200 meanwhile.
- [x] Autoview, Lens (see above).
- [ ] Horizontal, Vertical (help: NORMAL 55 mm, WIDE ANGLE 28 mm, NARROW ANGLE 75 mm).
- [x] VIEWMODE > Filled Planes: faces shaded with patterns.
- [x] PROJECTION > Perspective (ticked), Parallel: redraws.
- [x] 2-D > OPEN: back to drafting. FILE menu items as in 2-D (help), not tried.

## OUTPUT.PRG (printing and plotting; s25, s26, pt9.png)
- [x] Start from the GEM desktop (we autostarted it). "MasterCAD Hard Copy program": Select Printfile, Preview Printfile, MC Desktop,
  Begin Printing, Begin Plotting; Setup: PLOTTER, PRINTER, PAGE SIZE, PEN SPEED, SCALE. INFO column: pages (ANSI A) Ver/Hor, FX80, HPCOLORPRO, scale.
- [x] Select Printfile (GEM item selector, `*.PRF`); "Printfile selected: C:\TOOLS.PRF". Preview: window, "Press RETURN to continue...".
- [x] Begin Plotting: HPGL on the serial port (`IN;SP1; IP0,0,10170,7840; VS25; ...`), then "Insert New Page" CONTINUE/CANCEL. Scale read 1:100.
- [x] Begin Printing, SCALE, PRINTER, PAGE SIZE (see above).
- [ ] PLOTTER, PEN SPEED (help: scale default 1:8 style choices; pen speed 1-80).
