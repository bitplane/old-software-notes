# RiscCAD 8.01: what has been explored

## For the writer
Start from the 8f demo guide (programs/risccad-demo/new/guide.md). This section is what was seen in 8.01 (29-31 Dec) and alone should be trusted over the older notes. Anything not listed here is **not checked in 8.01**: take it from the demo guide or the CD manual and say so. Pictures named below are in the work folder's shots/.

**Saving works and is reliable**: hexagon saved first try, restarted, reopened; about 25 more saves since (s2, s3).

### Saving and opening
- Save drawing: F3, disc button or Drawing menu. Box "Save": path field, "Clipboard" (greyed), Cancel, Save. Type a full path + Return (HostFS::HostFS.$.D.name). Over an existing file: "A drawing with this name already exists. Click on Save to replace the old file with the new version." Cancel / Save. (F3 once did nothing after a window had been dragged; the disc button worked.)
- Save symbol (Shift-F3): box "Save symbol", folder "$" (the library root), name "Symbol", Cancel, Save, "Clipboard". Writes !Library.Root.NAME, filetype 020. Click Save (Return once did not save). Inserted from the Library button: listed beside the folders, preview with red + and percentage, Insert, click, Adjust. **Trap**: saved without setting the reference point, the symbol's insertion point is the paper's bottom left corner, so it lands far from the click.
- Save template (Ctrl-F3): box "Save template", name "Template"; writes !Templates.Root.NAME (020). Reopening it: opened as a drawing by path; "Load template" on the icon bar menu pictured (tm.png), not read.
- Before symbols work, the Filer must have seen !Library and !Templates, else "Filing system or path CADLibrary: not present. (Error code 27370)".
- **Closing a changed drawing asks** "Do you want to save your edited drawing ?" Discard / Save (the demo discards silently).
- No "Save to CADStore", no "Load from CADStore", no "Protection...", no "Password maintenance" in 8.01 (menus seen; CADStore is not in the manual).

### Plot (to a file)
- Open: Adjust on the printer button, or Drawing > Plot... (Shift-Print did nothing under the emulator). Box titled with the driver, at first "CalComp 5624 inkjet": Pen usage (Layer, Pen No, Speed, Use pen 1 only, Thick lines); Plot position (Scale plot by, X offset (mm), Y offset (mm), Centre plot); Output (Parallel, Serial, File, Queue greyed, Immediate); Drivers, Scan, Output as screen, Cancel, Plot.
- Drag a driver from !Drivers.Drivers.Misc onto the upper part of the box: "Plotter driver for DXF loaded." Misc: DXF, DXF_E (exploded), CSV ("Point to CSV", points only), Lister ("Object Lister"). Also !Drivers.Drivers.HPGL (DXY1300, DXY1300T, DraftPro, DraftProT) and Graphtec (MP3x00): not loaded.
- Choose File, then click the menu button beside the field: a Save box "Plot" opens; type the path, Return. **Trap**: the field itself takes no typing; keys go into "Scale plot by" (which became 0). Without a path: "To save, drag icon to directory viewer." A box "Plotting to file" (Vectors, Bytes, Lines, Time, Layer) has Close.
- DXF: LINE entities in mm, layers named by number. All four Misc drivers wrote files. HPGL: an earlier plot with the default driver (testdata allhpgl,021).
- Print: not tried (no printer driver).

### Converters (CD, UTILITIES archive, ArcFS; not installed by !INSTALL)
- UTILITIES holds !Plotters (with !RiscDXF and !RiscDRAW inside) and !NetPlot. nspark reported a CRC error on !RiscDXF's !Runimage, but it ran and converted correctly.
- !RiscDXF (help: version 1.60): "Set source and destination files"; Source, Destination, Scale 1.000, Millimetres / Inches, Explode text, Explode symbols, Quit, Start. Drag the file to Source, drag the Destination icon into a directory window ("Ready to start"), Start. A typed destination path alone gives "No destination file". Both directions tried: RiscCAD > DXF, and DXF > RiscCAD (hexagon exact, layer "9").
- !RiscDRAW 1.00: **Draw > RiscCAD only**; Source, Destination, Smoother curves. Same dragging. Rectangle and text came through (on layer 0). Its help: converts "all normal text, and lines", curves are split into lines, grouping ignored.
- !NetPlot (network plot server, needs a plotter: not run), !Plotters (opens its Queue folder; not tried further), !Settings (installed; not run).

