# Malz++Kassner CAD 5 Professional (5e, 2001-Aug-10): what is explored

## Compared with 4.5 Economy (read this first)
**Language: this copy is the ENGLISH edition** (`MKCAD5ProEnglish.exe`, "Malz++Kassner CAD 5 Professional English"), not German. All names below are exactly as shown. Economy was German; same order, so its names map across (Datei=File, Bearbeiten=Edit, Konfiguration=Configure, Gestalten=Shape, Zeichnen=Draw, Geometrie=Construction Aid, Trimmen=Trimming, Beschriften=Text, Bibliothek=Library, Extra, Hilfe=Help). Only Wine's own file-dialog labels are German (Suche in, Dateiname, Dateitypen, Öffnen, Abbrechen), from the German locale.

**Same as Economy** (by menu/screen, not all re-tried): program layout, left toolbar, status line, hotkeys (L, G, P, K, O, R, X, M, Y, T, F, W, D, U, Z), Draw/Shape/Trimming basics, Construction Aid menu (no construction line/circle commands in either menu, though the help describes them).

**New or different in 5 Professional** (seen on screen):
- Own format `.mkd` (Economy `.t4g`); **opens Economy's `.t4g`** ("TVG 4 Drawings (*.t4g)" in Open): 15 of our files opened correctly, see `../testdata/README.md`.
- New asks "Which template shall be used for the new drawing?" (Default Template / Choose Template... / Cancel). Configure > Template.
- Default units of a new drawing: "Scale 1:1, Inches" (English edition). An opened t4g keeps "Maßstab 1:1, Millimeter" and layer "Zeichnung".
- Several pages per drawing: Configure > Page Frames (New, Edit, Move, Activate, Sort, Delete, Reset Status), Zoom > Active/Next/Previous/Go to/All Pages. (Economy: one "Blattformate" box.)
- Windows: Overview (Shift+V), Property Window (Shift+J), Block Window (Shift+Y), Guide (Shift+R); Skin...; Apply CAD 4 Options...
- Many more open/import types (bitmaps, coordinates); plug-ins (Coordinates TXT, Sample Plug-In, Create Library Listing).
- A dimension stored by Economy as 99,46 displays as "99.46".

**Economy lacked** (now on screen): File > Miscellaneous, Print Section; Edit > Comment, Edit Variables...; Layer -Management and Pen -Management; Shape > Copy Properties (Shift+C) and -Defaults, move Perpendicular/Parallel, scale Reference Distance, rotate Reference Points; Line On Straight Line/Horizontal/Vertical/Mid-Perpendicular/Center Cross/Tangential and Perpendicular Append; Draw > Bézier Curve, Equidistant; more tangent, polygon, circle and arc methods; Trimming > Surface/Curve booleans, Connect Objects (Tangentially), Transform Object to..., Clipping; Text > Reference, Calculate; Library > Position Number, Generate Parts List, Replace Block/Library Name, Convert External Blocks.

**Neither has** (help describes them as plug-ins; NOT in this install's menus or file types): DXF, DWG, HP-GL import/export, BMP export, Digitizer, Color Handling, Perspective, RAL colors, Function Plotter, Texture, Edit Geometry Data, Dimension/Lettering plug-ins.

## For the writer
**Sources.** Help `mkcad5.hlp` (1610 topics, English; one per command): `python3 -I notes/tools/winhlp.py mkcad5.hlp help.txt` (made at `$W/res/mkcad5.txt`), then `notes/tools/topic.py help.txt 194` or a title regex; titles in `notes/help-titles.txt` (menu overviews: 1 File, 26 Edit, 45 Configuration, 147 Shape, 194 Draw, 277 Construction Aid, 328 Trim, 375 Dimension, 413 Library, 427 Extra, 477 Help). Economy guide: `../../../malz-kassner-cad-45/new/guide.md` (its command descriptions apply to most entries). **The screen wins over the help.**

**Tried (first pass):** install, start boxes, all menus read on screen (`shots/menu-*.png`), Open, New, Import, Export, Save refusal.
**Tried (second pass, see the "Second explore pass" sections at the end; they win over the older checklist below):** most Draw commands (lines, tangents, circles, arcs, polygons, ellipses, Bezier, spline, freehand, equidistant, hatching), main Shape and Trimming commands, text, main dimension kinds, Calculate > Area, Determine Values, block creation, the layer/pen/coordinate-system boxes, units and position grid, EMF export of our own drawing and its re-import.
**Third pass (end of file) ran:** Block Insert, Position Number, Parts List (refused), Move Points, Group, Division, Multiple Copy Array, Drawing Settings, Zoom Factor.
**Still open:** Surface/Curve pieces (box only read); Change Order, Align last click, Copy Properties, Edit Text; Radius dimension's last click; rest of Construction Aid; rest of Zoom, page frames, Layer/Pen Management, Settings/Options; Transform Object to, Clipping, Connect, Inner Arc; Center Cross, Tangent 3-5; Dimension Parameters/Edit; Extra menu (snap modes). Describe these from the help (and Economy's guide) and say so.

