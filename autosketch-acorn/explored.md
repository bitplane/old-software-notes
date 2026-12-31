# AutoSketch 2.0 for Acorn Archimedes: explored

## For the writer
The guide is written (`../guide.md`). What is tried, from texts only, open, and to retry: `review.md`. Set-up is remembered in `$.Resources.SketchCfg`; the scanned supplement is for the RM Nimbus MS-DOS version.

## Start
[x] Runs on RISC OS 4.02. No key, password or serial question. On RISC OS 5, only opening the program disc was tried: its boot file raised `Application may have gone wrong. Click Continue to try to resume or Quit to stop Application.`
[x] Asked at every start as we run it (nothing was remembered):
- `Select pointing device:` 1 `Arch mouse`, 2 `Keyboard cursor keys`; `Pointer selection:`
- `Select display device:` 1 `Mode 12 (640x256, Standard Monitor)`, 2 `Mode 20 (640x512, Multiscan Monitor)`, 3 `Mode 27 (640x480, VGA-type Monitor)`
- `Select colour scheme:` 1 `White background, red text`, 2 `Black background, red text`, 3 `Grey backgound, dark blue text` (sic), 4 `Blue background, white text`
- `Select plotter:` No plotter; Epson/IBM Graphics Printer; Hewlett-Packard LaserJet; Hewlett-Packard Plotter; Houston Instrument Plotter; PostScript Laser Printer; Plotmate Plotter (BBC mode); Roland DXY 880
- (HP) `Select Plotter Model:` 7220, 7470, 7475, 7550, 7580, 7585, 7586
- `Plot connection:` Parallel port; System printer; Hardware handshake serial port; File
[x] Screen: menu line with free memory and clock; bottom line with command prompt, coordinates and drawing name.
[x] File > Information: `By Ben Halpern, Kern Sibbald, and John Walker` / `(C) Copyright 1986-1989 by Autodesk, Inc.` / `Archimedes conversion: David Thompson, Mike Somekh` / `(C) Copyright 1988-1989 by Autodesk Ltd.` / `Release 2.0 3 April 1989 S/N 83-700504`, the configuration, a Latin quotation (Ockham).

## Draw (all tried)
- [x] Arc (A3): `Start point:`; three points, start, on the arc, end.
- [x] Box: `First corner:`, opposite corner. Command repeats.
- [x] Circle (A4): `Center point:`, then a point on the circle.
- [x] Curve: `First point:`; points, click the last one again to end. 8 segments per span by default.
- [x] Fill Region: `Enter point:`; corners, click the first again. Filled solid.
- [x] Line (A1): `Enter point:`, two points.
- [x] Part: `Select part file` dialog, then `To point:` with the part dragged in magenta. Inserts copies, offset from the base point (0,0 by default).
- [x] Point: one click; drawn as a dot.
- [x] Polygon (A2): `First point:`; corners, click the first again to close.
- [x] Text: `Enter point:`, type, Return. Default height 0.3.

## Change
- [x] Undo F1, [x] Redo F2, [x] Erase F3
- [x] Group (A9): `Crosses/window corner:`; see the note above. [x] Ungroup (A10)
- [x] Move F5: `Select object:`, from point, to point.
- [x] Copy F6: same; the original stays.
- [x] Stretch F7, [x] Property, [x] Scale, [x] Mirror, [x] Break F4
- [x] Rotate: select, centre, `Second point:` with `(Angle: 0)` shown; our box turned 45 degrees.
- [x] Chamfer: `Select line(s):`, two sides; 0.5 and 0.5.
- [x] Fillet: two sides, radius 0.5. On a box or polygon first: `The selected object is a polygon. This operation requires 2 lines. Convert polygon to line segments?` Yes / No.
- [x] Box Array: done with point method (Accept). Earlier: after selecting a circle asked `Column spacing  First point:` (not finished). [x] Ring Array

## View (all open)
- [x] Last plot box (`No plot box found.`), Zoom box, Zoom limits, Zoom full, Pan, Redraw (`shots/f/s12-s14.png`)
- [x] Last view (menu), Zoom X (factor 2 doubles the picture about the middle).

## Assist
- [x] Coords: shows `6.0000,4.0000` at the bottom. [x] Grid (A6): dots. [x] Snap (A7): points go to whole units.
- [x] Ortho (clicks and typed points pulled level/upright), [x] Frame (control polygon), [x] Attach (end, mid, centre by pointing at the object; wins over Snap, but Snap moves the pointer first).

