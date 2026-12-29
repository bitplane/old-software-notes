# Draw4D-Pro 1.0: what is explored (explore agents 1 and 2, 29 Dec 2026)

## For the writer
**Icon pass (later, 29 Dec): see `review.md`**: 7R deletes the current point, 13R mirrors, a no-tool drag moves the
corner last clicked. That replaces what is said about those below.
**Writer's stage (Sonnet, 29 Dec) corrects the older text below** (details in `review.md`, `../guide.md`):
right button on an icon opens its settings; 5R box select; 9R hide, 9L show; 13R mirror; a click on a corner selects;
a drag with no tool moves a point; Assign A Path, textures, filled rendering, Save IFF and Save 24 Bit all work.

Three explore agents. **Agent 3's findings below correct the older tables further down.** Pictures are in the work
folder's `amiga/shots/`. Coordinates are xdotool positions on the 1024x768 display.

**New and tried (agent 3):**
- **Delete:** select, icon 7L `867,352` (octagon, X and line): "Delete Selected Polygons?" OK / NO; OK removes them
  (saved file: 0 polygons). 7R is not the delete icon.
- **Move:** Preferences > Manual Entry `drag:3:720,48:740,108`: fields Point X, Y, Z, "Current Point <>", (n) New Pnt,
  (N) New Poly, (m) Move Pnt, (M) Move Poly, DONE. Move Poly shifts the polygon so that the **current point lands on**
  the typed X,Y,Z (absolute). **Then right click in the drawing to accept.** Without it DONE and Save leave the file
  unchanged although the screen shows the move (seen with Move Poly and with Move Pnt). After loading, Current Point is
  NA and nothing moves; New Poly / New Pnt set it. New Poly put its first point at 0,0,0.
- **Mirror:** no Mirror command found. Dragging the Scale icon (11R) far enough sideways turns the factor negative and
  mirrors (260 px right: -0.95). Defaults > Mirror Defaults exists (Mirror X / Y / Z Axis, all On); what uses it is open.
- **Icons:** 8L and 8R: drag + right click moved only the third point of a selected triangle, (1000,0,-4000) to
  (3640,0,-5120), the same for both (rule unknown, probably stretch tools). 9L: selection drawn solid white until the
  right click; file unchanged. 9R: the selected polygon vanishes from the screen but is still in the saved file
  unchanged (probably hide). 4L, 4R, 1R, 2L, 6R: drag + right click changed nothing in the file. 12R and 13L: again
  "No polys selected" with a polygon selected. 13R with a path, and 10R's second half: still not tried.
- **Path:** click the line (turns white), Paths > Make Poly A Path `drag:3:295,48:330,65`: "Path Defaults": Rotation
  X/Y/Z (Start, Rotate, Start, Cycles, Ease%I, Ease%O, Del%I, Del%O, Type Cyclic), Movement (Status Off, Last Off, Move
  Forward, Type Cyclic, PLock Off; Cycles 1.00 and ease/delay fields), Transparency button, Align (Status, Reverse,
  Axis x), ACCEPT. With Movement Status On (`279,250`) and ACCEPT (`755,332`) the path is drawn red and is saved.
  **Assign A Path** (`...:330,140`): "No polys are selected" twice (clicking the rectangle's edge did not select it;
  Select All not tried). So an object following a path is open.
- **Animation:** Tools > Preview Animation (F9) `drag:3:225,48:260,260`: "Generate Sequence": three Start / Rot pairs,
  Number of Frames 30, From 1 to 30, Save to `Ram:Draw4D.anim`, Save, Accuracy, Individual, 24 bit, Looping (all Off),
  ABORT, BEGIN. Save On + Save to `Results:anim.anim` + BEGIN wrote the file. A second try with Rot 90 and 10 frames
  wrote no file (cause not looked at).
- **Menus:** all seven opened and read; entries as in "Menus" below. Item y: Tools 65 Axis, then 11 px a row to 270 Show
  Filled; Paths Make Poly A Path 65 ... Assign 140, UNassign 151, Eye Path 162, Deform 173.