**Traps**
- Demo: see "Trial limits". Never tried to get round it.
- DXF cannot be read. File > Open on a .dxf says: "The file C:\t\small.dxf is seemingly a bitmap. Please use the command »File >Import...« to open it." (no DXF entry there either).
- Coordinates TXT needs the first line `Malz++Kassner TXT 5.00;` and a last line `999;`, else "The file ... is using an unknown format. It can possibly be opened using the command »File >Import...«." (even from Import).
- Imported coordinates are mm **measured from the centre of the page**, not the origin: (20,200) landed at about (125,349) on A4.
- Bitmap import asks "Shall the bitmap be embedded into the drawing (instead of including only a reference)?" Yes/No/Cancel, then wants a position, then opens the file box again (Esc).
- Export commands stay active and ask "Choose Objects"; Shift+click two corners selects a rectangle.
- With a hotkey popup open, or no dialog where you expect one, typed text runs commands (X, M, L, D ...).
- Right click with nothing under way opens the graphic menu; Return while a point is asked opens coordinate typing; both swallow hotkeys (Esc).
- Default units are inches even though the examples in notes are mm; change in Coordinate Systems > Edit > Unit.
- F4 (position grid) closed Economy under Wine; here the menu entry was used and F4 not pressed.
- Under Wine the start message boxes and others can lie behind the main window.

## Trial limits (exact words)
- Start: "IMPORTANT NOTE!" (web site, phone), then "ATTENTION! - ATTENTION! - ATTENTION! The trial version of this application has expired end of April, 2002! It is NO LONGER POSSIBLE TO SAVE files, or to print or copy data to the clipboard without garbling! We want to remind you at this point that it is ILLEGAL to use this software longer than 30 days without unlocking it. ..." (`shots/expired-message.png`), then "Order & Unlock..." (User Name, Unlock Code; Cancel), then welcome "Welcome to CAD 5!" (Tour, Tutorial, Reference, Continue).
- Title: [Test Version] becomes [Locked Version].
- Save, and Export > Coordinates: "Demo or Locked Version. Saving impossible." (Cancel).
- Export > EMF: "Demo or Locked Version. The metafile will contain a grid!" (Continue / Cancel): red horizontal and blue vertical lines over the drawing (`../testdata/import-out-grid-emf.png`). WMF presumably the same (not tried).
- Print, clipboard: notice says garbled; not tried.

## Checklist
`[x]` run to completion; `[ ]` only seen in the menu (description from help); (greyed) = disabled on an empty drawing.

### File
- [x] New... Ctrl+N: with changes first "The drawing »New Drawing« has changed. Save it?" Yes/No/Cancel, then the template question (shots/new-save-question.png).
- [x] Open... Ctrl+O: box "Open Drawing... [Ctrl+O]", starts in C:\mkcad5\Drawing (27 samples), buttons Öffnen, Abbrechen, Paths >, Options..., Info..., Hilfe. Types: All Files, MKCAD Drawings (*.mkd), Duplicates (*.dup), TVG 4 Drawings (*.t4g), Enhanced/Windows Metafiles, All Known Bitmap Types, bmp, jpg, pcd, pcx, png, ras, tga, tif, wbmp, Coordinates (*.txt) (shots/open-filetypes.png). No .t3g/.t2g: converters `t2g_t3g.exe`, `t3g_mkd.exe` ship alongside (help convert.hlp; not tried).
- [x] Save Ctrl+S (save test): refused. [ ] Save As...
- [ ] Drawing List... (C)
- Import Ctrl+I, popup (shots/menu-file-import.png): [ ] 1 Malz++Kassner CAD (*.MKD); [x] 2 Enhanced Metafile; [x] 3 Windows Metafile (our Economy WMF, placed at once); [x] 4 Bitmap (*.*) (our PNG); [ ] 5 -Embed Bitmaps; [ ] 6 -Update; [x] A Coordinates (*.TXT) (inserted as markings, box title "Import Coordinates (*.TXT)...").
- Export Ctrl+E: [ ] 1 MKD (not tried on purpose: a saving command); [x] 2 EMF; [ ] 3 WMF; [x] A Coordinates TXT (refused).
- [ ] Miscellaneous: Destroy Drawing..., Create Duplicate, Load Duplicate, Archive Drawing..., Autosave... (saving commands, not tried)
- [ ] Print... Ctrl+P, Print Section  - [ ] Exit Alt+F4

### Edit
- [ ] Undo Ctrl+Z, Redo Ctrl+A, Delete Undo Information, Cut Ctrl+X, Copy Ctrl+C, Paste Ctrl+V (greyed until something changed)
- [ ] Comment > (help: Create, Edit, Delete, Parameters, Display, Foreground, Delete All, Import, Export), Drawing Details..., Edit Variables..., Command Queue... (H)

