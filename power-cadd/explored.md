# Professional Power CADD 6.5.0 command checklist

## For the writer

**Tried in the program:** all main-menu tools. Line, rectangle, circle and arc variants including modify, trim, break, tangents and the three-point arc; MOVE, COPY, ROTATE, SCALE, TRANSLATE options used in daily work; dimension types and settings; text entry, editing and styles; sections; scale and origin; point facilities; file, plot (HP-GL, DMPL), symbol and part basics. Details below, `[x]`.

**Only from the manual or program texts:** ELLIPSE CONCENTRIC/ARC/MODIFY/CTR-RAT-ROT and SLOPE, SPLINE point editing, ALL OFF, SCALE IS from arc length or radius, COMBINE CANCEL, removing one port, FIND, symbol and part housekeeping, other plotter types, keyboard shortcuts, macros, DOS switches, display profiles (Appendices A-D, PARAMS.TXT). Read the `[ ]` lines below.

**Open:** MOVE TEXT does not work for us (manual: point at the text and drag).

**Writer stage, corrections (see review.md)**
- SAVE DRAWING with NUMBER empty writes nothing (seen twice now).
- Hatch at 45 degrees filled the same rectangle on a second trial; INVALID BOUNDARY did not repeat.
- Panning (click in WINDOW) tried. Only F7-F10 function keys answer under DOSBox-X with synthetic keys; F10 exits at once.
- Menu items open only when the click is on the word.

**Traps**
- NEW DRAWING clears at once (RESTORE brings it back); the last session comes back at start.
- SAVE DRAWING: the number, revision and name fields keep their old text, and typing adds to it (LBREAK.DWG got `11`, `AA`). Seen once: with NUMBER empty the bottom SAVE DRAWING button did nothing until the fields were filled; an earlier session did save with empty fields. Retry before stating it.
- Overwriting takes a second press of SAVE and leaves a .BAK.
- Three-point arc: end point must not be level with the start.
- EXTEND LINES moves the end nearer the click.
- Colour 1 is black on the black screen.
- Section at 45 degrees reported INVALID BOUNDARY DESCRIPTION where 30 worked.
- Printed shortcut list is not reliable for 6.5.0 (Shift+F9 opened DWG SET UP).

`[x]` means an operation was performed in the installed 6.5.0 DOS copy. `[ ]` means its effect is open. **UI** marks an opened menu or dialog. **Manual** refers to the supplied 6.5.0w `CADMANUL.TXT`, followed by section number. Parameter and release documentation are identified separately. A checked heading does not imply every option under it was used.

The main menu is a right-side column at VGA 640 × 480. Its labels are in the order below within each group. Numbers after main-menu labels are click Y coordinates at X around 543–558. There is no heading on the actual main menu.

## A. Geometry, view and precision input

See the opened side menus, advanced tool menus, [hands-on geometry notes](geometry.md) and [fixture byte comparisons](geometry-format.md).

