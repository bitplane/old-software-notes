# Imagine 4.0 (Amiga): Project, Stage and other editors (fourth explore agent)

All "seen" unless marked (help). Screen coordinates are the ones to ASK `tools/drive.py` for (1024x768 screen).

## For the writer
Order of work that gave a rendered picture: Project > New, subproject New, Stage Editor (load objects, add light, move
light and camera, Save Changes), back to Project Editor, **Range**, **Generate**, "Generate All", **Show**.

Traps, most useful first
- Generate does nothing, silently, until a frame is selected: press **Range**, "Start, End, Step" (shows `1,1,1`), Return.
  The cell then turns orange. Clicking the cell itself did not select it for us.
- "Generate New Cells Only" (ticked by default) must be unticked to render a finished frame again (a finished cell has a small x).
- While it renders only a "Cancel" box is live; other clicks are ignored. The title bar says "frame 1 ... initializing ...",
  "generating ... 42.00% complete.", "generating palette ...". Trace of 320x200 took about 2 minutes, scanline under 1.
  The picture file grows during rendering: wait for the Cancel box to go before copying it.
- A requester with one text field ("Layer Number", "Track Object ?", "Start, End, Step"): click in the field first,
  then Return. Return alone did nothing for "Layer Number".
- In the Stage a newly loaded object or light is **not** picked; the one picked before stays picked, and Transformation
  moves that one. Undo (Right Amiga+U) took the move back.
- Smoothing: our 8-point box renders as a rounded cup, not a box (objects have Phong on by default).
- An amiga:key sent while a Transformation requester is open types the letter into the field.

## Project Editor
- Title "Imagine: (no project open)", after New "Results:demo". Menus: Editor, Project, Show.
  Editor menu at 107,103; Project menu at 162,104 (New 177,120; `drag:3:162,104:177,120`).
- **New:** "Project Name (New)": Drawer, list, File, OK, Disks, Parent, Cancel. Drawer Results:, File demo gave drawer
  `demo.imp` (with `objects/`, `staging`) and `demo.imp.info`.
- Screen: "Rendering Subproject: (none)" New Open Delete Modify; "Stills" (row of 7 cells, numbered) Generate Show Delete
  Range Info Import; "Generate New Cells Only" [x], "Auto Dither" [x], "Use Firecracker24" [ ]; "Movie" Load, Play Once,
  Play Loop, Drop, Edit, Make. New 303,183; Modify 717,183; Generate 168,414; Show 303,414; Range 575,414;
  "Generate New Cells Only" box 121,450.
- **Subproject New:** "Rendering Subproject Name" (File: small), then "Parameters for Rendering Subproject: small":
  - "Rendering Method": B/W Wire 410,231, Color Wire, Scanline [x] 726,231, B/W Shade, Color Shade, Trace 726,242.
  - "Picture & Pixel Sizes": Width 320 (474,267), Height 200, X Aspect 6 (654,267), Y Aspect 7, button Presets (760,273):
    HAM, HAM Overscan, HAM Quarterscreen, Laced HAM, Laced HAM Overscan, Laced HAM Quarterscreen, Lores, "... more".
    HAM Quarterscreen set 160x200, aspect 12:7, LACE ticked.
  - "Options": Stereo 3D, Field Rendered, Flip Fields. "Motion Blur": Extra Frames 0, Shutter Time slider.
  - "Path for Stills" `Results:demo.imp/small.pix`; "File Format": RGBN-12bit [x], ILBM-12bit, RGB8-24bit, ILBM-24bit
    (494,381), Separate R,G,B, DCTV. "Amiga ViewModes": AAcs, HAM [x], HIRES, LACE (740,393).
  - "Path for Movie" `Results:demo.imp/small.pix`, "File Format": Imagine [x], ANIM. OK 381,456, Cancel.
  - Saved as `demo.imp/small.pix/specs` (1528 bytes).
- **Still picture:** Range 575,414, click field 507,228, Return; Generate 168,414; "Palette Method:" Generate All 515,300,
  Generate 1st, Specify File, Use Previous, "... Cancel". Result `demo.imp/small.pix/pic0001`.
  With ILBM-24bit it is a normal IFF ILBM (BMHD 320x200, 24 planes, plus CMAP, CAMG and IMRT chunks); ffmpeg reads it.
- **Show** 303,414 puts the selected frame's picture on the whole screen; a click returns.

