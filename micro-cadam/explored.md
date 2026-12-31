# Micro CADAM demo: checklist

## For the writer
(Complete as of the end of round three, 31 Dec 2026. Trust this section over anything older below; details of the newer functions are under "Round three" at the end.)

- **Runs as supplied:** `SET MCADAM= /dMOUSE /c03F8 /s050`, as in the maker's INSTALL.TXT. Only this setting was used. Version: Micro CADAM Cornerstone 1.3C, free demonstration edition, Altium, 1993 (PLOT's title screen says "an IBM company").
- **Tried and worked:** logon; pop-up (F1) and sidebar (Ctrl-F1); PT; all LN ways, multilines; circle, arc, ellipse, spline; corner, chamfer; relimit; show/no show/erase; offset; line type and colour of existing elements; **groups: trap, move, copy, turn, scale, mirror, erase/restore**; **dimensions: horizontal, vertical, aligned, angle, radius, diameter, curve, chain, decimals, moving one**; note with size and angle, changing a note's size; arrow symbol; **a detail page, two dittos of it, changing both**; window scale; point/circle analysis; FL start/call/file/replace/delete/user/text/units/drive/plot data/logoff; DOS menu; DXF out and in; PLOT on the Epson driver; the worked drawing below.
- **Only from the program's texts**, so say so in the guide: auxiliary views, hatch and fill, electrical, sections, symbols other than the arrow, group sets and attributes and stretch, note editing and boxes, tolerances, DATA MANAGER, DEFAULTS.
- **Open (tried, no result):** dimension /TEXT/ (`Invalid edit` for `2.20+-0.01` and `REF`), so no tolerance; base-line dimensioning beyond the first one (the second landed far off screen, `Key space = 8.000`); group turn gave no visible change in three tries before it worked.
- **Not tried:** DATA MANAGER, DEFAULTS, MCINSTAL, MCTEST, CGITEST; FLIP, TRAP OUT, stretch, SETS, ATTRIBUTE; dimension text height, datum, /TOTAL/, /N-S/, /SP/, /SHO/; NT edit/move/general note/box/justify; hatch and fill (no command that hatches a closed shape was seen; the words appear only in the ditto options /NORMAL/FILL/HATCH/, in symbol and note menus); SY shapes other than ARW, making symbols; AV views; OR origin; changing units; WN windows other than 1 and 2 (/1/.../7/, /SET/, /OVRLY/); layers.
- **Idea of the program:** pick a function; its choices are on the bottom line (underlined = active); the second screen line says what it wants; answer by SELECT (left button), INDICATE (middle), typing + Enter, or YN (right button or F2). Coordinates are inches from the origin; at window 1.0 the drawing area shows about 8.5 x 4.9.
- **Traps:**
  - CORNER: key the radius (or YN) before INDICATE, or the shown radius (first time 0 = sharp) is used.
  - NT: key `size,angle` BEFORE indicating; after INDICATE the typing is the note's text.
  - A function opens again in the submenu and modes last used (TY stays in /COLOR/ until /RETURN/; CR stays in arc mode; LN keeps PT-PT; GP comes back in MIRROR or TRANSL until /RTN/).
  - GP: while a group exists only the group is shown, and GP opens with `YN abort`; YN drops the group (the elements stay) and the whole drawing is back.
  - GP: /TURN/ and /SCL/ are chosen at the `Key DX,DY` prompt, after the pivot; /TURN/ clicked at `Sel element / YN end` does nothing.
  - After an arc or line, YN means erase/restore: one press too many removes it (an empty drawing was filed that way).
  - RL /CLOSE/ on a trimmed line makes it an unlimited line across the screen; on an arc made as an arc it did nothing (one try).
  - OR /START/: the first entry is an angle in degrees,minutes,seconds, not a point.
  - Filing a name that exists asks `YN same name`, then `YN replace`: two YN; Enter does not replace. While the file-name prompt waits, the next typing goes into it.
  - Filing under another name: at `Key filename / YN same name`, `name,ext` gave `Bad syntax` (three tries). At the `YN replace` prompt, typing `MIRR` over `PLATE,2` wrote over the first letters only and filed `MIRRE,2`. Naming the drawing at /START/ works.
  - Calling: typing a name works when /CALL/ is underlined; SELECTing /CALL/ again lists the drawings.
  - An INDICATE or click on the bottom menu line or the top lines is not a point in the drawing (a trap corner put there: `No group elements present`).
  - DXF translator: SOURCE/TARGET DRIVE starts at C (the program here is on D). Changing a model name does not change the target file name beside it (slot 1 is pre-filled GARAGE). Empty a field with Home and Delete. A target name left as `...,1PLATE` (with a comma) sent the translator into an endless `UNIT 8? File name missing or blank - please enter file name`; the machine had to be restarted (seen once).
  - DXF out puts a 1-inch title `CAD , DEMO , PLATE  2` on layer 999; DXF in draws it as huge lettering over the drawing.
  - Plot data only works on a filed drawing: `Drawing must be filed before plot data can be used`. Whatever is outside the marked rectangle is not plotted.
  - Typing sent very fast has sometimes stopped registering (first explorer; not seen since with 1-3 s between entries).