### First drawing from the demo guide in 8.01 (s9 sheet, plate,020)
All ten steps work with the same places, keys and coordinates, ending in a real save (F3). Differences:
- Tools window is **one column of 11**: Point, Line, Circle, Arc, Text, Symbol, Dimension, Enquire, Edit, Select, Construction (demo guide: two columns, no Symbol).
- Help line says "Cursor", not "At cursor": "Line (Cursor): Enter start of line" / "Enter end of line", "Rectangle : Enter first corner", "Dimension : Enter point for dimension", "Text (Cursor): Type text then enter point", "Point (Cursor): Enter snap point", "Select : Select object (use adjust for multiple objects)", "Select (Move): Enter destination point of move".
- **The Rectangle tool makes four loose lines, not a group** (read from plate,020 and rect,020); step 7 (Ungroup) is not needed. Polygon does make a group.
- Line toolbox has **11** icons (6 + 5), no Chamfer; Rectangle is still the tenth.
- Step 10: F3 saves; closing a changed drawing asks.

### Demo guide section by section
- Starting / screen: same, except the Tools column and icon bar menu: **Info, Preferences, Load template, Quit**. Help line at start "RiscCAD (c) 1990-2000 David K Buck. Select a drawing tool". Snap window: the same 12 buttons. Toolbar: same. Coordinates window "XY": same. Needs RISC OS 4 (RISC OS 5 refuses it) and Wimp$Scrap.
- Toolboxes: Circle 9 icons, Text 6, Line 11, Dims 23 (demo list 22; the manual names four external diameter types).
- Drawing menu: Drawing info... ^F1, Save drawing... F3, Save symbol... Shift-F3, Save template... Ctrl-F3, Drawing setup... Shift-F10, Print... Print, Plot... Shift-Print. Drawing info box "About this drawing": Filename, Modified, Size, Scale, Units, Paper size, Selection, Size, Created, Editing.
- Style menu: same items ("Alignment"); with nothing selected it has "Dimension style ^D". Text size box "Text size" (2), "Text angle" (0), Cancel / OK: 5 and 30 applied. Italic Ctrl-I, Underline Shift-Ctrl-U, Boxed Ctrl-B all applied. Shift-F5 / Shift-F6 on a selection open "Scale by" / "Rotate by" with "Use reference point".
- Select menu: same items and keys. Transform, Windows, Utilities menus: same items.
- Rectangular array box: Rows, Columns, Column offset (X), Row offset (Y), "Select offset after OK", "Place box after OK", "Centre objects" (greyed), "Use original"; Close, OK. Down arrow moves between fields. 3 x 4 at 20 mm gave 12 circles.
- Ctrl-F10 mirrors left-right about each object's own centre; the reference point was ignored.
- Line style: window "Line style for 'NAME'": six patterns, layer, Thickness (0.3mm on Light_outlines; field takes no typing), Cancel, Set. Dashed applied to the whole layer.
- Area fill (Ctrl-F): window opens partly **off the top** of a 1024x768 screen; visible: Up, Add, Edit, Delete, Show patterns, Try, Scale, Angle, Indent 0.2mm, Close, **OK** (demo: Hatch). Return did nothing; on an ungrouped rectangle. No hatching made.
- Library: folders Architect, Electrical, Flowchart, Interior, Landscape, Logic, Maps, Mechanical, Panels (demo: three); Up, Root, Open, Delete, Close, Insert.

### Open
Move by (one try, the objects did not move). Reopening: rect and rectgrp were run again but the window title was not confirmed by OCR; textsize, onecircle and the saved symbol file were not reopened by path. The pictures in testdata/opened/ were checked by window title only, not by eye. CSV of a drawing with points not made.
Hatching (group first, then drag the Area fill window down); line thickness; layer colour and the Layers box (lay.png taken, not read); Preferences (pref.png, not read); mirror/rotate/scale with reference point, polar array, step and repeat, copy/paste; snaps other than Grid; other circle, arc, line and dimension constructions; Edit, Enquire, Construction tools; Display control, Grid, Scale view, Cursor style, Drawing setup, Save defaults; Print; HPGL driver dialogue. **The demo's two crashes (Line > Angle bisect, Arc > Divide) are not tested in 8.01.**

### Traps for driving it
Error boxes block everything until Continue. Four drawing windows at most. Keys go to the window with the caret. Library rows: clicking 15 px low picks the next folder.

## Checklist (from the reference manual; names as the manual gives them)

## Drawing tools  (ref. manual CHAP02)

## Main toolbox  (ref. manual CHAP02)