## Stage Editor
Open: Right Amiga+5 from the Project Editor. Title "Stage editor: Frame 1 (0.00 secs), Groups". Views TOP, PERSP, FRONT,
RIGHT. A new project already has a camera (CAMERA) at position 160,-320,160, alignment X -24.0948, Z 26.5651, and GLOBALS.
Bottom: Rot Mov Scl Loc X Y Z OK Can Shift | Coords ZI ZO CView Goto. CView 610,552.
- **Object > Load** (Right Amiga+L): "Object Filename (Load)", then "Layer Number" (0), then "Object File Info": Start Frame 1,
  End Frame 1, Filename + Browse, State Name + Browse, Number of cycles to perform 0.0000, Initial cycle phase (0.0 .. 1.0)
  0.0000, Reverse cycle motion, Spline Interpolation [x], Discontinuous Knot, Vel. Scaling #0 1.0000, #1 1.0000, OK 414,414,
  Cancel. The staging names the object by its name inside the file (our box.iob shows as TUBE), not by the file name.
- **Object > Add** (`297,103 down:3 297,129 420,129 480,Y up:3`): Axis, Light Source (Y 139), Open Path (149), Closed Path.
  Open Path: "You must specify a filename for the path", OK, then "Object Filename (Save)".
  - **Light Source:** "Light Source Info": Start Frame, End Frame, Red/Green/Blue Intensity 255.000, Point Source [x],
    Parallel Rays, Round Shape (X), Rectangular (X,Z), Cast Shadows (309,339), Diminishing Intensity, Controlled Falloff (Y),
    No Lens Flare (F/X flag), Transition frame count 0, OK 422,424, Cancel. The light appears at 0,0,0.
- **Pick:** click the object's axis point. Picked = blue/violet, last added but not picked = orange, others black.
- **Transformation** (Right Amiga+T): same requester as in the Detail Editor. Translate 373,302; Alignment 373,313 (shows the
  current angles); Position 373,336 (shows and sets the absolute position, World); fields X 597,279 Y 597,294 Z 597,309;
  Perform 437,371. Wait 4 s after the last Return before Perform.
- **Camera (Re)track** (Right Amiga+K) with the camera picked: asks "Track Object ?" (an object name). Left empty; aiming
  by name is not tried. We aimed with Alignment X -10, Z 0 from position 0,-600,120.
- **Camera view:** CView button, or Display > Camera View (ticked then): the PERSP view shows what the camera sees.
- **Save Changes** (Right Amiga+S): no question; writes `demo.imp/staging` (IFF FORM ISTG).
- Display menu: Coordinates, Grid On/Off, Grid Size, Redraw, Zoom In/Out, Set Zoom, Re-Center, Wireframe, Solid, Shaded,
  NewMode, Camera View, Lightsource View, View from Object, Perspective, Camera lines, Light Lines, Quick Stage, Bluing,
  Specify Layers, Add Layer(s), Remove Layer(s), Set Zone, Clear Zone, Load Backdrop, Clear Backdrop, Auto Load Backdrp,
  Reset Views.

## Files (new/testdata/stage/, see its README)
`demo.imp/staging-1frame`, `staging-4frames`, `small.pix/specs`, and `render-scanline|trace|bwwire.iff` with PNGs.
Pictures of requesters: `notes/shots/ex4-*.png`.

## Action Editor
Open from the Project Editor: menu `drag:3:107,103:130,161`. (Right Amiga+6 did nothing once, just after Show.) Needs an open
project. Title "Action Editor: Info". "Highest Frame #" 239,143 (click, Right Amiga+X, number, Return), "Looping" box,
"FRAME NUMBER" columns, one row per object (CAMERA, GLOBALS, TUBE, SPHERE, ...; "lyr:00"), tracks Actor, Posn., Align, Size,
Assoc, F/X 1-4 as coloured bars. Bottom: Add 99,552, Delete, Info, Cancel. Scroll bars right and below (a fifth object, our
light, was off screen; scrolling not tried).
- Raising Highest Frame # does **not** lengthen the bars: each still ends at frame 1.
- **Info mode** (default): click a bar, its requester opens; change "End Frame", OK. Frame 1 bars are at x 298; y: CAMERA
  Posn 187, Align 196, Size 205; GLOBALS Actor 266, Size 293; TUBE Actor 353, Posn 362, Align 371, Size 380; SPHERE Actor 441,
  Posn 450, Align 459, Size 468.
  - "Position Info" / "Sizing Info": Start Frame, End Frame (664,262), "End Frame Position (Size) Values" X Y Z, Spline
    Interpolation, Discontinuous Knot, Vel. Scaling #0, #1, OK 431,397, Cancel.
  - Actor bar: "Object File Info" (as at loading), End Frame 676,245, OK 414,414.
  - "Globals Info": Start Frame, End Frame (726,243), Global Brush Name + Browse + Max Seq., Backdrop Picture + Browse +
    Max Seq., Ambient R G B, Horizon R G B, +Zenith R G B, -Zenith R G B, Fog Bottom, Fog Top, Fog Length, Fog R G B,
    Star Field Density, Transition frame count, OK 369,415, Cancel.