### Worked first drawing (for the guide): a plate with a rounded corner, a hole, centre lines, two dimensions and a note
Words in /slashes/ are on the bottom menu line; SELECT = left button, INDICATE = middle, YN = right (or F2). "F1, LN" = press F1, SELECT the square LN in the pop-up. Wait for the second screen line to change before the next entry. Positions are in inches from the origin (centre of the screen, window 1.0).
1. Logon `Key group,user`: type `CAD,DEMO`, Enter.
2. FILES screen: SELECT /START/, type `PLATE,1`, Enter. At `YN remove axis block` press YN (axis arrows go; the origin point stays).
3. F1, LN. SELECT /PT-PT/. Press YN once (`YN chain mode`: each next point continues the line).
4. Type, each with Enter: `-3,-1.5`  `2,-1.5`  `2,1.5`  `-3,1.5`  `-3,-1.5`. The rectangle stands.
5. F1, CN (/CORNER/ is active). SELECT the top line, SELECT the right line (both turn green; prompt `Ind intersect/Sel pt,ln or menu/Key rad = 0.00000`). **Type `0.75`, Enter first**, then INDICATE inside the rectangle near that corner. (INDICATE before keying makes a corner with the shown radius, here sharp; YN `erase corner` undoes it.)
6. F1, CR (/CIRCLE/). Type `-1.5,0,0.5`, Enter: the hole (x,y,radius).
7. F1, LN (still PT-PT, chain off). Type `-2.25,0`, `-0.75,0`, then `-1.5,-0.75`, `-1.5,0.75`: two crossing lines.
8. F1, TY. SELECT /STYLE/, then /CL/. SELECT each of the two new lines, away from their points and crossing: they become dash-dot (weight changes to /L/). SELECT /EXIT/.
9. F1, DM (/HZ/ and /PRIM/ active). SELECT the left edge, SELECT the right edge. Prompt `Sel point / Ind dimension center`, `Key dec plc = 3`: INDICATE below the plate. `5.000` appears green. SELECT /RETURN/.
10. SELECT /RD/ (`Sel circle`), SELECT the corner arc, INDICATE above and right of it: `.750 R`. SELECT /RETURN/.
11. F1, NT. INDICATE above the plate, left (a small circle marks the start; prompt `... / Key note / YN vert`). Type `PLATE, 0.125 THICK`, Enter. (An INDICATE on the menu line does nothing.)
12. F1, FL. SELECT /FILE/, at `Key filename / YN same name` press Enter: `Drawing filed`.
13. After a restart: logon, at `Key filename / YN call` (/CALL/ underlined) type `PLATE,1`, Enter.

## The screen and the mouse
- [x] Line 1: function, `View PV`, `Scale`, `Wdo size, angle`. Line 2: prompt. Line 3: values (`X = ... Y = ...`, `Rad=`), `Det line/point/circle` = what was picked. Then `Id=name  Drv:D Grp:CAD Usr:DEMO` on FILES. Bottom: submenu. (shots sh1, sh4)
- [x] SELECT, INDICATE, YN with the three buttons: PT indicated and keyed, lines between selected points, SH erase and YN restore (sh4).
- [x] F1 pop-up, squares by row: PT LN CR SP / TY EL RL CN OF / GP SY DT DM / AN NT / FL SH AV OR / WN YN. Appears around the cursor; SELECT a square. With it open, SELECT a square; pressing F1 again and then clicking did not work (sh2, sh3).
- [x] Ctrl-F1 toggles pop-up and sidebar; in sidebar mode F1 shows a column at the right that stays: PT LIN CIR SPL TYP ELC RLM CNR OFF GRP SYM DET DIM ANL NTE FIL SHO AUX ORG WDO Y/N (sh5, sh6). Ctrl-F1 again returns to the pop-up.
- [x] Keyboard: digits, letters, `, . -` and Enter.

