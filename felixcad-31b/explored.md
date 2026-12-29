# FelixCAD 3.1b: what has been explored

## Writer stage (Sonnet, 29 Dec): guide.md written; these were open above and are now tried
- DIMROT, DIMCON/DIMBAS/DIMSER (first step only), DIMDIA, DIMCENT, DIMORD, DIMA3P, DIMA4P, DIMTNEW, DIMTMOVE, DIMTROT, DIMTHOME, DIMOBL, DIMUPD, DIMTYPE and its four sub-dialogs.
- UCS origin, R Z, C (manager dialog), W.
- HIDE: works with one drawing open (dialog "Hidden Lines", writes NONAME_0.FLX and opens it).
- ATTXEDIT, ATTEDIT, ATTVALUE, ATTMOVE, ATTROT, ATTEXP (wrote CFG\ATTEXP.TXT: '250').
- SETLIB, LIBRARY (OFFICE.PLB, Insert -> QINSERT *...OFFICE01.FLX, placed), PLBSETUP (opened only).
- SPLINE, wide polyline, layout viewport saved as FLX, DXF, DWG R14 and reopened (testdata).
- The manual has 356 pages; `manual.txt` in the work folder stops near page 228. Full text: `manual-all.txt` there.

## For the writer
**Sources on disk:** manual `C:\FELIX31\MANUALS\FELIXCAD.PDF` (User's Guide, November 1997; text in the work folder as `manual.txt`, 8,763 lines), `PGUIDE.PDF` (Lisp, menus, dialogs), help `APPLIC\FCAD.HLP`, menu `APPLIC\FCAD31.MNU`, command file `FCAD31.CMD`, side palettes `APPLIC\FC_*.MNP`. Paths under `wp/drive_c/FELIX31/`. The menu list below is taken from the MNU file.
**Tried (2 explore agents):** draw commands; TEXT, HATCH, four dimension kinds; all the main modify commands (stretch, expand, lengthen, change, intersect, delete partial, rejoin, fillet, chamfer, four arrays); polyline editing, vertex move, B-spline and curve fit; parts and INSERT (works repeatedly), attributes; properties, undelete, entity info; typed object snaps, Settings (all six tabs), grid/snap/ortho, units; zoom fit/back, 3D view direction, layout with a viewport; every Save As format, WMF and BMP out; layers, linetype, colour, thickness; Lisp.
**From the manual/help only, or open (most useful first):** VTXEDIT Insert/Delete/Width, POLYEDIT Close/Join; other ZOOM/PAN commands and named VIEWs; UCS; HIDE/RENDER; printing (no printer here); part library; MERGE, external parts; ATTEDIT family; remaining DIM commands; RTEXT, TEXTEDIT, FONT; HPEDIT; PCONTOUR, SKETCH, DRAWMODE; clipboard; File Manager, Configure, palettes, Window commands, Help.
**Test files still missing** (object kinds not drawn): spline and curve-fit polylines, a wide polyline, a layout with a viewport.

**Traps (seen here):**
1. In Wine, menu items are greyed with a drawing open (all Draw; Save, Save As, Save All, Print, Close). Commands and toolbar work. Not known on real Windows: keep out of the guide or put in review notes.
2. Enter on an empty line repeats the last command. Esc cancels (`*** Cancel ***`).
3. `UNDO` asks for `<Number>` and rejects anything else with `* Input Error! *` until Esc. `U` undoes one step (the menu's Undo sends `_U`).
4. 2DFACE takes corners zig-zag (1-2 bottom, 3-4 same direction on top). Going round the outline gives a bow tie.
5. `OFFSET` asks for the object first, not a distance, and then "Offset through point:".
6. `ARRAY` first shows `Individual>`: type the mode (`R`) there. `L` typed there gives `Input Error!`.
7. A `.FLK` lock left by a crash stops opening: `File C:\...\X.FLX locked on Tue Dec 29 15:16:06 2026 by NAME!`. Delete Lock Files / remove it.
8. `FILEDIA` 0 makes file commands ask at the command line; the extension then picks the format (.DWG = R12).
10. At `Select ...` and `Select first entity:` prompts, typed coordinates on the object work as a pick. SPLINE and PCURVE reject `L` (`Invalid point. Try again:` `No entity selected!`): give a point on the polyline.
11. `FILEDIA` was found back at 1 more than once after earlier work (and after a restart): set it again before NEW/OPEN. The BMPOUT/WMFOUT file dialog appears even with 0, and needs backslashes (`/` gives `A filename cannot contain any of the following characters: / : < > |`).
12. Enter after a finished command starts it again, so a spare Enter leaves you inside e.g. `ARRAY`, where other text gives `Input Error!`; Esc.
9. (Wine setup) empty file dialogs mean the account's profile folders are missing; see how-to.

## Differences from the FelixCAD 5 LT guide (`programs/felixcad/new/guide.md`)
Seen: no Startup Assistant; command line is at the **top**; menus are File, Edit, Draw, Modify, Detail, Dim, Parts, Options, View, Window, ? (no Tools menu); New asks for a file name straight away; text is `TEXT` with a dialog; DWG R12/R13/R14 and DXF save without any upgrade alert (5 LT trial refused them; 3.1b has no 2000 format); FLX header `00 04 FCAD 97` (5 LT: `00 09 FCAD 2000`); 30-day box says "You are using the program since 1 days with the 30-day evaluation period." with only OK. From the menu file: `PCONTOUR` (5 LT guide: BPOLY), no Sketch or Documentation Marks entries. Not checked: whether 3.1b has DTEXT, BPOLY, SKETCH as typed commands.

## Screen
Command line/history area top centre; `TSCREEN` or the **T** button opens "Command History / Lisp Interpreter". Toolbar top left (New, Open, Save, Print, ...; delete/undo/redo). A row of context buttons under it changes with the command (idle: PreSelect, Delete, ChangeProp, CopyProp, Pan, View, Planview, Identify, Distance, IntEndSnap; in LINE: Undo, Close). Left side bar: Ortho/Snap/Grid boxes, current layer `0`, linetype `Solid Line`, colour, zoom/pan buttons. Status line: `WCS` and X, Y, Z. A new drawing shows about 13.6 x 9 units. Start: `FelixCAD 3.1 for Windows NT and Windows 95`, `Startup... OK`.

## Checklist
`[x]` tried to completion, `[~]` partly, `[ ]` open (name from the menu file). Screenshots in `screens/` (`xNN.png` are the second agent's).

### File
- [x] New `NEW`: "New File" dialog, default `NONAME_0.FLX`, type "Drawing (*.flx)", "Load Template" box and "Template Drawing" button (template not tried). FILEDIA 0: `File name:`; existing: `File C:\T\POINT.FLX already exists! Overwrite <N> ?`
- [x] Open `OPEN`: FLX 3.0, FLX 2.1, DWG R12/R13/R14, DXF all reopened (our own files only).
- [x] Close `CLOSE` (Ctrl+F4; unsaved: "Drawing C:\T\NAME.FLX changed and not yet saved! Save Drawing?" Yes/No/Cancel).  - [x] Save `SAVE`: `Regenerating ...`; leaves NAME.BAK.
- [x] Save As `SAVEAS`: "Save As" dialog, "Files of type": FLX 3.0 Drawing, FLX 2.1 Drawing, AutoCAD R12 File (*.dwg), R13, R14, DXF. (`saveas-types.png`)
- [ ] Save All `SAVEALL`  - [ ] File Manager `FILEMAN`  - [ ] Delete File `DELFLK`  - [ ] Send `SENDFLX`, `SENDALL`
- [~] Print `PRINT`: alert "No standard printer installed!" (no printer in this setup)  - [ ] Printer Setup `PSETUP`
- [x] Layout Mode / Model Space `TLMODE`: toggles; layout starts empty (black). Run again to return.
- [~] Layout Viewport Control `VIEWPORT` (in layout): buttons New, ON, OFF, Layer, PLayer, View...; `First corner:` `Opposite corner:` (1,1 to 7,7) made a viewport showing the model (x128). Only New tried.
- [ ] Configure `CONFIG`  - [ ] Palette Manager `PALMAN`
- [ ] Resource Manager: `TEMPLATE`, `UNITSETUP`, `PALETTE`, `MENU`, `DLGEDIT` (DME.EXE), `BMPEDIT`, `LOADLISP`, `RUNMACRO`, `LISTFILE`, `EDITOR`
- [~] Exit `EXIT` (Alt+F4; save test)

### Edit
- [~] Undo `U` / `UNDO` (see traps)  - [~] Redo `REDO` (ran, no message; effect not checked)
- [x] Delete `DELETE` (also `ERASE`): `Select objects:`, ` 1  selected.`, `*** 1  selected. ***`; `ALL`, `L` (last) work.
- [x] Undelete `UNDELETE`: prompt `Undelete>`, and all deleted objects are back (4 deleted with `DELETE ALL`, 4 returned).  - [ ] `COPYSELECT`  - [ ] `PASTE`
- [x] `BMPOUT`: `Specify region to handle:` (Window, View, Extents; `E`), `Width (10...2000 pixel) of bitmap <138>:`, `Height (10...2000 pixel) of bitmap <68>:`, `Output to:` (File, Clipboard; `F`), Save As dialog. Wrote a 1-bit BMP (name lower-cased).
- [x] `WMFOUT`: `Specify region to handle:`, `Output to:` `F`, Save As "Windows Metafiles (*.WMF)"; 700-byte file. Clipboard choice not tried.
- [x] `PROPEDIT` (button ChangeProp): select, Enter; dialog "Edit Properties of Entities": Layer..., Linetype... (BYLAYER), Color... (BYLAYER, swatch), Thickness. Typing 1 in the colour box made the object red (x97).
- [x] `COPYPROP`: `Select entity for reference properties:` then `Select objects to modify...` `Select objects:`, Enter.  - [ ] `PROPLAYER`  - [ ] Explode `XPLODE`
- [x] Entity Info `EINFO`: `Select objects:`, Enter; window "Tables" / ENTITY INFORMATION, buttons Copy to Clipboard, Close. For a part insert: Type INSERT, Layer 0, Line type "Layer's line type", Color "Layer's color", Handle ID, Part name, Insertion point, Rotation angle, X/Y/Z scale factor, Attributes follow flag. For a LINE: Start point, End point, Length (x69).
- [ ] Drawing Database Tables `TABLES`  - [ ] Purge/Rename `TABSERVICE`
- [x] Identify `ID`: `Point: 3,4` -> `X: 3.00 Y: 4.00 Z: 0.00`
- [x] `DIST`: `First Point:` 0,0 `Second Point:` 3,4 -> `Distance: 5.00 Angle in XY plane: 53 Angle from XY plane: 0` / `Delta X: 3.00  Delta Y: 4.00  Delta Z: 0.00`
- [x] `AREA`: points 0,0 4,0 4,3, Enter -> `Area = 6.00` `Length = 7.00`, then asks `First point:` again.

### Draw (prompts verbatim)
- [x] `LINE`: `From point:` `To point:`... Enter ends. Buttons Undo, Close.
- [x] `CIRCLE`: `Center point:` `Radius <1.50>:`
- [x] `ARC`: `Start point:` `Second point:` `Endpoint:`
- [x] `NGON`: `Number of sides <4>:` `First corner of side:` `Distance or second corner of side:` (button Width)
- [x] `RECTANGLE`: `First corner of rectangle:` `Opposite corner:`
- [x] `ELLIPSE`: `Center point:` `Primary radius:` `Secondary radius:` (points)
- [x] `TRAPEZOID`: `Command TRAPEZOID loaded.` `Insertion point:` `Insertion angle <0>:` `Diameter of first side:` `Length:` `Diameter of second side:` (second 0 gives a triangle)
- [x] `CHAIN`: `First point:` `Next point:`; `C` closes.
- [x] `POLYLINE`: `First point:` `Next point:`; `A` -> `Endpoint of arc:`; `C` closes; Enter ends.
- [ ] Polyline Contour `PCONTOUR`
- [x] Filled Faces `2DFACE`: `First point:` `Second point:` `Third point:` `Fourth point:`, then `Third point:` for a strip; Enter ends.
- [x] Rings `RING`: `Center point:` (repeats); `D` -> `Inner diameter <0.50>:` `Outer diameter <1.00>:`
- [x] Construction Points `POINT`: `Point:` repeats.
- [x] `3DFACE`  - [x] `POLY3D` (both from Lisp)
- [ ] Drawing Modes `DRAWMODE`  - [ ] `SKETCH`, other typed commands in the manual

### Modify
- [x] `MOVE`: select, Enter, `Basepoint:` `Second point of displacement:`
- [x] `COPY`: `Basepoint:` `Target point:`
- [x] `ROTATE`: `Basepoint:` `Rotation angle:` (30 = anticlockwise)
- [x] `SCALE`: `Basepoint:` `Scale factor:`
- [x] `MIRROR` (keeps original) / [x] `FLIP` (moves): `First point of mirror axis:` `Second point:`
- [x] `STRETCH`: `Select objects:` (buttons Crossing, CPolygon, Remove) `C` -> `First corner:` `Other corner:`, Enter; `Basepoint:` `Second point of displacement:`. Corners inside the crossing window moved, rectangle got wider (x84). [ ] Displacem. option.
- [x] `ARRAY`: `Individual>` takes `I` (copies to target points, help), `R`, `N`, `C`. R: prints `_RECTANG`; `No. of columns:` `No. of rows:` `Distance between columns:` `Distance between rows:` (3, 2, 2.5 gave six circles). N: `_CIRC.NROT`, C: `_CI.ROT` (copies turned); both `Center point:` `Number of items:` `Angle to fill <360>:` (Enter = full circle) (x87).
- [x] `OFFSET`: `Select entity (line, circle, arc, 2D-polyline):` `Offset through point:`; repeats.
- [x] `TRIM`: `Select entities for cutting edge (line, circle, arc, 2D polyline):` Enter, `Select entity to trim (...)`.
- [x] `EXPAND`: `Select entities for border edge (line, circle, arc, 2D polyline):` Enter, `Select entity to extend (line, arc, 2D polyline):` repeats; the end near the pick was extended to the edge.
- [x] `FILLET`: `Select first entity:` `R` -> `Fillet radius <0.00>:` 0.5, `Second entity:`. Buttons Polyline, Distance, No_Trim.
- [x] `CHAMFER`: `D` -> `First chamfer distance <0.00>:` `Second chamfer distance <0.00>:`, `Select first entity:` `Second entity:` (0.5 is cut from the first line, 0.3 from the second) (x82). `P` -> `Select 2D polyline:` chamfers every corner (x95). `FILLET` `P` rounds every corner of a polyline likewise (x99).
- [x] `INTERSECT`: `Select first line:` `Second entity:`; both crossing lines cut at the crossing, the picked parts stay.
- [x] `LENGTHEN`: `Select entity (line, arc):`, `Current Length <1.50>: Dynamic:` with buttons Total, Percent, Relative; `T` -> `Total: 2.5`; the end nearer the pick grows; asks for the next entity.
- [x] `DELPARTIAL`: `Select entity (line, circle, arc, 2D-polyline):` `First point:` `Second point:`; the piece between is removed, leaving two lines. [ ] "1 Point" split (help).
- [x] `REJOIN`: `Select the first entity (Line, Arc) to rejoin:` `Select other line:`; the two pieces became one line again.
- [x] `POLYEDIT`: `Select a 2D polyline:` `Select option:` (buttons Close, Join, Width); `W` -> `New width of polyline <0.00>:` 0.15. [ ] Close, Join (help).
- [~] `VTXEDIT`: `Select a 2D polyline:` `Next:` (buttons Next, Previous, Insert, Move, Delete, Width); Enter steps to the next vertex, `M` -> `New position:`; Esc ends (x92, x93). Insert, Delete, Width from help.
- [x] `SPLINE` (loads `utils\flx_spln.lsp`): `Select polyline to alter to B-spline:` `Number of segments for approximation (2 to 1024) <8>:`; curve need not pass through the middle vertices. `SPLINE D` -> `Select B-spline to decurve:` restores the straight polyline.
- [x] `PCURVE`: `Select 2D-polyline to alter to curved polyline:` `Number of steps for interpolation points (0...6) <3>:` `Tension (0.0 ... 1.0) <0.50>:`; curve passes through the vertices (x91). [ ] `PCURVE D`.
- [x] `CHANGE`: `Select entity (line, circle, arc, text, attrib definition, insert):` Enter, `Modification point:`; for a line the end near the pick moved there. Other object kinds from help.  - [ ] Modify Parameters `EDITPAR`

### Detail
- [x] `TEXT`: dialog "Text": text box; Insertion Point X/Y/Z + "Interactive" (on); Height 0.20; Angle 0; Font STANDARD; Insertion Reference TL TC TR CL CC CR BL(default) BC BR UL UC UR; Align, Fit, Center; OK, Cancel. Then `Insertion point:`. Typed X/Y with Interactive off were ignored (text at 0,0; one method, three times). (`text-dialog.png`)
- [ ] `RTEXT`  - [ ] `TEXTEDIT`  - [ ] `TCORRECT`  - [ ] `FONT`  - [ ] `FCOMPILE`
- [x] `HATCH`: `Select objects:` (pick on an edge), Enter; dialog "Cross Hatching": File Name `C:\FELIX31\APPLIC\FCAD.PAT` + Find; Pattern Type ANSI31-ANSI38 (ANSI31 "Iron, Brick, Stone masonry"); Angle 0; Factor 1; Pattern / Standard / Cross; Associative (on); Create single lines (greyed). Angle 45 turns ANSI31 upright.
- [ ] `HPEDIT`  - [ ] `DIMDRAW`  - [ ] `DIMEDIT`

### Dim
- [x] `DIMHOR`: `First point:` `Second point:` `Position of dimension line:` `Dimension text <2.00>:` (Enter)
- [x] `DIMVER`, [x] `DIMALI` (Lisp, same prompts)
- [x] `DIMRAD`: `Select arc or circle:` `Dimension text <1.50>:` `Leader length:` (Enter); draws `R1.50` and a centre cross.
- [ ] `DIMROT`, `DIMCON`, `DIMBAS`, `DIMSER`, `DIMDIA`, `DIMCENT`, `DIMA3P`, `DIMA4P`, `DIMORD`, `DIMUPD`, `DIMTNEW`, `DIMTMOVE`, `DIMTROT`, `DIMTHOME`, `DIMOBL`, `DIMTYPE`

### Parts
- [x] Define `PARTDEF`: dialog "Part Selection": Part Name, Existing Parts, Preview; Delete Defining Objects (default) / Maintain Objects / Replace by Instance. Then `Insertion base point:` `Select objects:`.
- [x] Insert `INSERT`: dialog "Insert Part": Part Name (last name prefilled), External, Internal; Insertion at X Y Z (Interactive on), Scale Factor 1 1 1, Rotation 0, Default, Exploded; OK, then `Insertion point:`. Worked every time (8 inserts, two drawings): scale 1.5/0.5 with 45 degrees; Exploded leaves plain circle and line. Scale and rotation go back to 1 and 0 each time the dialog opens. The earlier two failures were not reproduced (x63, x65).
- [~] `QINSERT`: `Part name <P1>:` `Insertion point:` `X Factor <1>:` (buttons X=Y=Z=1, Corner, XYZ); cancelled there.
- [x] `INSERTQ`: dialog "Part Selection" (Part Name, Existing Parts, Preview); pick, OK, `Insertion point:` (buttons Factor, Rotation).
- [x] Attribute Definition `ATTDEF`: dialog "Attribute Definition": Name, Request, Value; Insertion point X Y Z / Interactive; Height 0.20, Angle 0, Font STANDARD; Reference Point (BL); Align, Fit, Center; Flags Invisible, Constant, Preselect. Then `Insertion point:`; the NAME shows in the drawing (x110).
- [x] Attributes on insert: after `PARTDEF` including an ATTDEF, `INSERT` asks `Insertion point:` then opens "Modify Attribute Values" (part name; columns Name (shows the Request text), Value; edit box; OK); the value shows in the drawing (x112).
- [x] `PARTDEF` with `FILEDIA` 0 asks at the command line: `Part name:` `Insertion base point:` `Select objects:`; the defining objects are deleted.
- [ ] `LIBRARY`, `SETLIB`, `PLBSETUP`, `MERGE`, `ATTXEDIT`, `ATTEDIT`, `ATTVALUE`, `ATTMOVE`, `ATTROT`, `ATTEXP`, `PARTEXP`, `ATTDEDIT`, `GROUP`, `XLINK`

### Options
- [~] Layer Manager `LAYER`: fields Layer, Current, New, Rename, Select; "Current Layer", "Used Layers: 1 of 4096"; On/Off, Unlk/Lock, Thw/Frz, Linetype, Color; "Alphabetically Sorted". Made WALLS (New, select row, Current, OK). New layer: On, Unl, Thw, CONTINUOUS, Black.
- [x] Linetypes `LINETYPE`: "Open Linetype File" (APPLIC: INCH.LIN, MM.LIN), then list, all preselected: CENTERLINE, DOT, DASHED1, DASHED2, DASHDOT, DASH2DOT, BORDER.
- [x] Current linetype/colour/thickness by variable: `(setvar "CELTYPE" "DASHDOT")`, `CECOLOR` 1 (256 = by layer), `THICKNESS` 1.5.
- [x] `SETTINGS`: dialog with six tabs (x101-x106). Object Snap: OFF button; Intersection, End Point, Mid Point, Point, Next on Entity, Center Point, Quadrant, Insertion Point, Tangent, Perpendicular; Cursor Snap Box 5, Select Box 5 (1-500 pixel). Snap/Grid: Snap Grid Active, Width 1.00, Height 1.00, Origin 0,0; Grid Spacing Active, Factor 1 (buttons 10, 2, 1:1, 0.1, 0.5); Orthogonal Mode Active. Draw Modes: Linetype Scale Factor 1; Fill Solid Entities (on); Arc Segments 48 (8-1024); Attribute Display Mode (Display as defined / all invisible / Display all); 3D Face Edges (Display as defined / Display all). Construction Points: 20 point symbols; Absolute Size / Relative to Screen, 5 Percent. View Parameters: Zoom In Factor 0.5, Zoom Out Factor 2, Pan Factor 0.5; Apply plan view to UCS settings (off); Display Coordinate Symbol (on). Edit Parameters: Mirror Text, Mirror Hatch (off); Offset Default Distance 0.00; Trim-Mode (on), Fillet Radius, Chamfer Distance 1 and 2; Highlight objects when selected (on), as dotted line (off), Let Groups be selectable (on).
- [x] `TGRID`, `TSNAP`, `TORTHO`: toggle the Grid/Snap/Ortho boxes at the left; grid shows as dots (x107). Effect of snap/ortho on drawing not tried.
- [x] `PRECPAR`: dialog "Precision Helps" (snap grid, grid spacing, object snap, ortho, cursor boxes in one) (x108).
- [x] `SETUP`: "Drawing Setup: Units of Measurement": Linear Units Format Decimal, Decimal Places 0.01; Angular Units Decimal Degrees, 0 places; Orientation (two buttons); Angle 0 Direction (arrows, 0) (x109).
- [x] Typed snaps at a point prompt: `end`, `mid` -> `of object:` then pick; `cen` asks the same (not completed). Others (int qua ins tan per pnt nxt) from the side palette.
- [ ] `SETLAYER`, `QLAYER`, `SETLINETYPE`, `SETCOLOR`, `THICKNESS`, `UCS` (and C, R Z, V), `UCSFOLLOW`, Palette Tools

### View
- [x] `ZOOMFIT` fills the window with the drawing; `ZOOMBACK` returns.
- [~] `3DVIEW`: dialog "View Direction": preview, Phi and Theta sliders, "View from" buttons (top, bottom, sides, four isometric), Refer to WCS, Drawing Preview. An isometric button + OK showed the drawing in 3D (x131). `PLANVIEW` ran (help: back to plan view).
- [~] `HIDE`: once, with several drawings open, alert "Unable to create another drawing!" (x132). Not retried.
- [ ] `VIEW`, `PAN`, `ZOOMWIN`, `ZOOMFAC`, `ZOOMIN`, `ZOOMOUT`, `PANUP/DOWN/LEFT/RIGHT`, `(ZOOMPAGE)`, `FHIDE`, `RENDER`, `RCONFIG`, `LICHTEDIT U`, `LIGHT`, `LIGHTEDIT`, `ARENDER`, Raster palette (`RASTER ...`, `RZOOM`), `VIEWPAR`

### Window
- [ ] `WCASCADE`, `WTILE`, `WICONARR`, `REDRAW`, `REGEN`, `REGENALL`, `WOPEN`, `QWOPEN`, `WCLOSE`

### ? (help) and other
- [ ] Help `?` (not opened; browser launch is off), `TUTOR`, `ABOUT`  - [x] `TSCREEN`
- [x] Lisp at the command line: `(getvar "FILEDIA")` -> `1`; `(load "C:/T/gen.lsp")`; `(command ...)` drives NEW, draw and dimension commands, SAVE, OPEN, SAVEAS, CLOSE. `(setvar "CMDDIA" 0)` -> `Error: Invalid parameter`.
- [ ] Side palettes (`FC_*.MNP`): Snap (end mid int cen qua ins tan per pnt nxt), Zoom, View, Raster, Tablet, Digitizer.
