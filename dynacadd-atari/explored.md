# DynaCADD 2.04.06 (Atari ST): what has been tried

## For the writer (read this first)
**Finish and write stage done (Sonnet, 29 Dec); `new/guide.md` is written. What follows in this block wins over the older text. See `review.md`.**
- [x] File: Save Part As (wrote X4B), Save Default (writes CONFIG/SEEDLC.DWG), Save Macro (MACRODEF.INF), List Ascii (showed README.200), Memory Status, Background Output (priority box, then *.PFL selector). Database Sort: clicked, showed the same box as Memory Status (not certain). Merge Drawing, Clear, Restore: confirm boxes seen, not carried out. Shots f_s10 to f_s22.
- [x] Color Palette ("SET COLOR PALETTE") and Paper Color ("SELECT COLOR") opened, nothing changed.
- [x] GCP finished with GCPVIEW (name TILT, click Iso view): listed in the GCP menu and still there after restart. GCPPLANE with typed positions added nothing (twice).
- [x] Revolve: REVANG 360, REVNCOPY 8, REVNMESH 1; 8 faces, 8 lines, 2 arcs (testdata/revolve). Sweep: the typed command did not register (once); open.
- [x] Fillet: see review.md and the guide.
- [x] Dimension needs a right click after its last position.
- [x] FontEdit starts by double click (menus read); CVG2DEF.TTP ("Calamus CVG to DynaCADD DEF 2.0") opens the parameter box; with none it ends.
- [x] Native X4 reopened after restart (testdata/pictures/extrusion-native.png).

Three explore sessions. Status: nearly all everyday commands tried. **The "did not work" results of session 2 (multiple copy, scale, stretch, array, offset, divide, trim-increment, figure insert, fillet) were lost keystrokes on a busy computer; all of them ran in session 3.** Where session 2 below says otherwise, this section wins. The Amiga 2.04 guide (`programs/dynacadd-amiga/new/guide.md`) matches closely. No manual on the disks; `CONFIG/HELP.DAT` is the help (quote it as such). The missing-key dialog never appeared.

**General way of working (tried)**
- Type the command words, each followed by a space. The pad lights the icon of the running command and the bottom line says "Select a 2D Location..." / "Select a 2D Entity..." / "Select a 3D ...". No lit icon = the command did not arrive: type it again.
- A command that needs a number (NX, INCX, PROJDEPTH, DISTANCE, DIVNDIV, TRIMINC, FILRAD) opens a calculator at the top left: type the digits, Return. Numbers are in drawing units (cm on a cm sheet).
- Positions: click, or Return, type `x,y[,z]`, Return. Entities: click them (they turn dotted). `;` ends the selection.