## Functions
### FL files
- [x] /START/: `Key filename`, `name,ext`; then `YN remove axis block` (arrows at the origin). /CALL/ then underlined: `Key filename / YN call`.
- [x] /CALL/ clicked while underlined: list of drawings by page (`Sel filename / Key page #`), bottom `/FWD/BACK/CALL/DELETE/CHANGE/USER/RETURN/LEV 3/SHOTXT/`; the demo's own samples are in it (marked P) (sh44).
- [x] /DELETE/ in the list: `YN delete / Sel filename`: SELECT the name (boxed), then YN: gone (sh45).
- [x] /FILE/: `Key filename / YN same name` (Enter also files a new drawing): `Drawing filed`. Existing name: `Key filename / YN replace`, bottom `/EXIT/`.
- [x] /USER/: `Key group,user / Sel menu`. /TEXT/: `Key text / YN out`. /DRIVE/: `Key drive`. Opened only; YN returned (sh41).
- [x] /UNITS/: `Sel option / YN return`, `Unit/inch = 1.0000`; UNITS *INCH FEET MM CM METER OTHERS; VIEW CONV 1ST ANGLE *3RD ANGLE; MAINFRAME COMPATIBILITY DIT/SYM TXT NO SCL, *DIT/SYM TXT NORMAL; DIMENSION *STANDARD ISO; HATCH/FILL OFF *ON. /RTN/ (sh41). Options not changed.
- [x] /PLOT/, /LOGOFF/: see "Round two" below
### PT point
- [x] /POINTS/ SPACE DEF PTS GRID. INDICATE, or key `x,y`. Prompt `Key X / Key X,Y / Ind pt / Sel any elem/ YN ers-res` (sh4).
- [ ] SPACE, DEF PTS, GRID
### LN line: `/HORIZ/VERT/PARAL/NORM/ANGLE/PT-PT/MLT/ /LENGTH/UNLIM/CTR (EXT)/`
- [x] HORIZ UNLIM (default): key a Y: a line across the whole screen. VERT: key an X. (sh20)
- [x] PARAL: first a point (key `x,y`, INDICATE or SELECT), then `Sel parallel element`: line through the point, parallel. NORM: the same, at right angles. (sh21)
- [x] ANGLE: point, then `Sel line / Key angle = 0 ,0 ,0` (deg,min,sec): `30` gave a line at 30 degrees. (sh21)
- [x] PT-PT: two points (SELECT, INDICATE or key). `YN chain mode`: each next point continues. Shows X1/Y1, X2/Y2.
- [x] HORIZ LENGTH: key X, then Y, `Key length = ... / Sel any element`, then `Ind direction` (stopped there) (sh22, sh23).
- [x] MLT = MULTILN: `/CONSTR/MOD/PUSH/CNVT/JOIN/SHOW/EXIT/ /AUTO/NOAUTO/`. `Key grid X,Y / YN accept`, `X grid = 0.25 , Y grid = 0.25`; `Sel pt 1 / Ind pt 1`, then points; lines follow the grid, level or upright (AUTO); YN erases the last; /EXIT/ returns to LINE (sh22).
- [ ] CTR, EXT; MULTILN MOD PUSH CNVT JOIN SHOW
### CR circle
- [x] /CIRCLE/: `x,y,r`; or SELECT a centre point and INDICATE a point on the rim. Prompt ends `/ YN arc` or `YN ers-res`.
- [x] Arc: YN at the fresh prompt: `[ Arc mode ]`; point 1, point 2, `Ind point 3 / Sel point 3 / Key radius / YN end`. Three INDICATEs (left, top, right of a circle) drew an arc of three quarters (sh25).
- [x] /ELLIPSE/: `Def point / Sel ellipse` (key `x,y`), `Key major diameter`, `Key minor diameter`, `Sel ln / Key rotation angle` (sh24: -2,-1; 3; 1.5; 20).
### SP spline: `/SPLINE/CONIC/LIN SPL/CONVERT/ /END/`
- [x] `Def point 1`, then points, `Def slope / Def point n`; YN takes back the last; /END/ draws it (sh36, sh37).
- [ ] CONIC, LIN SPL, CONVERT, slopes
### CN corner: `/CORNER/CHAMFER/`
- [x] SELECT two lines (green): `Ind intersect/Sel pt,ln or menu/Key rad = 0.00000`, bottom `/TRIM ALL/TRIM #1/TRIM #2/NO TRIM//CONVEX/CONCAVE/PIGTAIL/`. Key radius, then INDICATE the corner to keep. `Sel element 1 / YN erase corner` (sh9).
- [x] CHAMFER: `Sel line 1`, line 2, `Key length`, `Key angle = 45.000`, INDICATE: cut corner (sh25: 0.5, 45).
- [ ] CONCAVE, PIGTAIL, TRIM choices
### RL relimit: `/ENDS/BREAK/CLOSE/ /NORMAL/CHAIN MODE/`
- [x] ENDS: `Sel element to modify` (near the end to move), `Sel intersecting element / Ind limit`, `YN restore`: the end moves to the indicated place (sh26).
- [x] BREAK (`/NORMAL/BRK AROUND/BRK INSIDE/`): SELECT line, `Sel new element / Ind break`: INDICATE where: two pieces (sh27).
- [x] CLOSE: SELECT a trimmed line: it becomes unlimited (sh29).
### SH show: `/SHO/NO SHO/ERASE/PACK/ERS PTS/SHO DIM/NO SHO DIM/ERS DIM/`
- [x] ERASE: SELECT an element: gone; `YN restore element` (sh4).
- [x] NO SHO: hides it; `YN reshow element`. SHO: shows only the hidden ones, `YN show all`; SELECT those to keep visible again, `YN end` (sh28).
- [ ] PACK, ERS PTS (clicked once, nothing visible), the DIM entries
### OF offset: `/OFFSET/ /NORMAL/CHAIN/ /ONE-DIR/BOTH-DIR/ /NO-REPEAT/REPEAT/`
- [x] SELECT element, `Sel elem / Ind dir`: INDICATE the side, `Key offset = 0.0000, Num = 1.`: `0.4` made a parallel copy 0.4 away (sh27).
### TY type: `/STYLE/COLOR/`
- [x] STYLE: `/SOLID/DASH/CL/PHAN/NC/BRK/ /H/M/L/ /SHOW/RESET/ /EXIT/`: pick a style, SELECT elements (`YN restore`). CL gave dash-dot and weight L; DASH gave dashes (sh12, sh51).
- [x] COLOR: `/ELEM/ /ADD/REMOV/GROUP/TABLE/MODE/ /SIDE ON/SHOW/RESET/RETURN/`: `Sel element / Key color #`; `Color#=1 R,G,B=0 ,99 ,0`, `Mode not active`. 1 green, 2 cyan, 3 red (sh29).
- [ ] PHAN, NC, BRK, H/M looks; SIDE ON table; MODE, GROUP, TABLE
### GP group: `/MIRROR/TRANSL/TRAP/ABORT/SETS/ATTRIBUTE/`
- [x] TRAP: `/STRCH/NOSTRCH/ /TRAP IN/TRAP OUT/RESTORE/MODIFY/WINDOW/`: YN for a rectangle (`Sel point / Ind point / YN rectangle`), two corners, then SELECT /TRAP IN/: only the group shows. /RTN/ (sh30-32).
- [x] TRANSL (copy): `/STRCH/SHOW/WINDOW/COPY/ /PIVOT/MODIFY/MOVE/TURN/SCL/`. SELECT /COPY/ (status line then says COPY, the word turns to NOCOPY); YN (`Sel element / YN end`); `Sel pivot element / YN use origin`: SELECT the origin point; `Key DX,DY`: `-2.5,-1`: a copy there. `Key new DX,DY / Def new DX / YN same DX,DY` for more; /EXIT/ (sh33-35).
- [ ] plain move, TURN, SCL, MIRROR, SETS, ATTRIBUTE (`/ABORT/` shows `YN abort`)
### DM dimension: `/HZ/VT/PR/AN/NM/RD/DM/CV/CHG/SHO/N-S/SP/ /PRIM/BASE/CHAIN/`
- [x] HZ: SELECT two elements, `Sel point / Ind dimension center`, `Key dec plc = 3`, INDICATE: green `5.000`; `Sel elem / Ind ctr / YN erase / Key txt / Sel menu` and `/EXT-LN/OUT-SCL/DECPL/TEXT/JUST/RETURN/` (sh13).
- [x] RD: `Sel circle`: `.750 R`. DM (diameter): `1.600 DIA`. CV: `Sel circle or spline`: length along the curve, `5.027` for r 0.8 (sh14, sh38, sh39).
- [ ] VT, PR, AN, NM, CHG, SHO, N-S, SP, BASE, CHAIN; ISO standard
### NT note: `/NOTE/GEN NOTE/CHG/DISP/PARMS/POSN/ /NO-SPEC/SPEC/ /LH/CTR/RH/FILL/`
- [x] `Sel point / Ind point / Key size,angle / YN large`, `Size = 0.16406 Angle = 0.000`; INDICATE (small circle), `.../ Key note / YN vert`; type, Enter; `YN erase` (sh16).
- [x] size: key `0.4,15` first: larger, turned 15 degrees; stays until changed (sh38, sh51).
- [ ] the other words
### AN analysis: `/PT-ELEM/SECTION/ /REL/`
- [x] PT-ELEM: SELECT a point, then a circle: `X = 2.0000 Y = 0.00000 Radius = 0.80000` (sh38).
- [ ] SECTION, REL
### SY symbol, DT detail, EL electrical
- [x] SY `/SPECIAL/ARW/TRI/RECT/RIVET/DOT/BLN/DLTA/SECT/TXT-LN/`, ARW: `Def pt 1`, two INDICATEs: an arrow, head at the first (sh40).
- [ ] the other shapes. DT opened only: `/START/COPY/STD LIB/SHOW/USE/DITTO/TRANSFER/`, `Detail # = 0 Ditto count = 0`. EL opened only: `/LIBRARY/SCHEMATICS/`.
### WN window, AV views, OR origin
- [x] WN: `/MOVE/SIZE/BOX/TURN/OVRLY/SET/ /1/.../7/PLOT/`, `Ind ctr/Sel any/Key X,Y,size/Key size/YN axis`: `2` shows twice as much (`Wdo 2.0000`), `1` back (sh37).
- [ ] AV opened: `/START/CHOOSE/NO SHO/SHO/2-VU/3-VU/MOV/SCL/ERS/CHGPV/`; START `/ORTHO/TRUE/ISO/RETURN/`, `Sel line of sight / YN section line` (stopped there).
- [ ] OR: `/START/CHOOSE/NEXT/SHOW/NO SHOW/ERASE/`; START `Sel element / Key angle`, then `Def point` (stopped there).