### Configure (shots/menu-configure.png)
- [ ] Page Frames: New..., Edit..., Move..., Activate..., Sort..., Delete..., Reset Status (Activate/Sort/Delete greyed with one page)
- [ ] Coordinate Systems: List... Shift+F11, Edit..., Set Origin Shift+U, Display Grid Active F3, -Edit... Shift+F3, Position Grid Active F4, -Edit... Shift+F4
- [ ] Layers: List... Shift+F12, Edit..., Defaults..., Reset Status, Undo
- [ ] -Management (V): Select, Edit, Assign, Disable, Enable, Freeze, Melt, Ignore, Use, Shade Down, Light Up, Hide, Hide All Except, Concentrate On
- [ ] Pens: List... Shift+F10, Edit..., Defaults..., Line Patterns... Shift+F8, Reset Status, Undo
- [ ] -Management (Pens): same 14 entries as Layers -Management
- [x] Zoom (Z) > 1 Section A, 2 Pan Num*, [x] 3 Overview B (zoomed to all objects), 4 Original Size, 5 Factor..., 6 Active Page Shift+Home/S, 7 Next Page Shift+PageDown, 8 Previous Page Shift+PageUp, 9 Go to Page..., 0 All Pages Shift+End, A Previous View Num/, B Double Zoom Num+, C Halve Zoom Num-
- [ ] Drawing Settings: Screen... Shift+B, Output... Shift+A, Precision... Shift+G, Colors... Shift+X
- [ ] Template: Open..., Save As..., Save As Default. [ ] Program Status...
- [ ] Windows: Rearrange, Enlarge Window 2-4 (Shift+2..4, greyed), Display Overview Shift+V*, Panel Shift+L*, Status Shift+S*, Toolbox Shift+W, Property Window Shift+J*, Block Window Shift+Y, Guide Shift+R* (* ticked at start)
- [ ] Options: Windows... Shift+P, General..., Paths..., File Options..., Time Format..., Block Window..., Key Assignment... Shift+T, Mouse Button Usage... Shift+M, Skin..., Open..., Save As..., Apply CAD 4 Options..., Restore Default Values...
- [ ] Register File Extension...

### Shape (shots/menu-shape.png)
- [ ] Edit Properties J, Copy Properties Shift+C, -Defaults, Edit Text / Attributes E, Delete Objects Del, -Modify
- [ ] -Move / Copy W: Standard, Perpendicular, Parallel, Relative...
- [ ] -Scale: Factors..., Proportional, Non-Proportional, Reference Distance
- [ ] -Rotate D: Center..., Arbitrary, Reference Points
- [ ] -Reflect: Horizontal, Vertical, Line, Points on Line. -Distort: Horizontal, Vertical
- [ ] -Align: Centered Page Horizontal/Vertical/Both, Centered Frame H/V/Both, Horizontal Left/Middle/Right, Vertical Top/Middle/Bottom
- [ ] Move Points U: Standard, Perpendicular, Parallel, Relative..., Single Point
- [ ] Group: Create Group, Ungroup. Change Order: To Back, Behind Object, Before Object, To Front

### Draw (shots/menu-draw.png)
- [ ] Line L (default tool): 1 Standard, 2 On Straight Line, 3 Horizontal, 4 Vertical, 5 Mid-Perpendicular, 6 Perpendicular, 7 Parallel, 8 Parallel, Numerical..., 9 Angle to Line..., 0 Bisector of Angle, A Tangential Append, B Perpendicular Append, C Center Cross, D Polyline, E Zigzag Line (Standard drawn in the save test)
- [ ] Tangent G: Object - Point, ..Horizontal, ..Vertical, Object - Point - End-Points, Angle - Object - End-Points..., Object - Object
- [ ] Polygon P: Triangle, Quadrangle, Parallelogram, Rectangle (drawn in the save test), Arbitrary
- [ ] Regular Polygon: Standard..., On Circle..., Circumcircle..., Diameter..., Side Length - Center..., Inner Radius - Center...
- [ ] Circle K: Standard, On Circle, Circumcircle, Diameter, Incircle, Concentric, Tangential, Object-Point-Point, Object-Object-Point, Object-Object-Object, Radius-Point-Point, Radius-Object-Point, Radius-Object-Object
- [ ] Circular Arc O: Standard, On Circle, Circumcircle, Diameter, Concentric to Circle, Concentric to Circle Part, Tangential Append, Perpendicular Append, Radius (PP, OP, OO)
- [ ] Ellipse: Rectangular, Rotated, Distorted, On Ellipse. Elliptical Arc: Rectangular, Distorted, On Ellipse
- [ ] Arc Mode Shift+O: Arc (ticked), Sector, Segment, Toggle Arc Mode Shift+F2, Toggle Arc Direction F2
- [ ] Bézier Curve: Standard, Tangential Append, Perpendicular Append
- [ ] Freehand Line, Spline, Curve, Surface, Equidistant
- [ ] Hatching R: Objects, Generated Surface, Hatching Type List... Shift+F7, -Edit..., -Line Sequences..., -Set Fixed Point
- [ ] Sample Plug-In: Star (Polyline)..., Star (User Object)..., About...

### Construction Aid (shots/menu-aid-library.png)
- [ ] Display Construction Aid F9 (ticked), -Freeze Shift+F9, -Background (ticked), -Delete Completely, Marking
- [ ] Division: Distance, Object, Array. Multiple Copy: Markings, Rotation, Gradual, Distance, Object, Array