**Exact order, by command** (all tried on a cm sheet, results read from the saved file)
| Command | Order | Seen |
|---|---|---|
| Multiple copy | `TRANSFORM TRANSLATE TRANMCOPY`; click object; `;`; from position; to position; `;`; next to position; `;` ... right click to leave | circle (12,16): copies at (12,12), (12,8). Third pad icon lit, and the face toggle (TRANSFACE) beside it |
| Scale | `TRANSFORM SCALE`; click; `;`; from; to; `;` | circle r 1 at (12,12), from (13,13) to (14,14): r 2, same centre |
| Stretch | `TRANSFORM STRETCH`; click; `;`; from; to; `;` | line (2,18)-(6,18), from (6,18) to (8,18): (0,18)-(8,18). A ratio about the middle of the selection, **not** a displacement as the Amiga guide words it (one try; help also says ratio) |
| Array | `TRANSFORM ARRAY NX`; 3 Return; `INCX`; 3 Return; click; `;` | 3 circles at x 12, 15, 18: NX counts the original. Pad: IX, X count, IY, Y count, IZ, Z count |
| Offset | `TRANSFORM OFFSET DISTANCE`; 1 Return; click; `;`; position on the wanted side (copy appears at once) | line y=6, side (14,5): new line y=5 |
| Divide | `TRANSFORM DIVIDE DIVNDIV`; 3 Return; click; `;` | line 12..18 became three 2 cm lines (screen looks unchanged) |
| Trim by increment | `TRANSFORM TRIM TRIMINC`; 1 Return; click near the end to move; `;` | 12..18 became 12..19 |
| Fillet | `INSERT FILLET FILRAD`; 1 Return; click line 1; click line 2 (with crossing lines it ran only after `;`) | radius 1 cm arc. **Both tries kept the wrong sides**: lines (2,8)-(2,3)-(8,3) picked at (5,3), (2,6): arc centre (2.98,2), box "An error has occured while trying to Trim the selected line. Trim not performed." Crossing lines picked at (25,12), (22,15): arc centre (21,11), lines cut to stubs. Tell users to check, and UNDO (UNDO button not tried) |
| Insert figure | `INSERT SUBFIG`; selector: type name **with extension** `sq.fig`, Return; position | square placed, stored as one group. Without `.fig`: "An error has occured while attempting to open the selected file. No figure has been selected." Pad: ROTN, X, Y, Z scale (not tried) |
| Active layer | `EDITLAYER SELLAYER`; box "Layer :" 5 Return | layer 5 active **and every other layer switched off** (help says so; SELLAYERT does not) |
| Name layer | `EDITLAYER LAYERNAME`; box "Layer :" type name, Return | names the current layer (table showed 005 named `5`) |
| Layer on | `EDITLAYER LAYERON`; 0 Return; F8 | layer 0 back |
| Copy to layer | `EDITLAYER COPYLAYER`; 7 Return; click; `;` | copy on layer 7, original stays |
| Lock layer | `EDITLAYER LAYLOCK`; 0 Return | DELETE of a layer 0 circle then did nothing |
| Macro | `CREATE DEFMACRO`: box "DEFINE MACRO", letters A-Z, "Control+", text lines, OK / CANCEL; click letter, Esc to clear, type `INSERT CIRCLE ` (final space), OK; run with Ctrl+Z | circle command started. Shipped: A = `INI E DEF CVIEWS .25 X5 Y4,;RO AX -55 AY 0 AZ 45 X5 Y4,;` (3D view set-up); B = a long revolve demo (`I L Z1 Y0,Z0 ... REVA 360 REVN 36 ... HIDEF`; started from 2D it stuck at coordinate boxes) |
| DEF / 3D2 in | Alt+X; `DEF In` (or `3D2 In`); selector: name with extension, Return | DEF brought the 3D model and both views; 3D2 switched to 3D and showed the model from the top. Needs an active drawing |
| Views | `EDITVIEW DEFVIEW`; position of model 0,0; two window corners | dashed frame with axis arrows. For another direction: `EDITVIEW DEFVIEW CVIEWGCP` opens "SELECT GEOMETRIC CO-ORDINATE PLANE" (Top, Front, Right, Bottom, Rear, Left, Iso, CANCEL), click one, then the three positions |
| Extrude | `INIT3D` (button shows 3D); `INSERT LINE`, positions `1,1,0` `5,1,0` `5,4,0`, right click; `TRANSFORM PROJECT PROJDEPTH`; 2 Return; `PROJFACES`; click both lines in the Top view; `;` | two faces 2 cm high, seen in the Iso view |
| Hidden lines | `EDITVIEW HIDEFACE` | both views redrawn with hidden lines at once; frames and axes go until a redraw (F8) |
| New GCP | `CREATE DEFGCP`: box "INPUT 8 CHARACTER NAME" opens at once (further words typed go into the name), OK; then pick a method icon (4) and positions | **not finished**: GCP menu still "Empty" |
| Plot to a file | `OUTPUT PLOTTER`; dialog; click `PLOT`; selector `*.GEM`, type name, Return | `PLT.GEM` in the part's folder (`testdata/plot-gem`) |
| PostScript | see session 2; rendered with Ghostscript after adding `%!PS`: correct, turned 90 degrees because Rotate is on | `testdata/pictures/postscript.png` |