## Round two: DOS side, DXF, PLOT, groups


### DOS menu (m1)
- [x] `MENU` at `D:\MCADAM>`: box `Press <ESC> to exit`: MICRO CADAM CORNERSTONE / MICRO CADAM PLOT / MICRO CADAM DATA MANAGER / DEFAULTS Installation Defaults / DXF - MICRO CADAM to DXF FILE / DXF - DXF FILE to MICRO CADAM / MCINSTAL Installation Setup / MCTEST Configuration Test / CGITEST Graphics Test. Cursor keys and Enter. (`MENU.DAT` also names PLUS, PLOTPLUS, PRETRAN, POSTRAN, parametric design, WHATMEM; their files are not there and they are not shown.)
- [ ] DATA MANAGER (`MCDMN`), DEFAULTS (`MCOPT`), MCINSTAL, MCTEST, CGITEST: not started.

### DXF (x1-x6, x10-x12, i1-i7)
Both menu entries lead to `MICRO CADAM EXTERNAL FILE TRANSLATOR`, `PRESS ANY KEY TO CONTINUE OR PRESS [ESC] TO ABORT`; also `CD DXF` then `MCDXF`. Then `1. MICRO CADAM TO DXF FILE / 2. DXF FILE TO MICRO CADAM`, `ENTER THE NUMBER OF TRANSLATION DIRECTION:` (1). Bottom: `ARROW KEYS - UP/DOWN  PRESS:[F10] TO CONTINUE  [F1] FOR HELP  [ESC] TO ABORT`. After F10 on the form: `Do you want to save your changes? [Y/N]` (keeps the entries as defaults; N used).
- [x] Out, `MICRO CADAM TO DXF FILE`: SOURCE DRIVE (C), MICRO CADAM GROUP (CAD), USER (DEMO), OVERWRITE DXF(Y/N) N, BLOCK NAME METHOD (1/2/3) 3, TRANSLATE NOSHOW ENTITIES N, SUPPRESS ELEMENT COLOR N, then 10 lines `MICRO CADAM MODEL NAMES -> TARGET DXF FILE NAMES`. Gave `Verifying the MICRO CADAM model: ...`, `EXTRACTING MICRO CADAM DRAWINGS...`, `TRANSLATING FILES...`, `PROCESSING COMPLETE.`; files in `\MCADAM\DXF\NAME.DXF`; ten drawings in one run worked. Logs `ERRLOG`, `MCERRLOG` there.
  - In the DXF: layer = view name (PV); LINE, ARC, CIRCLE, TEXT; linetypes CENTER/DASHED; dimensions as blocks `*d1`...; an ellipse as INSERT of a unit-circle block `ELLIPSE`; a spline as POLYLINE; points are left out; title text on layer 999.