### Trimming (shots/menu-trimming.png)
- [ ] Trim Object T: Cut Out, Split, Resolve Completely, Length / Radius to Point, ..to Object, Angle to Point, ..to Object, Invert Orientation
- [ ] Surface / Curve F: Generate Surface, -Assemble, Assemble Curve, Union (A=A+B), Intersection (A=A×B), Difference (A=A-B), Split Non-Overlapping, Combine Outlines, Split into Outlines, Set Starting Point, Edit
- [ ] Connect Objects, Connect Objects Tangentially
- [ ] Chamfer Edge / -Round, Outer Arc / -Round, Inner Arc: each Object - Object..., One Edge..., Complete...
- [ ] Transform Object to: Invert, Zigzag Line, Circle, Circular Arc, Circular Sector, Circular Segment, Ellipse, Elliptic Arc, Elliptic Sector, Elliptic Segment, Curve, Surface
- [ ] Clipping: Create, Inside; Create, Outside; Create, Both; Resolve

### Text (shots/menu-text.png)
- [ ] Text X: Standard..., Frame, Reference..., Resolve. Dimension Line: Straight, Curved
- [ ] Dimension M: Length, Points; Length, Object; Distance, Object - Point; Distance, Object - Object; Radius, Points/Object; Diameter, Points/Object; Angle, Points; Angle, Line - Line; Angle, Circle Part; Arc Length, Points/Circle Part; Coordinates
- [ ] Calculate: Area, Perimeter / Length. Dimension Parameters...
- [ ] Edit Dimension: Dimension Orientation, Line Position, Extension Line End-Point, Number Rotation, Number Position, Recalculate Dimension, Edit Texts
- [ ] Determine Values: Coordinates, Straight Line, Distance Object - Point, Distance Object - Object, Radius, Relative Angle, Area / Perimeter. Font Management...

### Library
- [ ] Block Y: Insert..., Create (Insertion Point), Create (Frame), Edit..., Resolve Block Instances
- [ ] Position Number: Assign, Delete, Reorder. Generate Parts List...
- [ ] Clean Up Internal Block List, Convert External Blocks... (greyed), Replace Block Name..., Replace Library Name... (greyed), Library Management..., Create Library Listing...

### Extra (submenus from help, topic 427)
- [ ] Identify (Extended on/off, All F10, Previous F11, Use Permanent Selection F12, Active Page, Area, Toggle Area Mode, Discard); Permanent Selection (Set, Clear, Invert)
- [ ] Selection Filter (0), -Parameters... (Shift+0), Coordinate Entry (F8), Previous Point (Esc), Change Parameters... Shift+Esc, Finish Command, Cancel Command
- [ ] Duplicate / Multiline (F7), -Parameters..., Ortho Mode (F5), -Parameters... (Shift+F5)
- [ ] Snap Modes (Snap Active F6, Center, Quadrant, Edge, Corner / End-Point, Intersection, Construction Aid, Marking, Other Point, Relative, Dialog, Parameters; hold Shift to snap: Guide window)
- [ ] Menu (Workflow Manager, Graphic Menu, Standard Menu), Control Keys (Space refresh, mouse buttons, arrows, Home/End/PageUp/PageDown)

### Help
- [ ] Contents of Reference..., Help on Active Command... F1, Help Cursor Shift+F1, How to Use Help..., Order & Unlock... (seen at start), Important Information..., About Malz++Kassner CAD...

Makers (from the program and help): Malz++Kassner GmbH, Braunschweig, Germany.

# Second explore pass: commands run (29 Dec 2026)

Setup: new drawing, units changed to mm (Configure > Coordinate Systems > 2 Edit... > Unit... > Length), position grid 10 x 10 mm (Position Grid..., then menu "6 Position Grid Active"; F4 not used). Status line then reads x=20.0 y=20.0. Prompts below are the status line's `Input=` words, exact. Coordinates were read off screen at 2.59 px/mm (grid-snapped input), not with Determine Values unless said.

**Handling, all commands:** hotkey popups (L G K O P R) open at the mouse; type the entry's number/letter. A command repeats until another is chosen. Right click while input is under way ends/cancels; with nothing under way it opens the *graphic menu* (icon palette), and keys typed then go astray (Esc closes it). Return while a point is asked for opens coordinate typing in the status line (`l=` field), so hotkeys are then typed into it (Esc leaves). When a construction has two solutions a box appears: "Choose Object - Circle (1 of 2)", "Layer and pen unknown", "You can also use the Arrow keys, (Shift+)Tab, or Del.", OK / Next >> / Delete / << Previous / Cancel (this is the help's "Select object"). With one solution it is drawn at once. Del then Shift+Q deletes everything without a question (prompt "Choose Objects").