- **Add mode:** click Add, then a cell of the track (frame 4 of SPHERE Posn: 330,450). Title: "Starting frame is 4. Choose
  ending frame." A **second click** on the end cell is needed. We did not give it, so no second key was made: **open**.
  After that, expect the track's Info requester (not seen). Frame digits 1-4 are about 11 px apart from x 296.

## After a restart
Project menu > Open (`drag:3:162,104:177,129`), "Project Name" requester: Drawer Results:, File demo, OK: title
"Results:demo", and the Action Editor showed the saved bars and 4 frames. The rendering subproject was **not** reopened
("Rendering Subproject: (none)", Generate, Show and the Movie buttons greyed); its "Open" button should do it (not tried).

## Not done (ran out of tool calls), most useful first
1. Second key frame: Add mode, two clicks, values; extend the light's bars (scroll down).
2. Animation: "Movie" Make on the Project screen, then Play Once / Play Loop (greyed until a movie exists). Not opened.
3. Forms Editor (new form, sections, front/side, save) and Cycle Editor: nothing beyond the menus in `explored.md`.
4. Stage: moving with the Rot/Mov/Scl buttons, Position Bar, Snapshot, Lightsource View, Quickdraw; Show and Generate of
   frames 2-4; B/W Shade, Color Wire, Color Shade, ANIM format; subproject Open/Delete.

To run my set again: copy of `amiga/` in `~/work/imagine-amiga-4`, display 191, `d.sh` and `sheet.sh` there.
Requesters and coordinates above are for that screen. All waits of 5 to 10 s after a requester or menu action were enough.

---

# Second round (same agent line): animation, Forms, Cycle

Screenshots are in the work folder only; the pictures kept are in `testdata/`. "seen" = done in the program here.

## For the writer, round 2 (read this first; it closes items 1-3 of the list above)
Traps
- Entering the Stage in a project with more than one frame first asks "Frame Number"; other clicks wait for it.
- Right Amiga+N does not reach Imagine (it is an Amiga screen key): use Object > New from the menu.
- **Play Loop did not stop** with left or right click (also held 3 s), Space, Escape or Ctrl+C. We restarted the machine. The stop key is not known to us.
- Forms: Select with only one key cross section says "The current cross section is the only one defined" (OK).
- Changing editor from Detail, Forms or Cycle asks "OK to quit ... Editor ?" (seen for Detail; Yes).

## Action Editor: a second key frame (seen)
1. Click **Add** (99,552). Click the start cell in a track (frame 2 of SPHERE Posn, 309,450). Title: "Starting frame is 2. Choose ending frame."
2. Click the end cell (frame 4, 331,450). For a Posn. track a box "Specify Type": **Tween Position** (515,338) / **Follow Path**.
3. Tween Position opens "Position Info": Start Frame 2, End Frame 4, End Frame Position X Y Z (filled with the old position 80,0,40),
   Spline Interpolation [x], Discontinuous Knot, Vel. Scaling #0 1.0000, #1 1.0000, OK, Cancel. Set X 0, Z 60, OK. Stays in Add mode.
- **Info** mode, then click anywhere on a bar, reopens that bar's requester: "Light Source Info" (as in the Stage), "Position Info",
  "Alignment Info" (End Frame Alignment X Y Z), "Sizing Info" (End Frame Size X Y Z; a light shows 32,32,32). We set End Frame 4 in
  each of the light's four bars. Scroll bar: a click below the thumb (939,480) shows LIGHTSOURCE and a row "<new>".
- Project > Save Changes (A+S) saves, no question. "Looping" box (148,162): ticking it changes one byte of the staging.
- Stage at frame 4 showed the sphere at its new place; **CView** (610,552) shows the camera's view in the PERSP window.
- Follow Path: only the button seen. Not tried.

## Project Editor: subproject, rendering 4 frames, ANIM (seen)
- Subproject New "anim": Scanline, Width 160, Height 100, aspect 6:7, File Format **ILBM-12bit**, HAM unticked, movie File Format **ANIM**.
- Range "1,4,1", Generate, "Generate All": four pictures `anim.pix/pic0001..4` in under 90 s; a small x under each frame number.
  They are IFF ILBM, 160x100, 5 planes (32 colours). Frame 1 and 4 differ: the sphere has moved.