## Point Toolbox  (ref. manual CHAP02)
- [x] Cursor: Create point at cursor position. -- TRIED: saved points (2 points)
- [ ] Mid point: Place mid point between two positions.
- [ ] Corner XY: Place point at the X coordinate of the first position indicated, and t
- [ ] Intersection of 2 lines: Place point at the intersection of two lines.
- [ ] Intersection of line and circle: Place point at the intersection of a line and circle.
- [ ] Intersection of 2 circles: Place point at the intersection of two circles.
- [ ] Point layer: Specify layer onto which all points are placed.

## Line Toolbox  (ref. manual CHAP02)
- [x] Cursor: Place line between two positions indicated. -- TRIED: saved line (50 mm)
- [ ] Fixed line: Placed line of fixed length and angle. Create lines locked to angle mu
- [ ] Perpendicular line: Construct perpendicular line.
- [ ] Tangent to circle: Construct line tangent to circle.
- [ ] Tangent to 2 circles: Construct line tangent to two circles.
- [ ] Line normal to circle: Construct line normal to circle.
- [ ] Divide into 'n' parts: Divide a line into 'n' parts by spacing points along its length.
- [ ] Parallel line: Construct a line parallel to an existing line.
- [ ] Bisect angle: Create line bisecting angle of intersection of two existing lines.
- [x] Rectangle: Create rectangle. -- TRIED: two corners; saved rect
- [x] Polygon: Create regular polygon. -- TRIED: centre, then a corner; 6 sides by default; saved poly

## Circle Toolbox  (ref. manual CHAP02)
- [x] Cursor: Construct circle at positions indicated. -- TRIED: centre then point; saved circle
- [ ] 2 point: Construct a circle from 2 opposite points on the circumference.
- [ ] 3 point: Construct a circle from three points on the circumference.
- [ ] Fixed radius: Create a circle of fixed radius.
- [ ] Fixed diameter: Create a circle of fixed diameter.
- [ ] Divide into 'n' parts: Divide the circle into 'n' parts by placing points around the circumfe
- [ ] Parallel circle: Construct a circle parallel to an existing circle.
- [ ] Unknown size: Create a circle the same radius as an existing circle or arc.
- [ ] Centre mark: Create centre lines on circle or arc.

## Arc Toolbox  (ref. manual CHAP02)
- [x] Cursor: Construct arc at positions indicated. -- TRIED: centre, start, end; anticlockwise quarter; saved arc
- [ ] Start, end, centre: Construct arc specifying three points on circumference.
- [ ] Start, centre, end: Construct arc specifying three points on circumference.
- [ ] Fixed angle: Construct arc of fixed angle.
- [ ] Fixed radius: Construct arc of fixed radius.
- [ ] Fixed angle and radius: Construct arc of fixed angle and radius.
- [ ] Divide into 'n' parts: Divide an arc into 'n' parts by spacing points around the circumferenc
- [ ] Parallel arc: Construct an arc parallel to an existing arc.

## Text Toolbox  (ref. manual CHAP02)
- [x] Cursor: Place text at cursor. -- TRIED: type, then click (status "Type text then enter point"); saved text
- [ ] Scaled: Scale text between two positions indicated.
- [ ] Rotated: Rotate text between two positions indicated.
- [ ] Text generation: Automatically generate a text sequence.
- [ ] Text layer: Specify layer onto which all text is placed.
- [ ] Text entry: Open text entry dialogue.

## Symbol  (ref. manual CHAP02)
- [ ] Symbol: Place symbol.

## Dimension Toolbox  (ref. manual CHAP02)
- [ ] Linear internal: Create linear internal dimension.
- [x] Linear external: Create linear external dimension. -- TRIED: two points, then position; "40" shown; saved dim
- [ ] Linear external left: Create left linear dimension.
- [ ] Linear external right: Create right linear dimension.
- [ ] Horizontal internal: Create horizontal internal dimension.
- [x] Horizontal external: Create horizontal external dimension.
- [ ] Vertical internal: Create vertical internal dimension.
- [ ] Vertical external: Create vertical external dimension.
- [ ] Diameter internal: Create internal diameter dimension. Indicate text position.
- [ ] Diameter external type 1: Create external diameter dimension.
- [ ] Diameter external type 2: Create external diameter dimension.
- [ ] Diameter external type 3: Create external diameter dimension.
- [ ] Diameter external type 4: Create external diameter dimension.
- [ ] Radius internal: Create internal radius dimension.
- [ ] Radius external type 1: Create external radius dimension.
- [ ] Radius external type 2: Create external radius dimension.
- [ ] Radius external type 3: Create external radius dimension.
- [ ] Radius external type 4: Create external radius dimension.
- [ ] Pointer style 1: Create line with arrowhead at start.
- [ ] Pointer style 2: Create line with arrowhead at both ends.
- [ ] Pointer style 3: Create line with arrowhead at start and bubble text at end.
- [ ] Pointer style 4: Create two lines with arrowhead at start and bubble text at end.
- [ ] Dimension style: Open dimension style dialogue.

