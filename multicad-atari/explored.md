# MultiCAD 1.30: what was explored (29 December 2026)

## For the writer
**Tried to the end:** the PRIM shapes, attributes, layers, File load/save/clear/print/setup, imports, the 5k limit (first agent); Edit menu (all five), Mark/Cut/Copy/Paste/Rotate/Vflip/Hflip/Scale/Change level, Save block, Mechanical library, printing, polar lines, Space = repeat, horizontal dimension, Dim setup (second agent).
**Seen on screen but not used:** Units, Setup drawing, Preferences, Guides, Architectural and Electrical library boxes, TOOL panel.
**From the manual or program texts only:** tangents, perpendicular, arc fillet, arc radius, snaps, grid, set reference, LOOK keys other than Alt+R/Alt+W/Z, text import, block load, Load .INF.
**Does not work here:** Regular Polygon (nothing is placed), Bezier (line stays straight, neither button ends it: restart), DXF and CADja export.
**Confirmed by the writer (29 Dec):** walkthrough in the guide, save/quit/reopen (FIRST.MDF), Measure on writes the number, DXF alert, 5k: four boxes (More: Restricted, Manual; Go for it!; Register now), then Alt+S saves (BIG.MDF, 5080 bytes) and the boxes return.
**Traps:** see below. Most important: Clear/Quit alert's default button (Return) is **Save**; a file name typed without `.MDF` in a cleared selector is taken as typed (load: empty drawing, no message; save: file without extension).

### The two big findings
1. **DXF and CADja ASCII export never work in this copy.** Drawing and Clipboard both answer "[Drawing or clipboard is empty.] [Abort]" (tried: loaded drawing, fresh drawing, marked and copied block). Reading the code shows why: each exporter walks the objects until its pointer reaches the end, then asks "end minus pointer <= 0?", which is now always true. So the message has nothing to do with what you selected. Nothing is written. Whether it is deliberate or a bug, and whether the registered version differs, is not known. We did not patch the program. **Import of both works.** To get work out: save MDF (or print).
2. **5k limit = more than 5000 bytes of objects** (file size minus 64). Line or rectangle 24 bytes, so 208 rectangles (4992) are fine and the 209th (5016) trips it. Checked only after a command finishes. Then three alerts: "<< MultiCAD v1.30>> Public domain version v1.30. Restricted use. 5k limit on drawing size." [More|No more], "Public domain version v1.30 Obtain an 80 page manual and advice service when you register for the full version." [More|No more], "You can only Save, Quit or move around your drawing." [Register now]. They keep coming back, on the next action and sometimes at once. After "Register now" there was once a moment in which Alt+S opened the file selector: saving a just-made over-limit drawing worked (5080-byte file). Ctrl+B only brought the alerts back. Load, Quit, moving around, and saving a loaded over-limit file were not properly tried. Such a file opens after a restart and goes straight to the alerts. To go on: quit, start again, load a smaller drawing.

### Traps for users
- **A repeat grid is not checked against memory.** 114 x 114 rectangles drew on until "Mem:" read -62952 (249000 free at start). Restart after that.
- In "X No." / "Y No." the cursor stands before the 1 already there: typing 14 gives 114. Press Escape in the field first.
- **Text gets `@______` stuck on the end** ("ABC123@______") unless you click the Serial field and press Escape. Seen twice with vector text; with bit image text a stray digit typed there was appended too.
- "Thick" line is really a filled polygon with the current fill, and Width is in drawing units (5 = 5 inches). The line dialog remembers Thick.
- A drawing reopens at another magnification than you saved it at (Mag 0.51 -> 0.31 or 0.10); the manual gives Z / Alt+Z to zoom.
- Import switches the drawing to mm. Small DXF coordinates (1 to 4) are then too small to see. CADja circle with aw=0, ew=0 shows as a dot.
- A rectangle with no width or height typed is stored invisibly (save test).
- After File > Clear the file name in the title bar stays; Save would overwrite it.
- Clear keeps fill and line attributes. New session default fill is brick.

## Checklist
`[x]` tried to the end, `[ ]` open (manual only unless said).