- **Make** (866,511): "Make a looping ANIM ?" Yes/No (we: Yes), then "Delete picture files after using them ?" (we: No).
  Result `anim.pix/anim`, 14800 bytes: FORM ANIM, one ILBM with BODY, then 5 delta frames (ANHD operation 5, DLTA); 6 frames for 4
  plus the two loop frames. ffmpeg reads it.
- **Play Loop** (432,511) plays it full screen. Play Once, Load, Edit, Drop: not tried. Drop stayed greyed.

## Forms Editor (Right Amiga+3 from the Project Editor; works without a project)
Title "Forms editor: Edit" (then "..., Cross Section #1"). Views TOP (the cross section), FRONT and RIGHT (the two profiles), PERSP (result).
Bottom: Coords ZI ZO | NoSym FS RS/TS Both 90 | Select +Key -Key Copy Cancel | Edit Add Del (x = 249, 300, ... Select 499, +Key 565,
Edit 797, Add 849, Del 887; y 552).
- **Object > New** (`297,103 down:3 300,119 up:3`): "# of Points" 16, "# of Slices" 8, "X-Y Cross section" [x] / "Y-Z Cross section",
  "Two Former views" [x] / "One Former view" / "One Spacer view", "Seal Top End", "Seal Bottom End",
  "Cross Section Symmetry (Fixed)": None [x], X axis, Y Axis, Both Axes, Ok, Cancel. We: 8, 5, both seals. An 8-point ball appears.
- **Edit:** drag a point with the left button; PERSP follows. Seen in FRONT and TOP.
- **FS** (front symmetry, = Symmetry > Front view): dragging the left profile point outwards left a symmetric profile
  (the right one had already been pulled out by nearly as much and shifted only slightly to match: seen once, weak proof).
  RS/TS, Both, 90: not tried.
- **Add:** a click on a line of the TOP cross section added a point (8 -> 9). **Del:** one click near that point removed nothing (open).
- **+Key:** title "Pick a cross section to define as a \"key\""; click a level on a profile; title then "Edit, Cross Section #2", and
  dragging in TOP shapes that section only. -Key, Copy, Select with two keys: not tried.
- **Object > Save** (A+S) / **Load** (A+L): "Object Filename (Save)", Drawer and File. Saving again over a file asks "Overwrite existing file ?".
  A form file is an ordinary object file (TDDD) with an extra FOR2 chunk. It reopened in the Forms editor after a restart, and
  the Detail editor loads it as a mesh (Object > Load), with the moved point.

## Cycle Editor (Right Amiga+4; works without a project)
Title "Cycle editor: Cell 0*, Add" (* = key cell). Bottom: Coords ZI ZO Grp Obj Add Pivot Twist Move. Move button 491,552.
- **Object > New:** a root axis at the origin, no question.
- **Add:** single clicks on empty space added nothing (a limb probably needs a drag from a joint: open).
- **Object > Load** (A+L) of our ordinary grouped object asks "Not a \"Cycle\" object.  Convert it ?" Yes: the group becomes a root and a limb.
- **Goto** (A+C): "Cell number", field, Return. Title "Cell 4*" after **Make Key** (A+K) at cell 4.
- **Move:** title "Move (Groups)". One drag from about the limb's end moved nothing that we could see (open). So our key at
  cell 4 holds the same pose as cell 0.
- **Save** (A+S): "Object Filename (Save)". The converted cycle reopened after a restart.
- Pivot, Twist, Grp/Obj picking, the Cell menu beyond Goto and Make Key, Animate menu: not tried.