## Draw: results (tried = run to completion)
Line (L):
- [x] 1 Standard: "Enter Start-Point", "Enter End-Point". Same as Economy.
- [x] 2 On Straight Line (new): "Identify Reference Line", "Enter Start-Point", "Enter End-Point"; both points are projected onto the line's extension. (20..120,250), clicks (130,270),(190,240) gave (130..190,250).
- [x] 3 Horizontal (new): "Enter Reference Point", "Enter Start-Point", "Enter End-Point". ref (20,230), (40,200), (100,210) gave (40,230)-(100,230). [x] 4 Vertical (new): same prompts.
- [x] 5 Mid-Perpendicular (new): "Identify Reference Line", "Enter Start-Point", "Enter End-Point". On line x 20..120 gave x=70, y 270..290.
- [x] 6 Perpendicular: "Identify Reference Object", "Enter Reference Point", "Enter Start-Point", "Enter End-Point". As Economy's Lot.
- [x] 7 Parallel: "Identify Reference Line", "Enter Reference Point", "Enter Start-Point", "Enter End-Point". As Economy.
- [x] 8 Parallel, Numerical...: box "Distance: [mm]" (5.0), then the same four prompts; 10 mm gave an exact parallel. [x] 9 Angle to Line...: box "Angle: [deg]" (0.0), same four prompts; 45 gave a 45 deg line. As Economy.
- [x] 0 Bisector of an Angle: "Identify Reference Line 1", "Identify Reference Line 2", "Enter Start-Point", "Enter End-Point".
- [x] A Tangential Append (new): "Identify Reference Object", "Enter End-Point"; from the end of a horizontal line, end point (130,180) gave a collinear piece to (130,250). [x] B Perpendicular Append (new): same prompts; drew (90,240)-(90,210) off a horizontal line's end.
- [ ] C Center Cross (new): "Identify Reference Circle / Ellipse", then "Enter Point"; a point was never given successfully. From help: the point sets the size.
- [x] D Polyline: "Enter Start-Point", "Enter Point"...; right click ends. Open chain. As Economy's Linienzug.
- [x] E Zigzag Line: two points; small teeth on the line with pen 0.
Tangent (G):
- [x] 1 Object - Point: "Identify Reference Circle / Ellipse", "Enter Point". [x] 2 Object - Point, Horizontal (new): same prompts; point (110,240), circle top at y=240 gave a horizontal line to it. [ ] 3 Vertical, 4 Object - Point - End-Point, 5 Angle - Object - End-Point. [x] 6 Object - Object: "...Ellipse 1", "...Ellipse 2", drawn.
Circle (K), all drawn and positions checked on screen:
- [x] 1 Standard "Enter Center", "Enter Radius". [x] 2 On Circle "Identify Reference Circle" (lays a second circle on it; new). [x] 3 Circumcircle "Enter Point 1 on Circle".."3": (20,60),(40,80),(60,60) gave r20 at (40,60). [x] 4 Diameter "Enter Point 1 on Circle", "2" (new). [x] 5 Incircle "Enter Corner 1".."3". [x] 6 Concentric "Identify Reference Circle", "Enter Radius".
- [x] 7 Tangential "Identify Reference Object", "Enter Reference Point", "Enter Center": line y=250, centre (130,200) gave r50.
- [x] 8 Object - Point - Point "Identify Reference Line / Circle", "Enter Point", "Enter Point", box. [x] 9 Object - Object - Point. [x] 0 Object - Object - Object "Identify Reference Line / Circle 1".."3".
- [x] A Radius - Point - Point... box "Radius: [mm]", "Enter Point 1", "Enter Point 2". [x] B Radius - Object - Point... [x] C Radius - Object - Object... ("...Circle 1", "...Circle 2"). A radius box filled with junk says "This field does not contain a valid term." (Cancel).
Circular Arc (O):
- [x] 1 Standard "Enter Center", "Enter Radius", "Enter Start-Angle", "Enter End-Angle" (anticlockwise). [x] 2 On Circle "Identify Reference Circle", start angle, end angle. [x] 3 Circumcircle "Enter Start-Point", "Enter End-Point", "Enter Point on Arc". [x] 4 Diameter "Enter Point 1 on Circle", "2", start, end angle. [x] 5 Concentric to Circle "Identify Reference Circle", "Enter Radius", start, end. [x] 6 Concentric to Circle Part "Identify Reference Circle Part", "Enter Radius" (same angles as the reference).
- [x] 7 Tangential Append "Identify Reference Object", "Enter End-Point": off a line's right end to a point right of and below it, it drew the LONG way round (about 270 deg; F2 toggles direction, not tried here). [ ] 8 Perpendicular Append: prompts the same; an end point exactly below the line end drew nothing.
- [x] 9 Radius - Point - Point... [ ] 0 Radius - Object - Point, A Radius - Object - Object (not run; same pattern as circles).
Polygon (P):
- [x] 1 Triangle "Enter Corner 1".."3". [x] 2 Quadrangle (4 corners). [x] 3 Parallelogram (3 corners, 4th made). [x] 4 Rectangle. [x] 5 Arbitrary "Enter Start-Point", "Enter Point"..., right click closes it.
Regular Polygon (menu only, no hotkey):
- [x] Standard... box "Number of Sides:" (6), "Enter Center", "Enter Radius", "Enter Angle". [x] Inner Radius - Center... box "Number of Sides:", "Inner Radius: [mm]" (10.0), "Enter Center", "Enter Angle". [ ] On Circle, Circumcircle, Diameter, Side Length - Center.
Ellipse / Elliptical Arc / Bezier / Spline:
- [x] Ellipse Rectangular "Enter Center", "Enter Point on Frame". [x] Rotated + "Enter Angle". [x] Distorted "Enter Center", "Enter Point 1 on Ellipse", "Enter Point 2 on Ellipse". [ ] On Ellipse.
- [x] Elliptical Arc Rectangular: centre, frame point, "Enter Start-Angle", "Enter End-Angle". [ ] Distorted, On Ellipse.
- [x] Bezier Standard (new): "Enter Start-Point", "Enter Pivot 1", "Enter End-Point", "Enter Pivot 2". [ ] the two Append forms.
- [x] Spline: "Enter Start-Point", "Enter Point"..., right click ends; passes through the points.

