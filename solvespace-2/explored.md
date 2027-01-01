# SolveSpace 2.0: explored (29 December 2026, Wine 11 in the box)

## For the writer (most useful first)
Tried: sketching tools, most constraints, extrude, lathe, step translating and rotating, import/assemble, all export
commands, several Analyze commands, all Browser pages, one custom style, open/save.

Traps seen:
- **Esc ends line drawing but keeps the segment hanging on the mouse.** Press Edit > Undo (Ctrl+Z) after Esc; only the
  stray segment goes. Seen several times.
- Cubic: after one click, Esc (or picking another tool) removes it. After two clicks the curve stays, each further click
  adds a point on the curve ("INTERPOLATING C2 CUBIC SPLINE"), and Ctrl+Z removed the whole curve, not just the last
  point. Clicking back on the first point after two clicks did not end or
  close it; after four points it did close it (PERIODIC C2 CUBIC SPLINE, checked 1 January 2027). Making a plain 4-point Bezier
  that stays: still open.
- Red background = the solver failed. Browser: "SOLVE FAILED! inconsistent system / remove any one of these to fix it
  c009-pt-pt-distance / It may be possible to fix the problem by selecting Edit -> Undo." (got it by dimensioning, in
  the extrude group, a length already fixed by the sketch group; shots/g10.png).
- Double-click on a dimension did nothing when the label lay over the origin point; dragging the label away first
  fixed it (seen once).
- An angle constraint between nearly parallel lines puts its label far off screen; it looks as if nothing happened.
- Ctrl+Shift+V (Measure Volume) gave "Select workplane before constraining horiz/vert." under Wine+xdotool, i.e. the V
  shortcut ran; the menu item works. Ctrl+Shift+N, F, I worked. May be the test set-up only.
- TrueType text needs fonts in C:\Windows\Fonts. With none, the text is drawn as an X and "select new font" is empty.
  We copied Liberation Sans as arial.ttf (the default name) and restarted.
- Opening a file zooms to fit and faces the XY plane; the rotated view did not come back.
- Save As over an existing file asks "File already exists. Do you want to replace it?".

Mouse (tried): left click selects (clicks add to the selection; Esc clears), left drag moves points and labels,
**right drag pans, middle drag rotates**, right click on an entity opens a menu. Arrow keys did not visibly rotate
(one attempt, followed by F). Wheel zooms. F = zoom to fit. F3 on a face-on view: no visible change.
Scale at start: 5 px/mm ("view" page), XY workplane centred.

Open (not tried): Redo; Regenerate All; Rotate Imported 90; Cut; Delete and Select Edge Chain; Sketch In 3d group;
Sketch > Workplane; Same Orientation (needs two normals); the other View commands (+, -, W, F2, F3 on a turned view, F4,
perspective, inches, show toolbar/text window); group rename/delete/suppress/force mesh/relax; line style colour/width
changes, background image, factory defaults; configuration changes; Open Recent, Import Recent; periodic spline; Help
links (no network).

Done by the writer (29 December, second session):
- [x] Plain Bezier: B, click, then click ON an existing point (a line end): 4 points, "CUBIC BEZIER CURVE" (bezier_plain).
  A click in empty space adds a spline point instead.
- [x] Symmetric Y on one line: mirrored about the vertical axis (type 61). [x] Vertical V on a line.
- [x] Length Ratio Z ("0.554:1"), Equal radius Q on two circles, Lock Point ] (types 51, 130, 200).
- [x] Other Supplementary Angle U with the label selected: 64.75 -> 115.25.
- [x] Show Snap Grid > and Snap to grid . : point (-26.40, 26.20) -> (-25, 25).
- [x] Copy + Ctrl+V: copy lands slightly off, selected. Ctrl+T repeat 3, rotate 30, "paste transformed now": worked.
- [x] Difference solid: Shift+W on the origin, circle, Shift+X, "difference": through hole, 8000 -> 7757.787 mm^3.
- [x] Trace Point Ctrl+Shift+T, Step Dimension Ctrl+Shift+D (start/finish/steps 10), Stop Tracing Ctrl+Shift+S -> CSV.
- [x] Ctrl+N with unsaved changes asks "Do you want to save the changes?". Exit right after saving asks nothing.
- [x] Dimension value box takes arithmetic (20*2 -> 40.00). An extrude inside loop becomes a hole.