- [x] **LINE (11), POINT/POINT.** Two clicks (112,118) and (381,118) made a line. Escape left LINE. The line survived save and reopen in [START.DWG](../testdata/START.DWG). [Reopened view](../testdata/start-reopened.png).
- [x] LINE **CHAIN LINE**. Three points made a two-segment connected line. Scratch drawing
- [x] LINE **SLOPE/POINT**. The SLOPE field accepted 30° and a canvas pick produced a full-width construction line. Slope and direction tests
- [x] LINE **ALL DIRECTIONS**, **4 DIRECTIONS**, **8 DIRECTIONS**, **ISOMETRIC**. Three constrained pairs snapped to horizontal, 45° and about 30°. ALL DIRECTIONS was used for the typed GLINEA/GLINEB pair. Slope and direction tests
- [x] LINE **MODIFY**: pick the line, then two points. The line stays on its own path; each end goes to the point projected onto it. lines-trim-break
- [x] LINE **MODIFY ONE END**: pick near the end, then the new point; that end moves along the line to it (projected). modify-one-end
- [x] LINE **TRIM**: pick the limit line first, then the line to cut on the side to be removed. lines-trim-break
- [x] LINE **BREAK LINE**: pick the line, then the two ends of the gap (clicked or typed `-1x0y`, `1x0y`). Stays one entity: DELETE on one piece removed both. LBASE/LBREAK.
- [x] LINE **TANGENT TO** (toggle): click a free start point, then a circle; the line ends at the tangent point. line-tangent
- [x] **RECTANGLE (23), POINT/POINT.** Opposite corners (174,192) and (318,320) made the rectangle in START.DWG. Escape left RECTANGLE. [Reopened view](../testdata/start-reopened.png).
- [x] RECTANGLE **CENTER/POINT**, **CONCENTRIC**. One centre and one corner produced one box. A different shared centre with two corner picks produced two nested boxes. Scratch drawing
- [x] **CIRCLE (35)** → **CIRCLE → CENTER/POINT**, coordinates (0,0) and (1,0) inches. [Reopened circle](../testdata/gcircle-reopened.png)
- [x] **CIRCLE → ARC → RAD/POINT/POINT**, 1 inch radius, (1,0) then (0,1). [Reopened quarter circle](../testdata/garc90-reopened.png)
- [x] **CIRCLE → ARC → 3 POINTS**: start, end, point on the arc; counter-clockwise from start to end. Works clicked and typed (ARC3.DWG). **Trap:** an end point level with the start (same Y) is not accepted, in either direction; the next click is then taken as the end. That is why the earlier attempts failed. arc3 · arc3-level
- [x] CIRCLE **POINT/CENTER**, **CONCENTRIC**, **3 POINTS**, **RAD/POINT/POINT**. Five circles produced through the four variations. Scratch drawing
- [x] CIRCLE **TANGENT/TANGENT**: pick two lines. Tangent to the first at the picked spot; radius = distance from that spot to where the lines cross. In both trials the circle came out on the outer side of the corner, not the side of the second pick. circle-tantan
- [x] CIRCLE **TANGENT TO** (toggle, used with CENTER/POINT): centre, then a click on a line gives a circle touching it. circle-tangent-to
- [x] ARC **TANGENT/TANGENT**: two lines; the menu adds **COUNTERCLOCKWISE**. Arc came out on the outer side too. arc-tantan
- [ ] ARC TANGENT/TANGENT clockwise setting. Manual §7.323.
- [x] CIRCLE **MODIFY**: pick the circle, new start, new end (counter-clockwise); a circle became a quarter arc. circle-modify
- [x] **WINDOW (46)**, **SET SIZE**, **SET BOUNDS**, **RELOAD**, and **+10**. Size 8, two-corner bounds and redraw changed the view. +10 exposed layer bank 11–20. New bank and redraw · Bounds
- [x] WINDOW **−10**, **LAYER 2**, **ALL ON**. Minus returned from bank 21–30 to bank 1–10. Turning layer 2 OFF updated the label immediately, with the GLAY2 line disappearing only after RELOAD. ALL ON and RELOAD brought it back. Hidden · Restored
- [ ] WINDOW **ALL OFF**, individual switches other than layer 2, and panning. UI and manual §7.4.
- [x] **View locator** used across menus. Clicked **2** and **1/2** in WINDOW. The locator and view changed. Other values shown were **8**, **4**, **1X**, **1/4**, **1/8**. Manual §7.45 also covers panning. Changed view
- [x] **Point facilities**, signed typed X and Y, **LAST POINT**, **ALIGN**, **MIDPOINT**, **DIR/DIST**, **HOLD**. The last point formed the junction at the right of a horizontal line. MIDPOINT selected its centre. ALIGN took X from the first pick and Y from the second. HOLD at (330,340) followed by DIR/DIST 90°, 1 inch produced a point near (329,290). Facility scratch drawing · [Exact-coordinate fixture](../testdata/GLINEB.DWG)
- [x] Point facilities **INTERSECT** (pick two lines), **CIR CEN** (pick the circle), relative `2DX` + Enter (one Enter sets the point), `1` then Up arrow then Enter. points
- [x] **GRID ON**: dots follow the cursor; menu offers **GRID OFF**, **SPACING=**, **ORIGIN**; key **S** then `.5` set the spacing. grid Snapping to the grid and ORIGIN not checked (manual §6.122). PORTS ON is covered under Ports.
- [x] **Attribute bars on drawing tools**. Increased all four defaults from 16/1/1/1 to 1/2/2/2 and saved an arc. Colour 1 appeared black on black. The saved arc pair's only changes are four bytes of the element header. Changed controls · [Byte comparison](geometry-format.md) · [Layer-only fixture](../testdata/GLAY2.DWG)
- [x] **ELLIPSE (254)** → **ELLIPSE → CTR/PT**. RATIO accepted 2 then 1, showed **RATIO 2.000**. Used **SLOPE 0.000**, centre (0,0) and point (2,0). Ratio menu · [Reopened ellipse](../testdata/gell-reopened.png)
- [ ] ELLIPSE **CONCENTRIC**, **ARC**, **MODIFY**, **CTR/RAT/ROT**, changing **SLOPE**. UI, manual §9.5.
- [x] **SPLINE (265) → NEW SPLINE → DRAW SPLINE**. Four typed points then DRAW SPLINE. **DELETE LAST** was visible. Point entry · [Curve after reopen](../testdata/gspl-reopened.png)
- [ ] SPLINE **ADD POINT**, **DELETE POINT**, **MOVE POINT**, **ENDPOINT SLOPE**, **DELETE LAST**. UI, manual §9.6.
- [x] **FILLET (277)**, **RADIUS 0.250** and two picks, one on each leg, of a right-angle chain in a scratch drawing. The legs were trimmed into an arc. Result