- **Dialogs seen** (Defaults menu): Stretch Defaults: Type Linear, Magnet Off "(type ignored)", Factor 2.000, Mag Range
  10000. Lathe opens "Sweep Defaults": Angle 360, Segments 12, Connect Last On, Solid On, Type 1-4 (3 lit), Final X/Y/Z %
  100, Offset 0. Clone: Offset X/Y/Z 0. Scale: X, Y, Z 50.0000, Radial Off. Extrude: Offset 0 / 10000 / 0, Final % 100,
  Segments 1, Last Poly On, Swell Near, Power 0.0000. Attach Point: Current X/Y/Z 0. MatchPoints: "Match Point Range",
  MP Range 10, no button: click the field and press Return.
- **Reopened after a restart** (pictures looked at, title bar right, all differ; `testdata/*-reopened.png`): base, rotate,
  clone, scale, red, light, text, tri, tri-moved, tri-mirror. A failed load leaves "Unable to open drawing" up, which
  blocks every later step until OK.

**Open:** textures; the render screen's Preferences (none opened); Save 24 Bit (not retried); Save Anim on the render
screen; assigning paths; eye path; deform; lights other than Make; Append Spaces, Information, Quit; most Tools entries;
Quick Move / Canon / Group / Fill Defaults dialogs (not seen: a dialog was in the way).
**More traps:** New starts the view spinning again (Space). Saving over a file asks "File Exists, Overwrite?" OK / NO.

### Agents 1 and 2 (still valid except where agent 3 says otherwise)
**Tried, most useful first (exact order of clicks):**
1. **Start:** the view spins; `Space` stops it in a right-angle view (front view reads 90 / 180 / 0).
2. **Make a rectangle:** Tools > Make A Rectangle (`drag:3:225,48:260,97`); click a field (x 562; y Length X 208,
   Y 225, Z 243, Center X 260, Y 277, Z 294), erase, type, Return; ACCEPT `550,397`.
3. **Select:** Tools > Select All (`drag:3:225,48:260,108`); selected lines turn dotted or white. `Escape` deselects.
4. **The way every changing tool works:** select, click the icon (pointer changes shape), hold the left button in the
   drawing and drag, let go (old shape stays dotted, new one solid), **right click to accept**. Accepting deselects.
5. **Rotate** icon 6L `867,323`. **Scale** icon 11R `921,470`. **Clone** icon 12L `867,499` (one click, no drag; copy
   lies exactly on the original). **Pan view** icon 2R `921,206`. **Zoom window** icon 5L `867,294`. Zoom in/out 3L
   `867,235`, 3R `921,235`. Extrude 10L `867,440`, lathe 11L `867,470` (first agent).
6. **Colour:** select, Tools > Set Reflectivity (`drag:3:225,48:260,76`): "Poly Attributes" with Red, Grn, Blu, Ref
   (all 200), Trn, Hrd (0), "Value Random" and "Color Random" (Off, Low 0, High 255), "Poly Color" swatch, CANCEL,
   ACCEPT `669,407`. Value fields x 672; y Red 252, Grn 268, Blu 284, Ref 300, Trn 315, Hrd 331. Lines look the same
   in the editor afterwards; the colour is in the file and the rendering.
7. **Light:** select, Light/Texture > Make Poly A Light (`drag:3:400,48:430,97`): "Light Attributes" with Red Grn Blu
   (255), Start Strength 1.0000, End Strength 1.0000, Cycles 0, Range 100000, Type Cyclic, Highlights On, Start Color
   and End Color swatches, ACCEPT `685,379`. The polygon becomes a light and is not drawn in the rendering.
8. **Text:** Text > Load Font (`drag:3:525,48:560,76`): requester "Load Font"; click the drawer `D4Dfonts` `170,182`,
   then `Block.4df` at the same place, LOAD `150,290` (Times.4df is below). Text > Write Text
   (`drag:3:520,48:525,65`): "Write Text" with Current Font Block4D, Spacing 200, a Position field, Text, ABORT, WRITE.
   Click the text field `284,192`, type, WRITE `407,212`. "AB" appeared at the origin as outline polygons (A 2, B 3),
   about 2100 units high.
