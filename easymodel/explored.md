# Easymodel 2.1: what has been explored

## For the writer
**Sources.** `help.txt` = the program's whole help file (EASYMODEL.HLP) as text: read it, it explains every command. Menus, dialogs, captions and tooltips below come from the program's resources. Screenshots are in `~/work/easymodel/shots/`; pictures of results in `../testdata/`.

**Tried:** every drawing shape; New, Save (all 7 types), Load (.emd, DXF, VRML1, VRML2, 3DS), Exit; Select all, Delete, Undo, Center, Unsmooth, Material > Apply (Flat); colours; Degree; Settings (opened).
**Tried (second pass, details under "Second pass" below):** object, area (Objects, Points) and Face selection; deselect with "off"; Move, Copy, resize buttons, resize drag, resize rectangle, Rotate ball; Zoom, Windows, Cross; Walk through; w/f/g/p; Light position; Reflection; Modeling (facepoints, matrix, pointz line, save/load .mdd, Ok).
**Extra round:** most remaining commands tried. **Open:** see `review.md`.

**Traps (seen)**
- Drawing is click, move, click (some shapes: move, click again). Not a drag.
- Sphere radius is taken separately from the x and y offsets: move diagonally. A level move gives a flat disc.
- File > New clears at once, with no question; the title keeps the old file name.
- Box depth = distance of the third click from the second.
- Exit with changes: box "Scene is modified", "Do you want to save ?", Yes / No.
- Saving over an existing file: the script's Enter did not overwrite (a question presumably, not seen on screen).
- Save dialog: choose "Files of type" first; the extension is added (a typed .wrl with type Bitmap gave x.wrl.bmp).
- DXF / VRML / 3DS load by importing into the current scene (help), and can land outside the views: look at Survey view, then Edit > Center.
- Selection is saved in the file.
- Under Wine only: in a plain window the mouse stopped working after a file dialog; a Wine virtual desktop cured it. Typing in the Degree box appends unless the old value is selected first.

## Second pass (screenshots named in shots/)
Front view at 100 %: scene x = screen x + 220, y = screen y + 180.
- [x] Select button + click on an object: whole object selected (12 faces), orange outline; a click on a second object adds it (s2, m2). With "off" ticked a click deselects that object (m11). Radios and Points/Face boxes are greyed until the Select button is down. Pressing the button again releases it.
- [x] Edit > Select area > Objects: corner, move, corner: the object inside was selected (a1). Points: area over part of a box: moving then moved only the points inside (x min 280 to 240, max stayed 380) (q2, q3). Face: one click selects one face (q4).
- [x] Move button, then drag: all selected moved by the mouse distance (+50, +40) (s3).
- [x] Copy button: click a from-point, click a to-point: selected objects copied by that offset (0, +100); copies not selected (s6). Undo removed them.
- [x] >< (upper) shrinks 10 % (width 100 to 90), <> (lower) enlarges 10 % (90 to 99), Resize value 10, about the middle of the selection. The help says upper enlarges: wrong.
- [x] Resize drag (four-arrow button): drag down 50 px gave x1.21, up shrinks. With y and z unticked only x changed (n2-n4).
- [x] Resize rectangle: click two corners: selected object's x and y became exactly that rectangle, z unchanged (o7, o8).
- [x] Rotate ball: hover shows a label: top y+, bottom y-, right z+, left z-, upper right x+ (lower left presumably x-). Each click turns by the Degree value (15 seen) round the centre position. y = tilt round a horizontal axis, z = turn round a vertical axis, x = spin in the Front view's plane. All ticked = everything; unticked = selection only (z1-z6, m12-m14).
- [x] View > Windows > Only front window: one bigger Front view (v1). Front- Top - Side window brings Top and Side back; Survey view toggles (v8).
- [x] View > Zoom > 200 %: enlarged round the centre position (v3). Other...: box "Set zoom factor", "Zoom factor:", 50 then Enter worked (v5).
- [x] View > Cross > Off: cross lines gone (v7).
- [x] Walk through: own full window: Larger screen, Smaller screen, Quick/Normal/Slow, four arrows, Study, Close, Restore, Save as bitmap. Left-drag down moved away, up moved closer and through the scene; right-drag sideways turned the view; an arrow shifts the scene; Restore returns; Save as bitmap opens a save box of type "Bitmaps" (cancelled) (w0-w6). Study not tried.
- [x] Front view w, f, g, p: wired, flat, Gouraud, Phong (tooltips "Wired", "Gourad shading", "Phong shading") (l0-l2).
- [x] Options > Light position: X 450, Y 370, Z 800 by default; X 100 moved the highlight to the left (l4, l5).
- [x] Options > Reflection selected faces > Max, Normal, Min, None: stored per face; None = plain flat colour, no lighting (l8, f1-f3).
- [x] Options > Shadow: Max, Normal, None (no "min" as the help says). None: nothing visible changed after Reflection None (l9), so its effect is unseen.
- [x] Modeling: menus File (Load, Save, New), Color, Points & Faces (Make matrix > Faces and points / Only poins; Set matrix-xy position; Replace position; Matrixpoints x,y (left image); Matrixpoints z (right image); Facepoints; Points x,y,z; Faces). Extra buttons Picture up, Picture down. Facepoints: a click on the left without one on the right gives a box "Define z-position". Make matrix: two corner clicks, points every "Grid" units (md5). Set matrix-xy position: click left, red line with green range; "Matrix : points z": click a line in the right pane, right click; "Apply matrixline" set the depths (md9, md10). File > Save / Load .mdd worked. Ok copies the faces into the scene as one object and closes (md18); they arrived at y 50-150, above the views, Edit > Center brought them in.
- Trap: in the session where the grid was built by hand, Ok asked "Would you like to save first" and neither Ok, Cancel nor the close button then closed the window (Wine; seen once). Loading the .mdd in a new session and pressing Ok worked.