- [x] In, `DXF FILE TO MICRO CADAM TRANSLATOR`: TARGET DRIVE (C), GROUP (CAD), USER (DXF by default, set to DEMO), OVERWRITE MODELS (Y/N) N, EXPLODE DIMENSIONS (Y/N) N, CONVERT POLYLINES TO LINES (Y/N) N, then `DXF FILE NAMES -> MICRO CADAM MODEL NAMES` (pre-filled `DXFSAMPL` -> `MICROCADAM 1234`). Files are taken from `\MCADAM\DXF` without `.DXF`; model as `name,ext`. Gave `New drawing started CAD ,DEMO ,DXFIN 1`, `PROCESSING COMPLETE.`. Our small DXF (line, circle, arc, text) and our exported plate both opened in the program as drawn; centre lines and dimensions survived the round trip.

### PLOT (p1-p20)
- [x] In the program, on a called drawing: FL, /PLOT/ -> `Sel menu`, `/PLOT DATA/ /RTN/`. /PLOT DATA/: `Sel load pt / Ind load pt` -> INDICATE one corner; `Def opposite corner / Sel menu` -> the other; a box appears, `Redefine corner / YN end`; YN; `Key scale = 1.0000`: `1`; `YN accept / Sel menu`; YN. A table: ANGLE = 0 0 0, LOAD POINT X = 3.39356 Y = -2.29724, SCALE = 1.00000, NOTE SCALE = 1.00000, HEIGHT = 4.48197, WIDTH = 6.88666, SCALED HEIGHT, SCALED WIDTH; `Drawing must be filed before plot data can be used`; `/ANGLE/LOAD PT/SCL/NOTE SCL/HEIGHT/WIDTH//ERASE/FILE/RTN/`. /FILE/ goes to `Key filename / YN same name`; file it (YN, then YN replace: `Drawing filed`). (ANGLE, LOAD PT, SCL, NOTE SCL, HEIGHT, WIDTH, ERASE not tried.)
- [x] FL /LOGOFF/: `YN logoff` -> DOS prompt.
- [x] `PLOT` at DOS (menu: MICRO CADAM PLOT): title `MICRO CADAM PLOT`, `Key group,user`: `CAD,DEMO`. Then `PLOTTING`, `Key filename / YN call`, `/CALL/USER/DRIVE/LOGOFF/`. Typed `PLATE,2` Enter: the box goes blank and the plot is sent at once, no further question. Printer: `DEVICE=...EPSON100.SYS` in CONFIG.SYS with `SET EPSON100=LPT1`; QEMU's parallel port went to `lpt.out`: 31606 bytes of ESC/P graphics, the plate at 1:1 (5.000 is 5.0 in on the page). Plotter drivers (HPGL etc. in `\MCADAM\DRIVERS`) not tried.

