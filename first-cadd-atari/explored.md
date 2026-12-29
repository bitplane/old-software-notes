# First CADD 1.0: what was explored

## For the writer
**Tried here** (marks `[x]`): all drawing commands, text, components, line and window edits, zooms and pan, the plot dialog through to the printer, re-origin, base point, rotation/colour of text, the toggles, CONFIG.TOS menus, CONVDWG both ways. See "Second pass" below, which overrides older `[ ]` marks.

**Only from READ.ME:** the printed manual lacks TF/TV/FA/BA; C3 with points in a straight line gives anything; stretched items must not hold arcs or circles; check the floppy door.
**From the program's strings only:** component and memory limits messages, "BREAK POINTS TOO CLOSE!", "POINT CANNOT BE LOCATED", grid too small/large, forced save when out of memory, `.BAK` files when overwriting.
**Open:** colour monitor; angle entry (none seen); what DK changes on a mono screen; SR with a new value; TV's window; FIND with OK on a picked file; SG/LI are done (third pass).

**Traps, most useful first**
1. `LI` is *limits*; a line is `SL`. One SL with typed points draws one segment. Clicks at the command prompt draw while the pen is down; `PU` lifts it.
2. `LD` adds to what is on screen and keeps the old drawing name: `ED` first, give the right name at `SD`.
3. In PD, answering N to `PREVIEW DRAWING ON THE SCREEN ?` starts printing at once; a full page took about 3 minutes in Hatari and Escape did not visibly shorten it.
4. `SD`/`SA` onto an existing file asks `FILE EXISTS, OVERWRITE OR RENAME (O/R) >>`.
5. `SA` leaves out the fourth point of an ellipse.
6. `SA` froze the program (once, not retried) after `LD` of a file that had been converted ST-PC-ST and then `OR`.
7. TF, FA, BR, SG, ST, AL are toggles. After an unknown key sequence the prompt can stop answering; Escape.
8. Window edits take only objects wholly inside the window.

## Third pass (checking the guide)
- Guide walkthrough done from start to QU, then reopened after a restart with ED, LD: as written (MD showed 8.000000).
- [x] **Mouse buttons** (corrects "picked with the mouse"): left places a point, also on the menu; **right** picks the highlighted menu entry; right in the drawing area lifts the pen. Return was seen to set PEN IS DOWN and Space PEN IS UP (once each).
- [x] MA 45 degrees: 44.999995. LM: point on object, then its new place. SG: a mouse click lands on the grid (21.0004, 17.0005). TF twice: crosses, then text. LI 12, 18: ZL changes to 1:2.30. SD onto an existing file, O: saved, no .BAK appeared.