## Menus
### File
- [x] New: clears, no question (seen after a finished shape).
- [x] Save...: types Easymodel-files *.emd, DXF-files, VRML#1-worlds, VRML#2-worlds, 3D studio files, Bitmap, Jpeg. All written. Name offered: "noname". BMP and JPG are the Front view (help).
- [x] Load...: *.emd (replaces the scene, 19 files), DXF, VRML, 3DS (all gave geometry).
- [ ] Import Easymodel-file...: adds a .emd to the scene (help). Tried twice from the keyboard, nothing added (r_imp, imp2).
- [x] Save selection as object / Import object: object-box.obq, placed with a rectangle and click (o1, o2, obj).
- [ ] Print setup...: earlier test: "There is no default printer currently selected." [x] Print: same "no default printer" message (pr).
- [x] Exit.
### Edit
- [x] Undo: brought back a deleted box. Help: only the last change. The program keeps `undo.fil` beside itself.
- [x] Select area > Objects, Points, Face
- [x] Select all: orange outlines (selection colour).
- [x] Delete (toolbox button used; menu item same name).
- [x] Turn: vertex order reversed, mirrored (dark) faces lit again (r_t1, r3). Smart turn: on a correct box it turned face 5 inside out (r_c1); again and again gave a wrong pair (r_b3-b6).
- [x] Collect: box + sphere all selected became one object 0-23, selection cleared (r_co1). Mirror: x to 2c-x with c = centre position x (450, then 370), winding left inside out (r_m1, r_m2, r2, r4).
- [x] Face smoothing > Unsmooth selected faces (flag changes in file). [x] Smooth sets the flag back (r_c4).
- [x] Copy around: box "Form4" (X/Y/Z-direction, positions, Radians 15). Radians 90, Z: 3 copies, 4 objects, round the upright axis (r8, r_ca).
- [x] Center: moved an imported box to the middle.
- [x] Drag along: 15x15 square, Top view, start mid, 50 up: z -45 mid to 0 at the edges, linear; slider lower = sharper; R = round bump (r_g1-g4).
- [x] Extend faces on one triangle: Simple 3, Normal 4, Complex 7, Complex2 5 faces (r_e1-e4). [ ] User: nothing visible (r_u1).
- Material: [x] Apply... (window "Choose material": drive, folder, file list, preview; Wrap around with Width && height / Width / Height; Flat; Cancel. Flat tried). [ ] Resize Larger/Smaller; Move Left/Right/Up/Down; Resize and move...; Materials used
- [x] Modeling... (window "Modeling": two panes x,y and z; buttons Picture, Fill faces, Auto calculate face, Cross, Refresh, Del faces, Matrix : points z, Apply matrixline, Grid 5, Matrix xy-width 10, Ok, Cancel; menus File: Load, Save, New, *.mdd; Color White/Black; Points & Faces: Make matrix, Set matrix-xy position, Matrixpoints x,y / z, Facepoints, Points x,y,z, Faces: Auto/User calculate)
- [x] Glue selected points: two triangles, all selected: first one's corners went to nearest corners of the second (gl1).
### Options
- [x] Reflection selected faces > Max, Normal, Min, None
- [x] Shadow > Max, Normal, None
- [x] Light position... (X, Y, Z position, Ok, Cancel)
- [ ] Color...
- [x] Settings... (opened only): Degrees 15, Resize 10, "Scale 1 :" 1.00, Grid 5, Selection color (orange), Background color, Survey view X-rotation 0.00, Y 0.00, Z 30.00, Scale 0.30, Default search path C:\, buttons Ok, Cancel, Save settings (writes easymodel.cfg).
### View
- [x] Walk through... (window "Walk through scene": Study, Quick/Normal/Slow, Restore, Save as bitmap, Larger/Smaller screen, Close; controls in help)
- [x] Zoom > 100, 25, 50, 75, 125, 150, 175, 200, 300, 400 %, Other... ("Set zoom factor")
- [x] Windows > Front- Top - Side window / Only front window / Survey view (ticked)
- [x] Cross > On, Off (crosshair lines through the pointer)
### Help
- [ ] Help... (text in help.txt)
- [x] About...: shown at start: "Version 2.1 (Beta version)", "By J.Thesing". Help: also shows numbers of objects and faces.