9. **Render:** Tools > Show Filled (`drag:3:225,48:260,268`), dark grey screen; Return is `drag:3:100,48:157,331`.
10. Defaults > Observer Position: "Window Dist" 2500, "Image Dist" 100000, CANCEL `411,345`, ACCEPT.
11. Also from agent 1: pencil, extrude, lathe, Save As / Load, Manual Entry, Save IFF, PDraw clip, View Angle.

**Save 24 Bit (rendering's Project menu, `drag:3:100,48:157,267`):** a requester headed "Save IFF" (default
`Untitled.pic`), then "Draw Display?" OK / NO. NO left a header only (agent 1). OK `161,151` shows "24 bit save" with a
progress bar; the file stayed at 80 bytes (header: 320x200, 24 planes, BODY length 0) and the bar did not move in the
pictures taken. Cause not found (time, memory or a setting: open). Do not say it works.

**Only from the program's strings:** dialogs not listed above. No manual, no help in the program.

**Traps:** New, and Load over a drawing, ask first. No undo command in any menu. An open requester blocks everything
(the pointer shows WAIT over the drawing) until OK is clicked, `135,112`. Zoom window with a tiny box zooms enormously.
A clone is invisible until moved or saved. On a busy host, hold clicks about 1 s and let the pointer rest before
pressing, or they are lost. Sliding along the title bar while choosing a menu switches to the neighbouring menu.

## Screen
Title bar (menus on right button); drawing area; right column: view angles, X Y Z buttons, 24 tool icons (2 wide, 13 rows:
pencil and crosshair are tall), then `<` space-number `>` (shows 1). Axes: black X, white Y, red Z (vertical in 3D views).

## Tool icons, screen order (row, left then right)
Descriptions are of the picture. `[x]` tried, `[~]` clicked but the use is not established, `[ ]` not tried.

| | Row | Icon | What it does |
|---|---|---|---|
| [x] | 1L | white and red pencil | Draw (see Pencil) |
| [~] | 1R | upright red line crossing a white level line | crosshair: one click, nothing visible |
| [~] | 2L | arrowheads pointing in to a centre line from both sides | one click, nothing visible |
| [x] | 2R | four arrows up/down/left/right | **Pans the view** (scroll). Drag with the button held: axes and drawing move together; saved coordinates unchanged |
| [x] | 3L | double chevron pointing up | Zoom in (about 1.9 x) |
| [x] | 3R | double chevron pointing down | Zoom out |
| [ ] | 4L | hammer over a nail | ? (not really tried: a requester was open both times) |
| [ ] | 4R | claw / crowbar pulling a nail | ? (same) |
| [x] | 5L | nested dashed and solid rectangles | **Zoom window**: pointer becomes a circle-and-cross; drag a box in the drawing and that area fills the view (a tiny box gives a huge zoom). Coordinates unchanged. Zoom out with 3R |
| [ ] | 5R | several overlapping triangles | ? |
| [x] | 6L | circular arrow | **Rotate** the selected polygons about the origin: pointer becomes a circle arrow; drag (button held), release (dotted = old, solid = new), right click to fix. A rightward drag of about 120 px gave exactly 90 degrees in the front view: (x,z) became (z,-x), values off by 1 (4999 for 5000) |
| [~] | 6R | arrow from one upright bar to another | with one polygon selected: a click and a drag did nothing seen, coordinates unchanged |
| [ ] | 7L | octagon with an X and a line through it | ? |
| [~] | 7R | octagon with an X | with the polygon selected a click did nothing seen and nothing was deleted; delete guessed, not shown |
| [~] | 8L | upright parallel stripes | a click deselected the polygon; drag did nothing; coordinates unchanged |
| [~] | 8R | short lines scattered at angles | a click deselected the polygon; drag did nothing; coordinates unchanged |
| [ ] | 9L | red diagonal hatching | ? |
| [ ] | 9R | red checkerboard | ? |
| [x] | 10L | white diamond with red arrows to a red copy | **Extrude**: select the polygon, click the icon, drag in the drawing; depth and direction follow the drag. A rectangle became a closed 6-polygon box |
| [x] | 10R | L-shaped band | **Extrude along a path**: with a polygon selected asks "Click OK, then choose shape to extrude" (the selected one is the path, presumably). Not finished |
| [x] | 11L | three upright ovals, joined | **Lathe**: Select All, click, drag to the right: the rectangle was swept round a full circle in 12 steps (48 new polygons) |
| [x] | 11R | rectangle inside a rectangle, corners joined | **Scale / stretch**, each axis separately, about the polygon's centre: click icon, drag with button held, right click. A drag of 120 px right and 50 px up turned 6000 x 4000 into 600 x 5520, centre unchanged |
| [x] | 12L | two diamonds, offset | **Clone**: one click copies the selected polygons at the same place (saved file: 2 polygons with identical points, the Clone offset default being 0). The copy is left selected; a drag did not move it |
| [~] | 12R | slanted parallelogram over a level base line | always "No polys selected" (after Select All, and after clicking a line of the polygon). What it needs is open |
| [~] | 13L | two nested curves | always "No polys selected", as 12R |
| [~] | 13R | two triangles point to point | "One path must be selected". So it works on a path (not tried with one); not plain Mirror |