### GP groups, second look (g0-g7)
- [x] /TRAP/: `/STRCH/NOSTRCH/ /TRAP IN/TRAP OUT/RESTORE/MODIFY/WINDOW/ /EXIT/`, `Sel point / Ind point / YN rectangle`: YN, INDICATE two corners, `Redefine corner / Sel menu`, SELECT /TRAP IN/: the prompt returns, `/RTN/`. In /MIRROR/ the trapped lines then showed green.
- [ ] /MIRROR/: `/START/SHOW/RESET/REFLECT/FLIP/MODIFY/ /RTN/`, `Sel mirror line 1`; SELECT a line: `YN mirror line 2 / Sel any element / Sel menu`. SELECT /REFLECT/ after that, having been to another GP submenu in between: `No group elements present - Sel /START/`. No mirrored copy made.
- [ ] /TRANSL/: `/STRCH/SHOW/WINDOW/COPY/ /PIVOT/MODIFY/MOVE/TURN/SCL/ /RTN/`, `Sel element / YN end`, state line `NOSTRCH, RESET, VIEW, NOCOPY`. With /MOVE/, keying only `180` gave `DX = 180.00`, `Key DY / Ind DY / Sel point`. No move, turn or scale completed.

## Test drawings
See `testdata/README.md`: the drawings of both rounds, DXF files both ways, one plot file.