## Views
Front, Top, Side (editing) and Survey (no editing). Each has w / f / g / p = Wired, Flat, Gouraud ("Gourad shading"), Phong. Start: Front f, Top and Side w, Survey f. Scrollbars 0-440, at 220. w/g/p tried. [ ] Right click in Survey view saves a JPEG (help). [ ] Right click in a view sets the center position (help), the small cross used for rotate, zoom, and depth of new shapes.

## Objects (all tried in the Front view; example clicks for 1024x768)
- [x] Box (tooltip "Cube"): corner, move, corner, move, click for depth. 12 faces.
- [x] Sphere: centre, move, click. 550 faces at 15; 54 at 45; 1258 at 10.
- [x] Point (a cone): top, move down-right, click.
- [x] Tube: top-left, move, bottom-right. Capped, upright, 92 faces.
- [x] Circle (makes a cylinder): centre, move, click radius, move, click depth. 92 faces. With only 2 clicks nothing is stored.
- [x] Ring: centre, move, click; move, click tube size (clicks used: 200,200; 280,280; 215,215). 1152 faces.
- [x] Multi-surface: corner, move, corner. 15 x 15 squares at Degree 15, 450 faces.
- [x] Triangle: three clicks.
- [x] Polygon: click each point, right click, move, click for depth. Open / Closed radios. 3 points: closed 8 faces, open 4.
- [x] Multi-tube: line points (click each), right click, then circle: centre click, move, radius click. (Used 120,100; 200,180; 210,300; right; 300,200; 320,220.)
- [x] Array, x/y/z (z ticked by default): line points, right click, move to the turning point, click. 3-point line: 100 faces.
- [x] Array, lin: tick lin, line points, right click, second line (in Top view), right click: window "Preview line array" (rotate buttons, - +, Radians list, Ok, Cancel). Ok tried; rotations not.

## Toolbox, other controls
- [x] Degree list (step angle for round shapes; can be typed). [ ] Resize list (step for >< and <>).
- [x] Colour grid: with faces selected colours them; with none sets the colour for new shapes.
- [x] Select, Delete, Move, Copy, Resize rectangle, Resize mode (drag) with x y z boxes, >< <> (see Second pass). Texture box: on a wrapped sphere >< kept u,v when ticked, scaled them 0.9 when unticked (tx0-tx2).
- [x] Rotate ball with "All" box
- [x] Punch button: first click = object changed, second = tool (removed, Remove ticked). Square then sphere: square stayed flat (pin1, pout1). Sphere then square: tail (punched-in, s4). Glue radio: smaller tail (glued). [ ] Glue selected, Auto edge off.
- [x] Drag along button, slider, R (see Edit > Drag along).
- [x] On / off (selection mode). [ ] Points / Faces boxes. [x] "D": all three clicks of a second triangle snapped to the nearest existing point (r_d1).
- [ ] Toolbox moves by dragging its top or "Move toolbox" bar (top bar used)