## Pencil
- Click the icon (pointer becomes a pencil). With the left button held, moving the mouse moves the new point (rubber line);
  movement is relative, from the current point, not from where you press. 100 screen px = 6000 units at starting zoom.
- A first session starts at (0,0,0). Several separate drags moved the same point; they did not add points.
- A right click fixes it and ends the pencil (line turns black, small tick at its end). Picking the pencil again and
  repeating added one more segment to the same line.
- How to draw many points in one go, and how to close a shape: open.
- Draw in a flat view (press Space first). In the 90/180/0 view, moving up gives negative Z.

## Views and keys
- [x] Space: stop spin, right-angle view. [x] Escape: deselect. [x] Up: zoom out. [~] Left: nothing seen. [ ] other arrows.
- [x] Defaults > View Angle - Set: dialog "Set View Angle", View X/Y/Z, CANCEL, ACCEPT.

## Menus (from the open menus and the program's strings; shortcuts as shown)
Project: [x] New (n) · [x] Load (F5) · [ ] Append Spaces (SH F5) · [ ] Save (F6) · [x] Save As (SH F6) · [ ] Information (i) ·
[x] About · [ ] Quit (SH q)
Tools: [ ] Axis On/Off (SH a) · [x] Set Reflectivity (SH r) · [ ] Make An Arc (SH m) · [x] Make A Rectangle (ALT m) ·
[x] Select All · [ ] Set Quick · [ ] Triangles · [ ] Join Polys (F3) · [ ] Cleanup · [ ] Match Points · [ ] Record View ·
[ ] Restore View · [ ] Move to First · [ ] Move to Last · [ ] Space Control (SH sp) · [ ] Meld Polys (Ctrl m) ·
[ ] UnMeld Polys (m) · [ ] Toggle Trace Mode (~) · [ ] Preview Animation (F9) · [x] Show Filled (SH F9)
Paths: [ ] Make Poly A Path (CTRL p) · Unmake A Path · Alter A Path (ALT p) · Reverse Order of Points · Choose A New
FirstPoint · Show Assigned Polys (ALT o) · Show Assigned Paths (SH o) · Assign A Path (SH p) · UNassign A Path
- Eye Path: Make Path Eye Path (e), Alter EyePath (ALT e), Alter EyePath Node (SH e), Alter Node View (ALT F9), Unmake Eyepath
- Deform: Begin Level (SH k), End Level (CTRL k), Edit Levels (ALT k), First Lev Position (ALT j), Delete All Levels (j),
  Show Level Only (k)