## Second pass (finish stage)
- [x] PD: `SET PAPER WIDTH (8.000000) "`, `SET PAPER LENGTH (10.000005) "`, then three lines `ENTER ''V''/''F''/''S''`. S: scale `( 1 : ? )`, `PLOT ORIGIN: (0.0 , 0.0) INCHES`, `ROTATE 90 DEGREES ? (Y,N)`, `PREVIEW DRAWING ON THE SCREEN ? (Y,N)`. After preview Y: page outline shown, `PLOT SIZE 10 BY 8 / SCALE: 1.000000: 1. ORIGIN: x , y / PLOT THIS DRAWING ? (Y,N)`, then `PRINT/PLOTTING: name / HIT <ESCAPE> TO QUIT !`. F: went straight to the preview question; N there printed. No plot-to-file in the dialog; Hatari `--printer FILE` catches the Epson graphics.
- [x] OR: `ENTER NEW ORIGIN >>>`; typed 4,4: the whole drawing moved so that point became 0,0.
- [x] BP + MB: basepoint 10,10, MB 1,1 gave 11,11.
- [x] PA: `ENTER A NEW CENTER OF SCREEN`, that point moves to the middle.
- [x] ZV: value 2 gave status `ZOOM 1 : 0.500000` (the value is magnification).
- [x] TR 30, TK 2: saved in the characters (testdata TEXTROT). TS as before.
- [x] TD: asks a character, shows a grid screen (status `ZOOM 1 : 0.250000`); draw, `TE`: `CHARACTER DEFINITION ENDED FOR: Q`. Character cell box about 3/4 as wide as high.
- [x] FS: unknown name: `FILE OURS.FNT NOT FOUND !! / IS THIS A NEW FONT ? (Y,N)`; Y made it; OURS.FNT (90 bytes) appeared after TD/TE. Only one of two lines drawn in the definition was kept (not looked into).
- [x] TF: `FAST TEXT IS ON` (toggle). TV: asks `PLACE WINDOW >>>`.
- [x] BR: `BACKWARDS REDRAW IS ON` (toggle). READ.ME calls it BA.
- [x] AL: `EDIT ALL VISIBLE LAYERS IS ON`. ST: `SNAP TO TOLERANCE IS ON`. TO: `SET TOLERANCE (0.250000) "`.
- [x] F1 = NP (nearest point): at SL's second-point prompt... it entered the end of the nearest line as the point.
- [x] PC: `PC PLACE COMPONENT:` `ENTER PLACEMENT LOCATION >>>`, no name asked.
- [x] CZ 12: bigger cursor. DK: `SET DISPLAY TEXT COLOR (1)`. SR: `SET SCREEN DISPLAY WIDTH (8.000000) "` then height. LI: `SET HEIGHT LIMIT (24.000003) "` then width.
- [x] CONFIG.TOS (from the desktop): menu 1 Select a Printer (numbered pages of drivers, CR = next page), 2 Change the Default Drawing Parameters (grid size/display/snap, tolerance/snap, abs and delta coords, construction and reference points, video menu, status line, rubber banding, units: 1 Metric (mm) 2 English), 3 Function Key Commands (F1-F10; default NP, LE, then AA), 4 Drawing Size (height, width), 5 Color Selection (cursor, display text, drawing line, drawing text), 6 Exit to GEM: `KEEP THE CHANGES? (Y,N)`, N then `ABORT THIS SESSION? (Y,N)`.
- [x] CONVDWG.TTP: see format.md. Parameters `SOURCE TARGET`. Also PC to ST. A converted-back COMP loaded with LD.

## Screen
Mono 640x400. Top: `X .. Y .. △X .. △Y .."` (absolute and delta, inches). Right: menu `* ROOT DIR` with 14 entries. Bottom: `ENTER A COMMAND >>>`, then status `DRAWING NAME: N.DWG.  LAYER: 0.  ZOOM: 1 : 4.594536` / `MEMORY USED: %, LINE TYPE: 0, LINE COLOR: 1, PEN IS UP`. Start: any key, `ENTER A DRAWING FILE NAME >>>` (no extension), `IS THIS A NEW DRAWING (Y,N) >>>`. A new drawing's limits are 36 x 24 inches (CONFIG.FIL), origin bottom left. Menu entries can be picked with the mouse (from try.md). Menu list: `VIDEO.MNU` on the disk.

## DRAW
- [x] PO point: `ENTER LOCATION OF THE POINT >>>`; a small cross.
- [x] SL line: `ENTER STARTING POINT OF THE LINE >>>`, `ENTER NEXT POINT ON THE LINE >>>`.
- [x] RE rectangle: two corners.
- [x] RP regular polygon: centre, a corner point, then `ENTER THE NUMBER OF SIDES >>>` (6 gave a hexagon).
- [x] C2 circle: centre, point on circle.
- [x] C3 circle: three points on it.
- [x] A3 arc: three points (start, on arc, end).
- [x] A4 arc: centre, start, `ENTER A MIDPOINT OF THE ARC`, `ENTER THE END OF THE ARC`.
- [x] EL ellipse: two ends of the major axis, two ends of the minor axis.
- [x] CU curve: `ENTER A POINT ON THE CURVE >>>` repeated, `PU` ends. Passes through the points.