**Menus (session 3, screenshots `m_*.png`)**
- File: Save Part (S), Save Part As.., Save Default, Save Macro / Merge Drawing (M), File Transfer (X) / Clear, Restore / Database Sort, Memory Status / List Ascii (K), Background Output, Quit (Q).
- Set-Up: Drawing (N), Dimension (D) / Track/Grid/Axis / Pen Indexes (P), Pen Style / Layers (L), Hatch Pattern, Hidden Line / Color Palette, Paper Color (Z).
- Tools, ticked by default: Frame F, GCP J, Drawing Origin O, Tracking T, Help Messages H, View Clipping V, Rubber Band R, Full Crosshairs C, Screen Buffer, Inheritance I. Unticked: Grid G, Axis A, Graphics Y, Close Curve W, Text Boxed B, Printer Echo E.
- Images: 16 "Empty". GCP: Top (ticked), Front, Right, Bottom, Rear, Left, Iso, then "Empty".

**Dialogs (session 3; opened and closed with Return, settings not changed; * = highlighted)**
- Dimension, "DEFINE DIMENSION PARAMETERS": ARROWHEAD*, CIRCLE, SLASH; ARROWS IN*, OUT; ARROW FILL*, OPEN; TOL. ON, TOL. OFF*, SET LIMITS; LIMITS*, VARIATION1, VARIATION2; ARCH, DECIMAL*; IN LINE*, ABOVE, BELOW; UNIDIRECT*, ANGLED, ALIGN; LEAD ZERO(S), TRAIL ZERO(S), D.M.S., DEG.*; ABB'R, 000,00, 000.00*; SUPPRESS ARROW 1, ARROW 2, EXTNSN 1, EXTNSN 2, TEXT; SET GLOBALS; PREC 0-9 (3*); VIEW ECHO 1-4; OK.
- Track/Grid/Axis: Abs. Cartesian*, Rel. Cartesian, Abs. Polar, Rel. Polar; Grid-X, Grid-Y, Axis-X, Axis-Y (1.0000000), each pair with Major and X:04 Y:04; OK.
- Pen Indexes, "SELECT CURRENT PEN PARAMETERS": colours 1-9 A-F, Weight 1 2 3, style CONTINUOUS with arrows, three Set buttons, OK.
- Pen Style: Style Name CONTINUOUS, arrows, Global Line Scale 1.00000000, Local Line Scale 1.00000000, Line Index 0, Load, Save, Cancel, OK.
- Hatch Pattern, "SELECT HATCH PATTERN": preview with two arrows, OK.
- Hidden Line, "HIDDEN LINE PARAMETERS": Generate Entities, Display All Entities, Blended Planes, HIDE VIEW 1-4, OK, Cancel.
- Plotter, "CHANGE CURRENT PLOTTER PARAMETERS": "Plotter : GEM Metafile"; PLOT EXTENT Drawing, View, Window, Dbase*; PLOT SCALE None, Drawing, User, Best Fit*; PAPER SIZE A* B C D E MAX AA-AE A4-A0; Save, Config, Mirror, Rotate, Inquire, Disk*; pens 1-F speed 16; Serial*, Parallel; Cancel, PLOT.

**Supplied programs**
- INSTALL.TOS: "DynaCADD Hard Drive Installation Utility / Version 2.00 / Copyright (c) 1991 by Ditek International / All rights reserved / Install Version (T)-TT (S)-ST [B]-Both :" (not answered).
- FONTEDIT.PRG and CVG2DEF.TTP (no arguments): autostarted with 45 s wait, both left the bare GEM desktop. Open; not tried by double-click.
- MAKEPLOT.PRG, 150_200.PRG: see "Bundled programs" below.

**Still open:** fillet sides; finishing a GCP; revolve, sweep; FILDIA/CFIL, TRIMONE/MULTI/DIST, DIVLOC, EQUIDIST, ALIGN, offset paths, MASK, BURNVIEW, text changes, groups, pictures (DEFIMAGE); layer off/unlock/colour/style; the other EDITVIEW commands; File entries other than Save/Transfer/Quit (not opened); Color Palette, Paper Color; DXF 3D in, Merge; OUTPUT PRINTER/POINTFILE, plotting to a real plotter.