## B. Selection, editing, transformations and ports

See opened MOVE, COPY and GROUP, COMBINE through SCALE and TRANSLATE through PORTS.

See [editing trials](editing.md) for click sequences, screenshots and the manual's instructions for unverified options.

- [x] **MOVE (69)**, **MOVE**, **PLUMB**, **LEVEL**. On BFREE, moving the line moved its attached port and left the free port. PLUMB and LEVEL first accept a vertical or horizontal guide, then pick the entity. Move · Plumb · Level
- [x] MOVE **X ONLY**, **Y ONLY**, **DRAG ALL** / **DRAG BOX** (toggle). After a move: **BRING OTHERS** (next pick moves by the same amount), **EXTEND LINES** (the end nearer the click moves by the X shift, even if it is the unconnected end), **RECONNECT LINES** (line end follows to the new place), **RESTORE** (undid the last extend only). move-extend · move-reconnect
- [x] **COPY (81)**, **COPY/MOVE**, **COPY/ROT**. Copy/move retained the diamond and used it as the drag reference. Copy/rot preserved the source and placed a copy at 30° anticlockwise around the port. Copy/move · Copy/rot
- [x] **COPY ARRAY**. Entered row spacing .7, column spacing 1, 2 rows and 2 columns. Picking the free port placed the three additional diamonds above and to its right. Array
- [x] COPY **Y ONLY** (X ONLY tried on MOVE). After COPY/MOVE: **REPEAT** (one more), **REPEAT COUNT** `2` (two more), **REPEAT DISTANCE** `4` (copies up to 4 in from the original), **COPY OTHER** (same shift for another item). After COPY/ROT at 30: **REPEAT ANGLE** `90` gave copies at 60 and 90. copy-count · copy-other · copy-rot-angle
- [x] **GROUP (92)**, **SELECT**, **DESELECT**, **SELECT ALL**, **DESELECT ALL**. Box selection and single deselection of a permanent entity tested. Yellow is selected. **RESTORE GROUP** appears after DESELECT ALL. Selected · Cleared
- [x] **COMBINE (104)**, **ADD TO GROUP** then **COMBINE**. Selecting the ported line and standalone port temporarily hid them. COMBINE produced one flat three-element entity with the same two diamonds. Pending · [Reopened](../testdata/bcomb-reopened.png)
- [x] COMBINE **SEPARATE**. Picked the combined entity in BCOMB and clicked SEPARATE. BSEP reopens with the same appearance and now has three independent entity records. Separate · [Reopened](../testdata/bsep-reopened.png)
- [ ] COMBINE basic procedure without ADD TO GROUP, **CANCEL** and **RESTORE**. Manual §8.4.
- [x] **DELETE (162)**, **RESTORE**. One pick immediately removed the line and its attached port, leaving the free port. RESTORE restored both missing elements. Deletion · Restore
- [x] **ROTATE (196)**, **ROTATE**. The original turned by the typed `30` anticlockwise about the selected entity's port. Rotate
- [x] ROTATE **MIRROR**. Set **MIR.ANG.** to `45`, picked an axis point, then selected the horizontal line. The line became vertical with its attached port reflected. Mirror
- [x] ROTATE **NEW CENTER** (appears after the pick), the direction rose at the bottom right (up spoke = 90), **BEG.ANG.** `45` with angle `90` turned by 45, **RESTORE** shown. rotate-newcentre · rotate-begang
- [x] **SCALE (208)**. Picked the line and entered `1` and `.5` in succession. The length halved around the selected port. Scale
- [x] **TRANSLATE (219)**, **SCALE=**, **ROTATION=**, **DRAG ALL/BOX**. Ratio 0.5 and angle 30° made a reduced rotated copy. **MIRROR=**, **NEW CENTER**, **REPEAT**, **BRING OTHERS** present, effects manual §9.3. Translate
- [x] **ATTRIBUTES (230)**, **ENQUIRE**, **SET ALL**. ENQUIRE showed 16,1,1,1 from BFREE. SET ALL applied layer 2. Enquire · Set all
- [x] ATTRIBUTES **LAYER**, **WIDTH**, **STRUCTURE**, **COLOR**. Each exposed just its named control. With `PORTS ON` the pick targeted the port, and layer 2 persisted on it. With `PORTS OFF`, SET ALL applied the colour, structure, width and layer to the line, matching the four changed bytes. [Attribute controls and results](editing.md#attributes-and-delete)
- [x] **PORTS (288), add a point.** Clicked on the line at (244,135), giving a small diamond in the PORTS view. It also appeared in the next SYMBOL view. Did not save this change into START.DWG. The tool shows LAYER and point facilities.
- [x] **PORTS**, attached and standalone placement. The same line pick with `PORTS ON` and `PORTS OFF` yielded different new endpoints while preserving the host and its port. Single MOVE and COPY moved the attached point. COMBINE attached a free off-stroke port. [Controls and comparisons](editing.md#ports) · [Native bytes](edit-format.md)
- [x] **PORTS**, one snap test on a two-port entity. The pick redirected to the on-stroke port, though the off-stroke one was closer in the view. General choice rule unknown. SEPARATE made both ports independent. Multiple ports
- [x] **PORTS** plot visibility. Two same-setting, byte-identical PR outputs from GLINEA and BPORT confirm the diamond is absent from output. [File-stage comparison](library-format.md#plot-output-and-ports).
- [ ] Removing only an attached port. Manual §9.8.

## C. Dimensions, text, sections and drawing settings

See the opened side menus, dimension placement and [worked procedures](annotation.md).

- [x] **DIMENSION (127), PARALLEL preview.** With points (127,135) and (397,135), preview showed markers and the placement menu. Escape cleared the unaccepted preview. Placement options.
- [x] DIMENSION **HORIZONTAL**. Typed (−2,0) and (2,1), adjusted placement and accepted. CDIM is a four-inch horizontal dimension. [Reopened](../testdata/cdim-reopened.png).
- [x] DIMENSION **VERTICAL**, **ANGULAR**, **RADIAL**, **LABEL**, **ARC LENGTH** previews. Vertical from opposing rectangle corners showed `2"`. Angular picks at top right, top left and bottom left gave the anticlockwise `270^`. Radius of a one-inch circle showed `1"`; arc length of the same circle showed `6 9/32"`. LABEL picked the arrow point and accepted typed `EDGE` in the preview. Vertical · Angular · Radius · Label · Arc length.
- [x] DIMENSION placement **MOVE DIMENSION**, **MOVE LABEL**, **INTERNAL/EXTERNAL ARROW**, unit display **FT/IN MARKS** / **INCH**, **RESOL.** cycling `0.016` → `1/32`, and **ACCEPT**. Adjusted preview.
- [x] DIMENSION **TEXT=** and **ARROW=** (both `0.100` by default): `.3` and `.25` enlarged label and heads (DIMBIG/DIMDEF). Settings stay for the next dimension. **CANCEL** closed the preview; its lines stayed on screen. dim-menu · dim-sizes
- [ ] DIMENSION **LAYER** control: not clicked. Manual §8.5.
- [x] **TEXT (139)**, **EDIT/INSERT**, **FAST TEXT** / **REAL TEXT**, **SIZE=0.500** and resulting **SPACING=0.833**; left and centred justification, font 0 → 1, normal → bold. Fast text · Real text · Centre/font 1/bold. Picking the Fast Text bracket at its origin selected the original text for editing. Home, four Deletes and input changed `MARK` to `MARS` in the same stored record. [Reopened edit](../testdata/ctexte-reopened.png).
- [ ] **MOVE TEXT**: failed again (pick at the origin then click; press-drag-release): the menu fell back to EDIT/INSERT with a caret and the text stayed. move-text MOVE tool on the text did not move it either (one try). Manual §8.62 says point at the text and drag it.
- [x] TEXT **ROTATION=** `30`, **RIGHT JUSTIFIED** (cycle LEFT, CENTER, RIGHT), **ITALIC** and **UNDERLINE** (cycle NORMAL, BOLD, ITALIC, UNDERLINE). `SIZE=.3` set SPACING `0.500`. The **FAST TEXT** / **REAL TEXT** label names the mode in use. TSTYLE.DWG. text-style
- [ ] TEXT manual **SPACING**, **DRAG ALL/BOX** effect, attribute bars.
- [x] **SECTION (150)**, **ADD ENTITY**, **CANCEL LAST**, **CANCEL ALL**, **FILL**, **DIRECTION** and primary **DISTANCE**. Rectangle picked as one boundary entity. At 45° and spacing .250 it produced part of the hatch then reported `INVALID BOUNDARY DESCRIPTION`; at 30° the hatch filled the rectangle. 45° failure · 30° success.
- [x] SECTION **ADD ELEMENT** filled the rectangle after picking all four edges individually. **ADD POINT** accepted three corner picks and a repeated start point, then **FILL** left only hatch lines inside the triangular boundary. Edges · Points.
- [ ] SECTION has two lower fields both labelled **DISTANCE**, which showed `0.000`. Manual §8.7 describes one angle and spacing pair.
- [x] **DWG SET UP (334)**, **SET SCALE**, **SET ORIGIN**, **SCALE IS**, **LINE LENGTH** as ratio operand. Numbers `1`, `2` made the same 4-inch edge dimension read `8"`, without changing its screen size. For ratio `1 / ?`, LINE LENGTH followed by picking the rectangle edge supplied `4`. SET ORIGIN clicked the upper left corner of the rectangle. A new line from typed origin began there. Scale menu · Eight-inch preview · Length operand · Test line at the relocated origin.
- [ ] SET SCALE distance facilities **ARC LENGTH** and **RADIUS**. UI, manual §6.2 and §10.3.

## D. Drawings, plot, system and help

See DWG FILES, plot panel, STATUS, and [file and plot procedures](files-libraries.md).

- [x] **DWG FILES (311) → NEW DRAWING** (subitem Y11). Immediately cleared the canvas and offered RESTORE and US UNITS. Clear again before testing a cold read because the working session resumes on launch. Clear canvas.
- [x] NEW DRAWING **RESTORE** brought back the line cleared by NEW. The **US UNITS / METRIC UNITS** switch controls saved file units. The same rectangle entry at 1:1 gave centimetre values in METBOX and inch values in CSEC0. Restore · Metric entry · [Reopened](../testdata/metbox-reopened.png).
- [x] **GET DRAWING** (Y28). After a full restart and clearing the canvas, selected START.DWG then GET DRAWING at the bottom. The line and rectangle returned. GET file list.
- [x] **COMBINE DRAWING** (Y37). GLINEA appeared across the existing rectangle as a highlighted temporary group. Result.
- [x] **SAVE DRAWING** (Y53). Entered START.DWG, drawing number 1, revision A and name Line and rectangle, then clicked SAVE DRAWING at (300,413). Wrote 346 bytes. Save dialog. A second save with an explicit filename and empty identification fields also worked.
- [x] **SAVE DRAWING** existing file. First click on SAVE gave `File already exists, Press SAVE again to overwrite`. Second click wrote the file and kept the old one as METBOX.BAK. Prompt.
- [ ] SAVE DRAWING with an active group, documented by §10.14.
- [x] **CREATE DIRECTORY** (Y87), typed PLOTTEST in FILE NAME, then bottom button created C:\CAD650\DRAWINGS\PLOTTEST. Clicking its row entered it. Selector.
- [x] **DELETE FILE** (Y70) removed the disposable METBOX.BAK copy after row selection and the bottom DELETE FILE button. **DELETE DIRECTORY** (Y95) removed the empty scratch subdirectory GONE after row selection and its bottom button. Disposable directory selector.
- [x] File selector file rows, FILE NAME, NUMBER, REVISION, NAME and bottom commit button; NEXT PAGE offered when full; NO SORT toggled from SORT BY NAME ASC. NO FILTER exposed earlier US drawings beside the metric file and its backup. No filter · No sort.
- [ ] **FIND**, **FIND NEXT**, editing **CURRENT PATH**, alternate date and direction sort settings. UI, manual §10.101–10.108.
- [x] **PLOT/PRINT (322)**. At 1:1, PR wrote 86-byte HP-GL to disk. HI emitted 83-byte DMPL through COM2, captured by DOSBox-X's file serial device. Both trace the original 4×2-inch rectangle. Two identical HP-GL plots of a line with and without an attached port confirm the port marker is omitted in this test. PR setup · HI setup · [Actual plot streams](../testdata/README.md). Opened full-screen PLOT, with 16 pen assignments, seven line structure samples and eight widths. Scale presets **FIT TO PAPER**, **1:1**, **6"=1'**, **3"=1'**, **1-1/2"=1'**, **1"=1'**, **3/4"=1'**, **1/2"=1'**, **3/8"=1'**, **1/4"=1'**, **3/16"=1'**, **1/8"=1'**, **3/32"=1'**, **1"=10'**, **1"=50'**, **1"=100'**. Edit **PAPER SIZE**, **PAPER ORIENTATION**, **SCALE**, **PLOT WIDTH**, **PLOT HEIGHT**, **DEVICE**, four **MARGIN** values, **START PLOT**. Stage 0 tested HPGL with DEVICE PR. Stage 1 panel showed size D, LANDSCAPE, scale 1.00000, width 5.259, height 3.948, Device HP, margins left 1.300 and others 0.500. Manual §10.2 gives the alternate output types and switches.
- [x] **EXIT (346)**. Returned to the DOS C:\CAD650 prompt. A subsequent launch restored the working drawing. Manual §10.4 gives exit/confirm variants.
- [x] **HELP (380)**. PHDR index opened, Enter opened Basic Concepts, eXit resumed CAD. Index, Basic Concepts.
- [x] PHDR **Tab**, Enter opened Position Facilities, and **Previous** and **Index** returned to the list. Topic · Index.
- [ ] PHDR scroll bar, Shift+Tab and mouse double-click as listed by the viewer. **Print <F9>** visible, output untested.
- [x] **SHELL (392)**. Entered DOS subprocess. Typing `exit` returned to CAD. DOS prompt. Manual §4.32.
- [x] **STATUS (404)**. Bottom reads `ProPower CAD   version 6.5.0   19 October 1992   Serial#= Not registered`. Escape returned to the main menu. Status screen.
- [ ] Full keyboard assignments, Ctrl+F3 PLAY system prompts, DOS switches, alternative display profiles and persistent SESSION file internals. Consult §4 and Appendices A–D, `RELNOTES.TXT` and `PARAMS.TXT`. Verify each shortcut in 6.5.0 before relying on the printed Appendix B. Shift+F9 opened DWG SET UP here, while the manual assigns it to DWG FILES.

## E. Symbols and standard parts

See SYMBOL browser, SYM FILES side menu, STD PARTS, SAVE PART selector, and [worked library procedures](files-libraries.md).

- [x] **SYMBOL (415)**, **CREATE SYMBOL**, typed BAR with PICTURE enabled, selected first slot, saved the set, cleared the working set using **DELETE ALL**, explicitly reloaded it and placed BAR with **ENTER SYMBOL**. **DELETE SYMBOL** removed a selected slot from the working set; **DELETE PAGE** exposed DELETE THIS PAGE. SCALE input `2`, `1` displayed 0.500; rotation accepted 90.000. Create · [Placed from reloaded set](../testdata/bar-reopened.png) · Page confirmation.
- [ ] Insertion with new origin, transformed placement, confirmed page delete, box-only drag, name-only display and paging. UI, manual §11.1.
- [x] **SYM FILES (438)**, **GET SET** and **SAVE SET** validated with BAR.SYM. **COMBINE SET** accepted the current library on top of itself and returned to the main function. SAVE SET · Selected GET SET.
- [ ] Combining distinct libraries and testing collision order. SYM FILES **DELETE FILE**, **CREATE DIRECTORY**, **DELETE DIRECTORY**. Manual §11.2.
- [x] **STD PARTS (450)**, **SAVE PART** and **GET PART** validated with BOX.PRT. **COMBINE PART** appears after GET in the enlarged part preview. Clicking it inserts into the original drawing. The selector starts at C:\CAD650\STDPARTS. GET browser · [Part preview](../testdata/box-reopened.png) · After COMBINE PART.
- [ ] Part preview subset selection, STD PARTS **DELETE FILE**, **CREATE DIRECTORY**, **DELETE DIRECTORY**. Manual §12.12 and §12.14–16.