## COMPONENTS
- [x] CW component from window: two corners (`PLACE WINDOW >>>`), `ENTER THE COMPONENT NAME >>`, `ENTER THE COMPONENT REFERENCE POINT >>>`. The original objects stay.
- [x] CP place: name, `ENTER PLACEMENT LOCATION >>>`.
- [x] CS scale: `SET COMPONENT X-SCALE (1.000000)`, then `Y-SCALE`. CR: `SET COMPONENT ROTATION (0.000000)`, degrees. They apply to later placings (2, 2, 45 tried). Note: after a restart, having loaded drawings but never typed CR, a placed PAD still came out turned 45 degrees: where that is remembered is open.
- [x] CV save: name, then `SAVE FILE: ( PAD.CMP )  >>>` (Return accepts).
- [x] CL load: `ENTER THE COMPONENT NAME >>>` -> `COMPONENT DEFINITION LOADED FOR PAD`.
- [x] CX remove: `** WARNING THIS WILL REMOVE ALL REFERENCES OF THIS COMPONENT / DO YOU REALLY WANT TO REMOVE THIS COMPONENT: PAD (Y,N) >>`; Y removed it and its placings. Undefined name: `COMPONENT NOT DEFINED !!`.
- "COMP LIST" is a last menu page in VIDEO.MNU, not seen.

## TEXT
- [x] TP place: `SELECTED FONT IS: MAIN`, `ENTER THE TEXT STARTING POINT >>>`, `-- TEXT MODE -- HIT <ESCAPE> TO QUIT !!`, `ENTER A CHARACTER >>`. Type; Return starts a new line below; Escape ends.
- [x] TS size: `SET TEXT SIZE (0.250000) "` = character height in inches.
- [ ] TR: `SET TEXT ROTATION (0.000000)` (prompt only). [ ] TK: `SET TEXT COLOR (1)` (prompt only).
- [ ] TD: `ENTER THE CHARACTER TO BE DEFINED >>` (prompt only). [ ] TE ends a definition (strings).
- [ ] FS: `ENTER THE FONT NAME >>`; strings: `IS THIS A NEW FONT ? (Y,N)`, `LOAD FONT NOW ? (Y,N)`, `FONT x IS SELECTED !!`.
- [ ] TF fast text (text as points), TV shows it again (READ.ME).

## ZOOMS
The line after a zoom: `DRAWING : X.DWG  AT ZOOM, 1 : n`. Smaller n is closer.
- [x] ZA all (fit drawing). [x] ZL limits (whole 36x24 sheet, 1:4.59). [x] ZW window: two corners.
- [x] ZU up: `INDICATE CENTER OF ZOOM >>`, twice as close (4.59 -> 2.30). [x] ZB back: same question, twice as far.
- [x] ZV value: `ENTER ZOOM VALUE >>`, then `ENTER A NEW CENTER OF SCREEN >>` (asked, not finished).
- [x] ZP previous view. [x] RD redraw.
- [ ] PA pan: `ENTER A NEW CENTER OF SCREEN >>`. [ ] BR backwards redraw (menu; READ.ME calls it BA).