## Menus with keys (from menu screenshots; "tried" marks what was done, the rest is named after the menu only)
"A+" = Right Amiga. **Project menu** in every editor: the other editors (Project, Detail, Forms, Cycle, Stage, Action, Spline; tried: switches
editor), Save Changes A+S (Stage and Action; tried: writes `staging`), Quit A+Q (leaves the program), Undo A+U (tried in Stage),
Preferences, Quick Render (not Action), Memory (not Action).
**Display** (Forms, Cycle, Stage): Coordinates, Grid On/Off A+=, Grid Size A+-, Redraw A+R, Zoom In A+I, Zoom Out A+O, Set Zoom A+/,
Re-Center A+., Wireframe A+W, Solid A+H, Shaded, Perspective, Set Zone, Clear Zone; Forms and Stage also Load Backdrop, Clear Backdrop,
Reset Views; Stage also NewMode, Camera View (tried), Lightsource View, View from Object, Camera lines, Light Lines, Quick Stage, Bluing,
Specify Layers, Add Layer(s), Remove Layer(s), Auto Load Backdrp.
**Forms:** Object: New A+N (tried), Load A+L (tried), Save A+S (tried), Snap to Grid. Mode: Edit A+E (tried), Add A+A (tried), Delete A+D
(tried, removed nothing). Symmetry: Off A+0 (tried as NoSym), Front view A+X (tried as FS), Right view A+Y, Both A+B, 90 degree A+C.
Select. CrossSection: Select (tried), Make Key (tried as +Key), Unmake Key, Copy From, Cancel.
**Cycle:** Object: New (tried), Load A+L (tried), Save A+S (tried). Pick: Group A+1, Object A+2. Mode: not photographed (buttons Add,
Pivot, Twist, Move). Cell: First A+F, Last A+E, Next Key A+N, Prev Key A+B, Goto A+C (tried), Next, Prev, Make Key A+K (tried),
UnMake Key A+J, Copy From, Remove, Snapshot, Load Pose. Animate: Make, Free RAM, Play Once, Play Loop, Play Big.
**Stage:** Object: Load A+L (tried), Add (tried), Rename, Delete A+D, Clone, Show Path Length A+P, Transformation A+T (tried), Snapshot,
Position Bar A+7, Alignment Bar A+8, Size Bar A+9, Camera (Re)track A+K (tried), Reset Relative, Quickdraw All/Toggle/None, Attributes.
Mode: Pick Groups A+1, Edit Path A+2. Pick/Select: Home A+Z, Select Next A+N, Select Prev A+B, Pick Select, UnPick Select, UnPick Last,
Find By Name A+V, Find Requester A+F. Path: Save Path, Split Segment, Delete Point. Frame: First, Last A+E, Next, Prev, Goto A+C,
Next Brk, Prev Brk. Animate: Make, Free RAM, Play Once, Play Loop, Play Big.
**Action:** Functions: Add A+A (tried as button), Delete A+D, Info A+I (tried as button), Cut A+K, Copy A+C, Paste A+P, Find A+F,
Sort A+O, Cancel A+X.

## Still open, most useful first
Stopping Play Loop; Follow Path (needs a path from Stage Object > Add > Open Path); Cycle: adding limbs and posing them, Animate >
Make; Stage: Rot/Mov/Scl buttons, the three Bars, Snapshot, Lightsource View, size/orientation changing over frames (the
requesters exist, only End Frame was changed); renders B/W Shade, Color Wire, Color Shade; Movie Load/Play Once; Forms Del, -Key.

## Third round (guide writer)
- [x] **All six rendering methods** on one frame (textured cube + brushed plane), `testdata/methods/`. Wire and shade ignore
  textures and brushes; Scanline and Trace show them. Coordinates in the parameters requester: B/W Wire 410,231, Color Wire
  556,231, Scanline 726,231, B/W Shade 410,242, Color Shade 556,242, Trace 726,242.
- [x] **Brush map**: Attributes > New > Brush... (516,345) > "IFF Brush Filename" > "Imagine Brush Mapping Info" (OK 251,484).
  Our 64x64 24-bit ILBM, defaults (Color, Flat in X and Z), rendered on the plane. `shots/brush-info.png`.
- **Range toggles**: giving a selected frame again unselects it (cell no longer orange, Generate then does nothing).
- Seen once: after entering the Detail Editor and leaving it, Project > New and Project > Open in the Project Editor highlighted
  in the menu but did nothing, until a restart. After the restart Open worked.
- Reopened after a restart: split-picked.iob (a triangle), dxf-own-2d.iob (disk, line and rectangle). Both as described.

### Worked example followed (same round)
- [x] Attributes sliders take nothing until a box (Color) is ticked. New light: only its Actor bar reaches Highest Frame #; Posn,
  Align, Size stay at frame 1. Loaded object: the same.
- [x] Cancel in "Position Info" after Tween Position still leaves the new bar; Action "Delete" (155,551) then click removes it.
- [x] **Play Loop stops with Esc** (after Movie > Load of the anim). This corrects round 2 ("did not stop"); why is unknown.
  Show > Show ANIM also ends with Esc and returns to the file requester.
- [x] **Follow Path**: Stage Add > Open Path (message OK 354,159, then filename; object name PATH), Action Add on Posn, "Follow
  Path" 515,354 > "Follow Path Info" (Path Name 577,296, OK 414,382). Frame 4: the ball was on the path, no longer at X -60.
  `shots/follow-path-info.png`, `follow-path-frame4.png`. Not rendered, not reopened.
- Seen once: just after Show, the first choice from the Editor menu did nothing.