Also run after the list above:
- [x] Tangential/Parallel etc. done above; [x] Freehand Line "Enter Start-Point", "Enter Point": move the mouse, click the end; right click also ends; a wavy stroke is kept. [ ] Curve (same box as Surface).
- [x] Surface opened, not completed: after "Enter Start-Point" a box **Surface** (shots/surface-pieces.png): Line "1 Sharp (unrestricted) Join", "2 Relative Polar..."; Circular Arc "3 3 Points", "4 Smooth (tang.) Join - Ending Point", "5 Center Absolute - Ending Angle", "6 Center Relative Polar - Radian..."; Bézier Curve "7 Sharp (unrestricted) Join", "8 Smooth (tangential) Join"; Starting point "9 New Contour"; "Direction: [deg]"; Insert, Continue, Cancel. **Typed digits go into Direction: click the buttons** (as in Economy).
- [x] Equidistant (new): box "Equidistant": "Distance: [mm]" (5.0), "Round Edges" (ticked); "Identify Object", "Enter Reference Point" (side). Round a rectangle outside: offset with rounded corners.
- [x] Hatching 1 Objects: "Choose Objects", click an outline, hatched at once (45 deg). [x] 2 Generated Surface: "Choose Objects" (Ctrl+click the outlines, release Ctrl), "Enter Reference Point" (two points inside the area, then right click, which runs it): rectangle with round hole hatched around the hole. A try with a circle touching the rectangle's edge produced nothing, without a message. Same as Economy. [ ] 3 type list, 4 Edit, 5 Line Sequences, 6 Set Fixed Point. [ ] Arc Mode, Sample Plug-In.

## Shape (Modify): results
- [x] Delete Objects (Del): "Choose Objects"; Shift+Q = all. No question.
- [x] Edit Properties J: "Choose Objects", then box "Edit Object Properties - Surface" (title names the kind; a rectangle is a Surface), tab Object: Layer, Pen, Line Style (Pattern, width buttons 0 .13 .18 .25 .35 .5 .7 1.0, "Width: [mm]", colour), "Line End Cap / Line Join", "Filling Style", a "Fix" tick beside each, "Duplicate"; OK, Abbrechen, Hilfe (shots/edit-properties.png). Not changed/applied. If two objects lie under the click: the "Choose Object - ... (1 of 2)" box with "Layer »Drawing«", "Pen »*Standard«".
- [x] Move / Copy W 1 Standard: "Choose Objects" (click outline), "Enter Reference Point", "Enter Target Point"; Ctrl held while clicking the target leaves a copy (checked). As Economy.
- [x] Move / Copy 4 Relative...: box "Horizontal: [mm]", "Vertical: [mm]", "Duplicate"; 40/-30 moved exactly. [ ] 2 Perpendicular, 3 Parallel (new).
- [x] Scale 1 Factors...: buttons 0.5, 0.707.., 1.0, 1.414.., 2.0; "Horizontal Factor", "Vertical Factor", "Scale Dimension Texts", "Scale Line Widths", "Duplicate". Typing 2 in Horizontal doubled width only, about the object's centre. [ ] Proportional, Non-Proportional, Reference Distance.
- [x] Rotate D 1 Center...: buttons 0 45 90 135 180 225 270 315, "Rotation: [deg]", "Duplicate"; 45 turned a rectangle anticlockwise about its centre. [ ] Arbitrary, Reference Points (new).
- [x] Reflect 1 Horizontal: "Choose Objects", flips in place at once. [ ] 2 Vertical, 3 Line ("Choose Objects", "Identify Reference Line" reached; no line clicked), 4 Points on Line.
- [x] Distort Horizontal: "Choose Objects", "Enter Reference Point", "Enter Angle": rectangle became a parallelogram. [ ] Vertical.
- [ ] Copy Properties, -Defaults, Edit Text / Attributes, -Modify, Align, Move Points, Group, Change Order: not run; use help / Economy.

## Trimming: results
- [x] Trim Object T 1 Cut Out: "Identify Object to be Trimmed", "Enter Point 1", "Enter Point 2"; click the part to lose, then the two cut points: line 20..100 lost 40..70. As Economy.
- [x] 2 Split: identify, "Enter Point 1" (looks unchanged).
- [x] 3 Resolve Completely: "Choose Objects" (rectangle into lines; looks unchanged, not verified).
- [x] 4 Length / Radius to Point: identify (click near the end to move), "Enter Point": 120..150 became 120..190.
- [x] 5 Length / Radius to Object: identify, "Identify Reference Object": 20..50 extended to a line at x=80.
- [ ] 6 Angle to Point, 7 Angle to Object, 8 Invert Orientation. (The status line showed "Trim Object >Angle to Point", "Identify Object to be Trimmed" once.)
- [x] Surface / Curve F > Union (A=A+B) (key 4) and Difference (A=A-B) (key 6) (new): "Identify Areal Object 1", "Identify Areal Object 2". Two overlapping rectangles became one outline; difference left an L shape. [ ] the other nine (new).
- [x] Chamfer Edge > Object - Object...: box "Angle: [deg]" (45.0), "Length: [mm]" (2.0); "Identify Object 1 to be Trimmed", "... 2 ...": two lines short of each other were extended and chamfered.
- [x] -Round, Outer Arc > Object - Object... (command reads "Round Edge, Outer Arc"): box "Radius: [mm]" (5.0); same prompts; rounded corner. [ ] One Edge, Complete, Inner Arc, Connect Objects (Tangentially), Transform Object to, Clipping.

