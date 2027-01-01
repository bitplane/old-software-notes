# FLASH! CAD 1.8 (menu: Rel. 1.89): what is explored

## For the writer
**Sources.** `from-manual.md` = the on-line MANUAL (program key H), per command. The whole text is in the work folder,
`txt/manual.txt` (6864 lines, read off the screen by OCR; job work folder `oc-try-flash-cad`); lessons in `txt/lessons.txt`,
quick start in the program's `READ.ME`, keys in `KEYS.MSG`. Screenshots named below are in the work folder, `shots/`.
Everything not marked tried here comes **only from the manual**.

**Tried (keyboard only):** drawing: line, RECTANGLES, CIRCLES, ARCS, ELLIPSE, POLYGONS, CURVES, DASHEDLINE, HATCH CC, GRID,
ALLVECTORS, TEXT, DIMENSION. Editing: ERASE CC/PC/CUT, COPY RANDOM/LINEAR/RADIAL (CC), MOVE CC, UNDO, EXTENDTRIM (extend,
perpendicular), FILLET CRNR, BEVELS, OFFSETS WALLS, BTWEEN 2PT, ERASE1SIDE, GRPS/CONST, COPY SNG and ERASE SINGLE (groups).
Also: levels (CHANGE, LV button), TV01/TV02 switch, LOAD NEW/SCALE/DXF, 3D BLOCKS + VIEW POINT + F2, tutorial 001 (the demo).
Details with shot names: "Editing, levels, loading, 3D" below.

**Open:** COPY/MOVE with PC and CUT, MLT (both), SCALE/MIR/ROTAT in copy and move; group MOVE and ERASE CC/GLOBAL; OFSET (odd
result), SECT.; trim, PARAL/ANGLE/DIST/TRIAN; BREAKLINES (no visible effect to see), COOKIE CUT, STRETCH, MOVE POINT, CHANGCOLOR,
TANG, FILLETCIRC, PROJECTION, A SEQUENCE, WINDOW CC; EXPLODE, EDIT TEXT, IMPORT TXT; COPY BETWEEN TABLES (opened); changing
units, PARAMETERS (opened), snap `4`, ortho `7`, midpoint `*`, `,` `+` `-`; LOAD MERGE (unclear), HPGL, DGL, DGI; PLOTTER and
LASERPRINT (no file written); 3D EDITING, the animation (Alt+F2, Alt+F3 showed nothing moving).

**Traps.**
- **A plain number is inches**, not feet, in the INCHA unit: F10 `20` = 20 inches; dimensions print as `1'-8 5/8''`.
- **F10** moves from the *last point placed* (not from where the cursor was last); a click on a menu button counts too, so place a
  point first. It **also places the point** (drawing functions, TEXT, DIMENSION, FILLET, BEVELS). Do not press Return after it
  unless you want a second point in the same spot.
- **Arrow keys jump**, and hooks (`9`) grab only when you press Return, and only if the corner is inside the hook square. A
  cursor one jump (0.625 inch) past a corner gives a dimension of 20.625: `1'-8 5/8''`. Read the two numbers by the cursor.
- **UNDO after MOVE erased the moved rectangle** (`E2`). The manual says moves cannot be undone.
- Typing `2` or `3` when no prompt is up zooms.
- Leave a function with `.` twice (first drops the rubber band). A menu button only reacts after the first is left.
- `1` opens the menu of the current area, `5` changes area (CONSTRUCTION <-> GROUPS). Only the groups area is saved.
- A rectangle, circle etc. is drawn in the construction area; ALLVECTORS makes it a group. TEXT and DIMENSION go straight to groups.
- Default text is size 4 = 6 x 4 inches, huge next to a 20 inch drawing: SIZE > EDIT. After a restart size 5 was 3 x 2 again.
- A loaded drawing can be off the screen (F1 shows all, `6` goes back to the work screen).
- View panning moves the drawing under the cursor; we pressed F4 ("pan on/off" in the help; no message) and Home then stayed put.
- The last screen comes back after a restart (MEMORY.TMP, TABLE1.TMP): delete them before testing a load.

