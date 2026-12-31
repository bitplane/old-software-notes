# QCad 1.4.7: what was explored

## For the writer
- Best sources: the bundled manual (root/usr/share/doc/qcad/html/en/001-018.html, header says QCad, install text says 1.4.8).
- TRIED (finish stage): all edit tools; all snaps; all line tools (orthogonal/relative only once, see below); radius
  dimension; library insert; print preview; HPGL import; rotate/scale/mirror dialogs. Explore stage: basic drawing, text,
  dimensions, hatch, layers, attributes, preferences, open/save/EPS/PS.
- ONLY FROM THE MANUAL OR PROGRAM TEXTS: parallel arc, select tools other than all/single, measure tools other than
  point-point, zoom buttons other than autozoom, clipboard, redo, layer buttons other than +, Add file, DGN, fonts,
  patterns and libraries of your own.
- OPEN: CXF font save, DGN import, Help > Manual (needs a browser).
- TRAPS found in the finish stage: see "Finish stage" below.

## Finish stage (checked by saving and reading the DXF)
Procedure for edit tools needing a selection: tool, select, big button under the select palette, points, dialog.
- [x] Rotate: centre; "Rotate": Angle 30, "Number of copies (n):" 1. 90 deg, n=0: counter-clockwise.
- [x] Scale: centre; "Scale": Factor 1.5, copies 1. [x] Mirror: 2 axis points; "Mirror": "Copies (0/1):" 1.
- [x] Move+rotate: movement ref, rotation ref, target; "Move and rotate": Angle 0, copies 1.
- [x] Rotate+rotate: "Rotate and Counter-Rotate": Angle a 0, Angle b 0, copies 1 (a about first point, b about second).
- [x] Trim: "Trim element" (part to keep), "Limit element". [x] Trim two: both cut to the intersection.
- [x] Trim by amount: "Amount:" 1; click near an end; +1 made 100 into 101.
- [x] Divide: element, "Dividing point". A free click slightly off the line did nothing; X/Y point on it worked.
- [x] Cut out (title bar also says "Divide"): element, first, second dividing point.
- [x] Stretch: two corners of range, reference point, target; only end points inside the range move.
- [x] Bevel: "Dist. 1" 10, "Dist. 2" 10, "Trimming" on/off buttons. [x] Round: "Radius:" 10, two elements, then
  "Set rounding" (click the side).
- [x] Edit text: "Text to edit" click opens the text dialog filled in.
- [x] Text to objects: select, proceed; 6 texts became 169 LINE + 69 ARC.
- [x] Move to layer: "Change Layer" combo; typing a new name and Enter creates that layer.
- [x] Delete: select, proceed. [x] Attributes: "Choose the new attributes for the selected objects." Color, Width,
  Style, each starting at "unchanged" (dialog seen, not applied).
- [x] Move zero point: all coordinates are renumbered from the new zero (seen in the DXF: $PLIMMIN -20,-40).
- [x] Snaps (with Point tool): grid, endpoints, centre, middle, intersection auto, intersection manual (click both),
  distance ("Distance:" 10, click near an end), on object, X/Y, angle/radius ("Angle:", "Radius:", abs/rel). The
  chosen snap stays on for later tools.
- [x] Lines: angle ("Angle:" 45, to window edges), horizontal, vertical, parallel ("Distance:" 10), bisector
  ("Length:" 50), tangent point-circle, tangent circle-circle. [x] relative angle ("Angle:" 90) and orthogonal: made a
  line once; in later tries orthogonal stayed at the red preview on clicking (cause unknown, retry).
- [x] Radius dimension: click circle, "Set position", then end of the line; DIMENSION type 4.
- [x] Library browser (View): folders 3rd, misc, screws, templates; double-click opens; click folder, click preview,
  Height/Length/Factor/Angle, Insert, then place ("Paste objects", "Target point").
- [x] Print Preview (File): first shows "Setup Printer"; OK gives the page view; same menu item again goes back.
- [x] HPGL open (own file: PU0,0;PD4000,0,4000,2000,0,0;PU2000,3000;CI800;SP2;PU0,4000;PD4000,4000): only two LINEs came
  in (first pair of each PD), no circle; unit became Mil although coordinates are mm; layer named "-5832616".