**How the transform commands are worked (the main trap)**
- Type the command, click each entity, `;`, give the positions, then `;` or right button **again** to carry it out. Until then the positions only show as small x marks. A new command cancels it.
- Move, rotate, mirror and scale remove the original by default. The help: "Transform:COPY" in the Tools pad keeps originals. TRANCOPY keeps it.
- Trim moves the end nearest the click.

**Other traps**
- Each newly activated sheet starts with the defaults (inches). Set units, size and scale after activating it.
- Making a new part while a drawing is open: the drawing selector may not come up by itself ("No Drawing currently active. Please activate a Drawing."): Ok, then `Activate Drawing...`.
- "Activating a new Part will abort any changes to the current Part which have not been filed." (Ok / Cancel), seen right after a save too.
- The active layer is saved with the sheet.
- TRANSFORM MODIFY CHAPEN: a row is applied only when its `Set` button is highlighted.
- Text Editor: keypad Enter accepts, Return starts a line, Undo cancels (help; Enter tried).
- F10 zooms out (not redraw); F8 fits the sheet.
- PostScript output has no `%!PS` first line.
- Key: dialog "Protection Key Missing / 1) Turn Computer Off. 2) Install DynaCADD Key. 3) Turn Computer On. / Good Bye" is in `DYNACADD.RSC`; never appeared in four sessions. `README.200`: the cartridge dongle "has now been replaced with a joystick port key".

**Differences from the Amiga 2.04:** English; Alt+letter where Amiga uses Right Amiga; GEM menus drop on hover; text accepts with keypad Enter; transfer offers DEF, DXF, 3D2 (Imagine and Sculpt greyed; no LightWave/VideoScape/Caligari); File menu has Save Macro; header `DYNACADD2.0`, records 8 bytes longer (format.md). The Amiga guide's measured rectangle/area and German captions do not carry over.

## How things went (shots in `~/work/dynacadd-atari/run/shots`)
`[x]` done to completion here, `[ ]` open.

### Start and drawing setup
- [x] Autostart box "Do you wish to continue with the previous session..." : `Auto`, `No`, `Exit`, plus `Graphics Card` / `System Color` (not tried). `No` opens "MODIFY CURRENT DRAWING PARAMETERS" (`params.png`).
- [x] Activate Part / Activate Drawing (GEM item selector, `*.PRT`, `*.DWG`; type a new name). A new part defaults to C:\DYNACADD.
- [x] Units Inches, cm chosen (also Feet, Yards, Miles, mm, m, km). Size A4 (also A-E, AA-AE, A3-A0, W, H). Default 34 x 22 in. Scale D: and A: rows.
- [x] F8 fit sheet (F10 zooms out). [ ] F1-F7, F9 (from help: LOC END ORG INT BYDIG BYWIN BYPWIN ... DZWINDOW).

### Menus (from `DYNACADD.RSC`; letter = Alt shortcut shown)
- [ ] DynaCADD: DynaCADD... (About: tried in the save test), 6 accessory slots.
- File: [x] Save Part (S): box "Saving the current Part will overwrite any existing files..." SAVE / Cancel. [x] File Transfer (X). [x] Quit (Q) (save test; box QUIT / SAVE / CANCEL). [ ] Save Default, Save Macro, Clear, Restore, Merge Drawing (M), List Ascii (K), Save Part As.., Database Sort, Memory Status, Background Output.
- Set-Up: [x] Drawing... (N). [ ] Dimension... (D), Track/Grid/Axis..., Pen Indexes... (P), Hatch Pattern..., Pen Style..., Layers... (L), Color Palette..., Paper Color... (Z), Hidden Line....
- [ ] Tools: Frame F, GCP J, Drawing Origin O, Grid G, Tracking T, View Clipping V, Rubber Band R, Printer Echo E, Text Boxed B, Inheritance I, Help Messages H, Screen Buffer, Axis A, Graphics Y, Close Curve W, Full Crosshairs C.
- [ ] Images (defined pictures). [ ] GCP: Top, Front, Right, Bottom, Rear, Left, Iso, custom.