## Worked first drawing (tried, twice; saved, reloaded after a restart)
A 20 x 12 inch plate with a 3 inch radius hole, a label and a dimension. Start with an empty screen, at the construction area.
1. F4 (panning off).
2. `1`, RECTANGLES, `CE 1P` (bottom row). Home, Return (centre). F10, `10` Return, `6` Return. The green rectangle appears. `.` `.`
3. `1`, CIRCLES. Home, Return. F10, `3` Return, `0` Return. `.` `.`
4. `1`, ALLVECTORS (the shapes become one group).
5. `5`, `1`, TEXT, `SIZE` (bottom right). In the table press EDIT on line 5: "Enter the height of character :" `1` Return,
   width `0.7` Return (becomes 0.6875; line 5 is now selected). `.` closes the table.
6. F10, `-4` Return, `-4` Return (from the circle's right point). Type `ROOM1`, Return. `.` `.`
7. `1`, DIMENSION, `OFSET`. Press `9` (hooks). Home, Left 26 times, Down 16 times (the lower left corner), Return. F10, `20`
   Return, `0` Return (this places the second point: no Return after it). Home, Down 22 times, Return: the dimension, with
   witness lines, reads `1'-8''`. `9` again, `.` `.` (shots `b1`, `b2`; run twice, saved as ROOM0004 and ROOM0005).
8. `1`, SAVE FILES, `SAVE`. "Drawing :" `ROOM0002` Return, "Description :" `plate` Return.
   "Saving onto the disk has been completed."
9. Quit, start again. `5`, `1`, LOAD FILES, `NEW`, `ROOM0002` Return ("Resolution of the drawing mm. : .063"). F1: all there.

Steps ran as written (`tools/base.sh`, `tools/dim.sh`). The older ROOM0002 reads `1'-8 5/8''`: there the second point was walked
to with arrows and stopped one jump past the corner, out of the hooks' reach (shot `a3`/`c18` readout `1'- 8 5/8''`).

## Menus (positions on the 640 x 350 picture, for `M:X,Y`)
Construction (`menuC`): ERASE CC 55,48 / PC 160 / CUT 266; ARC/CIRCLE 55,64; W/CROSSING 160; GRPS/CONST 266; COPY RANDOM
y96, LINEAR y112, RADIAL y128 (CC, PC, CUT); MOVE y160; RECTANGLES 55,192; CIRCLES 160; ARCS 266; ELLIPSE 55,208; POLYGONS 160;
CURVES 266; DASHEDLINE 55,224; PROJECTION 160; OFFSETS 266; HATCH CC 55,256; HATCHMULTI 160; GRID 266; ALLVECTORS 55,288;
A SEQUENCE 160; WINDOW CC 266; 3D BLOCKS 266,304. Right: UNDO 481,48; FLASH! S/W 587; PARAMETERS 481,80; COORDINATE 587;
DASH PARAM 481,96; CIRCLE @3D 587; MOVE POINT 481,128; STRETCH PC 587; POINTS&GRP 481,144; CHANGCOLOR 587; EXTENDTRIM 481,192;
BEVELS 587; FILLETCRNR 481,208; FILLETCIRC 587; TANG1CIRCL 481,224; TANG2CIRCL 587; BREAKLINES 481,256; ERASE1SIDE 587;
COOKIE CUT 481,272; BTWEEN 2PT 587; QUICK MENU 481,288; QUIT 587.
Groups (`d4`): ERASE CC 55,48 / GLOBAL 160 / SINGLE 266; COOKIE CUT 160,64; GRPS/CONST 266,64; COPY RANDOM y96, LINEAR y112,
RADIAL y128 (CC, MLT, SNG); MOVE y160; TEXT 55,192; EDIT TEXT 160; IMPORT TXT 266; 3D UTILITY 55,224; VIEW POINT 160; 3D EDITING
266; LOAD FILES 55,256; SAVE FILES 160; LOAD FONTS 266; EXPLODE CC 55,288 / MULTIPLE 160 / PICK 266. Right: COPY BETWEEN TABLES
481,48; CONTROL 481,80; TUTORIAL 587,80; CHANGE 481,96; MANUAL 587,96; REPLACEGRP 481,128; STRETCH PC 587; POINTS&GRP 481,144;
PATTERNS 587; DIMENSION 481,192; AREA-PERIM 587; INFO GROUP 481,208; PLOTTER 481,272; LASERPRINT 587; QUICK MENU 481,288; QUIT 587.
CC = window holding things completely, PC = partly, CUT = cutting at the window, MLT = several picked groups, SNG = one (manual
line 1065 on).

## Checklist
`[x]` tried to completion, `[ ]` open (opened only counts as open).

### Keys
- [x] arrows move the cursor (about 8 px across, 6 down), Return = click, `.` cancel, Home centre
- [x] `1` area menu; twice = status table (`x1`)  - [x] `5` other area  - [ ] `2` / `3` zoom (not checked by picture)
- [x] F10: "HORIZONTAL :" "VERTICAL :"  - [x] F7: an `A` appears by the coordinates, which then count from the drawing's centre
  (`c1`); F10 is still a move  - [x] F1 overview with a white frame, `6` back to the work screen at the frame
- [x] H: on-line manual. Bar: `Press "ESC" to quit,Page up/down,or up/down arrows.Line #:` (`h1`); 16 lines a page
- [ ] F4 pan (pressed, effect only inferred)  - [x] F2 perspective, `6` back  - [ ] Alt+F2, Alt+F3 (pressed, nothing moved), F5, F8, F12
  Insert/Delete, Alt+D, Alt+F, Alt+I, Esc

### Status line
- [x] area or function name  - [x] colours 1-6  - [x] TV01  - [x] LV011 (level)  - [ ] INCHA (a click did nothing)  - [x] clock

### Construction area
- [x] line: with no function, Return, then F10 (or move and Return)
- [x] RECTANGLES. Buttons `NORML ROTAT CONCN DASHD DTDSH 1P 1P CE 1P TOTAL VERTI HORIZ`. Default 1P 1P: two corners. CE 1P:
  centre, corner; F10 `10`,`6` gave 20 x 12 (`d2`). Others not tried.
- [x] CIRCLES. `CE 1P, 1P CE, 2P CE, 3P, CONCN, CENTR, UNDO, SOLID, DASHD, DTDSH`. Centre Return, F10 `3`,`0`: radius 3, drawn as
  straight pieces (`d3`).
- [x] ARCS: clicks centre, +5,0, -5,+5 gave a full circle (test ARC00005); a part arc is open.
- [x] ELLIPSE. `CE 1P, 1P CE, ARCS, CPYAR, CPYEL, CENTR, CONCN, RATIO, ISOMT, UNDO`. Centre, F10 `4`,`2`: an ellipse, visibly
  tilted (`g_ELLIPSE1`); what the second point sets is for the manual to say.
- [x] POLYGONS. `HEXGN, NSIDES, ELIPT, 1P 1P, CE 1P, FIXED, CONCN, RATIO, UNDO, RPEAT`. Default: hexagon, centre then corner
  F10 `4`,`0` (`g_POLYGON1`). Other side counts open.
- [x] CURVES ("PARABOLIC CURVES"): `OPEN CLOSD FACTR UNDO`. Points by Return/F10, `0` ends: smooth curve (`g_CURVE001`).
- [x] DASHEDLINE (`DASHD DTDSH`): start, F10 `10`,`0`: dashes about 2.5 inches (`g_DASHLN01`). DTDSH not tried.
- [ ] PROJECTION  - [x] OFFSETS (WALLS; OFSET gave an odd result)
- [x] HATCH CC: opposite corners of a window round a closed shape; default lines at about 45 degrees, wide spaced (`g_HATCH001`).
  Buttons ANGLE, SPACE, DOUBL, CROSS (manual) open.
- [ ] HATCHMULTI  - [x] GRID: a sample cell (two corners, F10 `2`,`1`), then the far corner (F10 `8`,`4` from there): grid of
  lines (`g_GRID0001`).
- [x] ALLVECTORS: no questions; the shapes now draw dotted in the construction area and solid in the groups area (`r2`, `r3`)
- [ ] A SEQUENCE, WINDOW CC  - [x] 3D BLOCKS
- [x] ERASE, COPY, MOVE, UNDO, EXTENDTRIM, FILLET, BEVELS, BTWEEN 2PT, ERASE1SIDE (limits above)  - [ ] the rest (see Open)
  CIRCLE @3D, FLASH! S/W, QUICK MENU, QUIT
- Quick menu (bottom row): 3DBLK ERASE CUT2P COPY MOVE GROUP RECTN CIRCL ARCS STRCH EXTRM QUIT. CUT2P opens
  "ERASE BETWEEN TWO POINTS" with buttons CONST, GROUP (opened only).

### Groups area
- [x] TEXT: buttons `ROTAT MULTI LEFT CENTR RIGHT MONO WINDW LSPAC CSPAC SIZE`. Click the start point (bottom left), type,
  Return; `.` to leave. The default font is FONT27, drawn as double strokes.
- [x] SIZE table: columns `DIM HEIGHT WIDTH SELECT EDIT PICK`; lines 1-5 = 48x32, 24x16, 12x8, 6x4 (selected), 3x2 (`s1`-`s4`).
  PICK open.
- [ ] EDIT TEXT (opened, pick did nothing), IMPORT TXT
- [x] DIMENSION ("AUTOMATIC DIMENSIONING"): `INLIN OFSET ANGLE ARROW SLASH DOT TRMIN PARAM SIZE`; after INLIN/OFSET:
  `PARAL PERPN AUTO DIAM DECIM ZEROS DUAL HORIZ VERTI UNDO` (PARAL, AUTO, DECIM on). INLIN: two points, dimension on that line
  (`g3`, `i1`). OFSET: two points, then where the line goes (`j3`). Default ends are slashes, much bigger than 1 inch text;
  number in the current text size. UNDO removed the last one. ANGLE, ARROW, DOT, TRMIN, PARAM open.
- [ ] AREA-PERIM, INFO GROUP
- [x] SAVE FILES > SAVE (`r4`, `r5`); submenu `SAVE DXF LIST PATH`, "Current Path : C:\FLASH!\"
- [x] SAVE FILES > DXF: name, then "Keep the group (block) names? (Y/N)" (`r3`). Answer it, or the file stays empty.
  Holds LINE, TEXT, BLOCK/INSERT (dimension ends); units inches.
- [x] LOAD FILES > NEW: replaces what is there (loaded eight files one after another). Submenu `NEW MERGE SCALE DGI DXF HPGL
  DGL LIST PATH` (`r7`).
- [x] SCALE, DXF  - [ ] MERGE (unclear), DGI, HPGL, DGL, LIST, PATH, LOAD FONTS
- [x] MANUAL (same viewer as H; FIND and MAGIC submenus per the text, not tried)
- [x] ERASE SINGLE, COPY SNG, LEVELS (CHANGE), 3D BLOCKS/VIEW POINT, TUTORIAL  - [ ] the rest (see Open)
- Quick menu: 3DEDT VIEWP TUTOR MANUAL ERASE COPY TEXT DIM LOAD SAVE MOVE QUIT

## Editing, levels, loading, 3D (third round; shots in `shots/`)
Submenu buttons are on the bottom row, y=347, x = 52, 112, 172, 232, 292, 352, 412, 472, 532, 592.

### Construction area
- **ERASE CC / PC / CUT**: two window corners; erased at the second one. On an 8 x 4 rectangle with the window round its right side:
  CC took the right edge only (`c1`), PC left only the left edge (`c3`), CUT removed the right edge and cut top and bottom at the
  window (`c4`).
- **GRPS/CONST** ("ERASE CONTENTS OF SCREEN"): `CONST GROUP DO IT`; CONST then DO IT empties the area (`c5`).
- **COPY RANDOM CC** ("COPY WITH CC WINDOW"): window, a point to hold it by, then each place for a copy; `.` ends (`d1`-`d3`).
  `90100 ROTAT +90 180 -90 MIR X MIR Y SCALE C.C. CUT`; `+90` gave a turned copy (`f1`). SCALE asked nothing when pressed (`f2`).
- **LINEAR COPY**: `QTY SPACE UP TO DIRCT DISTN UNDO CC PC CUT`. Window, hold point, SPACE, a point: one copy at once (`g1`).
  QTY `3` Return: three rectangles in all (`g2`). Too far: `# ERROR #  Drawing has been placed outside limits press <CR>` (`f6`).
- **RADIAL COPY**: `QTY ANG ARC UNDO CC PC CUT`. Window, centre point (`g5`), QTY `4`: a copy every 90 degrees (`g6`).
- **MOVE CC**: window, hold point, new place: the original is gone (`E1`). Same buttons as copy. Then **UNDO**: screen empty (`E2`).
- **EXTENDTRIM** ("EXTEND/TRIM/PARALLELS"): `ANGLE PERPN PARAL DIST TRIAN EXTRM - SOLID DASHD DTDSH`. EXTRM (default): pick a
  line beyond its middle, then a point: it reaches to there (`E6`). PERPN: pick a line, then a point: a perpendicular from the
  point to the line (`E7`).
- **FILLET CRNR**: `CENTR CLIP ... UNDO SOLID DASHD DTDSH` (CLIP on). Pick two lines (F10 places each pick),
  `Enter the radius of the fillet :` `1`: rounded corner (`G2`, `G3`). In the file the arc is four lines.
- **BEVELS** ("BEVEL CORNER OF 2 LINES"): `DIST ANG MOD 1 MOD 2`. Pick two lines: cut at once, default distance, no prompt (`H8`).
  Picks with arrows + Return highlighted only the first line; F10 picks worked.
- **OFFSETS** ("OFFSET & WALL THICKNESS"): `THICK UNDO OFSET SECT. WALLS`. WALLS: window round a centre line, `Total thickness :`
  `1`: walls round it (`I1`, `I2`). OFSET, picking the top side of a rectangle, thickness `1`, gave slanted nonsense (`F6`).
- **BTWEEN 2PT** ("ERASE BETWEEN TWO POINTS"): `CONST GROUP`. Pick a line between two crossings (two small squares mark them),
  press again anywhere: that piece is gone (`G7`, `G8`).
- **BREAKLINES** ("BREAK LINES WITH A VECTOR"): two points of a breaker line; nothing visible changes (`G9`).
- **ERASE1SIDE** ("ERASE PART OF A LINE"): two points of a cutting line, a third on one side: what lay on that side of the
  crossed line is erased (`G10`).

### Groups area
- **COPY SNG** ("COPY A SINGLE GROUP"): pick (turns white), hold point, place; a cross follows (`H2`-`H4`). Buttons `90100 ROTAT
  +90 180 -90 MIR X MIR Y ZAXIS CUTIT`. In the file the copy seems to reuse the first group's lines (format.md).
- **ERASE SINGLE**: pick (white), press again: gone (`H6`, `H7`).
- **CHANGE** ("SHOW & CHANGE LEVELS"): `SHOW CHNGE ALL`. CHNGE, pick, `Enter a new level for the group :` `2`: status LV002
  (`M2`, `M3`), and the current level is then 2.
- **LV button** (status line): `Enter the current level number (1-255) :` (`M5`); `11` sets it back (LEVL0003).
- **TV button** (status line): TV02, the other table, empty (`M6`). **COPY BETWEEN TABLES** opens with `90100 ROTAT +90 180 -90 MIR X
  MIR Y` (`M8`), not completed.
- **LOAD > SCALE**: name, `Enter the enlargement factor(Enter=1.)` `2`: loaded twice the size (`K5`, `K6`). Loading shows
  `Resolution of the drawing mm. :  .063`.
- **LOAD > DXF**: name, `Minimum Resolution: .000305 Calculated : .003906 Proceed (Y/N)?:` Return, `Conversion completed!  Number
  of records :  73.` and level LV001 (`K7`, `K8`). The imported drawing was off screen and not looked at.
- **LOAD > MERGE**: asks a name; the merged text showed (`L1`), but the drawing saved after further keys held only the first
  rectangle. Open: retry.
- **PLOTTER** ("PLOT"): `WINDW EXTNT CALC PENS HPGL HPGL2 DMPL FILE`, then `DRAWING SCALE: 1 to 100.000`, `DIM. X : 2.032 mm.
  .080 inch`, `PORT:COM?`, `START`, a pen box per colour (`L4`). Two tries wrote no file.
- **LASERPRINT** ("PRINT ON HP COMP PRINTERS"): `WINDW 8x11 8x14`; after 8x11: `DRAWING SCALE: 1 to 1.069`, `DIM. X : 190.000 mm.
  7.480 inch`, Y 95.000 / 3.740, `COPY # 1`, `START` (`L8`). Not started.
- **EDIT TEXT**: `TOTAL SFONT S.COL S.SIZ EDIT SPACE ALIGN FONT COLOR SIZE` (`I3`). **EXPLODE** CC / PICK: opened only (`I5`, `Z1`).

### 3D, settings, tutorial
- **3D BLOCKS** (construction): `Height from zero : .00000   Enter Parameter : 31.25000`, buttons `ZAXIS HIGHT MATCH TRANS ELEVA
  XY@Z XY EXTRU SLOPE PROFI` (EXTRU on). A CC window round the lines makes the 3D group (`J1`, `J2`).
- **VIEW POINT** (groups): `MAKE CHNGE HIGHT ANGLE`. MAKE, a point, `Height from zero :` `8`, `Vertical rotation of view point?
  (down=negative):` `45`: blue lines show the view (`J3`-`J6`). **F2**: the block in perspective (`J7`); `6` back.
- **PARAMETERS** ("SCREEN PARAMETERS"): `GRID SNAP ONOFF KEY 7 CENTR RESOL ... GRID TXBOX` (`Z3`), opened only.
- **COORDINATE**: `MILLI CENTI METER KILOM INCHD INCHE INCHA FEETD MILES` (`Z4`), opened only.
- **TUTORIAL** (quick menu TUTOR): a list; `Running a tutorial erases the entire contents of the screen!` Press Esc once, enter the
  3 digit number. `001` is the demo: a box `FLASH!: THE MOST EXCITING PC CAD SOFTWARE ...`, `Press any key to continue`; units
  switched to METER (`K2`, `Z5`).

## Status table (`1` twice)
FILE SWAPPING PATH; DRAWING RESOLUTION .06250 Inch.; COORDINATE SYSTEM ARCHITECTURAL; MAXIMUM DRAWING AREA 4096.00000; GRID
SPACING 3.12500; SNAP DISTANCE .62500; TEXT HEIGHT 6.0000, WIDTH 4.0000, FONT27, size 4; CURRENT OPERATOR ARCHI; ORIGINATED BY;
CURRENT REVISION; "FLASH! Copyright 1994 Digitarch, A Durbe, D Tommei & F Farhat".