## Round three: drawing functions
All [x] were seen on screen.

### GP groups (menu /MIRROR/TRANSL/TRAP/ABORT/SETS/ATTRIBUTE/)
- [x] Trap (g2, g3): F1, GP, SELECT /TRAP/: `Sel point / Ind point / YN rectangle`. YN; `Sel corner pt / Ind corner`: INDICATE; `Sel opposite point / Ind opposite corner`: INDICATE; `Redefine corner / Sel menu`: SELECT /TRAP IN/; SELECT /RTN/. The group turns green and the rest is hidden. Only what lay wholly inside was seen taken. To drop a group: at `YN abort` press YN.
- [x] Move (g4): SELECT /TRANSL/: `Sel element / YN end`, bottom `/STRCH/SHOW/WINDOW/COPY/ /PIVOT/MODIFY/MOVE/TURN/SCL/ /RTN/`, state `NOSTRCH, RESET, VIEW, NOCOPY`. YN; `Sel pivot element / YN use origin`: YN; `Key DX,DY / Key DX = 0.0 / Ind DX / Sel pt or ln` (/MOVE/ active): type `1.5,0`, Enter: moved. Then `Key new DX,DY / Def new DX / YN same DX,DY`; /EXIT/, then /RTN/.
- [x] Copy (round one): as move, with /COPY/ selected first.
- [x] Turn (g12): at the `Key DX,DY` prompt SELECT /TURN/: `Sel lever elem / Key ang = 0 ,0 ,0`: type `30`, Enter: the group (whole plate and its dimensions) turned 30 degrees about the origin. /EXIT/, /RTN/, YN.
  - Three earlier tries (g5-g10; circle and two centre lines at the origin, trapped before a move) showed `Key ang = 30` and no change on screen; cause not found.
  - [ ] Lever way: SELECT a line gave `Det line`, `Ind end / YN element center`, then `Sel line`; not completed (g9).
- [x] Scale (g11): same place, /SCL/: `Key scl = 1.0000`: `2` doubled it about the pivot at once; `0.5` halved it again.
- [x] Mirror (g13-g16): trap; SELECT /MIRROR/: `Sel mirror line 1`, bottom `/START/SHOW/RESET/REFLECT/FLIP/MODIFY/ /RTN/`. SELECT a line that belongs to the group (only the group is shown; /SHOW/ did not bring the rest back): `Det line`, `YN mirror line 2 / Sel any element / Sel menu`. SELECT /REFLECT/: a mirror image is added, the original stays; `YN erase / Sel START`. /RTN/, YN to drop the group.
  - [ ] FLIP
- [x] Erase (g18, g19): with a group made and GP at /RTN/ level, F1, SH (/ERASE/): `Sel any element / YN erase group`: YN: the group is gone; `YN restore group`: YN brings it back.

### Filing under another name (g17-g20)
- [x] See the trap in "For the writer".