### Insert (typed; prompt "Select a 2D Location...")
- [x] `INSERT POINT` two points. [x] `INSERT LINE` chain, right click ends. [x] `INSERT BOX` 2 corners (4 lines). [x] `INSERT CIRCLE` centre, rim. [x] `INSERT ARC` centre, start, end: counterclockwise. [x] `INSERT ELLIPSE` centre, major, minor. [x] `INSERT POLYGON` centre, point: hexagon. [x] `INSERT SOLID` 3 corners, right click (a second right click was also given). [x] `INSERT TEXT TEXTLOC` (`text.png`); `TEXTHEI`, `TEXTWID` open the calculator. [x] `INSERT SECTION`, `BYWIN`, right click: 13 lines around a circular hole (`h7.png`).
- [ ] Fillet, elliptical arc, sfigure, pfigure, hatch pattern, line options (ortho, vertical, horizontal, perpendicular, parallel, tangents, angle, length), circle/arc options, polygon options, text modifiers.

### Curve
- [x] `CURVE BEZIER`, `CURVE BSPLINE`: 4 control points, right click (`curves`/`text.png`). [ ] convert, break, join, modify, close.

### Dimension
- [x] `DIMENSION DIMHORI`, `DIMVERT`, `DIMLOC`: two points, then line position (`dim2.png`). Values with 3 decimals.
- [ ] DIMLINE, radius, diameter, chains, baselines, centre lines, leader, angle, settings.

### Transform, first session
- [x] `TRANSFORM MODIFY CHALAYER`: box "Layer :" + OK/Cancel, typed 5, then select, right click. [x] `TRANSFORM MODIFY CHAPEN`: "SELECT CURRENT PEN PARAMETERS" (colours 1-9, A-F; weight 1-3; style arrows), OK, select (the line turns dotted), right click.

### View, 3D
- [x] `EDITVIEW DEFVIEW`: origin, then right click for full sheet. Draws axis arrows. [x] `INIT3D` switches to 3D (button shows 3D). [x] `INSERT LINE` x,y,z and `INSERT FACE` 3 corners.
- [ ] other EDITVIEW commands, hidden line, GCPs, project, revolve, sweep.

### File Transfer box
- [x] DEF Out : 3.0, DXF Out : 2D, DXF Out : 3D, 3D2 Out (selector, type a name; extension added). [ ] DEF In, DXF In 2D/3D, 3D2 In, Merge. Imagine and Sculpt 3D greyed.

## Second session (shots in the same folder; names given)