## Enquire Toolbox  (ref. manual CHAP02)
- [ ] Enquire distance: Report the distance between two positions.
- [ ] Enquire object: Report information on the chosen object.
- [ ] Enquire perimeter: Report perimeter of the chosen boundary.

## Editing Tools  (ref. manual CHAP03)
- [ ] Edit tool: The Edit tool allows objects which have already been created to be pic

## Stretch tool  (ref. manual CHAP03)
- [ ] Stretch: The stretch tool allows an area of the drawing to be moved, whilst ret
- [ ] Break line: Break line.
- [ ] Break circle: Break circle.
- [ ] Break arc: Break arc.

## Trim tool  (ref. manual CHAP03)
- [ ] Trim line: Trim line.
- [ ] Trim circle: Trim circle.
- [ ] Trim arc: Trim arc.

## Fillet tool  (ref. manual CHAP03)
- [ ] Fillet between 2 lines: Fillet between two lines.
- [ ] Fillet between line and circle: Fillet between line and circle.
- [ ] Fillet between 2 circles: Fillet between two circles.

## Chamfer tool  (ref. manual CHAP03)
- [ ] Chamfer between two lines: Chamfer between two lines.

## Join tool  (ref. manual CHAP03)
- [ ] Join two lines: Join two lines.

## Object Snap toolbox  (ref. manual CHAP04)

## Choosing an object snap  (ref. manual CHAP04)

## Overriding an object snap  (ref. manual CHAP04)

## Object snaps in detail  (ref. manual CHAP04)

## None  (ref. manual CHAP04)
- [ ] None: No snap.
- [ ] Grid: Grid snap.
- [ ] Point: Point snap.
- [ ] End: End snap.
- [ ] Centre: Centre snap.
- [ ] Quad: Quad snap.
- [ ] Mid line: Mid line snap.
- [ ] Distance on line: Distance on line snap.
- [ ] Distance around arc: Distance around arc snap.
- [ ] Absolute XY: Absolute XY snap.
- [ ] Relative XY: Relative XY snap.
- [ ] Polar XY: Polar XY snap.

## The Main Menu  (ref. manual CHAP05)

## The Drawing submenu  (ref. manual CHAP05)
- [x] Drawing info: Displays various information on the current drawing including filename
- [x] Save drawing: Allows the whole drawing to be saved or, if objects have been placed o -- TRIED: F3 or disc icon; full path + Return; reopened after restart
- [x] Save symbol: Allows the whole drawing to be saved into the symbol library or, if ob
- [x] Save template: Allows the whole drawing to be saved into the template library or, if 
- [ ] Drawing setup: Configure drawing sheet.
- [ ] Print: Print drawing to current printer driver.
- [x] Plot: Output plot file. -- TRIED: dialogue "CalComp 5624 inkjet" by default; Output File; see For the writer

## The Style submenu  (ref. manual CHAP06)
- [x] Text size: Set default text size.
- [x] Text angle: Set default text angle.
- [ ] Text alignment: Set default text alignment.
- [x] Italic: Toggle italic text. -- TRIED: Ctrl-I on selected text; saved textital
- [x] Underline: Toggle underlined text.
- [x] Boxed: Toggle boxed text. -- TRIED: Ctrl-B on selected text; saved textbox
- [ ] Symbol size: Set default symbol size.
- [ ] Symbol angle: Set default symbol angle.
- [ ] Dimension style: Set dimension style.

## The Select submenu  (ref. manual CHAP06)
- [x] Select all: Select all objects on active layers. -- TRIED: Ctrl-A in select mode; selected turns red
- [ ] Window: Select all visible objects within a user defined area.
- [ ] Clear: Clear selected objects.
- [ ] Cut: Cut selected objects to clipboard.
- [ ] Copy: Copy selected objects to clipboard.
- [ ] Paste: Paste clipboard contents onto current drawing.
- [x] Delete: Delete selected objects. (second round too) -- TRIED: Ctrl-K: "About to delete ALL selected objects. This operation cannot be undone. Are you sure ?" Cancel / Delete
- [ ] Move by (tried once through the submenu box, no effect seen): Move selected objects.
- [x] Group: Group selected objects. -- TRIED: Ctrl-G; saved rectgrp
- [ ] Ungroup: Ungroup the selected groups.
- [ ] Pull onto grid: Pull selected objects onto nearest grid point.
- [ ] Move to layer: Move selected objects onto specified layer.
- [ ] Area fill: Fill selected group.