## Screens
Two windows: the drawing (menu bar, toolbar at left, triad bottom left) and the text "Browser" (Tab shows/hides; F1 not
tried). Browser header: "home" link and "in plane: g002-sketch-in-plane" (or "drawing / constraining in 3d"), then a row
of show/hide icons (workplanes, normals, line segments, points, constraints, faces, outlines, shaded, mesh triangles,
... as pictures; only the constraints one, the 4th, was clicked). The header scrolls with the page.
Toolbar tooltips (from the program's strings): Sketch line segment, rectangle, circle, arc of a circle, curves from
text in a TrueType font, tangent arc at selected point, cubic Bezier spline, datum point; Toggle construction; Split
lines / curves where they intersect; Constrain distance / diameter / length, angle, horizontal, vertical, parallel or
tangent, perpendicular, point on line / curve / plane / point, symmetric, equal length / radius / angle, normals in
same orientation; Other supplementary angle; Toggle reference dimension; New group extruding active sketch, in new
workplane, step and repeat rotating, step and repeat translating, in 3d, importing / assembling file; Nearest isometric
view; Align view to active workplane.

## Browser pages
- [x] home: table "active / shown ok group-name" (g001-#references, g002-sketch-in-plane, ...), "show all / hide all",
  "line styles / view / configuration". shots/a1.png
- [x] group page (click a group name): "[rename/del]", type line, "show entities from this group", "force NURBS surfaces
  to triangle mesh", "relax constraints and dimensions", "treat all dimensions as reference", "requests in group",
  "constraints in group (N DOF)". g001 lists r001-#XY, r002-#YZ, r003-#ZX. shots/g001.png, g002.png
  - extrude adds "one-sided / two-sided", "solid model as union / difference", "color [change]" (shots/g14.png)
  - lathe: "lathe plane sketch", union/difference, color
  - step: "translate original sketch" / "rotate original sketch", one-sided/two-sided, "start with original / with copy
    #1", "repeat 3 times [change]" (shots/t1.png)
  - import: "import geometry from file 'C:\ss\extrude10.slvs' scaled by 1.000 [change]", "solid model as union /
    difference / assemble", "suppress this group's solid model" (shots/a4.png)
- [x] configuration (read, not changed; shots/cfg1.png, cfg3.png). Values as shipped:
  user color #0-#7; light direction #0 (-1,1,0) 1.00, #1 (1,0,0) 0.50; chord tolerance (in screen pixels) 2.00;
  max piecewise linear segments 10; perspective factor (0 for parallel) 0.300; snap grid spacing 5.00; digits after
  decimal point to show 2; export scale factor (1:1=mm, 1:25.4=inch) 1:1.000; cutter radius offset (0=no offset) 0.00;
  [x] export shaded 2d triangles; [ ] export curves as piecewise linear; [x] fix white exported lines; export canvas
  size fixed / (auto): margins left right bottom top 5.00; exported g code parameters depth 10.00, passes 1, feed 10.00,
  plunge fd 10.00; [x] draw triangle back faces in red; [x] check sketch for closed contour; OpenGL vendor/renderer.
- [x] view: "3D VIEW PARAMETERS": overall scale factor 5.000 px/mm [edit]; origin (maps to center of screen) [edit];
  projection onto screen right/up/out [edit]; "The perspective may be changed in the configuration screen."
- [x] line styles: s001-#def-active-grp, s002-construction, s003-inactive-grp, s004-datum, s005-solid-edge,
  s006-constraint, s007-selected, s008-hovered, s009-contour-fill, s00a-normals, s00b-analyze, s00c-draw-error,
  s00d-dim-solid; "create a new custom style"; "background color (r, g, b) 0.00, 0.00, 0.00"; "background bitmap image
  none - load background image (bottom left will be center of view)"; "load factory defaults". shots/styles.png
- [x] custom style page (s100-new-custom-style): rename/del; line stroke color, width 1.50, units pixels/mm; contour
  fill color, contours are filled; text height 11.50, units, angle; alignment left/center/right, bottom/center/top;
  show these objects on screen; export these objects. shots/d_style.png
- [x] selection info (select one thing), e.g. "LINE SEGMENT thru (...) (...) len = 40.00, IN GROUP, IN WORKPLANE, IN
  STYLE none, (unselect all)"; POINT at; PLANE FACE normal/thru; TRUETYPE FONT TEXT (font, text [change], select new
  font); INTERPOLATING C2 CUBIC SPLINE p0..pN. Several: "SELECTED: 3 items".
- From strings only: info for circle, arc, workplane, two points (distance), point+face, two vectors (angle), etc.

## Menus (shortcuts as printed: ../try/menus.png)
### File
- [x] New Ctrl+N; [x] Open... Ctrl+O; [ ] Open Recent; [x] Save Ctrl+S; [x] Save As...; [x] Exit (try.md).
- [x] Export Image... (PNG of the view, with constraints and planes)
- [x] Export 2d View... : DXF, PDF, EPS, SVG, STEP, HPGL (.plt), G code (.txt); type follows the extension typed.
  Afterwards the drawing shows "(x, y) = (0, 0) for file just exported / press Esc to clear this message".
  G code with constraints shown warns: "Constraints are currently shown, and will be exported in the toolpath. This is
  probably not what you want; hide them by clicking the link at the top of the text window."
- [x] Export 2d Section... : needs a selection, else "Bad selection for export section. Please select: * nothing, with
  an active workplane (workplane is section plane) * a face (section plane through face) * a point and two line segments
  (plane through point and parallel to lines)". With a face selected: DXF written. shots/g20.png
- [x] Export 3d Wireframe... STEP, DXF
- [x] Export Triangle Mesh... STL (binary, 12 triangles for the box), OBJ
- [x] Export Surfaces... STEP
### Edit
- [x] Undo Ctrl+Z; [ ] Redo Ctrl+Y; [ ] Regenerate All Space
- [ ] Snap Selection to Grid . ; [ ] Rotate Imported 90 (9)
- [ ] Cut Ctrl+X; [x] Copy Ctrl+C (used before Paste Transformed); [ ] Paste Ctrl+V
- [ ] Paste Transformed Ctrl+T: opened only. Browser "PASTE TRANSFORMED repeat 1 time, rotate 0.00 degrees, about pt
  [use selected], translate [use selected], scale 1.00, paste transformed now (or cancel operation)". shots/m_paste.png
- [ ] Delete Del (also in the right-click menu); [ ] Select Edge Chain Ctrl+E; [x] Select All Ctrl+A; [x] Unselect Esc
### View
- [x] Zoom wheel / Zoom To Fit F; [ ] + and -; [ ] Align View to Workplane W; [ ] Nearest Ortho F2; [ ] Isometric F3
- [ ] Center View At Point F4; [ ] Show Snap Grid >; [ ] Use Perspective Projection `
- [ ] Show Text Window Tab; [ ] Show Toolbar; [ ] Dimensions in Inches / (Millimeters, default)
### New Group
- [ ] Sketch In 3d Shift+3; [ ] Sketch In New Workplane Shift+W
- [x] Step Translating Shift+T: circle, Shift+T, drag the original circle's centre to set the spacing: 3 copies in all.
- [x] Step Rotating Shift+R: select a point (the origin), Shift+R, drag a copy to turn: 3 at 120 degrees.
- [x] Extrude Shift+X: 40x20 rectangle, Shift+X: a solid appears (view face-on, so it looks flat); middle-drag to
  rotate. Set the depth by selecting a depth edge, D, double-click the number, 10, Enter. Volume then 8000 mm^3.
- [x] Lathe Shift+L: rectangle, select one side line, Shift+L: cylinder about that line. From strings: also a point and
  a line or normal ("Bad selection for new lathe group...").
- [x] Import / Assemble Shift+I: pick a .slvs, the part follows the mouse, click to place; "6 DOF" left; group is named
  after the file. Did it twice (extrude10, lathe). [ ] Import Recent
### Sketch
- [x] In Workplane 2 (default); [x] Anywhere In 3d 3; [x] Datum Point P; [ ] Workplane
- [x] Line Segment S (click, click, ..., Esc, see trap); in 3d too
- [x] Rectangle R (two corners; adds H, H, V, V and 4 coincidences itself)
- [x] Circle C (centre, then radius); [x] Arc A (start, end, anticlockwise; centre is computed, then movable)
- [x] Bezier Cubic Spline B (see trap); [x] Text in TrueType Font T (click top left, move down, click; default 'Abc')
- [x] Toggle Construction G (select, G: line turns green)
- [x] Tangent Arc at Point Shift+A (click the corner point of a rectangle, Shift+A: corner rounded, originals kept as
  construction; with nothing selected the page "TANGENT ARC PARAMETERS" - radius automatic, delete original entities)
- [x] Split Curves at Intersection I (select two crossing lines, I: 4 lines joined at the crossing)
### Constrain (select first, then the command)
- [x] Distance / Diameter D (line: 40.00; circle: diameter 40.00 shown with the sign). Double-click number to edit.
- [x] Angle N (two lines; with wrong selection: "Bad selection for angle constraint. This constraint can apply to:
  * two line segments * a line segment and a normal * two normals")
- [ ] Other Supplementary Angle U; [x] Toggle Reference E (number gets " REF")
- [x] Horizontal H; [x] Vertical V (from rectangle); [x] On Point/Curve/Plane O (end of one line onto another)
- [x] Equal Q; [ ] Length Ratio Z; [x] At Midpoint M (point + line); [ ] Symmetric Y; [x] Parallel L;
  [x] Perpendicular [ ; [ ] Same Orientation X; [ ] Lock Point ] ; [x] Comment ; (click to place, text reads
  "NEW COMMENT -- DOUBLE-CLICK TO EDIT", double-click, type, Enter)
### Analyze
- [x] Measure Volume (menu): "The volume of the solid model is: 8000.000 mm^3 / 8.00 mL / Curved surfaces have been
  approximated as triangles. This introduces error, typically of around 1%"
- [x] Measure Area Ctrl+Shift+A (menu): "The area of the region sketched in this group is: 0.000 mm^2" in an extrude
  group (no sketch there); not tried in a sketch group.
- [x] Show Interfering Parts: "The assembly does not interfere, good."
- [x] Show Naked Edges: "The mesh is not self-intersecting (okay, valid). The mesh is watertight (okay, valid). Zero
  problematic edges, good. The model contains 12 triangles, from 6 surfaces."
- [x] Show Degrees of Freedom (free points are marked in cyan boxes)
- [ ] Trace Point, Stop Tracing, Step Dimension
### Help
- [x] About (try/about.png); [ ] Website / Manual (opens http://solvespace.com/helpmenu; no built-in help)
### Right-click menu on an entity
Assign to Style (No Style, Newly Created Custom Style...), Group Info, Style Info, Select Edge Chain, Cut, Copy,
Delete, Unselect All. shots/c_sub.png, m_* shots.