### Desk and File
- [x] About MultiCAD (box as above; its Info button shows the limit text)
- [x] Clear (no question after a save; [Save|Lose|Cancel] "The drawing has been changed." from the program's strings)
- [x] Load drg. Alt+L ("Load a Drawing", DRGS\*.MDF)
- [ ] Load .INF (N)
- [x] Save as.. Alt+S ("Save a Drawing"); writes DRGS\NAME.MDF and INFFILES\NAME.INF (746 bytes)
- [ ] Save (menu)
- [x] Setup (printer, Alt+O): "Printer Setup": Epson compatible (9 pin DPI 72; 24 pin 180/90/60) or HP Deskjet (300/150/100/75). Default seen: HP Deskjet, 100. (p1)
- [x] Print (Alt+P): "Hardcopy Options": Copies, Normal / As displayed, paper 4A..132 (default 80), [OK] keeps settings, [Print] prints. Black screen "PROCESSING & PRINTING", "X block: Y block: n% Printed. Press [Esc] to Abort". With Hatari --printer: PCL raster (ESC&l26A = A4, *t300R). RECT came out 600x300 dots at 300 dpi = true size. An empty drawing prints a blank page. (s4, print.png)
- [x] Quit Alt+Q: alert "The drawing has been changed." [Save|Lose|Cancel], Return = Save (opens "Save a Drawing"). Same alert from Clear. (r2)

### Graphics menu
- [x] Add [Space]: reopens the dialog of the last PRIM shape (tried after lines). The manual: "position the selected graphic onto the screen". (i2)
- [ ] Regular shapes > Lines, Polyline: Polyline item opened no dialog (click points); not completed
- [ ] Regular Polygon (Graphics > Regular shapes > Polygon): dialog Radius, #Sides (3-128), Angle. DOES NOT WORK here: after Ok (Return or button) no crosshairs; click, right click, drag, held button, Space: nothing added (h5-h7, i1, j2-j3). Manual says "outside diameter".
- [ ] Bezier Lines: dialog "#Sections 12, Pull 3"; two clicks give a straight line and a + pointer. DOES NOT WORK here: held Shift (xdotool and Hatari keydown 42) does not bend it; left, long left, right and double click do not end it. Restart needed. (m2, n1-n4)
- [ ] Bezier Polyline, Polygon
- [ ] Tangent->XY, Tangent->tangent, Perpendicular, Arc fillet, Arc radius (dialogs: trees 40-49 of rsc.py)

### Tools menu
- [ ] Un-undo (Undo key)
- [x] Attributes Alt+A: "Graphic Attributes": 36 fills (first hollow, "WH" last), 6 line styles, Width, 3 end shapes per line end, Bk, Rep / Tr / Xor / Rev. Tried hollow, style 2, end arrow, start arrow
- [x] Draw guide (Alt+G): "Guides": Position, Set level :16, Orientation (vertical/horizontal), [Cancel] [Draw guide]=default. Return adds a guide record (24 bytes). Snap-to-guide (Y) not tried. (q4)
- [x] Setup drawing (Alt+U), seen: "Drawing Parameters": Width/Height mm (210 x 297 default), buttons 2A A0-A7 80 80a 132, portrait/landscape. (q2)
- [x] Preferences Ctrl+D, seen: Crosswires Solid/Broken/[Dotted]; Paste mode [Drawing]/Outline/Both; Cut Refer. Origin/[Block]; Text [Normal]/Outline; Expert Yes/[No]; Scroll bar (greyed); Data memory 249000; Clipboard memory 70000; Save, Ok, Cancel. [ ]=default. (q3)

### Edit menu (all open)
- [x] Delete primitive: crosshairs, click a line, gone. Right button ends. (b8)
- [x] Break: crosshairs, click on a line: small x, two records. Right button ends. (b6)
- [x] Move one end: "Select line end to move" [Ok], click end, "Change a line" (X ortho, Y ortho, X extnd, Y extnd, Cursor junction, Make horizontal, Make vertical, Cancel), then click. X ortho tried. (b3, b4)
- [x] At common node: "Select first line." [Quit|Ok], click, "Select second line.", click: both extended to the intersection. (c1)
- [x] Second to first: same; the second line's picked end moves to the first's picked end. (c2)
- [x] Dim setup (Alt+B, not in the Edit menu shown): "Dimension Settings": leader arrows, dimension arrows (5 each), Level, Text size 0.200", Arrow size 0.200", Suffix, Precision 3, boxes Align, 1st leader, 2nd leader, Within dimension line, Offset with leader, Measure; 1st/2nd leader on. (t4)

### LIB panel
- [x] Mechanical Ctrl+M: icon box, Scale 1.000000, Ok, then F4 > Mouse to place (huge at scale 1 on A4). (f7, g1)
- [x] Architectural Ctrl+A, Electrical Ctrl+E: boxes seen (g2, g3); electrical has empty "?" slots

### PRIM panel
- [x] Line Ctrl+L: Xpos, Ypos, Thin/Thick (width), Polar (Angle, Length) / Cart (Xpos, Ypos), X No./Y No./spacing, Mouse. Tried Cart, Thin, Thick; Mouse in the save test; Polar open
- [x] Circle Ctrl+C: Rad, Xpos, Ypos, repeat
- [x] Arc Ctrl+R: Rad, Beg ang, End ang, Xpos, Ypos, repeat
- [x] Text Ctrl+T: Text (65), Text level (4), Serial, Atari bit image (scale, 4/6/13/26 pt, effects, direction) or Vector text (Filled, Line, Stencil, CADja; angle, size, orientation), Xpos, Ypos, Mouse. Tried one of each
- [x] Box Ctrl+B: Width, Height, Xpos, Ypos, repeat (shots: GRID208)
- [x] Polygon Ctrl+P: no dialog; click each corner, right button closes and fills
- [x] Ellipse Ctrl+I: H-rad, V-rad, Beg ang, End ang, Xpos, Ypos, repeat. Full ellipse tried
- [ ] Elliptical arc Ctrl+O
- [x] Polyline Ctrl+N: click points, right button ends

### BLOCK panel
- [x] F1 Mark: drag a dotted box; the marked area turns inverse
- [x] F3 Copy (no visible message)
- [x] F2 Cut: marked objects vanish, go to clipboard. (d2)
- [x] F4 Paste: "Paste": Xpos, Ypos, X/Y No., spacing, Mouse, Cancel, Ok. Mouse: click places a copy, again and again; right ends. (d3, d4)
- [x] F5 Rotate: "Rotate block": Angle, [Above angle ACW], [90 degrees ACW], Cancel. 90 tried. (d7, e1)
- [x] F6 Vflip (left-right mirror), F7 Hflip (tried with scale). (d6, e5)
- [x] F8 Scale block: "Change Drawing/Block": Primitives, Text bit, Text vector (Scale/Abs). 0.5 tried. (e4, e5). Shift+F8 scale drawing not tried
- [x] F9: "Change block layer / To layer:". 2 tried; level 2 then in use. (e6, e7)

### XFER panel
- [x] Save block Alt+D: "Save a Block", DRGS\\*.BLK. Name typed after Escape without extension is written without it. 3 lines = 72 bytes: records only, no header. (f1)
- [ ] Text import Alt+T
- [x] CADja ASCII import Alt+C (starts in C:\; open CADJA)
- [x] CADja ASCII export Alt+E: "Convert to CADja ASCII" [Drawing|Clipboard|Cancel]: always "empty", see above
- [x] DXF import Alt+J (the manual also gives Alt/J to "Drawing edJe"; here it opened DXF import)
- [x] DXF export Alt+X: same as CADja export

### TOOL panel (open)
- [ ] TOOL panel seen (f4): Ctrl+S snap grid, Ctrl+G grid, Ctrl+J edJe, Ctrl+U units, Ctrl+F set reference, Help, Undo, Alt+F8, Alt+1/2/3, Quit (Ret). The panel stays until Return and swallows other keys.
- [x] Units Ctrl+U, seen: Pixels mm cm Mtr Km [Inches] Feet Yards Other, Inches/unit, Scale 1:1, Grid 0.1, Mag, Guide snap range 0.1. (q1)
- [x] Horizontal dimension Alt+2: crosshairs; three clicks (two points, then the line position) draw leaders and a dimension line with arrows, no number while Measure is off. Right ends. 140 bytes. (t2, testdata/DIMH)
- [ ] Alt+1, Alt+3, Ctrl+S, Ctrl+Y, Ctrl+G, edJe, set reference, Help, Undo

### LAY panel
- [x] Layers Ctrl+X: 16 levels, Display and Draw columns, editable names (4 = "Text", 16 = "Guides"), User, All, Refresh, Cancel, Ok. Status "l:2" shows the draw level. Tried drawing on level 2
- [ ] View all Ctrl+V, Wipe Ctrl+W

### LOOK panel and keys
- [ ] World view Alt+W, Mark-and-zoom Alt+F, Keyboard shift Alt+K, Mouse shift Alt+M
- [x] Alt+R redraw
- [x] Z zoom in (0.51 -> 1.00), Alt+Z back; [ ] Clr-Home

## Screenshots
Pictures of results are in `../testdata/*.png`; other screenshots stayed in the work folder.