## FIND CMDS
- [x] FD / FC / FF: the GEM ITEM SELECTOR on `C:\FCADD\*.DWG` / `*.CMP` / `*.FNT`; Cancel closes it (Escape doesn't). Whether OK loads the picked file is open.

## LINE EDITS (act on the object under a point)
Missed: `OBJECT NOT FOUND !!`. Prompt: `ENTER A POINT ON THE OBJECT TO MOVE >` (ERASE, COPY, ...).
- [x] LB break: two points on a line; the piece between goes.
- [x] LG change: `SET LINE TYPE`, `SET LINE COLOR`, `SET LINE LAYER`, applied to the whole object (a whole rectangle).
- [x] LE erase. [x] LM move: point on object, `ENTER A NEW REFERENCE POINT OR OFFSET >>`.
- [x] LC copy: same, then `ENTER NUMBER OF COPIES (1 - 100) >>>`.
- [x] LK colour for new lines: `SET LINE COLOR (1)`. [x] LT type: `SET LINE TYPE (0)`; 2 is dashed; after WG with 3, dotted.
- [x] LL erase last (object). [x] MP move point: `INDICATE THE POINT TO BE MOVED`, `ENTER NEW LOCATION >>>`; a rectangle corner moves alone.

## WINDOW EDIT
- [x] WG change: two corners, `SET NEW LINE TYPE`, colour, `SET NEW LAYER`.
- [x] WE erase. [x] WM move: corners, stretch Y/N, `ENTER A REFERENCE POINT IN THE WINDOW`, `ENTER NEW LOCATION OF REFERENCE POINT`.
- [x] WC copy: corners, reference point, new point, number of copies (each at the same step again).

## LAYERS
- [x] LS current: `SELECT CURRENT LAYER: (0)`.
- [x] DL display: `DISPLAY ALL LAYERS ? (Y OR N)`; N: `DISPLAY LAYERS (0 - 255) ESCAPE TO QUIT`, `DISPLAY LAYER >>>` repeated; then `SELECT CURRENT LAYER`.
- [ ] AL all layers (edit all visible layers; strings `EDIT ALL VISIBLE LAYERS IS ON/OFF`).

## DRAWING
- [x] LD load (see trap 2), then the view fits everything. [x] SD save .DWG: `SAVE FILE: ( NAME.DWG )  >>>`.
- [x] SA save ASCII .TXT: `SAVE TEXT FILE: ( NAME.TXT )  >>>`. [x] ED erase drawing: `** WARNING ** ... DO YOU REALLY WANT TO ERASE THE DRAWING (Y,N) >>`; components go too.
- [ ] PD plot (from try.md: works to a printer; strings: V view, F fit, S scale `( 1 : ? )`, `PLOT ORIGIN`, `ROTATE 90 DEGREES ?`, `PREVIEW ... ?`, `PLOT THIS DRAWING ?`, Escape stops).
- [ ] OR re-origin: `ENTER NEW ORIGIN >>>` (strings).

## CONTROLS and GRIDS
- [ ] TO tolerance: `SET TOLERANCE (0.250000) "`. [ ] LI limits (width, height). [x] BP basepoint: shows `CURRENT BASE POINT: 0.000000 , 0.000000`, `SET A NEW BASEPOINT`.
- [x] FA (trap 7). [x] GS grid size: `SET GRID SIZE (0.999999) "`. [x] DG: `DISPLAY GRID IS ON`. [x] SG: `SNAP TO GRID IS ON`.

## DISPLAY (each toggle prints `... IS ON/OFF`)
- [x] DM video menu (off: drawing uses the full width). [x] DR reference points, DC construction points, DP standard points. [x] DA absolute coordinates, DD delta coordinates, DS status line, RB rubber banding.
- [ ] DK: `SET DISPLAY TEXT COLOR (1)`. [ ] SR: `SET SCREEN DISPLAY WIDTH (8.000000) "`, `HEIGTH (5.000000)` (sic). [ ] CZ: `SET CURSOR SIZE (5)`.

## UTILITIES
- [x] QU: `SAVE CURRENT DRAWING (Y ON N) >>>` (sic), then `TO CONTINUE ENTER A <C> .` / `TO QUIT ENTER A <Q> >>>`. CONFIG.FIL was not rewritten by this.
- [x] MO x,y from origin. [x] MR dx,dy from last point (10,10 then MR 5,3 gave 15,13). [ ] MB from basepoint.

## MEASURE
- [x] MD: points one after another, running total `DISTANCE = 10.000005"`, then 20.000004"; Escape ends.
- [x] MA: two points (`ENTER A POINT AT BASE OF ANGLE`, `ON THE ANGLE`), answers `THE ANGLE IS 0.000000 DEGREES.` for a level pair: direction from the X axis (only the level case tried).
- [x] MV area: points, `PU` shows `AREA = 50.000000 SQUARE"` (right for that triangle).