### Transform (sheet cm, A4; results checked in the saved `.DPT`; sets `testdata/edits-before` and `edits`)
- [x] `TRANSFORM TRANSLATE TRANMOVE`: line (2,18)-(5,18), from (2,18) to (2,17): now (2,17)-(5,17). `t_move.png`.
- [x] `TRANSFORM TRANSLATE TRANCOPY`: (7,18)-(10,18), from (7,18) to (7,17): both lines. `t_copy.png`.
- [ ] `TRANSFORM TRANSLATE TRANMCOPY`: from (25,8) to (25,7): the line moved, the original was gone, and a third position did nothing (tried twice; the pad still showed the first icon, Move). Help: copies to loc #2, #3 ... with `;` after each. Retry by clicking the third icon of the pad.
- [x] `TRANSFORM ROTATE` (default 90 degrees): (18,16)-(21,16) about (18,16): now (18,16)-(18,19), anticlockwise, original gone. Icons `INC angle`, `# COPY` (help: ROTANG, ROTNCOPY), not tried. `x1`-`x5.png`.
- [x] `TRANSFORM MIRROR`: (24,16)-(26,18), mirror line (27,16)-(27,19): now (30,16)-(28,18), original gone. `t_mirror.png`.
- [x] `TRANSFORM TRIM TRIMINTOF`: see above. `b1.png`.
- [x] `TRANSFORM TRIM TRIMCORNR`: (24,11)-(26,11) clicked x=24.5 and (27,12)-(27,14) clicked y=13: became (26,11)-(27,11) and (27,12)-(27,11).
- [ ] `TRIMINC` (typed 1, Return, click, `;`): nothing changed. Pad icons: ONE, CRNR, INTOF, multi, two distance icons. `b2.png`, `c6.png`.
- [ ] `TRANSFORM DIVIDE DIVNDIV` (typed 3, Return, click, `;`; twice): line not divided. No number box was seen. `b3.png`, `c1.png`.
- [ ] `TRANSFORM OFFSET DISTANCE` (1, click line, `;`, (10,5.5), `;`): no new line. `b4.png`.
- [ ] `INSERT FILLET FILRAD` (typed 1, two lines clicked, `;`): an arc of radius 2.54 cm (1 inch) was stored at centre (4.54,5.54) for the lines meeting at (2,3); the lines were not trimmed. Once. No number box seen.
- [x] `TRANSFORM MODIFY CHARAD`, type 2, Return: circle radius 1 to 2 (drawing units). `b5.png`.
- [x] `DELETE`, click, `;`: line removed. `b5.png`.
- [ ] `TRANSFORM STRETCH` and `SCALE` with `BYWIN` then typed corners: stayed at "Select a 2D Entity...", nothing changed. Window corners may need mouse clicks. `c2.png`.
- [ ] `TRANSFORM ARRAY` (`NX`, 3, `INCX`, 2, click circle, `;`): no copies. `c3.png`, `c4.png`.
- [ ] ALIGN, offset paths, MASK/UNMASK, BURNVIEW, CHALOC, text changes, TRIMONE, TRIMMULTI, TRIMDIST, DIVLOC, EQUIDIST.

### Layers
- [x] Set-Up > Layers (Alt+L): table "Layer Name Ste Act Lck Col Wgt Style", rows 000-011 per page, arrows at the right, OK / Cancel; defaults: state filled, weight 1, CONTINUOUS. `e5.png`, `f4.png`.
- [x] Click the Act box of 005, OK: top of screen "LAYER:5", new line stored on layer 5; still active after reload.
- [ ] Name, on/off, lock, colour, weight, style cells; EDITLAYER pad and commands.

### Figures
- [x] `CREATE DEFFIG`: click the 4 sides of a box, `;`, reference position (2,11), `;`: file selector `*.FIG`, typed `sq`: `SQ.FIG` (253 bytes, 4 line records, the same records as `.DPT`; `testdata/figure`).
- [ ] `INSERT SUBFIG` (selector, name, position): twice, no object seen or saved (the second time on a sheet not saved afterwards). Selector typed `sq`. POLYFIG, GROUP, RELEASE.

### Inform
- [x] `INFORM COUNT`: window "Command History": "Total number of entities : 30" then Point, Line, Circle, Arc, Ellipse, Ell. Arc, Text, Solid, Bspline, Bezier, Groups. Close box top left (148,61); it stays until closed. `d1.png`.
- [x] `INFORM MEASURE MEASDIST` (2,3) to (6,6): "X1 : 2.000000 Y1 : 3.000000 X2 : 6.000000 Y2 : 6.000000 dX : 4.000000 dY : 3.000000 2D Distance : 5.00000000". `e1.png`. Pad icons: angle, distance, perimeter (curve), area.
- [ ] VERIFY (a clicked circle turned dotted, no report before `;`), MEASANG, LIST ... (LSTEXTENT showed no window), MEASAREA, MEASPERIM.

### Import
- [x] Alt+X, `DXF In : 2D` (236,160), selector, `prims`: box "DXF COLOR TRANSFORM : BACKGROUND" Dark (default) / Light / None; the drawing then appears on the open sheet, in cm. Points, box, circle, arc, both texts and the solid returned; ellipse, hexagon and splines are lines (124 line records). Saved: `testdata/dxf-import`. `g4.png`.
- [ ] DEF In, DXF In 3D, 3D2 In, Merge. Buttons: DEF In (236,128), DXF In 3D (236,192), 3D2 In (222,224), Merge (270,224).