### DM dimensions (d1-d11), submenu `/HZ/VT/PR/AN/NM/RD/DM/CV/CHG/SHO/N-S/SP/ /PRIM/BASE/CHAIN/`
After placing any: `Sel elem / Ind ctr / YN erase / Key txt / Sel menu`, `/EXT-LN/OUT-SCL/DECPL/TEXT/JUST/RETURN/`; SELECT /RETURN/.
- [x] /VT/: `Sel point / Sel line / YN datum`: SELECT the bottom line, `Sel point 2 or line 2`: SELECT the top line, `Sel point / Ind dimension center`, `Key dec plc = 3`: INDICATE to the right: `2.200`.
- [x] /DECPL/ on it: `Key decimal place = 3`: `2`, Enter: `2.20`.
- [ ] /TEXT/: `Key text`: `2.20+-0.01` and later `REF` gave `Invalid edit`.
- [x] /PR/ (aligned): `Sel orientation line / Sel pt 1 of pt-pt`: SELECT the slanted line; `Sel point 1`, `Sel point 2`: SELECT its two ends; INDICATE: `1.414`.
- [x] /AN/: `Sel line / Key angle type or dec plc = -3`: SELECT the slanted line, `Ind end / Sel line 2`: SELECT the right edge; INDICATE: `315°0'0"` (the large angle; how to get the small one not tried).
- [x] /DM/: SELECT circle, INDICATE: `1.200 DIA`.
- [x] /CHG/ (move): `Sel dimension`: SELECT it: `Det STD dimens`, `Sel new dimension / Sel or Ind dim ctr / Key txt / Sel menu`: INDICATE: it moves there.
- [x] /HZ/ + /CHAIN/: SELECT left edge, SELECT the circle's centre point, INDICATE above: `1.300`; SELECT the right edge: `2.700` in line with it; `/TOTAL/` appears (not tried).
- [ ] /HZ/ + /BASE/: `Key space = 8.000`. Left edge, right edge, INDICATE below: `4.000`. Then SELECT a point: the next one was drawn far below the screen; YN erased it. Keying `0.4` as the space was accepted but no second base dimension was made afterwards.
- A point at a corner where the top and slanted lines meet did not register as `point 2` twice (prompt stayed).

### NT notes (d12-d14)
- [x] F1, NT; INDICATE the start; `Key note`; type, Enter. Then `YN erase / Sel or Ind pt / Sel note / Key size,ang`, `Size = 0.16406 Angle = 0.00000`; INDICATE again for another note below. `0.3,0` typed after INDICATE became the text.
- [x] SELECT /CHG/: `Sel note`, `/EDIT/MOVE/SIZE/ANGLE/SMALL/LARGE/JUST/FIT/ /NO-SPEC/SPEC/ /RTN/`. /SIZE/, SELECT the note at its start, type `0.4`, Enter: `Size = 0.40000`, the note grows.
- [ ] EDIT, MOVE, ANGLE, BOX, GEN NOTE, more lines in one note

### DT details and dittos (d12-d15)
- [x] F1, DT: `Sel menu / Sel ditto`, `Detail # = 0 Ditto count = 0`, `/START/COPY/STD LIB/SHOW/USE/DITTO/TRANSFER/`. SELECT /START/: a new detail page (top line says `Detail`), `Detail # = 1`, `Sel ditto / Key detail #`, `/FWD/BACK/PIVOT/LEVER/USE/DITTO/RESET/COPY/ERASE/TRANSFER/RTN/`. Draw there with the usual functions (F1, CR, `0,0,0.5`).
- [x] Place: F1, DT, /RTN/ (back to the view), SELECT /DITTO/: `Key X,Y / Sel pivot / Ind pivot / YN key det #`, `/SHO DIT/SHO FIL/SHO XH/RESET/NORMAL/FILL/HATCH/DITTO/RTN/`. Type X, Enter, `Key Y`, Y, Enter (or `x,y`): the detail appears there; again for a second: `Ditto count = 2`; `YN erase`.
- [x] Change both: F1, DT, /RTN/, SELECT /SHOW/ (the detail page), `Key detail #`: `1`; draw a line; F1, DT, /RTN/: both dittos show the line.
- [ ] making a detail from elements already in the view; /USE/, /COPY/, /STD LIB/, FILL, HATCH
