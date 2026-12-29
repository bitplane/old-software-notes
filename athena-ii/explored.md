# Athena II 1.80: what has been explored

## For the writer
(third and last explore round; results of its last script are in "Third round, part 2" below the lists)

**Tried:** all 16 panels; lines (2-point, rectangle), circle, arc, ellipse, point; 9 of 12 dimension buttons and the leader; text;
layer choice; erase one object, erase ALL, UNDO; MOVE, COPY, ROTATE, ROTATE COPY, MIRROR, MIRROR COPY, SCALE, TRIM; area selection;
fills; B-spline (insert, show control points); ZOOM VALUE/ALL; grid; SAVE, LOAD (test files reopened, testdata/README.md), MERGE,
CREATE PART, INSERT PART, PRINT to the end, SAVE TO DEGAS.
**Open:** SCALE COPY, BREAK, ARRAY COPY, CHANGE/MOVE LAYER; fill MOVE/DELETE/OPAQUE/BORDER; spline point editing; DELETE/BREAK PART;
3 dimension buttons; isometric beyond the first prompt; ZOOM IN/OUT/AREA, OFFSET WIN; the rest of line, point, circle tools;
entity information and report; the pages under SET DEFAULT SETTING; plotter output.

Traps, most useful first:
- **Area selection stays on.** After pressing A (`AREA SELECT` at the foot) it was still on in later commands, where clicking a line
  then did nothing. Press E to pick single objects again (by the strings; the E key itself was not tried). AREA takes only objects wholly inside.