## Settings (all dialogs seen, defaults below; picture `pictures/settings-dialogs.png`)
Applied in session 4: all the entries still shown `[ ]` except Chamfer and Fillet (standard values used). Effects are in the guide's Settings table; pictures were checked on screen, test drawings in `../testdata`.
- [ ] Attach: End point, Midpoint, Quadrant, Center, Node point all On; Attach mode Off
- [ ] Box Array: Point (ticked) or Fit; Row distance 1, Column distance 1, Rows 2, Columns 2, Baseline angle 0
- [ ] Chamfer: 0.5, 0.5. [ ] Fillet radius 0.5. [ ] Curve: Drawing Segments 8, Frame Off
- [x] Color: Red, Yellow, Green, Cyan, Blue, Magenta, Black; Color code 7. Red (1) used.
- [ ] Grid: X Spacing 0, Y Spacing 0, Grid On. [x] Snap: 0.5, 0.5 applied; grid followed
- [x] Layer: `Layer status`, 1-10, Current and Visible. Current 2 used; hiding open.
- [ ] Limits: Left 0, Bottom 0, Right 12, Top 9
- [x] Line type: Solid, Dashed, Hidden, Center, Phantom, Dot, Dashdot, Border, Divide, Dots; Scale factor 0.5. Dashed used.
- [ ] Part base: `Part Insertion Base Point` X 0, Y 0, Set by pointing
- [ ] Pick: `Pick interval` 1; `The value set in this box specifies how close you must point to select an object, in percent of screen height.`
- [ ] Property: `Change property modes`: color, dimension units, font, layer, line type, text (all ticked)
- [ ] Ring Array settings: Point or Pivot point; centre X 0, Y 0; Number of items 4; Included angle 360; Degrees between items 90; Draw clockwise; Rotate items as copied (ticked)
- [ ] Text: `Text and Font Modes`: load italicc, monotxt, romanc, romans (Load Font); Standard Font active; Height 0.3, Angle 0, Width factor 1, Obliquing angle 0
- [ ] Units: Decimal or Architectural; 0-6 digits (3 ticked) or 1/1"-1/64" (1/4" ticked); Decimal suffix

## Measure
- [x] Distance: two points, `Distance is 5.657` for (1,1)-(5,5).
- [x] Angle, [x] Area (`Area = 12.000` / `Perimeter = 14.000`), [x] Point (`Coordinates: 3.000,2.000`), [x] Bearing, [x] Show properties
- [x] Angle dimension: `Select first line:`, second line, place. Text `45.000` with degree sign.
- [x] Align dimension, [x] Horiz dimension, [x] Vert dimension: `Points to dimension:`, two points, then where the dimension line goes. Three decimals.

## File
- [x] New: if modified, `The current drawing has been modified. To save the changes select Save. To discard the changes select Discard. Select Cancel to abort the command.`
- [x] `Ureset`: `Are you sure you want to mount new floppy (old undo file will be lost)` / `DO NOT CHANGE DISKS UNTIL PROMPTED`, OK / Cancel
- [x] Open: `Select drawing file`, folders and drawings, Up / Down / Page up / Page down, File box.
- [ ] Save. [x] Save as: `Save as file`. Drawings go to folder `SKD`; a copy was also seen in `BAK`.
- [x] Make DXF: `Write DXF file`, into `DXF`. [x] Read DXF (`Select DXF file`; adds to the drawing)
- [x] Make sprite: `Do you wish to save only part of the screen as a sprite? Press: OK for YES, CANCEL for NO`; into `SPRITE`.
- [x] Pen info (`Pen Specifications`: pen 1-6, speed 1-5), Plot area (`Paper Size` with Create Plot Box On, Clip Box Off), Plot name (`Plot file name`)
- [x] Plot: `Plot file name`, then `Paper Size`: A (11 x 8.5 in.) ticked, B (17 x 11 in.), A4, A3; Inches/Millimeters; X Plot Size 10.1518, Y Plot Size 7.79824; Drawing Units 1 = Plotting Units 1; Rotate by 90 degrees Off. HP-GL file in `PLT`.
- [x] Game (board only: `Get 4 in a row or fill column`, 1-8, OK, Help)
- [x] Make slide: `Make Slide file`, into `SLD`. [x] View slide (`Select slide file`; Redraw removes it)
- [x] Quit: leaves a `*` prompt; Return goes back to the desktop.

Menu picture: `pictures/menus.png`.

## Typed points (session 4)
[x] `x,y`, `r(dx,dy)`, `p(d,a)`, `p(d<a)` taken; `(x,y)`, `d<a`, `r(d<a)` give `Bad point specification.`; the text stays on the line until the command is chosen again. Files `typed`, `typed_snap`.