- Traps: closing a modified drawing asks "has been modified but not saved! - Save now?" Yes/No/Cancel (so not silently
  lost). Auto redraw is off: elements can vanish from the screen until Redraw/Autozoom. Menu pick of a hovered element
  needs the mouse to move onto it. After the default unit went mm > inch > mm, qcad.conf kept inch values (page
  8.26772 x 11.6929 taken as mm, fractional format, text 1/5): new drawings were then wrong. Check prefs after a change.

## Traps (seen)
- Right-click, not Escape, goes back.
- Typing a coordinate does nothing until you click on the drawing.
- The text dialog keeps the last angle, radius and shape (but not the text): a new text may come out tilted or arched.
- Romans font shows nothing for micro, plus-minus, divide (the characters are still saved).
- Hidden layers come back visible after reopening.
- A unit changed in General Preferences did not affect File > New until QCad was restarted.
- Colours in the DXF are QCad's own numbers, not AutoCAD's; the Arrow tool writes a DIMENSION type 7 (see format.md).
- Save As EPS of a dimensioned drawing lost the arrowheads, and the dimension texts came out as dots (testdata/dims-eps.png).
- From the save test: Save As EPS renames the document to the .eps, so a later Ctrl+S writes the EPS.
  In "Print to file", Ctrl+A doesn't select all (End, Shift+Home).
- From the manual: saving clears undo; adding/removing/renaming layers can't be undone; closing needs a save first.

## Menus (items covered by "Finish stage" above count as tried) (shots/file-menu.png; other menus read from screenshots)
[x] = tried to completion. [ ] = open (description, if any, from the manual).
File
- [x] New Ctrl+N. New "Document n"; A4 page outline, grid size bottom right ("5.00 mm", '1/4 "').
- [x] Open Ctrl+O. Dialog; typing the name + Enter opens. DXF only tried. [ ] HPGL, DGN, CXF
- [ ] Add (puts a file into the current drawing)
- [x] Save Ctrl+S (asks a name first time: "File save", "Drawing Exchange (*.dxf)")
- [x] Save As: types DXF, EPS, Font (*.cxf). Existing name: "The file '...' does already exist! Do you wish to overwrite
  it?" Yes/No. EPS tried. [ ] CXF
- [ ] Setup printer... [ ] Print Preview [x] Print... Ctrl+P to PostScript file (save test)
- [x] Close input file Ctrl+W  [x] Quit Ctrl+Q  [x] recent files listed below Quit
Edit
- [x] Undo (toolbar arrow; hot key U from manual)  [ ] Redo  [ ] Copy Ctrl+C  [ ] Cut Ctrl+X  [ ] Paste Ctrl+V
Zoom: [ ] Redraw, [x] Autozoom (toolbar), [ ] Zoom to page, [ ] Increase, [ ] Decrease, [ ] Window, [ ] Pan zoom,
  [ ] Tagged, [ ] Zoom 1:x
View: [ ] Show/hide Layerlist  [ ] Show/hide library browser  [ ] Show/hide grid
Options
- [x] General Preferences (shots/settings.png). Options: Type "Absolute", Drawing scale "1.0 mm = 1 Millimeter" (unit
  list: None, Inch, Foot, Mile, Millimeter, Centimeter, Meter, Kilometer, Microinch, Mil, ...). Language: English.
  Appearance: Font Helvetica, Charset ISO-8859-1, sizes GUI 12, grid info 12, status 12, library 10. CAD: Preview
  elements 100, Snap range 32 px, Mark size 4 px, Auto redraw (off). Grid: Decimal, minimum 0.001/0.001. Dimensions:
  Millimeter, Decimal, 0.01; angle Deg, Decimal_Degrees, 0.01; text 5, arrow 3, over length 2 (more below, cut off).
  Page: A4 Portrait 210x297, origin 0/0. Printing: printer "lp", print program empty. Paths: additional library path
  /usr/share/qcad/libraries. (Manual: browser path for F1; the conf has BrowserPath="netscape".)
- [x] Current drawing settings: Measuring System, Grid, Dimensions, Page (no unit change tried there)
Documents: [ ] list of open documents
Help: [x] About (save test: "Version: 1.4.7, Released: 24/Mar/2001")  [ ] Manual F1 (needs a browser)