### Output
- [x] `OUTPUT POSTSCRPT`: box with Postscript / Encapsulated / Color; PRINT EXTENTS Drawing, View, **Dbase**; PRINT SCALE Drawing, None, **Best Fit**; SEND OUTPUT Serial, **Parallel**, Disk, Mirror X, Mirror Y, **Rotate**; SET PEN / PAPER SIZE pens 1-9 A-F, Page, Weight, No. 01; EXECUTE Save, Cancel, PRINT (bold = default). Return = PRINT: "DynaCADD PLOTTER STATISTICS / Sending Output to Plotter / Color, View, Entity / ** Right Mouse Button Aborts **". 27,745 bytes arrived at the printer port in about 20 s: `testdata/postscript/IMP.PS` (the dxf-import drawing). `h1.png`.
- [ ] Disk (writes a file instead), Encapsulated, `OUTPUT PLOTTER`, `OUTPUT PRINTER`, `OUTPUT POINTFILE`.

### Other
- [x] Resting the pointer on a top icon shows its command and a line of help in the title bar (SHOWCOM "Show Command History Window.", DZEXTENTS "Zoom Drawing Extents.").
- [ ] `CREATE DEFGCP`: after `INIT3D` it asks "INPUT 8 CHARACTER NAME" (OK / CANCEL); not finished. `h4.png`.

### Bundled programs (each autostarted once, 14 s)
- MAKEPLOT.PRG: editor of plotter definitions: "Plotter Name", GLOBAL PARAMTERS (sic) "No. Pens", "Resolution"; PLOT; PLOTTER COMMANDS "Pen Speed, Pen Up, Pen Down, Window Clip, Select Pen, Rotate Plot, Delimiter". `u_MAKEPLOT.png`.
- 150_200.PRG: opens a grey screen with an empty frame; nothing operated. `u_150_200.png`.
- FONTEDIT.PRG, CVG2DEF.TTP, INSTALL.TOS: the picture still showed the EmuTOS boot screen. Open.

## Commands the help documents (from help)
`TRANSFORM` ALIGN, ARRAY, BURNVIEW, DIVIDE (DIVLOC, DIVNDIV), EQUIDIST, MASK, UNMASK, MIRROR, MODIFY (CHALAYER, CHALOC, CHAPEN, CHARAD, CHATFONT, CHATHEI, CHATROT, CHATSLA, CHATSPACE, CHATWID, EDITTEXT, TXTORIENT), OFFSET (DISTANCE, THROUGH, TRACEPATH, TRACEENDS, SOLIDPATH), PROJECT, REVOLVE, ROTATE, SCALE, STRETCH, SWEEP, TRANSLATE, TRIM (ONE, MULTI, INTOF, CORNR, INC, DIST). `CREATE` DEFFIG, DEFGCP, DEFIMAGE, DEFMACRO, DEFORIGIN, GROUP, RELEASE, LOADFONT, SELFONT, REMGCP, REMIMAGE, TRANGCP, POINTFILE. `EDITVIEW` DEFVIEW, DELVIEW, DYNAMIC, HIDEFACE, HIDE, SEEK, RESETVIEW, REVCLIP, REVORG, REVSCALE, ROTVIEW, SCRVIEW, VIEWGCP, VIEWZEXT, VIEWZIN, VIEWZOUT. `EDITLAYER` SELLAYER, SELLAYERT, LAYERON, LAYEROFF, LAYLOCK, LAYUNLOCK, LAYERNAME, COPYLAYER, COLLAYER, COLSTYLE, COLWEIGHT. `INSERT FILLET` FILRAD, FILDIA, CFILRAD, CFILDIA. The help text comes out with `strings CONFIG/HELP.DAT`; each entry starts `Command:`.