## The Transform submenu  (ref. manual CHAP06)
- [ ] Mirror: Mirror selected objects.
- [ ] Rotate: Rotate selected objects ACW.
- [ ] X scale: Scale selected objects along X axis.
- [ ] Y scale: Scale selected objects along Y axis.
- [ ] Magnify: Scale selected objects along X and Y axis.
- [ ] Polar array: Copy selected objects around a circle or arc.
- [x] Rectangular array: Copy selected objects into a grid formation.
- [ ] Step and repeat: Copy selected objects along a line.

## The Windows submenu  (ref. manual CHAP06)

## The Utilities submenu  (ref. manual CHAP06)
- [ ] Scale view: Change the size of the drawing on screen.
- [ ] Grid: Display on-screen grid.
- [ ] Cursor style: Change cursor appearance and colour.
- [ ] Stretch groups: Toggle group access for stretch tool.
- [ ] Save defaults: Save default values to preferences file.

## The Program Menu  (ref. manual CHAP07)
- [ ] Info: Display information about RiscCAD.
- [ ] Preferences: Configure RiscCAD.
- [ ] Load template: Load template drawing.
- [ ] Quit: Quit RiscCAD.

## The Help window  (ref. manual CHAP08)

## The Layer dialogue box  (ref. manual CHAP09)

## Layer translation  (ref. manual CHAP09)

## Layer style and thickness  (ref. manual CHAP09)

## Editing objects  (ref. manual CHAP09)

## Redrawing layers  (ref. manual CHAP09)

## Choosing a new working layer  (ref. manual CHAP09)

## The Display Control dialogue  (ref. manual CHAP10)

## The Line Style dialogue box  (ref. manual CHAP11)

## Symbol and template management  (ref. manual CHAP12)

## The Library dialogue box  (ref. manual CHAP12)

## Creating symbols  (ref. manual CHAP12)

## Creating templates  (ref. manual CHAP12)

## Browser limitations  (ref. manual CHAP12)

## Page rulers  (ref. manual CHAP13)

## Appendix 1 - Output drivers  (ref. manual CHAP14)

## What is an output driver  (ref. manual CHAP14)

## Loading an output driver  (ref. manual CHAP14)

## Creating a default driver  (ref. manual CHAP14)

## Script file overview  (ref. manual CHAP14)

## Script commands  (ref. manual CHAP14)

## Keywords and variables  (ref. manual CHAP14)

## Conditional operators  (ref. manual CHAP14)

## Programming examples  (ref. manual CHAP14)

## Appendix 2 - RiscDXF  (ref. manual CHAP15)

## About DXF files  (ref. manual CHAP15)

## Converting RiscCAD files to DXF  (ref. manual CHAP15)

## Converting DXF files to RiscCAD  (ref. manual CHAP15)

## Batch processing  (ref. manual CHAP15)

## Notes on converting DXF files  (ref. manual CHAP15)

## Importing RiscDXF files into Draw  (ref. manual CHAP15)

## Appendix 3 - RiscDRAW  (ref. manual CHAP16)

## Converting Draw files to RiscCAD  (ref. manual CHAP16)

## Batch processing  (ref. manual CHAP16)

## Notes on converting Draw files  (ref. manual CHAP16)

## Appendix 4 - Other ancillary applications  (ref. manual CHAP17)

## !Drivers  (ref. manual CHAP17)

## !Settings  (ref. manual CHAP17)

## !Plotters  (ref. manual CHAP17)

## !Library  (ref. manual CHAP17)

## !Templates  (ref. manual CHAP17)

## !Patterns  (ref. manual CHAP17)

## Keyboard short-cuts  (ref. manual CHAP18)
- [ ] Keyboard short-cuts: keys

## Test files
See ../testdata/README.md. Scripts: tools/draw.py (NEW, SAVE:name), tools/reopen.py + reopen.sh/redo.sh (open after restart; RiscCAD allows only four drawing windows: "All drawing windows are in use. Close an existing drawing window and try again.").