## Text, Dimension, Calculate: results
- [x] Text X 1 Standard: box "Text >Standard..." (shots/text-box.png): text field, "Font" (Arial), "Font Heigth:" (sic, 5.0 mm), "Rotation", "Char. Distance", "Line Distance" (1.0), "Compression" (1.0), "Slant", "Tabulator Distance" (4.0), "Underline", "Insert >", alignment and writing-direction buttons, OK, Cancel. After OK: "Enter Position". The command stays active. No "no entry selected" complaint (Economy had one). [ ] Frame, Reference, Resolve, Dimension Line.
- [x] Dimension M 1 Length, Points: "Enter Start-Point", "Enter End-Point", "Enter Dimension Line Position". Text "60". As Economy.
- [x] 2 Length, Object: "Identify Reference Line", "Enter Dimension Line Position" ("40").
- [~] 6 Radius, Object: "Identify Reference Line / Circle", "Enter Dimension Line Orientation", "Enter Dimension Line Position", "Enter Dimension Position" (4 clicks; the last was not completed).
- [x] 8 Diameter, Object: the same kind of steps, gave "Ø20" on a circle r10 (identify, orientation, line position; a further click for the text if asked).
- [x] 0 Angle, Line - Line: "Identify Reference Line 1", "... 2", "Enter Dimension Line Position": "30.96°".
- [x] D Coordinates: "Enter Reference Point", "Enter Dimension Position": "(80;260)".
- [ ] 3, 4, 5, 7, 9, A, B, C.
- [x] Calculate > Area (new): "Choose Objects", "Enter Dimension Position": a circle r20 was labelled "€1256.64" (value right; the euro sign is what the screen showed). [ ] Perimeter / Length.
- [x] Determine Values 2 Straight Line: "Enter Start-Point", "Enter End-Point", box with "dx =", "dy =", "l =", "a =" (50, 30, 58.3095, 30.9638). 5 Radius: "Identify Reference Line / Circle", box "l =", "a =", "dx =", "dy =" (10.0). [ ] Coordinates, distances, angle, area.
- [ ] Dimension Parameters..., Edit Dimension, Font Management...

## Layers, pens, blocks, settings: results
- [x] Layers > 2 Edit... (shots/layers-edit.png): *Standard, Block, Construction Aid, Dimension, Documentation\ (with Block, Construction Aid, Dimension, Drawing, Hatching, Marking, Text), Drawing (current), Hatching, Marking, Text. "Properties for Screen and Output Identical"; Screen..., Output..., Display, Output, Freeze, Ignore, Shade; Selection..., New..., Copy..., Name..., Delete, Close, Activate, Apply, Reset, Layer Status >, Output to File... Nothing changed. [ ] List, Defaults, Reset, Undo, Management.
- [x] Pens > 2 Edit... (shots/pens-edit.png): *Standard and folders "0.25 mm\" (blue), "0.35 mm\" (green), "0.5 mm\" (red), "0.7 mm\", "1.0 mm\", each with Dash-Dot Line Narrow/Wide, Dashed Line, Solid Line; same buttons, plus Properties..., Assigned Layer >. [ ] the rest.
- [x] Block Y 2 Create (Insertion Point): "Choose Objects" (Ctrl+click or Shift+Q), "Enter Reference Point", box (shots/block-create-box.png): tree "* Internal Block List" > "*New Block", "Display", "Replace Objects by Instances" (off), "Retain Standard Attributes" (on), "Edit Attributes", "Edit Properties", "Resolve Properties" (on), OK, Cancel. OK stores it. A second block left with the same name asks "Block »*New Block« already exists. Replace?" Yes/No. [ ] 1 Insert (not reached), Create (Frame), Edit, Resolve, position numbers, parts list, the rest of Library.
- [x] Configure > Coordinate Systems > 2 Edit... (box "Coordinate Systems >Edit..."): list *Standard, "Scale 1:1, Inches" (current), "1:10, Inches", "1:100, Meters, Architect.", "1:100, Yards", "1:5, Inches", "1:50, Meters, Architect.", "1:50, Yards"; View..., Origin..., Unit..., Numbers..., Display Grid..., Position Grid..., OK, Activate, New..., Name..., Delete, Cancel.
  - Unit...: "Length" (Micrometer, Millimeter, Centimeter, Decimeter, Meter, Kilometer, Mil, Inch, Foot, Yard, Mile, Decipoint, ...), "Line" (Millimeter), "Angle" (Degree). The entry keeps its name "Scale 1:1, Inches" after changing to mm.
  - Position Grid...: "X-Grid", "Y-Grid" with buttons Off 0.01 0.05 0.1 0.25 0.5 1.0 2.0 2.5 5.0 10.0, "Grid Type" (none, rectangular, ...). Switch on with 6 Position Grid Active: works, clicks and status values snap.
