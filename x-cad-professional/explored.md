# X-CAD Professional 1.0 (Amiga, CAD Vision International): what has been tried (2 January 2027)

Marks: `[x]` tried to completion, `[ ]` open. "help" = from the program's own help (disk 5 `XCdoc/`), not tried.
Pictures are in `shots/`.

## For the writer

**Tried:** start, panels, typed coordinates, every DRAW noun but BOX and COMPONENT (which failed), the 7 dimension
types, symbols (define, draw, scale/rotate), netlines and terminals, move/copy/rotate/scale/mirror/trim/break/
stretch/delete/undo, grid, layer select, zoom window/all, measure distance/area, verify, opening the sample, the
dongle points, and the 3D program (menus, open, zoom extents, save).

**Only from help** (write from `XCdoc/`, and say so): saving and CLOSE DRAWING, DXF in/out, all plotting, viewports,
attributes, linking, hard/soft fonts, pattern fills, text parameters, images, journals, executive files, tablet,
dynamic menus (OPEN MENU), LIST/CHANGE variants, IDENTS position words (also Designer's notes: tried there).
**No help at all** for: BOX, COMPONENT, NETLINE, TERMINAL, REVERSE NETWORK, HIDE CROSS, ECHO SLIDE, CALCOMP,
SAVE/RESTORE VIEWPORT, and the whole 3D program.

**Traps, all seen**
- `VERB NOUN modifiers:points` then Return. Words complete on space. Letters that fit no word are dropped, so a
  wrong word turns into another: typing `pull window command` became `PLot Iff` and raised the dongle box.
- **Values from a list must be in CAPITALS** when typed: `draw dimension type horizontal` gave "Value not in list";
  `VERTICAL`, `LINEAR`, `POINT`, `ANGULAR`, `RADIAL`, `DIAMETRIC` worked.
- POLYGON and XHATCH: Return ends the outline, a **second Return** at "Loc" ends the command. Until then, what you
  type goes into "Loc". A polygon without modifiers is filled solid.
- TRIM, BREAK, STRETCH ENTITY: after picking the entity the prompt moves on by itself ("Trim point", "Break
  point", "From To"). Typing `:` there gives "Invalid character". MOVE/SCALE/ROTATE/MIRROR need the `:`.
- `draw line rectangle` makes 4 separate lines (rotating "the rectangle" turned one side).
- The command window covers the bottom of the sheet (about the lower 7 in of 22 x 17), also after `zoom all`.
- `ctrl+q` (the Quit button, shown `^Q`) leaves a command.

**Differences from X-CAD Designer** (its guide and notes): no right-button menus in 2D here (the right button did
nothing); instead clickable **Verbs / Nouns / Available Modifiers** panels. Designer's menus list 75 commands;
here there are the verbs and nouns below, including netlists (netline, terminal, component, network), attributes,
viewports, tablet, journal, and a separate 3D modeller. Typed syntax, points and prompts looked the same. Default
sheet here: 22 x 17 **IN** (status line: Layer 0, Depth 3, Viewport SHEET, "No drawing active.").

**Dongle.** Box: "Please place dongle in / mouse port 2." OK / CANCEL.
- Seen in 2D for: SAVE DRAWING, OUTPUT DXF, INPUT DXF, PLOT HPGL, PLOT HARDCOPY, PLOT IFF, PLOT RASTER.
- PLOT EPSON: no box, but "Cannot open XCTEMP:rastc due to error 205." (it wants the file PLOT RASTER makes).
- `close drawing`: once, nothing visible, drawing stayed. `close drawing quit`: "All modifications made to this
  drawing will be lost." (cancelled). Other plot devices not tried.
- 3D SAVE DRAWING: "NO DONGLE, Can't do this without one !" (`3d-no-dongle.png`).
- **DEFINE SYMBOL does not ask:** it wrote `symbols:SQ.sym` (352 bytes, starts `ACSY`), and DRAW SYMBOL read it back.

## Screen and input
- [x] Starts to the Verbs panel (`start-verbs.png`). Panel buttons: Return, Action (= `:`), Space, Quit, Help.
  Clicking a verb types it and shows its nouns; a noun shows "Available Modifiers"; a list modifier shows "One of ...".
- [x] **Help button** during `draw line ` printed "Valid characters are uppercase alphabetic" (`help-button.png`).
- [x] `select environment automenus all off` / `on`: removes / restores the panels. File requesters still open.
- [x] Typed points `x 1 15 ` in sheet units from bottom left; each prints `x` (taken) or `\` (nothing found).
  Entities are picked by a point on them; `window x .. x .. ` picks a window.
- [x] Clicking at the bottom right corner of the command window (by the CAD:Vision logo) sends it behind, so the
  whole sheet shows; a click on the **red bar** at the right edge brings it back. A click on the cyan bar once
  brought Workbench to the front (its depth gadget returns).
- [ ] Mouse points in the drawing (not tried today; the save test of 31 Dec drew a line by clicking).
- [ ] HELP MANUAL (typing `help manual` gave only `H`), position words (END MID ORG INTOF ...), command line editor.

## Command tree, as the panels show it (`nouns-1.png` to `nouns-3.png`)
ADD: ATTRIBUTE (help) | AMIGADOS: COMMAND | BREAK: ENTITY NETLINE | CHANGE: ARC ATTRIBUTE COLOURS DEPTH DIMENSION
ELLIPSE FONT LAYER NETLINE NETWORK POLYGON STRING SYMBOL TERMINAL TEXT TNODE VIEWPORT XHATCH | CLOSE: DRAWING
JOURNAL TABLET VIEWPORT | DEFINE: IMAGE LAYER PATTERNFILL SHEET SOFTFONT SYMBOL TEXT VIEWPORT | DELETE: ATTRIBUTE
COMPONENT ENTITY IMAGE NETWORK PATTERNFILL VIEWPORT | DRAW: ARC ARROW BOX CIRCLE COMPONENT CPOINT DIMENSION
ELLIPSE FILLET LABEL LINE NETLINE POLYGON SPLINE STRING SYMBOL TERMINAL TEXT TEXTFILE TNODE XHATCH | ECHO:
BORDERS DEPTH ENTITY GRID LAYER SLIDE | EXCLUDE: ENTITY | EXECUTE: DELAY FILE | EXIT: XCAD | EXPLODE: DIMENSION
SYMBOL | HIDE: CROSS | INCLUDE: ENTITY | INPUT: DXF | LINK, UNLINK: ENTITY NETLINE SYMBOL TERMINAL TEXT TNODE |
LIST: ATTRIBUTE COMPONENT DEPTH DIMENSION DIRECTORY GRID HARDFONT IMAGE LAYER MEMORY NETWORK PATTERNFILL SOFTFONT
SYMBOL TEXT VIEWPORT | MEASURE: ANGLE AREA DISTANCE | MIRROR: ENTITY | MOVE: ENTITY VIEWPORT | OPEN: DRAWING
JOURNAL MENU TABLET VIEWPORT | OUTPUT: DXF | PLOT: BENSON CALCOMP EPSON HARDCOPY HOUSTON HPGL IFF KYOCERA
LASERJET MITSUBISHI RASTER XEROX | REBUILD: GRAPHICS | REDRAW: DISPLAY | RESTORE: VIEWPORT | REVERSE: NETWORK |
ROTATE: ENTITY | SAVE: DRAWING VIEWPORT | SCALE: ENTITY | SCROLL: WINDOW | SELECT: DEPTH DIMENSION ENVIRONMENT
GRID LAYCOLOUR LAYER PATTERNFILL SOFTFONT SYMBOL TEXT VIEWPORT | STRETCH: ENTITY WINDOW | TRIM: ENTITY | UNDO:
LAST | VERIFY: ENTITY FAMILY NETWORK | ZOOM: ALL IMAGE MAP WINDOW

## DRAW (`draw-all.png`; modifiers as shown: `draw-modifiers-1.png`, `-2.png`)
- [x] LINE `draw line:x 1 15 x 4 16 x 4 15 ` Return. Modifiers LAYER DEPTH LENGTH HORIZONTAL VERTICAL PERPENDICULAR
  ANGLE TANGENTIAL PARALLEL RECTANGLE HARDFONT SOFTFONT ATTRIBUTE. RECTANGLE (2 corners) tried.
- [x] STRING: 4 points, joined. LAYER DEPTH PARALLEL RECTANGLE HARDFONT SOFTFONT ATTRIBUTE
- [x] CIRCLE: `radius 1 :` centre; `diameter 1 :` centre; no modifier = 3 points. Also TANGENTIAL PARALLEL (help)
- [x] ARC: 3 points (start, through, end). RADIUS STARTANG ENDANG PARALLEL (help)
- [x] ELLIPSE `majordiam 3 minordiam 1 :` centre. STARTANG ENDANG ROTATE (help)
- [x] SPLINE: 5 points, a curve through them. CLOSED (help)
- [x] CPOINT: small `+`.  [x] TNODE: small triangle.
- [x] POLYGON: 6 points, solid fill. PARALLEL RECTANGLE COLOURFILL PATTERNFILL HALFTONE SHADOW (help)
- [x] XHATCH `draw xhatch distance 0.2 angle 45 :` outline, Return, Return. Without DISTANCE nothing showed (once).
- [x] FILLET `draw fillet radius 0.5 :` a point on each of two lines. Right with two separate lines; on two lines
  drawn as one chain it once made a three-quarter loop instead.
- [x] TEXT `draw text text "TEXT 1" :x 1 10 `. Also RECTANGLE INCREMENT TNODE TERMINAL PARAMETERS ATTRIBUTE
- [x] TEXTFILE `draw textfile name Results:note.txt :x 17 8.5 `: one text per line. FROM TO PARAMETERS
- [x] LABEL `draw label text "NOTE" :` arrow point, text point. ARROWHEAD POSITION BUBBLE UNLINK (help)
- [x] ARROW `draw arrow:` 2 points: only a head at the 2nd appeared (once). ARROWHEAD EXTENSION ON (help)
- [x] DIMENSION `draw dimension type X :`. HORIZONTAL and VERTICAL and LINEAR: 2 object points, 1 for the dimension
  line ("3'", "1.3'", "2.385'"; inches carry a `'` mark). POINT: 3 points, prints "X 11.000 / Y 8.000". RADIAL,
  DIAMETRIC: a point on the circle, a text point. ANGULAR: 4 points (3 gave "Too few locations entered.").
  LAYER DEPTH ALIGN DPARAMETERS TPARAMETERS EXPLODE ATTRIBUTE (help)
- [x] SYMBOL: see below. NAME NODIR PARAMETERS LABEL EXPLODE ATTRIBUTE
- [x] TERMINAL `draw terminal:` points: circle with a dot. LAYER DEPTH CONNECTION ATTRIBUTE
- [x] NETLINE `draw netline label "N1" :` 2 points: requester "End of netline is not connected to a terminal"
  OK / CANCEL (`netline-box.png`); OK draws it. Between two terminals it drew without asking.
- [x] BOX: `draw box:` gave "Failed to load overlay: drawbox, error 1" (once; `mods/drawbox.obj` is there).
- [ ] COMPONENT: NAME NODIR PARAMETERS LABEL ATTRIBUTE. `draw component name Results:SQ` drew nothing.

## Symbols
- [x] `define symbol name ` opens "Choose filename ..." on `symbols:` (empty as supplied; disk 7 `Symbols/` is empty
  too). Type the name in the lower field, OK. Then `:` , pick entities (`window x .. x .. `), `:`, origin, Return.
- [x] `draw symbol name ` + requester, `:` point. `parameters scale 2 angle 45 :` works (`symbol-scaled.png`).
  Without NAME and nothing selected, nothing was drawn. [ ] EXPLODE, CHANGE, LIST, SELECT SYMBOL (help).

## Editing (`edits.png`, `grid-edits.png`)
- [x] `move entity copy:x 2 6 :x 2 6 x 2 5 ` (pick, `:`, from, to)
- [x] `scale entity scale 2 :` pick `:` centre; `rotate entity angle 45 :` pick `:` centre
- [x] `mirror entity copy:` pick `:` two axis points
- [x] `trim entity:` pick, then point: cut back to it   [x] `break entity:` pick, point: splits in two
- [x] `stretch entity:` pick the end, from, to   [x] `stretch window:x .. x .. ` from, to
- [x] `delete entity:` pick, Return   [x] `undo last` brings it back
- [ ] CHANGE LAYER / DEPTH typed, effect not checked. CHANGE (others), EXCLUDE, INCLUDE, LINK, UNLINK, EXPLODE.

## Display, layers, asking
- [x] `zoom window:` 2 corners, `zoom all`   [x] `select grid size 1 ` (dots at once), `echo grid off`
- [x] `select layer layer 2 ` (status shows Layer 2; new lines looked white like layer 0)
- [x] `measure distance:` "Distance: 5.000000 inches,  delta x: 3.000000  delta y: 4.000000"
- [x] `measure area:` 4 points: "This area = 6.000000 square inches."  [ ] AREA ENTITY, ANGLE (stayed at "Loc")
- [x] `verify entity:` circle, Return: last line "Radius: 1.000000  Start angle: 0.000  End angle: 360.000" (the
  command window shows only 2 lines of output)
- [x] `list grid` "Viewport SHEET  no grid selected."; `list memory` "Symbol cache: 32344 from 32768"; `list layer`
  showed nothing.
- [ ] Viewports, SELECT LAYCOLOUR, ECHO LAYER/DEPTH, ZOOM MAP/IMAGE, SCROLL, DEFINE SHEET, images (help)

## Files
- [x] `open drawing name ` opens "Choose filename ..." on `drawings:` (`3D` is listed in red: a folder). Then "The
  current drawing will not be saved." (if one is drawn), "Do you want to create a backup of this drawing?".
  `drawings:OXFORD-MODEL.xdr` (disk 7) opens: 1600 x 1000 MM, 3D-looking wireframe in colours (`sample-oxford.png`).
- [x] `exit xcad` with work on screen: "The current drawing will not be saved." (`exit-box.png`; not confirmed)
- Save, DXF, plot: see Dongle. Files the help names: `.xdr` drawings, backup to `XDRBACK:`; journals, executive files.

## Settings and supplied files (from the disks)
`s/startup-sequence`: assigns MENUS DRAWINGS SYMBOLS LOVLY MODS POVLY XFONTS XCDATA XCTEMP (RAM:) and five XCad3D
ones. `S:xcad-startup` (read at start): echo cpl on, select grid on, position/pull windows. `XCDATA`: patternfill.ptf,
softfonts.sft, aegis.ptf, attribute. `XFONTS`: FINELINE HELV STANDARD TEMPO gts times. `menus/dynamic`, `menus/tablet`.
Disk 1 `README`: manual directory assignments, HPGL plotter set-up (read it for plotting). Disk 6 `XCad-Utils`:
HPGL2DXF, HPGL2PS, HPGL2AEGIS, HPGL2SCULPT, HPGL2CNC, HPint_to_file/SER, DXFFIX, DXFSETUP, COMPATT, Iff2Xmenu, and
68881 maths libraries.

## 3D modeller (`xcad3d`, disk 3)
Title seen: "X-CAD3000 (3D Modeller) (c) Copyright 1992 Digital Multimedia." (The 2D binary says "X-CAD Professional
Release 1.0 Copyright (C) 1989 CAD Vision International.", read in the file.) At start: "Failed to open an ARexx
port." (no ARexx running here). Lower window: two columns of three numbers, message line (`3d-start.png`).
Start scripts: `3D_{MED,HI}-{8,16}col[-NTSC]` run `XCAD3d [ntsc] [MEDRES] colours N`.
- [x] **Right-button menus** (`3d-menus.png`):
  FILE: ADD XCAD, CLOSE DRAWING, EXIT XCAD3D, INPUT DXF, OPEN DRAWING, SAVE DRAWING, SAVE IFF, SAVE TURBOSILVER
  DRAW: CIRCLE, LINE, POINT, SPLANE, SREV, STRING, SURFACE, SYMBOL
  EDIT: BREAK ENTITY, CHANGE COLOUR, DELETE ALL, DELETE ENTITY, EXPLODE ENTITY, EXPLODE SYMBOL, MIRROR COPY/ENTITY,
  MOVE COPY/ENTITY, PROJECT ENTITY, PROJECT SURFACE, ROTATE COPY/ENTITY, SCALE COPY/ENTITY
  DISPLAY: MODIFY COLOURS, REDRAW DISPLAY, RENDER SURFACES, ROTATE DISPLAY, SCROLL DISPLAY/DOWN/LEFT/RIGHT/UP,
  SELECT DISPLAY, ZOOM ALL/DOWN/EXTENTS/SCALE/UP/WINDOW
  LAYER: CHANGE, ECHO, LIST, SELECT LAYER.  PLOT: PLOT HP-GL
  VERIFY: LIST SYMBOLS, MEASURE DISTANCE, VERIFY ALL, VERIFY ALL COUNT, VERIFY ENTITY
  SELECT: ARC POINTS, AUTOMENU, COLOUR, CPL, GRID, LAYER, MESH, UNITS
- [x] A menu entry types the command and shows a "Modifier Menu." panel. OPEN DRAWING: Activate, Colours, Name,
  NoActivate, NoColours, NoRequesters, Requesters, Symbol. Name opens "Input Filename." (`3d-open-requester.png`).
- [x] Sample `drawings:3D/OXFORD-MODEL` (406 KB; also `HOUSE`, and a picture `ormond-final.320x512.ham`, which gives
  "Failed to open"). After opening only a flat line showed; `zoom extents` ("No extents found, calculating
  extents.") drew the front of the building (`3d-oxford.png`).
- [x] `save drawing`: refused, see Dongle. [ ] Drawing, editing, ROTATE DISPLAY, RENDER SURFACES, DXF, IFF, HP-GL.
  Dongle words also in its modules (read in files): "Can't use 'IFF' without one.", "Can't use 'PRINT' without one."

## Proof stage, 2 January 2027
Results are in `review.md` and in `../guide.md`. Useful when driving: `open journal name Results:j1` puts the
whole command window into a file on the host (`amiga/results/`). `keyboard_key_f9 = action_key_help` added to the
copy of `amiga.fs-uae` gave nothing on F9. Symbols: `../testdata/symbols/`.