## Toolbar
[x] new, open, save  [x] colour, width 0-8, style (solid, dash, dot, dash-dot, dash-dot-dot)
[ ] print preview, print, zoom buttons, cut/copy/paste, redo, grid / layer list / library browser toggles

## Layer list (buttons: show all, hide all, +, -, attributes, remove empty)
- [x] "+" opens "Add layer": Name, Color, Width, Style, Ok/Cancel; the fields start at the current attributes. Last
  clicked layer (dark bar) is current. [x] double-click a name hides/shows it (eye icon).
- [ ] show all, hide all, remove, rename/attributes, remove empty

## Drawing tools (shots/palettes.png; order left to right, top to bottom)
Status bar shows: coordinates Abs/Rel, what the left/right buttons do, tool name.
- Points: [x] single point
- Lines: [x] two points (chains: "L: Next point")  [ ] angle  [ ] horizontal  [ ] vertical  [x] rectangle (2 corners)
  [ ] parallel  [ ] bisector  [ ] tangent point-circle  [ ] tangent circle-circle  [ ] orthogonal  [ ] relative angle
- Arcs: [x] centre, point, start angle, end angle (Direction buttons ccw/cw in the panel)  [x] three points  [ ] parallel
- Circles: [x] centre+radius ("Radius:" box)  [x] centre+point  [x] three points
- Text: [x] dialog: Proportional, Textheight 10, Letter spacing 2, Word spacing 6, Line distance 14, Angle, Radius,
  Fixed width, Alignment left/centre/right, Shape straight/arc up/arc down, Font (Normal default, Romans seen), buttons
  new/open/save/cut/copy/paste, Ok; then click the position. Ctrl+Shift+D/O/U/+/: type degree, diameter, micro, +-, divide.
  [ ] arc down, fixed width, not proportional, load/save text
- Dimensions (panel: diameter-sign box, label field, upper and lower tolerance): [x] aligned (2 points, line position)
  [x] horizontal [x] vertical [x] angle (line, line, arc position, then "Shorten 1st leg", "2nd leg") [x] diameter
  (circle, "Set position", "Set dimension line") [ ] radius (tried with two clicks only: nothing made; probably three)
  [x] arrow (2 points)  [ ] label override
- Hatch: [x] pick contours with the select palette (tried Select all), big button below = proceed; "Create hatchings":
  pattern (0, 135, 45, 90, arcs, concrete, honeycomb, plastic, sand) and factor 1.0. An inner circle stays unhatched.
- Measure: [x] point-point (bottom right "dx = 100  dist = 116.619  dy = 60")  [ ] line-point [ ] line-line [ ] angle
  [ ] coordinates (also edits) [ ] area
- Select: [ ] deselect all, [x] select all (also key s), [ ] single, contour, deselect/select window, deselect/select
  crossing line, invert, layer, doubles. Selected objects turn red.
- Edit (order): [x] move/copy  [ ] rotate  [ ] scale  [ ] mirror  [ ] move+rotate  [ ] rotate+rotate  [ ] trim
  [ ] trim two  [ ] trim by amount  [ ] divide  [ ] stretch  [ ] cut out  [ ] bevel  [ ] round  [ ] edit text
  [ ] text to objects  [ ] move to layer  [ ] delete  [ ] attributes  [ ] move zero point
  Move/copy: select, key o (or the big button), reference point, target point; "Move / Copy": "Number of copies (n):" 1
  (n=0 move, 1 copy, >1 repeated copies). Panel has an "Angle:" box. Tried with n=1: copy made, original stays selected.

## Snap buttons (while a tool wants a point)
free, grid, endpoints, centre, middle, intersection auto, intersection manual, distance, on object, [x] X/Y (abs/rel),
[ ] angle/radius. Only X/Y tried. Hot keys (manual): F, G, E, C, M, X, D, L, K.

## Library browser
[ ] not opened. Libraries in /usr/share/qcad/libraries: 3rd, misc, screws, templates.

## Test-drawing stage (31 Dec, testdata/fine)
- Tried: File > Open on a .cxf loads the installed font of that file name, else Courier (not the chosen file).
- Tried: Move/Copy box keeps the last number typed. Library Factor does not change Length.
- Tried: font CXF save of own glyphs; EPS after reopening keeps dimension arrows and numbers.
