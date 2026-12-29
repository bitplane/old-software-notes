# MicroCAD 2.0: what was explored

## For the writer
- **Tried**: every icon, left and right functions, except the items left `[ ]` below. 17 drawings reopened after a restart.
- **From MICROCAD.DOC only**: items marked (doc). Section 8 (file format, DXF mapping) was checked in part.
- **Traps** (all seen):
  - A colour icon recolours the *current* object as well as setting the colour of new ones. Draw, then colour, and
    the next colour click changes the object you just drew.
  - No Save: the diagram is written when you erase the screen, open another, or leave. Changes to views, windows,
    colours or units are saved with the diagram too (opening a diagram and turning windows on rewrote the file;
    opening and leaving without change did not).
  - A click in the drawing area repeats the selected function, including video test or print.
  - Turning the grid on turns the view windows off, and turning windows on turns the grid off.
  - MICROCAD.DXF is written on leaving the program and is overwritten each time.
  - A new diagram takes the number after the highest; gaps are not reused (013 deleted, next was 015).
  - Rotation icons turn very fast (2 s on Spin: -987 degrees; a 0.02 s press 21 degrees at 20000 cycles, 2 at 1000).
  - The "ortho" projection looks oblique (depth drawn at 45 degrees).

## Screen
640x480. Icons: two columns x=12 and x=44, rows y=12+30n. Help message top left; date, time, number top right when a
diagram was retrieved (e.g. `12-29-26 15:02  10`); "Allaway" bottom right. Origin = screen centre (352,240).
Startup background is dark teal. Hover messages are exact, from the screen.

## Icons (row order), with the hover message
- [x] `Draw Lines`: drag. Line 200,200-400,300.
- [x] `Draw Verticals & Horizontals`: drag; snaps to the predominant direction.
- [x] `Draw Circles / Ellipses`: left drag from centre = circle; right drag from one side = ellipse.
- [x] `Draw Rectangles / Squares`: left drag corners; right = square.
- [x] `Draw 3D Boxes`: drag corners; depth = width, centred on Z=0 (140 wide gave Z -70..70).
- [x] `Enter Text / Change Font`: click, type, Enter or click. Backspace works. A solid bar shows while typing.
  Right click on icon: 5x7 / 8x14, changes current text too.
- [x] `Fill-Unfill / Outline`: left solid fill; right outline of a patterned rectangle.
- [x] `Pattern Fill / Pattern Gallery`: left = fill, again = next; right = gallery of 64 (8x8).
  - [x] Pattern editor: right click on a pattern in the gallery: 8x8 matrix, normal and reverse preview; left toggles
    a dot, right returns to the diagram. Stored in the diagram as a record.
- [x] Circle resize: centre stays, shape becomes an ellipse. Find erased still works after leaving and reopening.
- [x] 3-D box exported with windows off = 12 LINEs.
- [x] `Line Types / Arrows`: left steps line type (dashed first); right steps arrow heads on H/V lines.
  - [x] all nine line-type steps back to solid; arrows right, left, both, none; slanted line none.
- [x] `Semi-Circle`: cycles (doc) full, top, bottom, right, left, UR, LR, LL, UL, full. 1, 3, 5, 8 clicks checked.
- [x] `Clone Object / Diagram`: left drag = copy of current object; right = clone diagram (number and date vanish).
- [x] `Move/Resize Object / Move Diagram`: left drag moves; right drag resizes; right on icon = move whole diagram.
  Left then also right button = Z move (dragging down: Object Z -80, object looks bigger).
- [x] `Erase-UnErase Object / Erase Screen (diagr...`: left erases current object, again restores; right erases screen
  (diagram saved). With dimensions on: first click removes the dimensions, second the object. Group goes together.
- [x] `Find-Grab / Group-Ungroup`: left = step to next object; click on object grabs; hold right on objects to group;
  left click then hold right on a member removes it.
  - [x] find erased (right on icon), then Erase restores.
- [x] `Color Object / Redefine` x4 (cyan, green, red, orange at start): right = 64 colour gallery; right click there =
  64 variations; left picks; right cancels.
- [x] `Grid On-Off / Redefine Background`: dots every 10; new objects snap (checked in file). Right = colour gallery
  (opened, a choice made).
- [x] `Overlay-Mix / Reset Colors`: right steps 4 schemes: dark grey, light grey, white, black (the startup teal is
  not one of them). 
  - [x] left click: red fill covers green; again: yellow mix.
- [x] `Spin Left-Right (Object/View)`, `Tilt Up-Down (Object/View)`, `Roll CW-CCW (Object/View)`: left object
  (spin, checked in file), right view (all three, held 0.6 s). Reverse with the other button (doc).
- [x] `Normal (Object/View)`: right restores view and zoom (checked). Left restores object rotations (Spin 70 -> 0).
- [x] `Perspective Min-Max / Cursor Speed`: left flattens, again restores. Right: half, double, normal (doc; effect
  not observable with automated pointer).
- [x] `Zoom In/Out`: left x2, right x1/2.
- [x] `Axis Windows On-Off / Dimensions-Units`: left = front, side, top (1/4 scale) plus 3D and a status panel
  (Cursor X/Y, Scale, Object X/Y/Z, Height, Width, Depth, Length, Slope, Area, Roll, Tilt, Spin, PERSP/ORTHO/ISO).
  Right = dimensions: integer (199), tenths (19.9), ft-in (16'7"), 16ths (12 7/16), off.
  - [x] click in side window: `Rotate Diagram 90 Degrees (Left/Right)`; top window `(Top/Bottom)`. Changes the
    object coordinates.
- [x] `Axis Lines On-Off / Orthographic-Isometric`: left lines; right PERSP, ORTHO, ISO, PERSP.
- [x] `Print (IBM/Epson 8-pin single-density) / Setup`: right cycles `IBM/Epson 8-pin single-density`,
  `Epson LQ 24-pin double-density`, `HP LaserJet - Portrait`, `HP LaserJet - Landscape`,
  `HP PaintJet 16-color encoded`. Printing to a file: done in the save test (35,138 bytes, Epson 8-pin).
- [x] `Review Portfolio / Diagram Gallery`: left = next in number order (after erase screen: 1, 2); right = 64 at
  1/8 scale on black, no text shown; click one to open.
  - [ ] both buttons fast forward (doc); right click for next 64.
- [x] `Product Info / Video Test`: left pages through MICROCAD.DOC (`Next Page / Previous Page`); right: black/white
  resolution pattern, 16x16 colour saturation, grey and hue, then back.
- [x] `Return to DOS / File Data`: left saves, shows the licence, click again for DOS. Right held = object list in hex
  (TYPE Y0 X0 Z0 Y1 X1 Z1 MODE TILT ROLL SPIN TEXT, `=` marks current) and view parameters.

## Command line
- [x] `=name` export file, `/name` printer device or file (used). - [ ] paths, 33-character limit (doc).

## Error messages (doc)
`VGA Required.`, `Download incomplete.`, `Mouse driver not installed.`, `Insufficient disk space for conversion.`
- [x] `Download incomplete.` seen with MICROCAD.DOC moved away. The others not provoked.