- [ ] Zoom (only Overview), page frames, Drawing Settings, Template, Windows, Options, Program Status.

## EMF export of our drawing
Export Ctrl+E, 2: "Choose Objects", Shift+two corners, file box "Export >Enhanced Metafile (*.EMF)" (name "untitled.emf" in C:\mkcad5\Drawing; "Please click the "Options" button to edit the settings of this file command."), Speichern, then "Demo or Locked Version. The metafile will contain a grid!" Continue. Import (Ctrl+I, 2) of that file put it centred on the page at once. Result: `../testdata/cad5-test.emf`.


## Third pass: finish stage (29 Dec 2026), screenshots in work folder shots/f/
- [x] Block Y 2 Create (Insertion Point), named PLATE (type the name over "*New Block", Return, OK).
- [x] Block Y 1 Insert: box "Block >Insert..." (tree under "* Internal Block List"; open the +, click the name, a preview appears). Ticks: Display, Transmit Instance Layer to Block, Apply Block Layer to Instance, Transmit Instance Pen to Block, Apply Block Pen to Instance, Copy Local Attributes (on), Edit Local Attributes, Retain Block Scaling, Adjust Line Width; buttons 0.1 0.25 0.5 1 2 4 10, "Scaling:"; buttons -90 -45 0 45 90 135 180, "Rotation: [deg]"; OK, Cancel. Then "Enter Position", block follows the pointer, command repeats. OK with no block picked places nothing.
- [x] Library > Position Number > 1 Assign (2 Delete, 3 Reorder): "Choose Objects" (click instance), "Enter Reference Point", "Enter Target Point"/"Enter Point", box "Position Number:" (1), OK: balloon with leader.
- [x] Library > Generate Parts List...: box: Output File c:\mkcad5\untitled.txt, ANSI/ASCII, Browse...; "Blocks to be Regarded" All Blocks in Drawing / Permanently Selected Blocks Only / Library; "Grouping" Each Instance Separately / Equal Instances Together / Position Numbers Separately / Position Numbers Together; Continue..., Options..., Cancel. Continue: "Available Attributes" *00 Block Name, *01 Library Name, *02 Line / Position Number, *03 Number, #AutoPosNum; "Output Attributes"; OK, Append, Insert, Replace, Delete, Cancel; "Generate Header". OK: "Demo or Locked Version. Saving impossible." No file written.
- [x] Move Points U 1 Standard: "Choose Points" (click a corner), "Enter Reference Point", "Enter Target Point": rectangle corner moved, lines follow.
- [~] Align > 7 Horizontal, Left: "Choose Objects", "Identify Reference Line" (no line clicked). Submenu 1-3 Centered Page H/V/Both, 4-6 Centered Frame, 7 8 9 Horizontal Left/Middle/Right, 0 A B Vertical Top/Middle/Bottom.
- [x] Group > 1 Create Group (2 Ungroup): "Choose Objects" (Shift+Q) grouped at once, command reads "Group >Group Objects".
- Change Order submenu: 1 To Back, 2 Behind Object, 3 Before Object, 4 To Front (not run).
- [x] Construction Aid > Division > 1 Distance: "Enter Start-Point", "Enter End-Point", box "Division >Distance": Linear (Segments, default 2), Logarithmic (Decades), Golden Section (Divisions), Geometric (Initial Length, Fixed Factor / Fixed Number), Arithmetic (Initial Length, Fixed Summand / Fixed Number), Relation (list; Delete, Insert, Replace, Append; Sum), "Active" radio per group, "Rotate" (greyed); OK. 100 mm line got 3 red cross markings (ends and middle). Submenu 2 Object, 3 Array.
- [x] Construction Aid > Multiple Copy > 6 Array: "Choose Objects", "Enter Reference Point", "Enter Corner 1", "Enter Corner 2", "Enter Corner 3", box "Multiple Copy >Array, First Edge" (same fields as Division), OK, box "... Second Edge", OK: copies laid out. Submenu 1 Markings, 2 Rotation, 3 Gradual, 4 Distance, 5 Object.
- [x] Shift+B: box "Edit Drawing Settings..." tabs Screen, Output, Precision, Colors (shots/f/a5.png).
- [x] Zoom Z 5 Factor: box "Zoom >Factor..." "Zoom Factor:".
- Shift+P (Options > Windows) opened nothing; Page Frames > New from the menu by keyboard opened nothing (left open).
- Extra > Identify submenu: 1 Extended Identification on/off Tab, 2 Identify All F10/Shift+Q, 3 Previous Identification F11/Q, 4 Use Permanent Selection F12, 5 Identify Active Page, 6 Identify Area, 7 -Toggle Area Mode Shift+F6, 9 Discard Identification Shift+Tab. Snap Modes: 0 Snap Active F6, 1 Center, 2 Quadrant, 3 Edge, 4 Corner / End-Point (on), 5 Intersection (on), 6 Construction Aid (on), 7 Marking (on), 8 Other Point, 9 Relative, ...

- Note (guide stage): Generated Surface needs a point near the hole as well as one near the outer outline, or the hole is hatched over.