Light/Texture: [ ] Load/Alter Texture (F8) · Set Texture (SH F8) · Set Shading (Alt F8) · Make Poly A Light (CTRL i) ·
Alter A Light (ALT i) · Unmake A Light · Assign A Light (SH i) · Unassign A Light
Text: [x] Write Text (t: "No Fonts are loaded") · [x] Load Font · Save Font · Flush Font · Define Letter (ALT t)
(fonts on disk 1, `D4Dfonts/`: Block.4df, Times.4df)
Defaults: [x] Observer Position · Stretch · Mirror · Lathe (CTRL l) · Clone (CTRL c) · Scale (CTRL s) · Extrude (CTRL e) ·
Attach Point - Set (CTRL a) · [x] View Angle - Set · [ ] MatchPoints Default · Quick Move (CTRL q) · Canon (SH c) ·
Group (CTRL g) · Fill Defaults
Preferences: [ ] Track ATP (CTRL t) · Quick Move (q) · Borders · [x] Coordinates (SH F10) · [x] Manual Entry (F10, in the
save test: New Poly, New Pnt, Point X/Y/Z, Move Pnt, Move Poly) · [ ] ATP Length (SH F4) · Close Workbench · Open
Workbench · CanonClip (c) · Isometric (F7) · Screen Ratio · Save Icons (ticked) · Pal Editor

## Render screen (Tools > Show Filled)
Its own right-button menus. With default settings it drew a coloured wireframe on grey.
Project: [ ] Redraw · [ ] Redraw Frame # · [x] Save IFF (default name Untitled.pic) · [ ] Save Anim · [x] Save PDraw Clip
(save test) · [~] Save 24 Bit (asks "Draw Display?"; NO left a header-only file) · [ ] Hide Unshown · [x] Return
Preferences (none tried): Set Mode, Light, Light Attenuation, Image Control, Palette, Fog (Depth Cue), Rounding, Fade,
Highlights, Ham Dither Level, Transparency, Alter Textures, Load Background, Screen Mode, Screen to Back, 24 Bit Size

## Dialogs, from the program's strings (not seen)
- Make A Rectangle (seen): Length X/Y/Z (10000, 0, 10000), Center X/Y/Z, Grid Off, Segments X/Y/Z
- Make An Arc: Segments, Center X/Y/Z, Radii, Angle
- Sweep Defaults (probably the Lathe one): Angle, Segments, Connect Last, Solid, Type, Offset X/Y/Z, Final X/Y/Z %
- Extrude Defaults: Offset X/Y/Z, Final X/Y/Z %, Segments, Last Poly, Swell, Power
- Clone: Offset X/Y/Z. Mirror: Mirror X/Y/Z Axis. Match Point Range. Observer Position: Image Dist, Window Dist.
  Clipping Planes: Near, Far. Eyepath Node: Pitch, Yaw, Roll. Attenuation Factors: Constant, Dist, Dist Squared
- Fill Defaults: Set Screen Mode, Light Mode, Fill Mode, Fog, Reverse Value, DCTV Filter, Visible Lights, Soft Edges,
  Dither, Textures, Gouraud, Transparency, Rounding, Pal Match (HAM), Phong, Dual Pass Filter, Fade
- Save PDraw Clip: Clip Name, Save To, Black/White Outlines, Vert Sort, Horiz Sort, Poly Rem Sens, Color, PDraw 2.0
- Spaces: Change Space, CREATE, DELETE, MoveSelected, Current
- Messages: "Delete Selected Polygons?", "Selected can not be a path", "Poly cannot be a light", "Must end deform mode
  first", "No eyepath exists", "Current Poly has only one point", "Error in File Read"

## Disk 2 (not opened)
Backgrounds, Textures, and example `.4d` files in Drawings, Deform, EyePath, Movement: good for checking a reader and for
trying paths and animation. `hdinstall` on disk 1 speaks of a manual with tutorials.