- **The file selector keeps its folder.** `ERROR: CAN'T OPEN FILE X.AII!` means the selector's `Directory:` line is not where X is
  (seen: `C:\ARCHLIB.001\` and `C:\ARCHLIB.001\CLMATE_C.TRL\`, the parts library). SAVE writes there too, without a word. Look at the
  line before typing a name; click the close box of the list to go up. In our set-up a held click on LOAD fell through into the
  list and opened its first folder (how-to.md); once or twice SAVE ended up there too, cause not pinned down.
- LOAD asks for the file first, then `Loading a file erases the drawing in memory. Continue?` with **CANCEL as default**.
- Erase ALL's alert also defaults to CANCEL. SAVE overwrites without asking. Type the extension.
- Choosing a fill pattern starts digitizing at once; a click meant for INSERT becomes point 1 of the fill.
- Right click leaves a command; on an open panel it does nothing (move off it first); on the drawing it brings the last panel back.
- A dimension is saved as loose lines and a text (format.md). Text goes where the pointer is when Return is pressed.
- The program dropped to the desktop once (`Panic: Illegal Instruction` in Hatari's log) shortly after saving splines; cause unknown,
  and our setting of the mouse position in memory may be to blame.

## Finish round (fourth agent)
Done: SCALE COPY, BREAK ITEM, ARRAY COPY, Set Defaults pages, PAIR2 reopened after a restart (testdata/PAIR2.png), XFORM1 added.
Still open: CHANGE LAYER, dimension buttons row 1 4th (`SELECT LINE`) and row 2 2nd and 4th (`SELECT BASE LINE`) - the test
rectangle came out with zero size, so there was nothing to select; isometric beyond its panel (SET ZERO, SELECT ENTITY, VIEW /
T-REF F-SEL, F-REF T-SEL, R-REF T-SEL / T-REF R-SEL, F-REF R-SEL, R-REF F-SEL).
Mouse: on this start the screen was 36 x 30 px per inch (X = (px-318)/36, Y = (210-py)/30); px below 70 is the icon column.

## Verification round (the guide's worked example)
- ARRAY COPY with rows 1, columns 1: no spacing prompts; 4 copies on the original (TMP1.AII; seen twice).
- ERASE circle: one object per click on coincident circles. MIRROR COPY of 1 and then 2 circles. Horizontal dimension, ADD TEXT,
  SAVE, QUIT alert, restart, LOAD (grid came back). ENTITY INFORMATION: full page TYPE, LAYER, LINE STYLE, LINE WIDTH, CENTER, RADIUS.
- CHANGE LAYER tried again: file stayed on AA. See review.md.

## General (tried)
- 16 icons, 8 each side, always visible; an icon opens its panel over the drawing. Panel names below are the program's.
- Prompts in the line above the drawing; `(RT TO QUIT)` = right button goes back. After a tool, right click returns to its panel.
- Commands repeat (READ_ME.1ST): the line tool asks for a first point again after each line.
- [x] UNDO key: drew a line, right click (Line Menu showing), pressed Undo: the line and the panel went.
- [x] key A at `ENTITY SELECT` changes the foot line to `AREA SELECT`; two corners; only objects wholly inside are taken. Keys A area, E entity, D deselect, S select (READ_ME.1ST; strings `AREA ENTITY SELECT DESELECT`).
- Selection filters / other strings: `SELECTED`, `VISIBLE` in the Layer Menu.

Panel pictures are in. File Menu buttons (x,y): SAVE 181,178; LOAD 320,178; MERGE 461,178; DELETE 181,215; PRINT 321,215;
QUIT 461,215; SAVE TO NEO 213,258; SAVE TO DEGAS 430,258; DEFAULT COLORS 213,298; PLOT 430,298.

## Source of the lists
Screenshots of the panels, the program's strings, and `READ_ME.1ST` on the disk (addendum to the printed manual, which we don't have).

## Line Menu (icon 1 left)
Tools, by the pictures (prompts from strings):
- [x] two-point line. `DIGITIZE FIRST POINT (RT TO QUIT)`, `DIGITIZE SECOND POINT`; rubber band; LINE1.AII
- [ ] parallel line (`SELECT REFERENCE LINE`, `DISTANCE [..]:`; READ_ME: the side is the side of the first click)
- [ ] perpendicular (`SELECT REFERENCE LINE`)
- [ ] tangent from point to circle (`SELECT POINT` / `SELECT CIRCLE`)
- [ ] continuous polyline (`DIGITIZE POINT 1`, `DIGITIZE POINT n`)
- [ ] line at an angle (`DIGITIZE ANCHOR POINT`, `DIGITIZE SECOND POINT OR ENTER ANGLE`, `ANGLE:`, `LENGTH:`)
- [x] rectangle: two corners; stored as 4 ordinary lines. BOX1.AII
- [ ] tangent to two circles (`SELECT FIRST LINE` ...)
- [ ] vertical line / [ ] horizontal line / [ ] the last two of the bottom row (vertical at distance; two verticals)
- [x] 9 line styles down the right side (solid, dashed, dotted, dash-dot, long dashes, dash-dot-dot, three wider/double). Dashed tried: LINE2.AII. Picture of the panel: style 1 y=133 ... 9 y=310, x=478.

## Point Menu (icon 3 left)
- [x] point at a digitized position (CURVE4.AII) (`DIGITIZE POINT`, or typed `X COORDINATE:` `Y COORDINATE:` per strings)
- [ ] middle of a line  - [ ] end of a line  - [ ] centre of a circle  - [ ] intersection of two lines

## Circle Menu (icon 2 left)
- [ ] circle by 2 points  - [ ] by 3 points  - [x] centre + radius (`DIGITIZE CENTER`, `DIGITIZE RADIUS`, `RADIUS:`)
- [x] ellipse, first button of the middle row: centre, then one corner giving both semi-axes (CURVE3.AII; prompt wording not captured)  - [ ] ellipse with two semi-axes digitized
- [x] arc centre, begin, end: counter-clockwise; `DIGITIZE CENTER (RT TO QUIT)` again afterwards (CURVE2.AII)  - [ ] arc by 3 points  - [ ] fillet (`SELECT 2ND LINE OR SET RADIUS = n`)
- [ ] CENTER LINES ON / OFF (default OFF)  - [ ] ADD CNTR LINE  - [ ] REMOVE CNTR LINE (`SELECT CIRCLE/ELLIPSE`)

## Dimension Menu (icon 4 left)
12 buttons, 4 across at x=162,270,372,475; rows y=155,222,292. Line selection shows `ENTITY SELECT` at the foot. All tools repeat;
right click returns to the menu. Numbers have 3 decimals. Pictures, files DIMA.AII, DIMB.AII.
- [x] row 1, 1st: horizontal length of one line. `SELECT REFERENCE LINE (RT TO QUIT)` > click the line > `DIGITIZE LOCATION POINT` > `4.500`
- [x] row 1, 2nd: vertical length, same prompts (`2.000`)
- [x] row 1, 3rd: aligned with a slanted line, same prompts (`4.031` for a line 3.5 x 2)
- [ ] row 1, 4th (picture: three lines meeting in a point)
- [x] row 2, 1st: from a base line. `SELECT BASE LINE (RT TO QUIT)` > `SELECT NEXT LINE (RT TO END)` > `DIGITIZE TEXT LOCATION` > `2.000`;
  then `SELECT NEXT LINE` again: the next one (`4.000`, also from the base) is stacked below by itself; right click ends
- [ ] row 2, 2nd (vertical version of it, by the picture)
- [x] row 2, 3rd: tried the same way, gave the same stacked `2.000`, `4.000` from the base. How it differs from row 2, 1st is open.
- [ ] row 2, 4th (vertical version)
- [x] row 3, 1st: diameter. `SELECT CIRCLE (RT TO QUIT)` > `DIGITIZE TEXT LOCATION` > `2.000 DIA` with leader and two arrows
- [x] row 3, 2nd: radius. `SELECT ARC (RT TO QUIT)` > `SELECT LOCATION` > `1.000 R`
- [x] row 3, 3rd: angle. `SELECT FIRST LINE (RT TO QUIT)` > `SELECT SECOND LINE`; drawn at once, no location asked (`29.745`, in degrees, no sign)
- [x] row 3, 4th: leader with text. `DIGITIZE FIRST POINT (RT TO QUIT)` (arrow tip) > `DIGITIZE SECOND POINT` > `TEXT:` type, Return

## Fill Menu (icon 5 left)
- [x] 36 patterns, numbered row by row (4 rows of 9). Clicking one goes straight to `DIGITIZE POINT 1 (RT TO QUIT)`, `DIGITIZE POINT 2` ...;
  corners of the area, right click draws the fill; then `POINT 1` again. FILL1.AII pattern 21, FILL2.AII pattern 1; both reopen.
- [ ] INSERT  - [ ] MOVE (its prompt seen once: `DIGITIZE NEW POINT (RT TO QUIT)`)  - [ ] DELETE (control points)  - [ ] OPAQUE  - [ ] BORDER
- READ_ME: digitize the control points that bound the area.

## Layer Menu (icon 6 left)
Two 16 x 16 grids, `SELECTED` (left, cell centres x=127+12*column, y=156+12*row) and `VISIBLE` (right, x from 345, all filled at start).
Rows and columns are both lettered A to P, so 256 layers.
- [x] click a SELECTED cell: it becomes the current layer (hatched square); AA stays marked solid once it isn't current.
  Tried row C, column B: the line saved afterwards has layer word 0x0021 (LAYER1.AII). SCREEN INFORMATION calls it `CB`: row letter, then column letter.
- [ ] switching layers off in the VISIBLE grid

## Erase Menu (icon 7 left)
Panel: by type (line, circle, arc, B-spline; point, ellipse, elliptical arc, part; fill, layer, TEXT, ALL).
- [x] ALL: alert `Are you sure that you want to erase drawing in memory?` [OK] [CANCEL], CANCEL is default.
- [x] one line: the line button > `SELECT ENTITIES TO DEL (RT TO END)` > click the line > right click: it is gone (a02-a04).
- [ ] the other types (same prompt by the program's strings)  - [ ] layer (`...erase the current layer?`)

## Text Menu (icon 8 left)
Buttons x=318: ADD TEXT y=134, ADD ROTATED 170, CHANGE TEXT SIZE 206, EDIT TEXT SIZE 242, DISPLAY TEXT 278 (highlighted at start),
DO NOT DISPLAY 314.
- [x] ADD TEXT: `DIGITIZE LOCATION (RT TO QUIT)` (the first agent also got `TEXT SIZE [..]:` before it; not seen this time), type, Return; repeats.
  The point is the text's left end on its baseline or middle (not checked); it snaps to the grid (TXT1.AII, TXT2.AII)
- [ ] ADD ROTATED TEXT  - [ ] CHANGE TEXT SIZE  - [ ] EDIT TEXT SIZE  - [ ] DISPLAY TEXT  - [ ] DO NOT DISPLAY TEXT (strings)

## Transformation Menu (icon 1 right)
Buttons: two columns x=245 and 395; rows y=111,151,191,231,271,311; CHANGE LAYER y=359. Pictures.
Selecting: `ENTITY SELECT` at the foot, click each object, right click ends the selection.
- [x] MOVE: `SELECT ENTITIES TO MOVE` > click > `( RT BUTTON TO EXIT )` > right click > `DIGITIZE ORIGIN` >
  `DIGITIZE DESTINATION (RT BUTTON MULTIPLE)` > click; the object jumps by destination minus origin, the menu returns
- [x] ROTATE COPY: `SELECT ENTITIES TO ROTATE` > click, right click > `DIGITIZE ROTATE AXIS` > `ROTATION ANGLE:` 90 Return: a copy turned
  90 degrees counter-clockwise about that point; the original stays
- COPY (same prompts as MOVE, button 395,111): saved XCOPY.AII holds: type 1 line style=2 width=1 layer=row A col A (-3.5,2)-(-2,2) / type 1 line style=2 width=1 layer=row A col A (-3.5,0)-(-2,0) / type 1 line style=2 width=1 layer=row A col A (-5.5,-3)-(4.5,2)
- MIRROR COPY (395,191; select, right click, then two points of the mirror line): XMIR.AII holds: type 1 line style=2 width=1 layer=row A col A (3.5,-2.88658e-15)-(2,-2.22045e-15) / type 1 line style=2 width=1 layer=row A col A (-3.5,2)-(-2,2) / type 1 line style=2 width=1 layer=row A col A (-3.5,0)-(-2,0) / type 1 line style=2 width=1 layer=row A col A (-5.5,-3)-(4.5,2)
- [x] ROTATE: `SELECT ENTITIES TO ROTATE` > click, right click > `DIGITIZE ROTATE AXIS` > `ROTATION ANGLE:` -90 Return: the original itself
  turned 90 degrees clockwise (positive is counter-clockwise) (a07-a10)
- [x] MIRROR: `SELECT ENTITIES TO MIRROR (RT TO END)` > select, right click > `DIGITIZE START OF MIRROR LINE` > second point (a11-a13;
  the result was under the panel, not looked at; MIRROR COPY is proven by XMIR.AII)
- [x] SCALE: `SELECT ENTITIES TO SCALE` > (A, two corners), `( RT BUTTON TO EXIT )`, right click > `DIGITIZE SCALE ORIGIN` > `SCALE FACTOR:` 2
  Return: (-2,-1)-(0,1) became (-2,-1)-(2,3) (SCALE1/SCALE2.AII, b02-b07)
- [x] TRIM: `SELECT ENTITY TO BE TRIMMED (RT TO QUIT)` > click the line on the part to **remove** > `SELECT ENTITY TO TRIM TO` > click the
  boundary line: the clicked end is cut off at the crossing; asks for the next one (b14-b16)
- [x] SCALE COPY: same prompts as SCALE; factor 2 about (0,0) on a circle at (2,1) r .5 (with an array duplicate lying on it): two copies
  at (4,2), in the file x radius 1, y radius 0.5; drawn round with radius 1 (fin/s09 c4-c6, s10 e0)
- [x] BREAK ITEM: `SELECT ENTITY TO BREAK` > one click at the break point > `LINE HAS BEEN BROKEN` / `ELLIPSE HAS BEEN BROKEN`. A line
  becomes two lines meeting at the point; a whole ellipse becomes one elliptical arc (type 9) with a 10 degree gap at the point (XFORM1)
- [x] ARRAY COPY: `SELECT ENTITY TO COPY:` > click > `NUMBER OF ROWS:` 2 > `NUMBER OF COLUMNS:` 3 > `HORIZONTAL SPACING:` 2.5 >
  `VERTICAL SPACING:` 2.5: 3 rows x 4 columns (the counts are of ADDED rows/columns), up and to the right, plus a second circle on the
  original (13 circles in the file)
- [ ] MOVE LAYER  - [ ] CHANGE LAYER (tried once, layer in the file stayed AA; a click may have been lost)

## Magnify Menu (icon 2 right)
Buttons: ZOOM IN 181,198; ZOOM AREA 321,198; NORMAL 461,198; ZOOM OUT 181,238; ZOOM ALL 321,238; OFFSET WIN 461,238;
ZOOM VALUE 215,278; REPAINT 425,278.
- [x] ZOOM VALUE: `ZOOM TO VALUE:` 2 Return: twice as large about the screen centre; the menu returns
- [x] ZOOM ALL: the drawing fills the window
- [ ] ZOOM IN  [ ] ZOOM OUT  [ ] ZOOM AREA  [ ] NORMAL (clicked, result not looked at)  [ ] OFFSET WIN  [ ] REPAINT

## Info Menu (icon 3 right)
- [x] SCREEN INFORMATION: full page `AT MAGNIF = 1, 1 SCRN INCH = 1 INCH`, magnification 1.000E0, screen and grid offsets 0, grid 5.000E-1,
  current layer `AA`, text size 2.500E-1, arrowhead size 2.500E-1, snap, display, mouse position style OFF. A left click leaves it.
- [ ] ENTITY INFORMATION (`SELECT ENTITY TO VERIFY`)
- [ ] SET DRAWING UNITS (`Units Menu`: INCH FOOT YARD MILE MILLIMETER CENTIMETER METER KILOMETER)
- [x] SET SCREEN DISPLAY = `Display Mode`: NO DISPLAY, [x] ABSOLUTE CARTESIAN (X:/Y: readout at the foot, inches from screen centre),
  [ ] RELATIVE CARTESIAN, [ ] POLAR COORDINATE, [ ] SET ASPECT RATIO (`USE (+) & (-) RT-EXIT, ESC FOR DEFAULT`)
- [x] SET DEFAULT SETTING: `Set Defaults`. DIMENSIONS asks `ARROW SIZE [.250000]:` then `DIM LINE OFFSET [.125000]:` (then ACCURACY,
  BASLINE SPACING by the strings; Returns not looked at). TEXT SIZE asks `TEXT SIZE [.250000]:`. AUTO REPAINT and CENTER LINES
  buttons are hatched when clicked; after CENTER LINES a new ellipse had centre lines (XFORM1). (fin/s15 k0-k6)
- [ ] PRINT ENTITY REPORT (`PRINTING REPORT, HIT RIGHT BUTTON TO STOP`)

## Part Menu (icon 4 right)
- [x] CREATE PART: `SELECT ENTITIES TO PUT IN PART (RT TO END)` > select, right click > `DIGITIZE ORIGIN OF PART` > a `Save to Disk` item
  selector, `C:\*.PRT`; type name.PRT. Saved BOXPART.PRT (360 bytes). The drawing is unchanged.
- [x] INSERT PART: item selector, type the name > the part follows the pointer, `DIGITIZE DESTINATION (RT FOR COPIES)` > click places it (p5-p7).
  Copies by right click: from the prompt, not tried.
- [ ] DELETE PART  [ ] BREAK PART. Library on the disk: `ARCHLIB.001\*\*.PRT`.

## Grid Menu (icon 5 right)
- [x] DISPLAY ON  [ ] DISPLAY OFF  [x] SNAP ON  [ ] SNAP OFF  [x] SIZE (`X GRID SPACING [.250000]:`, `Y GRID SPACING [.250000]:`; panel closes)
- [ ] OFFSET (`X GRID OFFSET:`, `Y GRID OFFSET:`). Too fine a grid: `GRID TOO SMALL TO DISPLAY`.

## B-Spline Menu (icon 6 right)
- [x] INSERT SPLINE: `DIGITIZE POINT 1 (RT TO QUIT)`, then 2, 3 ...; straight lines between the first points show while digitizing, the
  curve is drawn on right click. It starts and ends on the first and last point and passes inside the others. SPLINE1.AII reopens.
- [x] MOVE CTRL PT: `SELECT POINT TO MOVE (RT TO QUIT)`, `AREA SELECT`, the control polygon with a mark at each point (d09). Moving one: not seen.
- [ ] INSERT CTRL PT  - [ ] DELETE CTRL PT

## Isometric Menu (icon 7 right)
- [ ] buttons: SET ZERO, SELECT ENTITY, VIEW, T-REF F-SEL, F-REF T-SEL, R-REF T-SEL, T-REF R-SEL, F-REF R-SEL, R-REF F-SEL; `SELECT COMMON POINT FROM TOP/FRONT/RIGHT VIEW`, `SELECT ENTITIES FOR ISOMETRIC`

## File Menu (icon 8 right)
- [x] SAVE: GEM `ITEM SELECTOR`, `C:\*.AII`; type the extension. Saves over an existing file without asking.
- [x] MERGE: item selector, type the name: the file's objects are added to the drawing in memory, no alert seen (FILL2 onto SCALE1, g1)
- [x] LOAD (save test, see ../try.md)  [ ] DELETE  [ ] QUIT (asked to confirm in the save test)
- [x] SAVE TO DEGAS (save test)  [x] SAVE TO NEO: on the mono screen no file appears and no message was caught (string `CANNOT SAVE NEO FILE IN HIRES`)
- [x] PRINT (needs GDOS): `Page Orientation` HORIZONTAL/VERTICAL > `Scale Output` DRAWING/VIEW WINDOW > `Print Output` BEST FIT/TO SCALE >
  `Pages required : 1 (Esc) or (Ret)` > Return > `DONE!`. 139933 bytes reached the printer port (FX80 driver).
  `PRINTING SCALE` (with TO SCALE): from the strings, not tried.
- [ ] PLOT: item selector `C:\*.PLT` > ROLANDP.PLT > `DRAWING SCALE [1.000000]:` > Return: nothing more shown and no file written; presumably it
  goes to the serial port, which we did not capture. Roland DGY-800 by the strings; `DRAWING`/`VIEW WINDOW`, `PLOTTING...` not seen.
- [x] SAVE TO NEO (again, o1): no message, no file, on the monochrome screen.  [ ] DEFAULT COLORS

## Third round, part 2 (last script)
- Isometric: VIEW asks `DIGITIZE CONSTRUCTION POINT`; SET ZERO showed no prompt (i2). Nothing further tried.
- INFO > SET DEFAULT SETTING opens `Set Defaults`: DIMENSIONS, TEXT SIZE, DEFAULT UNITS, SCREEN DISPLAY, AUTO REPAINT ON/OFF, CENTER LINES
  ON/OFF. SET DRAWING UNITS opens `Units Menu`: INCH (current), YARD, MILLIMETER, METER, FOOT, MILE, CENTIMETER, KILOMETER. No button
  inside either was pressed.
- Dimension buttons row 1, 4th asks `SELECT LINE (RT TO QUIT)`; row 2, 2nd `SELECT BASE LINE (RT TO QUIT)`. Neither produced a dimension:
  area selection was still on. Row 2, 4th was not reached.
- A `TEXT:` prompt appeared once after a run of lost clicks and swallowed everything until the program was restarted.
