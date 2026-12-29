# VersaCAD Design 5.3: everything there is to explore

Marks: `[x]` tried on screen (it was run, not necessarily every option of it), `[h]` not tried but described in the
program's help, `[ ]` open (only known from the menu files). `(help N)` is the entry number in `V2D.HLP`, dumped in
the program's own text (`v2d-help.txt`, not kept here). Only 2D has a help file. For 3D and Bill of Materials the best text is the message files,
the program's own text (`U3DMES.TXT`, not kept here) and `UBMMES.TXT` (prompts for each command).

Lists come from the program's own menu files, uncrunched with `crunch X.MNU /u /m` (the program's own text (`U*MNU.TXT`, not kept here), one line
per menu in the program's own text (`menus-*.txt`, not kept here)). Menus that only say [enter]/[esc] (typing prompts) or only Yes/No are left
out. The letter after a name is the key that picks it. **The `[esc]` menus (LINE:, COPY:, ...) are the
options that appear while a command is running; test them inside their command.** Only the main 2D, 3D and BOM
screens and the ones marked `[x]` have been seen on screen, so expect a few menus that this hardware never shows.

## Grouping

| group | module | contents | items |
|---|---|---|---|
| G1 | 2D | 2D: adding objects, object properties, function keys, input and snap | 308 |
| G2 | 2D | 2D: Modify and Construct | 322 |
| G3 | 2D | 2D: Group, Hatch, Inquire | 327 |
| G4 | 2D | 2D: Dimension, Switches, Units | 186 |
| G5 | 2D | 2D: Filer, Window, Library and symbols, iNput and overlays | 123 |
| G6 | 2D | 2D: Output (plot, print, specs, colours), macros and CPL | 80 |
| G7 | 3D | 3D: modelling (scene) menus | 307 |
| G8 | 3D | 3D: Create (object editor: points, surfaces, sweep, import) | 357 |
| G9 | 3D | 3D: viewing - viewports, camera, windows, display (hidden/shaded), export | 72 |
| G10 | BOM | Bill of Materials | 96 |
| G11 | config/utilities | Main menu, installer, ENVIRO, utilities, translators | 30 |

2D is **G1 to G6**; 3D is **G7 to G9**; G10 is Bill of Materials; G11 is setup and the outside programs.
Suggested agents (one or two groups each): **A** G1, **B** G2, **C** G3, **D** G4, **E** G5 + G6, **F** G7,
**G** G8, **H** G9 + G10, **I** G11. Item counts include repeated option names (Template, Marker, Quit ...),
so the real work is smaller than the number.

## G1. 2D: adding objects, object properties, function keys, input and snap (308 items)

Results of the G1 explore stage. "tried" = seen on screen; "help" = only from V2D.HLP; "open" = not known.
Screenshots named below are in `~/work/versacad/g1/shots/`.

### Screen
- Left: menu title and entries; press the capital letter. Bottom lines: prompts. Status line, e.g. `M I . T B . C   in [ 0", 0"]`:
  1 input mode (M mouse, A/R/P keyboard), 2 snap (. I G O T), 3 (stayed `.`; open), 4 T = object tracking,
  5 B = object blink, 6 (`.`; open), 7 C (open). Then units (`in`) and the coordinates, in fractions: `9. 3/16"`
  is 9 3/16 inches. With Coor disp Relative (F3) they are measured from the last accepted point (can be negative).
- Snap is Increment (`I`) on a new workfile.

### Function keys
- F1 INP MODE: Mouse / Absolute / Relative / Polar / Quit / [esc] (tried).
- F2 SNAP: None / Increment / Grid / Object / inTersect / Quit / [esc] (tried).
- F3 REF/ORG: Origin / Reference / Coor disp / Tracing / Quit (tried, shots f3*, a1, a2):
  Origin: `Place cursor and press button to define the new origin.` `X: 0"  Y: 0"`, submenu Clear/Quit.
  Reference: same, `define the new point of reference.`, submenu Clear/Quit.
  Coor disp: `coordinate type: absolute`, choices Absolute / Relative / Polar (what the status line shows).
  Tracing: `Tracing: No`, Yes/No. Escape on these returns to DRAFTING.
- Ctrl-F3 SCREEN: Text / Command / System / Quit (tried, shots a4-c3). Text: `Text display: Strike any key to
  return to the program . . .`. Command: prompt `>`, runs one DOS command (`ver` ran), then `Strike any key`,
  then asks `>` again; Escape returns. System: DOS shell, `To return to the Drafting Program, type "exit".`,
  starts in C:\VCAD53\V2D.
- F4 object tracking off/on: status `T` <-> `.` (tried). Ctrl-F4 object blink: `B` <-> `.` (tried).
- F5 cursor size: switched between a small + and full-screen crosshairs (tried; help also lists "no cursor",
  not seen in four presses).
- Ctrl-F5 (tried, shot d1): menu titled LIST: Cursor / dispList / Scroll / In / Out / Home / Full / Redraw /
  Birdseye / Quit / [esc], message `Keypad now used for cursor movement.`
- Alt-F5 keypad toggle pan/zoom <-> text editing (help; nothing visible when pressed).
- F6 UPDATE: lineStyle Density lineWidth Level Pen Color grp Name Rotation Increment Text Z coord Find Quit
  (tried, shot d3). Leave with Q (Escape does not leave it).
- F8 device scale: the cursor is then confined to a quarter of the screen and moves more finely (tried).
  F7 device reset: back to the whole screen (tried). Pressed while the UPDATE menu is open, neither does anything.
- Ctrl-F1 clear type-ahead, Ctrl-F2 re-snap, Ctrl-F6 coordinate freeze, Ctrl-F7 CPL input, Ctrl-F8 printer
  dump (help; effects not seen).
- F9 / Ctrl-F9 / F10 / Ctrl-F10 macros: help; see G6.

### Properties menu (P): sets what NEW objects get (tried, shots p*, q*, r*)
Menu `PROPS`: lineStyle Density lineWidth Level Pen Color grp Name Text Z coord Quit ? help. Each prompt shows the
current value and `Integer number expected as input.`; type a number, Enter. Out-of-range input is silently
ignored (value stays). Escape returns.
| item | prompt | default | accepted (tried) |
|---|---|---|---|
| lineStyle S | `linestyle:` | 1 | 1-63 (0, 64, 99 ignored) |
| Density D | `density:` | 1 | 1-15 (0, 16 ignored); plotter overstrikes (help) |
| lineWidth W | `linewidth:` | 1 | 1-31 (32 ignored) |
| Level L | `level:` | 1 | 1-250 (0, 251 ignored) |
| Pen P | `pen:` | 1 | 1-31 (0, 32 ignored) |
| Color C | `color:` | 1 | 1-1000 and more (1000 accepted, 0 ignored) |
| grp Name N | `group name:` (`Character string expected as input.`) | new | 7 characters, rest cut off |
| Text T | five fields, Enter moves on: `width:` 1/4", `height:` 1/4", `font:` 1 (std,std), `column:` 3/8", `row:` 3/8" | | |
| Z coord Z | `top:` 0", `bottom:` 0" (`Decimal number expected as input.`) | 0", 0" | |

Colours show as screen colours (4 blue, 200 cyan). The values are kept in the workfile and saved with a drawing; Filer > New did not change the values set here.

F6 UPDATE (tried, shots b13-b18) changes the same globals in the middle of a command, then returns to it with Q.
Extra entries: Rotation (`rotation:` 90.0000 degrees, `Decimal number expected as input.`), Increment
(`increment:` 1/4"), Find (with an empty screen: `There are no objects on the screen to update properties.`).

### Snap (F2; tried)
Menu SNAP: None / Increment / Grid / Object / inTersect / Quit / [esc]. Works in the middle of a command.
- None `.`: free cursor.
- Increment `I` (default): cursor moves in steps of the increment (1/4" default; Units > Increment or F6).
- Grid `G`: cursor jumps between grid points. Set them with Units > Grids (`X spacing:`, `X divisions:`,
  `Y spacing:`, `Y divisions:`; empty by default, so Grid then does nothing). With spacing 2" dots were shown
  every 2" and the cursor snapped to them (shots Z10-Z13). Spacing 0 removes the grid.
- Object `O`: menu OBJ SNAP: Equation / Next / Quit, prompt `Place cursor and press button to find the snap
  object.` Click on an object: the status shows `O` and the cursor can then only move along that object (for a
  line, between its ends). With Equation on (press E before clicking) it can run past the ends, along the infinite
  line. A click too far from the object leaves the old snap on, with no message. Next: not tried (help/menu: the
  next object at that place). (shots X10-X16)
- inTersect `T`: menu INTR SNAP: ONE PNT (default) / Two pnts. ONE PNT: `find the object intersection.` click
  right on the crossing (2 to 3 screen dots; 1/4" away did nothing). Two pnts: `find first object of the
  intersection.`, `find the second object of the intersection.` Then the status shows `T` and the cursor is locked
  on the intersection; click to use it. (shots Y20-Y32)
- Ctrl-F2 "returns snap to the last selected object" (help).

### Input modes (F1; tried)
Menu INP MODE: Mouse / Absolute / Relative / Polar / Quit / [esc] (the first is Digitizer, Joystick or Keyboard on
other hardware: menu files). F1 works in the middle of a command, so you can mix modes. In a keyboard mode every
letter goes into the input field: go back to Mouse (F1 M) to use a command's letter options.
- Absolute (`A`): `Absolute X:` then `Absolute Y:`, inches from the origin, decimals allowed.
- Relative (`R`): shows `from: X", Y"` (last point), asks `Delta X:`, `Delta Y:`.
- Polar (`P`): `from: ...`, `Polar Angle:` (degrees), then `Polar Length:`.
The window on a new workfile is Units > Base: left 0", bottom 0", right 30", top about 22" (24 screen dots an inch
at 800x600).

## Add (menu ADD): Line Multiline Rectangle Polygon Circle Ellipse Arc Symbol Bezier pOint Text Guides sKetch Quit ?
Common to all (tried): the prompt says what to click next; letters on the left switch options while the command
runs (an option that is on is shown in CAPITALS); [esc] throws away everything added since the command started;
options start again each time the command is chosen (Multiline width and Numlines are remembered).
Arrow, Template (dotted construction object) and Marker (+ at the centre or ends) are on/off switches.

### Line (A L) - tried
`define the first endpoint of the line.` (menu: Single Erase Quit), then `define the second endpoint of the line.`
and lines chain until Q. Options then: Arrow (at the 2nd end) Template Marker (+ at the middle) Guide (a full-screen
guide line along the line being drawn) Xaxis (horizontal only) Yaxis (vertical only) FREE Rotate (each press turns
the lock by the rotation angle, 90 by default; the cursor then only sets the length) Detach (next click starts a new
line) Single (every line asks for both ends) Erase (undo the last point) Quit (keep the lines). Shots w0-w4, z0-z9,
A0-A9.

### Multiline (A M) - tried
`define the first endpoint of the lines.` `Width: 1/4"`. Before the first point: Single Offset Join Width Numlines
Erase Quit. After it: Marker Template Xaxis Yaxis FREE Rotate Detach Single Caps Handle Pivot Offset Join (Lock
appears when JOIN is on) Width Numlines Erase Quit.
Width: `Enter new width:`. Numlines: `Enter new line count:` (2 default). Caps: each press cycles none, start, end,
both. Handle: cycles where the cursor holds the set (outside edge, centre, inside edge). OFFSET on: Width is the
gap between neighbouring lines, off: the overall width. Join, Lock, Pivot: see help 401 (Join/Lock not tried on
objects; Pivot pressed, effect not clear). Shots M0-M12, N0-N9.

### Rectangle (A R) - tried
First menu: CORNERS (default) / Three pts. Corners: `define one corner of the rectangle.`, `define the opposite
corner of the rectangle.`; options Template Marker XAXIS Rotate. Three pts: `define the rectangle's first corner.`,
`define an adjacent corner.`, `define the rectangle's size.`; options Template Marker ORIGINAL (any angle) Xaxis
Rotate. One rectangle, then back to ADD. Shots R0-R15.

### Polygon (A P) - tried
Menu: 3 to 9 sides, or Other: `Enter the number of polygon sides (3..180):`. `define the center of the polygon.`,
`define the radius of the polygon.` (the cursor sets radius and, FREE, rotation). Options Template Marker Xaxis
Yaxis FREE Rotate. Shots R16-R19.

### Circle (A C) - tried
First menu: CENTER/RAD (default) / Diameter / Three pts.
- Center/radius: `define the center of the circle.`, `define the radius of the circle.` Options Template Marker
  Xaxis Yaxis FREE Radius. Radius: `Enter new circle radius:`, then shows `Circle radius = 2.1/2"`; click to place.
- Diameter (D before the first click): first end, `define the second endpoint of the diameter.`; option Diameter:
  `Enter new circle diameter:`.
- Three pts (T): `define the first point on the circle.` ... `third point on the circle.`; options Template Marker
  FREE Radius. One circle, then back to ADD. Shots K0-K18.

### Ellipse (A E) - tried
First menu: AXES ONLY (default) / Centr/axes. Axes only: `define the first minor axis endpoint of the ellipse.`,
`define opposite minor axis endpoint.`, `define the major axis endpoint.` Centr/axes: `define the center of the
ellipse.`, `define the minor axis endpoint.`, `define the major axis endpoint.` Options Template Marker Xaxis Yaxis
(major axis horizontal/vertical) Rotate FREE Axis (`Enter new ellipse minor axis radius:`). Shots E0-E9.

### Arc (A A) - tried
First menu: THREE PTS (default) / Centr/2pts.
- Three pts: `define the first endpoint of the arc.`, `second endpoint`, `define a third point on the arc.` Options
  Arrow Template Marker FREE Radius (`Enter new arc radius:`, `Arc radius = 6"`; the cursor picks one of the
  possible arcs).
- Centr/2pts (C): `define the center of the arc.`, first endpoint, second endpoint. Arc runs counterclockwise;
  Direction reverses it. Options Arrow Template Marker Direction FREE Inc angle (`Enter new included angle:`,
  `Included angle = 120.0000 degrees.`) Radius. Shots F0-F15.

### Symbol (A S) - tried
Menu: Active lib / Symbol num / Erase / Quit. Active lib: `The current library is demolib. Name of the new library ?`
-> `Active library changed to demolib.` Symbol num: `Enter the symbol number (1..100) ?`, then the symbol hangs on
the cursor: `place the symbol.` Options: Rotate (90 deg a press) Image (mirror) Handle (`enter the symbol's handle
point.`) Factor (`X-axis scaling factor ?`, `Y-axis scaling factor ?`) Outline (help: draws only part) Global (help:
take current properties) Active lib, Symbol num, Cut (help: break and trim objects it is put into; not tried) Erase
Quit. The demo library's symbols are in their own colours and very big in a new workfile: factor 0.02 to 0.1.
Libraries shipped: DEMOLIB.2DL, CABIN.2DL (V2D\LIB). Shots c14-d33.

### Bezier and Spline (A B) - tried
First menu: Spline / BEZIER (default), `define the first point of the curve.`
- Bezier: `define the second endpoint of the Bezier curve.`, then `define the control points of the Bezier curve.`
  Options Arrow Template Markers Line (dotted tangent line to continue smoothly) First / Second / BOTH (which
  control point follows the cursor) Place (freeze both) Quit. A click accepts the curve; the next one starts at its
  end. Shots H0-H10.
- Spline (S): `select points of the curve.` Below: `First: In  Last: In  Channel width: 1/4"  length: 0"`.
  Options Arrow Template Markers First Last Both (each: `Select first endpoint type.` In / Out / Clamped / Relaxed)
  Detach Stream (points are taken as the mouse moves, free-hand) Channel (`Channel width:`, `length:`) Erase (last
  point) Quit (draw and keep). Seen once: after Detach, two further points and Quit drew nothing. Shots P0-P24.

### pOint (A O) - tried
`define the position of the point.`; options Arrow (arrowhead instead of dot) Template Marker (+ instead of dot)
Rotate (turns the arrowhead) Erase Quit. Repeats until Q. Shots O0-O13.

### Text (A T) - tried
`Text:` with a list of control keys: Ctrl-I/K/J/L move the start up/down/left/right (by the Properties > Text row
and column), Ctrl-R turn 90 degrees, Ctrl-B block mode, Ctrl-E erase (the last string comes back into the field).
Type, Enter, then `place the text's lower left corner.` (Rotate Block Erase Quit). With Block on, each further
string goes below the one before, without clicking. Enter on an empty `Text:` line returns to ADD.
Editing keys in the field (help 20): Backspace, Tab, Ins, Del, arrows, Ctrl-arrows, up/down recall the last four.
Fonts: 1 (std,std), 2 (block,block) seen; V2D\FONTS also has SLANT. Shots T0-T18, c10-c13.

### Guides (A G) - tried
`place the guideline.` A full-screen line follows the cursor: MOVE, XAXIS (default, horizontal), Yaxis (vertical),
Rotate (turns about the point where you pressed R), Crosshairs (a second line at right angles). Click leaves it on
screen, dotted. Shots U0-U8.

### sKetch (A K, and K on other menus) - tried
Redraws the screen (help 314; [esc] stops a redraw). Nothing else.

### Quit (Q) and ? (help) - Q back to DRAFTING; ? shows the help text (V2D.HLP).

### Display list keys
Ctrl-F5 > In / Out / Home / Full / Birdseye answered `Display list not installed.` with this VGA driver. Keypad keys
in DRAFTING or during Line did nothing visible (open).

### Saving (seen while making drawings)
Filer > Save > All > name, Enter. An existing name asks `Drawing already exists, replace ?` (Yes/No). Guide lines
are not saved. A placed symbol's objects are saved inside the drawing. Multilines (and caps) become plain lines, a
spline becomes one Bezier per span. Drawings: `../testdata/` (46, each reopened after a restart); format:
`format.md`, reader `tools/read2d.py`. Shipped samples also hold an object type 5 (probably dimensions, G4).

### Open
F4/Ctrl-F4 visible effect (needs Modify), Ctrl-F1/F6/F7 CPL/F8 printer dump effects, Multiline Join/Lock/Pivot on
real objects, object snap Next, symbol Cut/Outline/Global, keypad.

## G2. 2D: Modify and Construct

Results of the G2 explore stage. "tried" = seen on screen and/or read back from a saved file; "help" = V2D.HLP only;
"open" = not known. Screenshots named are in `~/work/versacad/g2/shots/`.

### Modify: how an object is picked (tried)
DRAFTING > Modify (M). Menu MODIFY: Move Copy Rotate Scale Image Delete Undelete Explode Text Handle Properties Find
`<` backward `>` forward Guides sKetch Quit ? help. There is no "select then act" box: every command works on ONE
object, the **blinking** one (help 301). On entry the last object added blinks. Change it with `,` (the `<` key, back
in the object list) or `.` (`>`, forward; the list is circular), or Find (F):
- Find: menu FIND: Next / [esc], `Place cursor and press button to find the desired object.` Click on the object;
  back in MODIFY with it blinking. Where two objects cross, the earlier one in the list is taken; then F, N (no
  click) takes the next one at that point. A click on empty space: no message, the blinking object stays the same.
- For several objects at once use Group (G3).

### Move (M) - tried
The object leaves its place and follows the cursor by its handle point. `Place cursor and press button to move the
object.` Click = drop; [esc] = cancel, object stays where it was. Menu (the active choice is in CAPITALS):
- Handle: each press goes to the next handle point. Line: extra handle (if defined, else the first end again) >
  first end > second end > middle > back. Circle: centre by default. Rectangle: first corner, etc. Whether a
  handle chosen this way is remembered for the next command: open.
- Xaxis / Yaxis: lock to horizontal / vertical movement from where the object is when pressed. FREE releases.
- Original: the object jumps back to where it was (stays there while the cursor moves; click to accept).
- Swap: exchanges the direction of the object (tried on a line: the two ends changed places in the saved file, no
  visible change without an arrowhead). Can be used in Move, Rotate and Scale.

### Copy (C) - tried
`Place cursor and press button to make a copy of the object.` Each click drops one more copy, until Quit (keep them;
[esc] removes every copy made since Copy was chosen - tried). Menu: Handle FREE Xaxis Yaxis Original Place Repeat
Erase Quit [esc].
- Place: the ghost stays where it is while the cursor moves (menu shows PLACE); click to fix the copy there.
- Erase: removes the last copy. (The copy just placed is invisible under the ghost until the cursor moves: they are
  XOR-drawn.)
- Repeat: menu REPEAT: One dir / Two dir / Circular / Quit. The "total number" counts the original (checked):
  - One dir: `Total number of copies ?` (number, Enter), then `Place cursor and press button to define the change in
    direction of the copies.` Click where the handle of the first new copy goes; every copy steps by that same
    offset. 3 gives original + 2. The offset is measured from the original, or from the last copy already placed by
    hand (then the new ones continue from it, also total-1 of them).
  - Two dir: `Total number of copies in X direction ?`, `... in Y direction ?`, then `... define the change in the X
    direction of the copies.` (only the horizontal part of the click counts), then `... in the Y direction ...`
    (only the vertical part). 3 and 2 gives a 3 x 2 grid of 6 including the original.
  - Circular: three fields, Enter moves on: `Incremental rotation:` 90.0000, `Total number of copies:` 4, `Object
    rotation:` 90.0000 (defaults), then `... define the center point of copy.` Copies are placed counterclockwise
    round that point every increment; each is also turned by the object rotation (checked in file: 45, 4, 45).

### Rotate (R) - tried
The object turns about its pivot so that its handle point aims at the cursor. `... rotate the object.` Click to
accept. Menu: Handle Pivot Swap Rotate Original Zero FREE [esc]. Two dots mark pivot and handle. Default pivot and
handle on a rectangle: first corner and the next corner along its width.
- Rotate: each press turns by the Units rotation angle (90) counterclockwise; the cursor no longer counts (ROTATE
  in capitals). Original: the old angle. Zero: handle set due east of the pivot (0 degrees). FREE: follow the cursor.
- Handle: next handle point; the cursor angle is then measured to that point.
- Pivot: menu PIVOT, `... define the pivotal point.`, click any point.
- With a keyboard input mode (F1) the menu is only Handle Pivot Swap and a point is typed (tried: the Absolute
  and Polar prompts appear). A ROTATE menu "Abs angle / Rel angle" is in the menu file but was not seen (open).

### Scale (S) - tried
`... move the cursor to scale the object.` The first handle stays fixed; the other follows the cursor's projection
on the line joining them, so the object scales about the fixed point. Menu: Handle Factor Swap Unproprtnl [esc].
- Factor: `Decimal number expected as input.` `Enter scaling factor ?`; applied at once to the original size and the
  command ends (4" x 2" with 1.5 gave 6" x 3").
- Unproprtnl (U): adds Xaxis / Yaxis to the menu; X and Y then scale separately, or one only. U again turns it off.
- Same menu for line, circle and text (text characters grow with it). Other SCALE menus in the menu file
  (Factor Length Move Scale Both) were not seen here; probably belong to fences/groups (open).

### Image (I) - tried
Mirrors the blinking object in a line that crosses the whole screen. `Place cursor and press button to define the
image line.` Nothing is previewed; the click does it. Menu: MOVE XAXIS Yaxis Rotate Copy [esc].
- XAXIS (default): horizontal line. Y: vertical. Rotate: the line turns about the point where the cursor was when R
  was pressed. Move: fix the angle and carry the line with the cursor again.
- Copy (C, shown COPY): keep the original and add the mirrored one; without it the original is replaced.
- Text is moved to the mirrored position but stays readable (not mirror-written).

### Delete (D) - tried
The blinking object goes at once, no question: `An object has been deleted.` The next one in the list blinks, so
D D D deletes several. Deleted objects stay in the workfile but are **not saved** in the drawing file.

### Undelete (U) - tried
Menu UNDELETE: Yes / No / Quit; each deleted object blinks in turn (earliest in the list first). Y brings it back,
N skips. After the last one, back to MODIFY.

### Explode (E) - tried
`Object has been exploded.`, at once; the first piece blinks. Rectangle -> 4 lines. **Circles, arcs and Bezier
curves become many short straight lines, not arcs**: a 3" radius circle -> 180 lines, a 270 degree arc -> 135 lines
(plus one of zero length), a Bezier span -> 40 lines. Help 37: not for text, points, dimensions; symbols fall into
their objects. The original is only marked deleted: Undelete
offers it again (tried with a rectangle; the pieces stay, so delete them too).

### Text (T) - tried
Menu TEXT: Edit Justify Adjust Find `<` `>` sKetch Quit. The line `Text: ...` shows the blinking text. `<` `>` here
step through texts only.
- Edit: menu EDIT: control: I (up) K (down) J (left) L (right) R (rotate) [enter] [esc]; prompt `Edit: GAMMA`.
  Typing overwrites; Insert toggles insert mode; Delete, arrows, Ctrl-End (delete to end) work (tried; more keys in
  help 39). With Ctrl: I J K L move the text one character column/row (3/8" at 1/4" text) in its own frame; R turns
  it 90 degrees about its start. Enter keeps everything; [esc] undoes text, moves and turns (tried).
- Justify: menu JUSTIFY: Right Left Center Top Bottom Quit. Pick one, then `... define the justification line.`
  (full-screen line: vertical for Right/Left/Center, horizontal for Top/Bottom; click). Then `... find the text to
  be justified.` and click texts one after another; each moves so that its left end / right end / middle / top /
  bottom is on the line (all five checked in saved files). Quit goes back to JUSTIFY.
- Adjust: turns an upside-down text (180 degrees) to read normally in the same place; applies at once.
- Find: as in MODIFY but for text (help 42).

### Handle (H) - tried
Menu HANDLE [esc], `... define the object's handle point.` The click is kept with the object as an extra handle and
is current in the next Move/Copy/Rotate. It is saved in the drawing (an offset in the object's own frame).

### Properties (P) - tried
Menu MOD PROPS: lineStyle Density lineWidth Level Pen Color grp Name Rotation Text Z coord Misc Override Global Klear
Update Find `<` `>` Quit ?. Two steps: propose, then Update.
- Each item shows `current:` and `proposed: none` for the blinking object; type, Enter. A `<` marks menu items with a
  proposed value. **Nothing changes until U (Update)**, which applies all proposals to the blinking object and makes
  the next one blink; keep pressing U to give the following objects the same values.
- Rotation: degrees, 0-360. Text: `width:`, `height:`, `font:` (n/a on other objects). Z coord: top, bottom.
  grp Name: 7 characters. Misc: `arrow:` `template:` `marker:`, each Yes/No.
- Global: proposes all of the current Properties values (all but Rotation). Klear: forget the proposals.
- Override (symbols only, help 55): on other objects `Override applies only to symbols. This object is not a
  symbol.` `Press [enter] to continue.`

### Guides (G), sKetch (K), ? help
As in Add: guide line with MOVE XAXIS Yaxis Rotate Crosshairs (help 21); K redraws; ? shows help.

### Construct (DRAFTING > Construct, C) - tried
Menu CONSTRUCT: Extend Break Fillet Chamfer Normal Parallel Tangent Guides sKetch Quit ? help. Here objects are
picked by **clicking on them** when the prompt asks (no blinking object). The status info under the prompt shows the
current radius / angle / distance. Quit keeps the work; [esc] throws away what the sub-command did and returns to CONSTRUCT
(tried in Chamfer).

#### Extend / trim (E)
`Place cursor and press button to define the first line or circular arc to extend.`, then `... the second ...`. Menu
EXTEND: AUTOMATIC (default) / Manual / Erase / Quit / [esc].
- Automatic with two lines: both are lengthened or cut to their meeting point; of a line that crosses it, **the part
  you clicked stays**. Erase undoes the last one.
- Manual: menu EXT TRIM: No trim / [esc], `... define the endpoint of the object to trim.`; the object concerned
  blinks; click the end to cut off (or N = No trim, keep it whole).
- Line and circle (or arc): always goes manual: menu EXTEND: Next / Quit. The circle's pieces blink one after
  another with Next; click to take the one shown (on a full circle: the top half shown/clicked was removed), then the
  line's choices (to the near or far crossing) the same way. Exactly how the click and the blinking piece combine
  was not pinned down (open).
- A trimmed line can end up stored from its other end.

#### Break (B)
Menu BREAK: Two pnts / Object / Fence / Undo / sKetch / Quit / ? help. Undo restores one break at a time.
- Two pnts (T): `define first break point.`, `define second break point.`; options AUTOMATIC and CLOCKWISE (both on).
  A line loses the stretch between the points. On circles, and on rectangles, the part removed runs **clockwise from
  the first point to the second** (rectangle 8x4: clicking the two points left-to-right on the bottom side left only
  that short stretch; right-to-left removed it and left 5 lines). The circle becomes an arc.
  With Automatic off (A): menu DELETE: Yes / Next / Quit, `... accept the deleted parts.`; parts blink, N shows the
  other, Y deletes the blinking one.
- Object (O): menu OBJ BREAK: ONE PNT (default) / Two pnts / Quit / [esc], `... find the object intersection.` Click
  on the crossing; then DELETE: Yes / Next / Quit: the four pieces (two per object) are offered in turn, so two Y's
  make a clean corner. Two pnts (help 409): one click on each object.
- Fence (F): menu FENCE: DELETE (default) / Break / Copy; `define one corner of the fence.`, `define the opposite
  corner of the fence.` (after the first corner also Move Rotate SCALE Place). Delete removes whatever is inside the
  box from all objects. Break and Copy then ask `define the handle point.` and `define the new location of the
  group.` (menu MOVE: Quit): Break moves the cut-out piece there, Copy leaves the originals whole and puts a copy.
  Rotate turns the fence by the Units angle, Scale/Move/Place shape and place it (help 410; not tried).

#### Fillet (F)
`define the first object bounding the fillet.` `Fillet radius = 1/4"` (default = Units increment), then `... second
object ...`. Menu FILLET: Radius SMALL Large Circle TRIM AUTOMATIC Manual Erase Quit [esc].
- Radius: `Enter new fillet radius:`. Objects are shortened or lengthened to meet the arc.
- Large: the arc goes the long way round (270 degrees on a right angle). Small is normal.
- Circle: draws a whole circle touching both objects instead of an arc (lines were trimmed back to it).
- Trim (T) off: arc only, lines untouched; Automatic/Manual then disappear from the menu.
- Manual: after the arc, DELETE: Yes Next Quit offers the line pieces to remove.
- Erase: removes the last fillet and restores the lines (tried).

#### Chamfer (C)
`define the first line to be chamfered.`, `... second line ...`; shows `Chamfer angle = 45.0000  length = 1/4"`
(defaults). Menu CHAMFER: Angle / Length / Erase / Quit. `Enter new chamfer length:`, `Enter new chamfer angle:`.
Length is measured back from the corner along the **first** line, angle is between the chamfer and the first line
(2" and 30 degrees cut 2" off the first and 1.155" off the second). Erase restores the corner (tried).

#### Normal (N): a perpendicular
`define a baseline.` (click a line), `define first endpoint of the line.`, `define second endpoint of the line.`
`Angle: 90.0000  Distance: 7.11/64"` (distance of the first point from the baseline). The second point only sets
length/direction along the normal. One line per baseline, then it asks for a baseline again. Options during the last
step (menu OPTIONS): Arrow Template Marker Distance Rotation Original Snap Erase Quit.
- Distance: `Enter new distance from line:` moves the start to that distance.
- Rotation: `Enter new angular offset from line:` (60 gives a line at 60 degrees).
- Original: back to the clicked distance and 90. Snap: the far end is locked to the baseline.

#### Parallel (P)
Menu OPTIONS: Automatic / MANUAL (default) / Distance / Original / Erase / Quit; `Angle: 0.0000  Distance: ...`.
- Manual: baseline, first endpoint, second endpoint (any length); during the last step the Normal options (Arrow,
  Template, Marker, Rotation, Snap ...).
- Automatic (A): baseline, then one click: a copy of the whole baseline through that point (same length).
- Distance (D): `Enter new distance...`; with Automatic the click only chooses the side (2 gave exactly 2").
- A circle as baseline gives a concentric circle (tried, Automatic + Distance). A rectangle's side is not accepted
  (nothing happens): Explode it first.

#### Tangent (T)
Menu TANGENT: Free / Tangent / Parallel / Normal / sKetch / Quit / ? help.
- Free: choose what to draw: LINE (default) / Arc / Circle / Ellipse, Undo, Quit.
  - Line: `define tangent point on an arc, ellipse or circle.`, then `define endpoints of the line.`; the line runs
    from the touching point to the cursor. Arrow Template Marker Next (other side) Undo.
  - Circle: `define tangent point on a line, circle or circular arc.`, then `define the center and radius of
    circle.`; the circle grows to touch. Template Marker Diameter Radius (`Enter new circle radius:`) FREE Next.
  - Arc: same first prompt, `define center and radius of arc.`, then `define the beginning arc angle.` with
    Direction (the other way round) / Undo / Quit.
  - Ellipse: `define tangent point on a line.`, `define center and minor axis of ellipse.`, `define the major axis
    endpoint.`; Template Marker Axis FREE Undo. (Axis: not tried.)
- Tangent (between two): `define tangency on first circle or circular arc.`, `... second ...`, then `define the
  tangent line.`: Next steps through the 4 tangents (two outside, two crossing), click to accept. Arrow Template
  Marker Next Erase Quit.
- Parallel: `define tangent point on an arc, ellipse or circle.`, `define a baseline.`, `define second endpoint of
  the line.` `Angular offset from line = 0.0000`; Next = the other side. Rotation changes the offset; Original, Snap.
- Normal: the same with `Angular offset from line = 90.0000`.

#### Guides, sKetch, Quit
As elsewhere (help 21, 314). Guides seen from Modify: a full-screen line, MOVE XAXIS Yaxis Rotate Crosshairs.

### G2 other observations
- Ctrl-F4 (object blink off): in Modify nothing marks the current object, yet commands still act on it. With F4
  (object tracking) off and blink on, blinking and `,` `.` still worked. F4/Ctrl-F4 settings stay in the workfile.
- Workfile, not drawing: deleted objects can be undeleted until Filer > New.
- Test drawings added: FILLET CHAMFER PARCIRC PARLINE EXTEND BRKARC TANGENT HANDLE HANDLER TEXTMOD (testdata/).

### Open
Abs/Rel angle rotate menu, the SCALE menus with Length/Move/Both, Extend with arcs and the click rule for
line-circle, fence Move/Rotate/Scale/Place, chamfer Erase, ellipse-tangent Axis, Modify on symbols (Swap,
Override), Modify > Find Next in Properties.

## G3. 2D: Group, Hatch, Inquire (327 items)

### Group (DRAFTING > Group, G) - tried
Menu GROUP: Build Move Copy Rotate Scale Image Explode Properties Delete Undelete List Where Number View Guides
sKetch Quit ? help. Shots k1-w8 (g3). There is one **current group** (a selection), built with Build; every other
command acts on it. With nothing built: `There are no objects in the current group.` `You must build a group first.`
The current group stays until Build > New (also after leaving the menu; after Copy and Image with Copy it is still
the originals, not the copies). "Group names" are a separate thing: a 7-character name stored on each object.

#### Build (B)
Menu BUILD: New Add Remove Inverse Subset Choose Properties Fence Objects Where Quit ? help. Selections add up.
- New: `Proceed with New ?` y: `Current group cleared.` `All options will add objects to the current group.`
- Add (default) / Remove: `All options will remove objects from the current group.` Subset: `Only objects that
  belong to the group will be considered to stay in group.` The mode stays until Add, Remove or New.
- Inverse: `The objects that were contained in the group are now out of the group.` `The objects that were not
  contained in the group are now in the group.`
- Choose: `Place cursor and press button to find an object.` `Use options to confirm object selection.` Menu
  CHOOSE: Confirm `<` backward `>` forward Next Quit [esc]. Click (the found object blinks), then **C** (Confirm):
  `Object chosen added to current group.` The click alone does not add it.
- Fence: `define one corner of the fence.`, `define the opposite corner of the fence.`; after the first corner menu
  FENCE: Move SCALE (default) Place [esc] (help 87). `All fenced objects have been added to the current group.`
  **An object is taken if the box merely crosses part of it** (tried with a box over half a rectangle, and over a
  piece of one edge with no corner in it); it need not be wholly inside.
- Properties: menu BLD PROPS: lineStyle Density lineWidth Level Pen Color grp Name Text Z coord Misc Quit ?.
  Numeric items loop until Enter alone, e.g. `Integer number expected as input. Press only [enter] to quit.`
  `Color to select (1..4095):` then `Objects with selected screen colors added to current group.`
  - Level: a strip of 50 levels, `level #: 1`; menu LEVELS: Yes No Up Down Jump Quit [bs] [space] [enter] [esc].
    Y marks and moves on, Enter finishes: `Objects in selected levels added to current group.`
  - grp Name: `Enter group name, * for multiple group name selection`, `Name: new`. `N*` takes all names starting
    with N (help 84; `i*` accepted). If nothing changes: `The current group remains unchanged.`
  - Text: Wdth/hght (`Text Selected:` `Text width:` `Text height:`) or Font (help 85).
  - Misc: `Arrow: No` `Template: No` `Marker: No`, each Yes/No. Z coord: top/bottom (help 403, not tried).
- Objects: menu OBJECTS: Line Rectangle Polygon Circle Ellipse Arc Symbol Bezier pOint Dimension Text Quit ?. E.g.
  `All circles have been added to the current group.` / `... removed from ...`. Line opens BUILD LNE: All lines /
  Lines only / Hatch only / Guide only (help 447-449; not tried). Dimension: Linear / Angular (help). Symbol asks
  library name and number, Enter = all (help 88).
- Where: blinks the members. Quit.

#### Move (M)
`define the handle point.`, then `define the new location of the group.` Menu MOVE: Attached Xaxis Yaxis FREE [esc]
(typed coordinates work, F1).
- Attached (shows ATTACHED; only for a group built by Fence): stretches. Tried: fence round one end of a rectangle
  plus a circle: the circle moved, the rectangle's far corner moved with it and the other corner stayed.

#### Copy (C)
Menu COPY: Single "One dir" "Two dir" Circular sKetch Quit ?. **Each first asks `New group name (... for auto
increment): new`** - the copies get that name; Enter keeps `new`; type `...` for numbers (10, 11, ... from
Group > Number). A number or coordinate typed before answering this goes into the name.
- Single: `define the handle point of the group.`, `define the change in direction of the copies.` One copy.
- One dir: `Total number of copies ?` (includes the original), handle, change of direction. 3 gave 2 new copies at
  equal steps, named 10 and 11.
- Two dir: `Total number of copies in X direction ?` `... in Y direction ?`, handle, `define the change in the X
  direction of the copies.`, `... Y direction ...`. 2 x 2 gave 3 new copies.
- Circular: `Incremental rotation:` 90.0000, `Total number of copies:` 4, `Group rotation:` 90.0000 (Enter moves
  on), `define the center point of copy.`, then `define the handle point of the group.` Counterclockwise round the
  centre; each copy turned by the group rotation.

#### Rotate (R)
`define the pivotal point.`, `define the handle point.`, `move the cursor to rotate the group.` (a line joins pivot
and cursor). Menu ROTATE: Abs angle / Rel angle [esc]. Rel angle: `Enter new rotation angle ?`, applied at once
(30 = 30 degrees counterclockwise). Abs angle: not tried.

#### Scale (S)
`define the stationary point.`, `define the handle point.`, `scale the group.` Menu SCALE: Factor Length MOVE SCALE
Both [esc] (MOVE and SCALE/Both in capitals = active: by default positions and sizes both scale).
- Factor: `Enter scaling factor ?` (0.5 halved the group about the stationary point).
- Length: `Enter new length ?` (help: distance from stationary point to handle; not completed).
- Move only / Scale only and Unproprtnl (shown only if all members have the same rotation): help 93.

#### Image (I)
`define the image line.` Menu IMAGE: MOVE XAXIS Yaxis Rotate Copy [esc], as in Modify (G2): the line crosses the
screen, click does it. With COPY: asks `New group name (... for auto increment):` and keeps the original (tried
with Yaxis: mirrored about a vertical line).

#### Explode (E)
`Put exploded objects into the current group (Y/N) ?` Y: the pieces replace the originals in the group.
No message afterwards (help 404: N keeps the originals in the group so Undelete can bring them back).

#### Properties (P)
Menu GRP PROPS: lineStyle Density lineWidth Level Pen Color grp Name Text Z coord Misc Override Global Klear Update
Quit ?. Type a value (`color:  proposed: none`; `group name:  proposed: none`), a `<` marks the item, **U (Update)
applies all proposals to every member** (tried with Color and grp Name; names are stored in lower case when typed
with Shift here - PLATE listed as `plate`: open whether Caps matter). Override (symbols), Global, Klear: help 105-107.

#### Delete (D) / Undelete (U)
`Proceed with Delete ?` Yes/No: `The current group has been deleted.` `Proceed with Undelete ?`:
`The current group has been undeleted.` (help 110: not after Build > New; then use Modify > Undelete.)

#### List (L), Where (W), Number (N)
- List: `Group directory: There is a total of 2 group(s) in the workfile.` `new (3)   plate (1)` = name (objects).
- Where: blinks members, `Press [enter] to quit out of the WHERE option.`
- Number: `Enter start of group numbering:` (used by `...` in Copy/Image).

#### View (V): isometric views
Menu VIEW: RIGHT (default) Left Top Copy Angle Un-iso [esc]; `define the handle point.` then (with Copy) `define the
location of the isometric group.` and menu VIEW: Name / Quit (Name = `New group name` for the copy). Tried Right,
Left, Top with Copy on a square holding a circle: Right has vertical edges and edges at +30 degrees, Left at -30,
Top at +30 and -30; edge lengths stay true. The rectangle becomes 4 lines, the circle an ellipse (radius r ->
r x 1.2247 and r x 0.7071, turned 60 / -60 / 0 degrees). Without Copy the group itself is converted (help).
- Angle: 5 to 85 degrees, default 30 (help 406; not tried).
- Un-iso: build the isometric face into the current group, choose Right/Left/Top (which face), U, click: it goes
  back to the flat shape where the handle is (tried on the right face: square and circle again).

#### Guides, sKetch, Quit, ? help
As in Add and Modify.

### Hatch (DRAFTING > Hatch, H) - tried
Menu HATCH: New Pick Boundary Inquire Hatch Delete Where List Size Calculate sKetch Quit ? help. Shots a7-j1 in
`~/work/versacad/g3/shots/`. Hatching = plain parallel lines inside a computed boundary. Order of work:
**New > Pick > Boundary > Hatch**.

- **New**: `Proceed with New (Y/N)?` (menu PROCEED Yes/No). Forgets the picked objects and boundary. Without it,
  new picks are added to the old ones. On entering HATCH with picks in memory: `Some objects have already been
  picked for the hatch boundary.`
- **Pick**: `Place cursor and press button to find an object. Use options to define boundary.` Menu PICK: All
  Partial Unpick `<` backward `>` forward Next Quit [esc]. Click an object (or use the blinking one; All/Partial
  appear once one is found), then:
  - All (A): the whole object bounds the area (tried: rectangle + circle inside: the circle became a hole).
  - Partial (P): menu PARTIAL [esc]: `Place cursor and press button to define the part of the object bounding the
    hatch area.`, `... define the object's first intersection point.`, `... second intersection point.` Tried on a
    rectangle cut by a line (rectangle Partial, then line Partial). **The part clicked was not reliably the part
    used**: top point then bottom point with the right side clicked gave the right half; bottom then top with the
    LEFT side clicked also gave the right half; top then bottom with the left side clicked gave a boundary of area
    0 (nothing hatched, no error) in two runs and the right half in one. Treat as open; check with Calculate > Area
    or Inquire. Partial pick of crossing single lines: not tried.
  - Unpick, `<`, `>`, Next: help only (remove an object from the pick list; step through objects).
  - Q ends picking. [esc] not tried.
- **Boundary** (B): `Hatch boundary calculated.` (also said for a single open line). With nothing picked:
  `Cannot create hatch boundary, no objects have been picked.` The boundary stays in memory until New (kept after
  hatching, deleting hatch and saving), so you can hatch again without picking.
- **Inquire** (I): blinks the boundary pieces, `Press [enter] to stop blinking and continue.`
- **Hatch** (H): four fields, Enter moves on (a field is cleared by the first key typed; Enter keeps the value):
  `spacing:` (first time = Units increment, 1/4"), `shift:` 0", `angle:` 45.0000, `number:` 1. Line under them:
  `Decimal number expected as input.` Lines are drawn after the fourth Enter. All four are remembered; number goes
  up by 1 after each hatch (deleting a set does not give the number back).
  - spacing: distance between lines measured square to the lines, drawing units. angle: degrees counterclockwise
    from horizontal (help: -360 to 360). shift: moves the whole set sideways by that distance (checked in files:
    1/8" moved every line 1/8"). For double lines hatch the same boundary twice, second time with a shift.
  - Hatch lines are ordinary line objects and take the current Properties (tried: lineStyle 2 gave dashed hatch).
  - Without a boundary: `Cannot hatch, no boundary has been calculated.`
- **List** (L): `Hatch directory: There is a total of 2 hatch line set(s) in the workfile.` then `1 (17)   2 (17)`
  = set number (count of lines). Empty: `There are no hatch line sets in the workfile.`
- **Where** (W): `Show what hatch line set ?` number, Enter: the set blinks, `Press [enter] to stop blinking and
  continue.`
- **Delete** (D): `Delete what hatch line set ?` number, Enter: `Hatch line set deleted.` at once (help: cannot be
  recovered; Enter alone cancels - tried). Unknown number: `Hatch line set does not exist.` The screen may show
  gaps in the outline until sKetch.
- **Size** (S): `Changing hatch file size will clear previously calculated hatch boundaries.` `Enter new size of
  hatch file (3..30720 vectors):` default 1024 (file V2D\V2D.HAT). [esc] leaves it.
- **Calculate** (C): needs Pick + Boundary, not hatching. Menu CALCULATE: Divisions Area Section sKetch Quit ?;
  on entry `Divisions used in calculations: 100`.
  - Divisions: `Enter the number of divisions for the calculation. Larger numbers require more time, but
    approximate the area and cross section properties more closely.` `(divisions must be greater than 1):` 100.
    2000 took about a minute here (`Please wait while calculating area. Press [esc] to abort.` `Area calculations
    remaining: N`). The setting stays.
  - Area: `Approximate results:` `Area: 67.4882 sq in` `Divisions: 100` `Perimeter: 48.9/16"` for a 10x8 rectangle
    with a radius 2 hole (exact 67.4336; 48.566). Perimeter includes the hole.
  - Section: `Enter full pathname of file for Section properties storage.` `([enter] for none) ?` then a full text
    screen (`Press [enter] to continue.`) and, if a name was given, the same text in that file: Divisions, Cross
    section area (sq in), then "about absolute X-Y axis": Moment, Center of gravity, Moment of inertia, Radius of
    gyration, Section modulus, and "about area's center of gravity": Moment of inertia, Radius of gyration, Section
    modulus; each an X, Y pair in scientific notation, no units printed (inch-based here).
- sKetch, Quit, ? help: as elsewhere.

#### Hatch patterns
There is no pattern list and no pattern file for Hatch: every hatch is one set of parallel lines; patterns are built
by hatching the same boundary several times with other spacing / angle / shift / lineStyle. The program ships ready
recipes in `VCAD53\V2D\CUSTOM\HATCH.CMD` (a compiled command file for a **digitizer tablet overlay** area, help
429; iNput > Overlay; needs a tablet, not tried). Ctrl-F9 > Execute does not run it: `Execute what macro ?` looks
for `\vcad53\v2d\custom\NAME.mac` (`Cannot find the following macro:`). Each recipe asks `Enter Hatch Spacing:`
(s below), then hatches. Read from the file (lineStyle 1 solid; 2 dashed; "s,shift,angle"):
1. single: (s, 0, 45).
2. double lines: (s, 0, 45) + (s, s/3, 45).
3. solid and dashed alternate: dashed (s, s/2, 45) + solid (s, 0, 45).
4. cross hatch: (s, 0, 45) + (s, 0, 315).
5. cross, one direction dashed: dashed (s, 0, 315) + solid (s, 0, 45).
6. vertical, 1 dashed + 3 solid per period: dashed (s, 0, 90) + solid (s, s/1.33, 90), (s, s/2, 90), (s, s/4, 90).
7. dashed 45 triples over horizontal: dashed (4s, 0, 45), (4s, 3.5s, 45), (4s, 3s, 45) + solid (s, 0, 0).
8. grid: (s, 0, 90) + (s/2, 0, 0).
9. three directions: (s, 0, 0) + (s, 0, 45) + (s, 0, 315).
The file's other commands repeat menu functions (New, Pick, Boundary, Inquire, Delete, Calculate, Divisions
25/50/75). No pattern names are in the file. `V2D\V2D.PAT` (text) holds lineStyles 2-8 as draw/move lengths:
2 `d0.25 m0.25`, 3 `d0.375 m0.125`, 4 `d0.8125 m0.0625 d0.0625 m0.0625`, 5 `d0.625 m0.125 d0.125 m0.125`,
6 `d0.375 m0.125 d0.125 m0.125 d0.125 m0.125`, 7 `d0.0 m0.5` (dots), 8 `d0.0 m0.25` (dots; template style).

### Inquire (DRAFTING > Inquire, I) - tried
Menu INQUIRE: Objects Drawing Measure dispList Version dRive sKetch Quit ? help. Shots x3-z25 (g3). Lengths and
coordinates are shown in the current Units format (here inches and fractions, `12.3/4"` = 12 3/4"), areas as
decimals with `sq in`, angles as decimal degrees counterclockwise from horizontal.

#### Objects (O)
Shows one object; the menu (and its title) depends on the object's type. Change object with `<` `>` or Find
(F, then click). Bottom line always: `total area: 0.0000 sq in   total perim: 0"`. Menus with area/length also
have: + (add this object to the totals), - (subtract), Zero. A line adds its length to total perim. Tried:
circle + then rectangle - gave -67.4336 sq in and -13.17/32"; Zero reset both.

| menu | items and what they print |
|---|---|
| LINE | Start/end `start: X: Y:  end: X: Y:`; Change `change: X: 7" Y: 7"`; Rotation `rotation: 45.0000`; Length `length: 9.29/32"`; Hatch `hatch set: n/a` (or the set number, `hatch set: 1`); Properties |
| RECTANGLE | Corners `initial: X: Y:  opposite: X: Y:`; Wdth/hght `width: 10" height: 8"`; Rotation; Area/perim `area: 80.0000 sq in  perimeter: 36"` |
| CIRCLE | Center; Start `start: X: 9" Y: 6"`; Diam/rad `diameter: 4" radius: 2"`; Rotation; Area/perim `12.5664 sq in`, `12.9/16"` |
| ARC | Center; Start/end; Diam/rad; Incl ang `included ang: 270.0000`; Rotation; Length `9.27/64"` |
| ELLIPSE | Center; aXes `major: 8" semi-major: 4" minor: 2" semi-minor: 1"`; Rotation; Area/perim `12.5664 sq in`, `18.5/16"` |
| POLYGON | Center; Diam/rad `diameter: 4" radius: 2"`; Sides `sides: 6`; Rotation; Area/perim `10.3923 sq in`, `12"` |
| BEZIER | Start/end; Cntrl pts `first: X: Y:  second: X: Y:`; Rotation; Length `10.3/16"` |
| POINT | Location `location: X: 2" Y: 2"`; Properties |
| TEXT | Text/font `text: HELLO 123  font: 1 (std,std)`; Start; Wdth/hght `width: 1/4" height: 1/4"`; Rotation |
| SYMBOL | Libry/numb `library: demolib  symbol #: 3`; Handle `handle: X: 8" Y: 8"`; Rotation |
| DIMENSION | Start/end; Measure `measure: 5"`; Height `height: 15/16"`; Rotation |

Properties prints e.g. `linestyle: 1  density: 1  linewidth: 1  level: 1 / pen: 1  color: 1  grp name: edge /
z-top: 0"  z-bottom: 0"` (a dimension shows `linestyle: n/a`). (Dimension read on a shipped sample.)

#### Drawing (D)
`Inquire information about what drawing ([enter] for workfile) ?` then a text screen `Drawing information for:
workfile`, `Levels used:` (grid 1-250, 50 a row; a digit marks a used level, else `.`), `Plotter pens used:`
(1-31; shows the pen's last digit, e.g. `12..5.7....`), `Press [enter] to continue.`

#### Measure (M)
Menu MEASURE: Measure / Show all / Quit / ?.
- Measure: `Define the first measure point.`, `Define the second measure point.` Then the values follow the cursor,
  one at a time, chosen by menu (capitals = shown): Change (`change X: / change Y:`, default) Length
  (`Length: 12.3/4"`) Rotation (`38.6817 degrees`) Area (`79.3140 sq in`, the box with the two points as corners)
  First pnt (`first X: / first Y:`) Place Quit. Place holds the second point so the cursor can move away; the
  next click goes back to the MEASURE menu. A rubber line joins the points.
- Show all: prints first X/Y, change X/Y, rotation, area, length of the last measurement together.

#### dispList (L), Version (V), dRive (R)
- dispList: `Display list memory is not being used.` (help 417: expanded memory boards).
- Version: `VersaCAD (tm), Two-dimensional drafting, Version 5.3`
- dRive: `Drawings pathname: \vcad53\v2d\draw\` (editable).
- sKetch, Quit, ? help: as elsewhere.

### G3 open
Partial pick (which side is taken; with single lines), Pick Unpick/Next/</>; Group: Abs angle rotate, Scale
Move/Scale only and Unproprtnl, View Angle, Build > Objects > Lines/Dimension/Symbol submenus, Build > Properties
Z coord/Text/Misc (prompts seen, no selection made), Group Properties Override/Global/Klear; HATCH.CMD with a tablet.
Menus FENCE/REPEAT/LIST/NOOBJECTS in this group's list: FENCE Delete/Break/Copy belongs to Construct > Break > Fence
(G2); no separate FENCE-with-Group menu, LIST or NOOBJECTS menu was met.

## G4. 2D: Dimension, Switches, Units (186 items)

Results of the G4 explore stage. "tried" = seen on screen; "help" = only from V2D.HLP; "open" = not known.
Screenshots named below are in `~/work/versacad/g4/shots/`.

### Dimension: menus and the order of steps (tried)
DRAFTING > Dimension (D): `DIMENSION`: Linear / Angular / Setup / sKetch / Quit / ? help.
Linear and Angular each open `LINEAR` / `ANGULAR`: Single / Baseline / Chain / sKetch / Quit / ? help.
There is **no radius, diameter or leader dimension**; a circle gives `Object selected cannot be used for dimensioning.`
(`Press [enter] to continue.`, shot j4). Leaders are drawn by hand (line with the Arrow property, and text).

Steps of a linear dimension (menu name, prompt):
1. `LIN SINGL` (`LIN BASE`, `LIN CHAIN`): Object / Two pts / Undo / Quit / [esc]. The mode in capitals is the current one;
   it stays for later dimensions. `Place cursor and press button to define the first endpoint of the dimension.`,
   then `... the second endpoint ...`.
   - Two pts: the two points are where you click (snap applies).
   - Object: click near each end of a line, rectangle or polygon side; the point jumps to the object's exact end. A click
     away from any object: `There is not an object near the point selected.` (shots o2-o9).
2. `LIN HGHT`: `... to define the depth of the dimension.` The dimension follows the cursor. Single: Xaxis / Yaxis /
   True angle / Extensions / Markers / Undo / Quit. Chain and Baseline offer **Xaxis / Yaxis only (no True angle)**
   (shot k1); a skew chain therefore measures X (or Y) distances.
   - True angle (the state of a fresh program): dimension line parallel to the two points, true length.
   - Xaxis / Yaxis: horizontal / vertical dimension line, only the X / Y part of the distance. The choice stays.
   - Extensions: each press steps: none, second only, first only, both (shots p1-p4).
   - Markers: steps through the marker styles (below) for this dimension.
3. `DIM TEXT`: `... to place the dimension text.` and `Distance: 10.0000`. The text follows the cursor.
   Items (capitals = on): Xaxis Yaxis True / Rotate / Break / Lock / Center / Outside / Precision / Decimal / Feet /
   Inches / Edit / Undo / Quit. In Feet or Inches display Precision is not listed. For angles there is no Lock, Feet or
   Inches (Xaxis/Yaxis/True are still listed).
   - Rotate: turns the text 90 degrees each press (shot qb).
   - Break: the dimension line is cut around the text (shot qd).
   - Center: the text is kept midway between the extension lines; off, it goes where the cursor is.
   - Lock: the text is kept at a standard height just off the dimension line; off, it goes where the cursor is.
   - Outside: arrowheads drawn outside the extension lines, pointing in, and the line between them left out (shot qe).
   - Precision: `Select number of significant digits:` 0 to 4, Space/Backspace to change, Enter. They are digits after
     the point (12, 12.0, 12.00 ...).
   - Decimal / Feet / Inches: `12.0000` / `1'-0"` / `12"` for 12 inches. Fractions are written `18.5/16"` (18 5/16),
     `1'-6.5/16"`; 10" in Feet display is just `10"`.
   - Edit: `Edit dimension:` lets you retype the text (`REF 12` accepted).
   - Undo: steps back.
   The number lies along the dimension line (turned for true-angle and Y-axis dimensions).
   The text is drawn with the current text size and font (Properties > Text, default 0.25 x 0.25, font 1). The text size
   does not change the arrowhead size.
4. Back at step 1 for the next one. Single: two new points. Chain: only the next second point, measured from the
   previous one. Baseline: the next second point, always measured from the first one.
   - Chain has `Height` (capitals = on, the default): on, the next dimension lines up with the previous one and goes
     straight to text placement; off, you are asked for a new depth (`LIN HGHT`: Extensions / Markers / Undo / Quit).
   - Baseline (linear and angular) asks for a new depth every time; its menu is just Undo / Quit.
   - Shared extension lines are drawn once (a chain link keeps only its new one; in a baseline only the last/longest
     dimension records the common one).
   - The help speaks of a Detach option to start a new series; no such item was in any menu: Quit and start again.
- Undo (seen in a chain) removes the last dimension. Leave with **Q** (three times back to DRAFTING).
  **Escape throws away the dimensions made in the command**, and Escape pressed at the DRAFTING menu right after also
  removes them (tried: a drawing saved after it had no dimension).

Angular (`ANG SINGL`: Object / Three pts):
- Three pts: `define the vertex of the dimension.`, then first endpoint, then second. The angle runs counterclockwise
  from first to second (help and tried).
- Object: click near the end of one line, then of the other; vertex = where they cross (53.1301 for lines to (14,4) and
  (10,12) from (4,4); shots j1-j3).
- `ANG HGHT`: Direction / Extensions / Markers / Undo / Quit. The arc radius follows the cursor but is **never smaller
  than the distance from the vertex to the first endpoint** (a depth point nearer than that gives that radius).
  Direction: the other way round (270 instead of 90 degrees).
- Text: `Distance: 45.0000` (degrees). Chain (`ANG CHAIN`: Height / Undo / Quit) adds each angle from the previous point;
  Baseline measures each from the first side and asks a new radius.

### Dimension > Setup (tried, shots set*)
`SETUP DIM`: Defaults / Lock / Break / Outside / Center / Markers / Units / Precision / sKetch / Quit / ? help.
Each option shows `Linear x:` and `Angular x:` lines (Lock: linear only). **Space/Backspace** changes the highlighted
value, **Enter** moves to the angular line and then leaves; typed letters and digits are ignored.
| item | values | default linear / angular |
|---|---|---|
| Lock | Yes / No | Yes / - |
| Break | Yes / No | No / Yes |
| Outside | Yes / No | No / No |
| Center | Yes / No | Yes / Yes |
| Markers | arrows without extensions; forward slashes without extension; back slashes without extension; forward slashes with extension; back slashes with extension; arrows with extensions; none | arrows without extensions (both) |
| Units | linear: decimal / inch / feet; angular: decimal / degrees/minutes/seconds | decimal / decimal |
| Precision | 0-4 | 4 / 4 |

- Defaults: `Angular and linear dimension features will be set to their default values.` `Proceed with Default ?`
  (Yes/No), then `... have been set to their defaults.`
- The DIM TEXT switches and these are the same settings: Feet chosen while placing text shows as `Linear units: feet`
  here. They last: Filer > New did not reset them.
- "Extensions" in the marker names means the dimension line runs on past the extension lines (help: "slash with or without
  extension"); the arrowheads are only a few screen dots at the starting view.
- Degrees/minutes/seconds text: `49.23'55.20"` (49 degrees 23' 55.20").
- sKetch (K) redraws; ? shows the help. Quit goes up one level.
- The menu files also list a second `DIMENSION` menu with a `What` item (menu 353); not found on screen (open).

### Dimensions in the drawing (tried)
A dimension is saved as two objects: the dimension (lines, arrows, arc) and an ordinary text object with the number.
The number is fixed text: nothing recalculates it (the file holds the typed text). Inquire / Modify on a dimension: open.

### Switches (S)
Menu `SWITCHES`: Fat lines / Marker / Template / Grids / Hatch / Symbols / Outline / Words / Reverse / Upright /
All levels / Levels / sKetch / Quit / ? help. Each switch shows its value on the bottom line; answer Y or N (menu
Yes / No / [enter] / [esc]), Enter. The screen changes at the next redraw (sKetch, K). Switches are **saved in the
drawing** and come back when it is loaded (SWOFF reopened after a restart shows them off); Filer > New keeps them.
| switch | prompt | default | off / on does (tried unless said; shots x1-x3, y1-y3, g4) |
|---|---|---|---|
| Fat lines F | `fat lines:` | Yes | No: every line one dot thick, whatever its width |
| Marker M | `center marker:` | Yes | No: the + of objects made with Marker is hidden |
| Template T | (not captured) | Yes | No: template objects hidden |
| Grids G | `grids:` | Yes | No: grid dots not drawn |
| Hatch H | `hatch sets:` | Yes | No: hatch lines hidden (kept in the drawing) |
| Symbols S | `symbols:` | Yes | No: placed symbols hidden |
| Outline O | `outline:` | No | Yes: symbols drawn as their designated outline only (help). No change seen with DEMOLIB symbol 3 |
| Words W | `words:` | Yes | No: each text is drawn as two parallel lines of its length |
| Reverse R | `reverse sketch:` | No | Yes: sKetch draws the newest objects first (help; effect not visible in a still picture) |
| Upright U | `text upright:` | No | Yes: text at 180 degrees is drawn reading left to right (the text itself is not changed) |
| All levels A | `all levels:` | Yes | No: only levels marked Y in Levels are drawn (level 1 off: only the level 2 line stayed; a placed symbol also stayed) |

(The Template prompt wording was not captured.)

Levels (L): screen `level #: 1`, a ruler 1-50 and one `Y` or `.` per level. Menu `LEVELS`: Yes / No / Up / Down /
Jump / Quit / [bs] / [space] / [enter] / [esc]. Y or N sets the level under the cursor and moves right; U / D move 50
levels (1 -> 52 -> 102 seen); Space / Backspace move without changing; J asks for a level number (250 accepted);
Enter returns. 250 levels.

### Units (U)
Menu `UNITS`: Symbol / Rotation / Increment / Units / Base / Grids / Angle disp / Coor disp / sKetch / Quit / ? help.
All of it is saved in the drawing; Filer > New did **not** reset it (units stayed `yd` after New).
| item | prompt | new value | tried |
|---|---|---|---|
| Symbol S | `symbol scale:` `Decimal number expected as input.` | 1.0000 | scale applied to symbols as they are added (help); set to 2 |
| Rotation R | `rotation:` | 90.0000 (degrees) | the step of the Rotate options; set 45 |
| Increment I | `increment:` | 1/4" | step of Increment snap; set 0.5. Fractions such as 1.1/16" accepted in inch/feet units (help) |
| Units U | `dwg units:` `eq. dwg units:` `eq. abbreviation:` `eq. dwg factor:` | inches | see below |
| Base B | `left:` `bottom:` `right:` `top:` | 0, 30", 0, 22.5/32" | see below |
| Grids G | `X spacing:` `X divisions:` `Y spacing:` `Y divisions:` | none | see below |
| Angle disp A | `angle display type: decimal degrees`, menu `ANG DISP`: Decimal / Min/sec / Bearing / [esc] | decimal | Bearing: polar readout like `[N 71.13'48.12" W   9. 1/2"]`; Min/sec looks like `38.39'35.18"` (help) |
| Coor disp C | `coordinate type: absolute` (Absolute / Relative / Polar) | absolute | what the status line shows; same as F3 |

**Units**: Space / Backspace step through `inches`, `inches as feet`, `inches decimal`, `feet`, `feet as inches`,
`feet decimal`, `miles`, `millimeters`, `meters`, `kilometers`, `user defined` (then wraps); Enter accepts. Status
line shows the short name (`in ft mi mm m km`, or yours) and the coordinate format: `1'- 8. 3/64"` (inches as feet),
`20'- 0.31/64"` (feet), `20.0400` (decimal units). The numbers are not converted: 20.04 stays 20.04 when an empty
drawing goes from inches to feet. User defined: after Enter give the abbreviation (typed over the old one; Ctrl-End
clears the rest), the equivalent unit (Space: inches, feet, miles, millimeters, meters, kilometers) and the factor
(`yd`, feet, 3 tried). **Once the drawing has objects the units cannot be changed**:
`Save this workfile and Merge into another workfile defined in units desired.` `Press [enter] to continue.`
Effect on dimensions: the number is in drawing units in Decimal display. Feet / Inches display is only offered when
the drawing unit is an inch or foot kind (tried: feet drawing gives `10'-0"` / `120"` for 10); in millimetre, metre and
user-unit drawings DIM TEXT has no Feet or Inches and Setup's inch choice gives the plain decimal number.

**Base** (the whole-drawing window, i.e. the drawing's scale on screen): fields `left:`, then `right:`, then
`bottom:` in that order (Enter moves on; top is computed to keep the screen shape), then it redraws. New drawing:
left 0", right 30", bottom 0", top 22.5/32" (24 dots per inch at 800x600). Setting right 60 draws everything half
size (top 44.5/16"). Only allowed at the base window: `You must be at the base window to change the base window
parameters.` (message file). There is no separate "drawing scale" setting: objects are stored at full size; plot
scale belongs to Output (G6).

**Grids**: tried X spacing 5, X divisions 5, Y spacing 4, Y divisions 2: dots every 1" along lines 4" apart, and every
2" along columns 5" apart, from the origin (shot g3). Too fine a grid: `Grids will not be drawn because they are too
close together.` (message file). Enter alone on divisions = 1 (help). Grid snap uses it (F2).

### G4 open
- Arrowhead / slash size: a few screen dots at the starting view; no setting found (text size does not change it).
- Menu 353 (`Defaults ... What`): not seen. Template switch prompt wording; Outline and Reverse effects not visible.
- Inquire / Modify / Group operations on a finished dimension: not tried. Dimensioning a polygon side or rectangle in
  Object mode: help only. Angular Outside: Setup value toggled, no dimension drawn with it.
- Min/sec angle display and Relative coordinate display: not saved in a test drawing.
- Test drawings: `testdata/` `DIM*`, `UN*`, `BASE60`, `UNSET`, `SWSCENE`, `SWOFF`; record layouts in `format.md`.

### Menu lists (from the program's menu files; [x] = tried in this stage)

**DIMENSION (menu 158) — from DRAFTING > Dimension**

- [x] Linear `L` (help 412)
- [x] Angular `A` (help 413)
- [x] Setup `S` (help 414)
- [h] sKetch `K` (help 314)
- [h] Quit `Q` (help 22)
- [h] ? help `?` (help 316)

**LINEAR (menu 434) — from DIMENSION > Linear**

- [x] Single `S` (help 458)
- [x] Baseline `B` (help 459)
- [x] Chain `C` (help 460)
- [h] sKetch `K` (help 314)
- [h] Quit `Q` (help 22)
- [h] ? help `?` (help 316)

**ANGULAR (menu 435) — from DIMENSION > Angular**

- [x] Single `S` (help 458)
- [x] Baseline `B` (help 459)
- [x] Chain `C` (help 460)
- [h] sKetch `K` (help 314)
- [h] Quit `Q` (help 22)
- [h] ? help `?` (help 316)

**SETUP DIM (menu 363) — from DIMENSION > Setup**

- [x] Defaults `D` (help 414)
- [x] Lock `L` (help 414)
- [x] Break `B` (help 414)
- [x] Outside `O` (help 414)
- [x] Center `C` (help 414)
- [x] Markers `M` (help 414)
- [x] Units `U` (help 414)
- [x] Precision `P` (help 414)
- [h] sKetch `K` (help 314)
- [h] Quit `Q` (help 22)
- [h] ? help `?` (help 316)

**DIMENSION (menu 353)**

- [x] Defaults `D`
- [x] Lock `L`
- [x] Break `B`
- [x] Center `C`
- [x] Markers `M`
- [x] Units `U`
- [x] Precision `P`
- [ ] What `W`
- [h] Quit `Q`

**DIM TEXT (menu 32)**

- [x] Xaxis `X`
- [x] Yaxis `Y`
- [x] True `T`
- [x] Rotate `R`
- [x] Break `B`
- [x] Lock `L`
- [x] Center `C`
- [x] Outside `O`
- [x] Precision `P`
- [x] Decimal `D`
- [x] Feet `F`
- [x] Inches `I`
- [x] Edit `E`
- [x] Undo `U`
- [h] Quit `Q`

**DIM TEXT (menu 58)**

- [x] Xaxis `X`
- [x] Yaxis `Y`
- [x] True `T`
- [x] Rotate `R`
- [x] Break `B`
- [x] Lock `L`
- [x] Center `C`
- [x] Outside `O`
- [x] Decimal `D`
- [x] Feet `F`
- [x] Inches `I`
- [x] Edit `E`
- [x] Undo `U`
- [h] Quit `Q`

**DIM TEXT (menu 159)**

- [x] Xaxis `X`
- [x] Yaxis `Y`
- [x] True `T`
- [x] Rotate `R`
- [x] Break `B`
- [x] Center `C`
- [x] Outside `O`
- [x] Decimal `D`
- [x] Precision `P`
- [x] Edit `E`
- [x] Undo `U`
- [h] Quit `Q`

**DIM TEXT (menu 432)**

- [x] Xaxis `X`
- [x] Yaxis `Y`
- [x] True `T`
- [x] Rotate `R`
- [x] Break `B`
- [x] Lock `L`
- [x] Center `C`
- [x] Outside `O`
- [x] Precision `P`
- [x] Decimal `D`
- [x] Edit `E`
- [x] Undo `U`
- [h] Quit `Q`

**LIN HGHT (menu 20)**

- [x] Xaxis `X`
- [x] Yaxis `Y`
- [x] Extensions `E`
- [x] Markers `M`
- [x] Undo `U`
- [h] Quit `Q`

**ANG CHAIN (menu 155)**

- [x] Object `O`
- [x] Three pts `T`
- [x] Height `H`
- [x] Undo `U`
- [h] Quit `Q`

**ANG HGHT (menu 171)**

- [x] Direction `D`
- [x] Extensions `E`
- [x] Markers `M`
- [x] Undo `U`
- [h] Quit `Q`

**LIN CHAIN (menu 172)**

- [x] Object `O`
- [x] Two pts `T`
- [x] Height `H`
- [x] Undo `U`
- [h] Quit `Q`

**LIN SINGL (menu 375)**

- [x] Object `O`
- [x] Two pts `T`
- [x] Undo `U`
- [h] Quit `Q`

**ANG SINGL (menu 401)**

- [x] Object `O`
- [x] Three pts `T`
- [x] Undo `U`
- [h] Quit `Q`

**LIN SINGL (menu 402)**

- [x] Undo `U`
- [h] Quit `Q`

**LIN HGHT (menu 403)**

- [x] Xaxis `X`
- [x] Yaxis `Y`
- [x] True angle `T`
- [x] Extensions `E`
- [x] Markers `M`
- [x] Undo `U`
- [h] Quit `Q`

**LIN BASE (menu 404)**

- [x] Object `O`
- [x] Two pts `T`
- [x] Undo `U`
- [h] Quit `Q`

**ANG BASE (menu 405)**

- [x] Object `O`
- [x] Three pts `T`
- [x] Undo `U`
- [h] Quit `Q`

**LIN BASE (menu 406)**

- [x] Undo `U`
- [h] Quit `Q`

**ANG CHAIN (menu 437)**

- [x] Height `H`
- [x] Undo `U`
- [h] Quit `Q`

**ANG BASE (menu 438)**

- [x] Undo `U`
- [h] Quit `Q`

**ANG SINGL (menu 439)**

- [x] Undo `U`
- [h] Quit `Q`

**LIN HGHT (menu 440)**

- [x] Extensions `E`
- [x] Markers `M`
- [x] Undo `U`
- [h] Quit `Q`

**SWITCHES (menu 11) — from DRAFTING > Switches**

- [x] Fat lines `F` (help 229)
- [x] Marker `M` (help 230)
- [x] Template `T` (help 231)
- [x] Grids `G` (help 232)
- [x] Hatch `H` (help 233)
- [x] Symbols `S` (help 234)
- [x] Outline `O` (help 235)
- [x] Words `W` (help 420)
- [x] Reverse `R` (help 236)
- [x] Upright `U` (help 237)
- [x] All levels `A` (help 238)
- [x] Levels `L` (help 239)
- [h] sKetch `K` (help 314)
- [h] Quit `Q` (help 22)
- [h] ? help `?` (help 316)

**LEVELS (menu 95)**

- [x] Yes `Y`
- [x] No `N`
- [x] Up `U`
- [x] Down `D`
- [x] Jump `J`
- [h] Quit `Q`

**UNITS (menu 40) — from DRAFTING > Units**

- [x] Symbol `S` (help 240)
- [x] Rotation `R` (help 241)
- [x] Increment `I` (help 242)
- [x] Units `U` (help 243)
- [x] Base `B` (help 244)
- [x] Grids `G` (help 245)
- [x] Angle disp `A` (help 421)
- [x] Coor disp `C` (help 422)
- [h] sKetch `K` (help 314)
- [h] Quit `Q` (help 22)
- [h] ? help `?` (help 316)

**ANG DISP (menu 441)**

- [x] Decimal `D`
- [x] Min/sec `M`
- [x] Bearing `B`

## G5. 2D: Filer, Window, Library and symbols, iNput and overlays (123 items)

**FILER (menu 4) — from DRAFTING > Filer**

- [x] Get `G` (help 120)
- [x] Save `S` (help 121)
- [h] Merge `M` (help 122)
- [h] Delete `D` (help 123)
- [x] New `N` (help 124)
- [h] Crunch `C` (help 125)
- [h] List `L` (help 126)
- [h] Ext list `E` (help 127)
- [x] What `W` (help 128)
- [h] dRive `R` (help 130)
- [h] Pause `P` (help 131)
- [h] sKetch `K` (help 314)
- [h] Quit `Q` (help 22)
- [h] ? help `?` (help 316)

**GET (menu 166) — from WINDOW > Get**

- [h] Name `N` (help 440)
- [h] Begin `B` (help 441)
- [h] End `E` (help 442)
- [h] Forward `F` (help 443)
- [h] Reverse `R` (help 444)
- [h] Quit `Q` (help 22)
- [ ] ? Help `?`

**SAVE (menu 167) — from FILER > Save**

- [x] All `A` (help 121)
- [h] Group `G` (help 121)
- [h] dispList `L` (help 121)
- [h] Quit `Q` (help 22)
- [ ] ? Help `?`

**WINDOW (menu 6) — from DRAFTING > Window**

- [h] Base `B` (help 140)
- [h] In `I` (help 141)
- [h] Out `O` (help 142)
- [h] Pan `P` (help 143)
- [h] Full `F` (help 144)
- [h] Get `G` (help 145)
- [h] Save `S` (help 146)
- [h] Delete `D` (help 147)
- [h] List `L` (help 148)
- [h] Redraw `R` (help 149)
- [h] What `W` (help 150)
- [h] sKetch `K` (help 314)
- [h] Quit `Q` (help 22)
- [h] ? help `?` (help 316)

**WINDOW IN (menu 21)**

- [h] Move `M`
- [h] Scale `S`
- [h] Place `P`

**WINDOW (menu 45)**

- [h] Move `M`
- [h] Scale `S`
- [h] Place `P`
- [ ] Unproprtnl `U`

**WIND OUT (menu 96)**

- [h] Move `M`
- [h] Scale `S`
- [h] Place `P`

**WINDOW (menu 412)**

- [ ] Boundary `B`
- [h] Factor `F`

**FACTOR (menu 413)**

- [ ] Boundary `B`
- [h] Window `W`

**BOUNDARY (menu 414)**

- [h] Factor `F`
- [h] Window `W`

**BIRDSEYE (menu 449)**

- [h] Yes `Y`
- [h] No `N`
- [ ] Larger `L`
- [ ] Smaller `S`

**ZOOM OUT (menu 454)**

- [h] Move `M`
- [h] Scale `S`
- [h] Place `P`

**ZOOM IN (menu 455)**

- [h] Move `M`
- [h] Scale `S`
- [h] Place `P`

**LIBRARY (menu 35) — from DRAFTING > Library**

- [h] Make `M` (help 160)
- [h] Active `A` (help 161)
- [h] Delete `D` (help 163)
- [h] Crunch `C` (help 165)
- [h] List `L` (help 166)
- [h] Ext list `E` (help 167)
- [ ] Overlay `O`
- [h] Symbol `S` (help 168)
- [h] dRive `R` (help 175)
- [h] sKetch `K` (help 314)
- [h] Quit `Q` (help 22)
- [h] ? help `?` (help 316)

**SYMBOL (menu 22) — from LIBRARY > Symbol**

- [h] Add `A` (help 169)
- [h] Delete `D` (help 170)
- [h] Handle `H` (help 171)
- [h] Outline `O` (help 172)
- [h] List `L` (help 173)
- [h] dRive `R` (help 174)
- [h] sKetch `K` (help 314)
- [h] Quit `Q` (help 22)
- [h] ? help `?` (help 316)

**INPUT (menu 8) — from DRAFTING > iNput**

- [h] Digitizer `D` (help 250)
- [h] Mouse `M` (help 256)
- [h] Keyboard `K` (help 251)
- [h] Plotter `P` (help 252)
- [h] Overlay `O` (help 423)
- [h] Alt menu `A` (help 424)
- [h] Quit `Q` (help 22)
- [h] ? help `?` (help 316)

**OVERLAY (menu 161) — from INPUT > Overlay**

- [h] Area `A` (help 434)
- [h] Get `G` (help 435)
- [h] Save `S` (help 436)
- [h] Delete `D` (help 437)
- [h] List `L` (help 438)
- [h] Overlay `O` (help 439)
- [h] sKetch `K` (help 314)
- [h] Quit `Q` (help 22)
- [h] ? help `?` (help 316)

**AREA (menu 339) — from OVERLAY > Area**

- [h] Add `A` (help 425)
- [h] Delete `D` (help 430)
- [h] Replace `R` (help 431)
- [h] Tracing `T` (help 432)
- [h] Inquire `I` (help 433)
- [h] Quit `Q` (help 22)
- [h] ? help `?` (help 316)

**ADD (menu 340) — from AREA > Add**

- [h] Drawing `D` (help 426)
- [h] Menu `M` (help 427)
- [h] Library `L` (help 428)
- [h] Command `C` (help 429)
- [h] Quit `Q` (help 22)
- [h] ? help `?` (help 316)

**ALIGNMENT (menu 418)**

- [ ] Portrait `P`
- [ ] Landscape `L`

**REFERENCE (menu 84)**

- [ ] Clear `C`
- [h] Quit `Q`

**ORIGIN (menu 141)**

- [ ] Clear `C`
- [h] Quit `Q`

### G5 results: Window (tried, shots g5/shots w*, p*, k*, r*, s*, d*, q*)
Screen shots named here are in `~/work/versacad/g5/shots/`. Reference drawing used: `testdata/REF1.2D`.

Menu WINDOW (DRAFTING > Window, W): Base In Out Pan Full Get Save Delete List Redraw What sKetch Quit ? help.
The menu stays open after each command (Q back).
- **What** (W): `Current window:` `left: 0"  bottom: 0"` / `right: 30"  top: 22.5/32"` (the base window at
  800x600, 22 5/32"), in drawing units, fractions.
- **In** (I): `Place cursor and press button to define one corner of the window.` (menu WINDOW IN: [esc]), then
  `... define the opposite corner of the window.` with a box following the cursor and menu Move / SCALE (default,
  stretches the box) / Place (box frozen, cursor free) / [esc]. The box need not have the screen's shape; the new
  view contains it all. Corners at (13 3/8, 9 21/32) and the opposite one gave window 13 3/8..21 29/32 x
  9 21/32..15 61/64. Curves are redrawn smooth at the new scale.
- **Out** (O): same two corners and menu (title WIND OUT): the present view is shrunk into the box you draw, so a
  smaller box zooms out further.
- **Pan** (P): `... define a handle point on the current window.`, then `... define the new position of the
  window's handle point.` A screen-sized box follows the cursor; where you leave it becomes the new view. Same scale.
- **Full** (F): `Full window calculated and displayed.` Fits the whole drawing (REF1: 7/16..29 9/16 x 1/4..21 3/4).
  Help 144: may take a minute on a big drawing, [esc] aborts.
- **Base** (B): back to the base window (0..30 x 0..22 5/32 here; set in Units > Base).
- **Save** (S): `Save as what window ?` name -> `view1 has been saved` (lower case). Stored in the workfile (help
  146: saved windows go into the drawing; only the view, not the contents).
- **List** (L): `Window directory:  There is a total of 1 window(s) in the workfile.` `view1`.
- **Get** (G): menu GET: Name / Begin / End / Forward / Reverse / Quit / ? Help.
  Name: `Get what window ?` -> redraws at it. Begin/End/Forward/Reverse walk a history of the views made with
  Window > In (tried after Base, In, In): R = one back, F = forward again, B = first (the base view), E = last.
  Straight after Get Name, R says `There is not a previous window.` and F `There is not a next window.` Help 440-444:
  up to 20 views, kept separately for zooming in and out (the Out history was not tried).
- **Delete** (D): `Delete what window ?` -> `Are you sure you want to delete this window ?` y -> `view1 has been
  deleted`.
- **Redraw** (R): draws every object again (help 149: use after an aborted sKetch). sKetch: see G1.

### G5 results: display list, keypad, Ctrl-F5 (tried)
The "display list" is a stored copy of the picture used for quick pan and zoom. As installed it is off.
Turn it on in ENVIRO (main menu E, or `cd \vcad53`, `enviro`): menu 3 (screen), S, Enter through the adapter and
"use the hardware features" questions, at `What type of display list hardware is to be used by the Drafting
program?` press Space to pick **none / Expanded memory / Virtual memory**, Enter through the rest, X saves.
Drafting then shows `L` as the last status-line letter (`C` = keypad moves the cursor).
- Ctrl-F5 menu LIST: Cursor / dispList / Scroll / In / Out / Home / Full / Redraw / Birdseye / Quit / [esc].
  dispList (L): `Keypad now used for display list pan/zoom.`; Cursor (C) gives the keypad back to the cursor.
  Alt-F5 toggles the same two modes. Choosing C, L or S closes the menu.
- With the keypad in L mode, **keypad arrows pan the view** (4, 8, 7 tried), about 13/32" (10 screen dots) a press at
  the base window. Keypad + - * and 5 did nothing.
- In, Out, Home: `The display list does not support this option.` Birdseye: `The display list does not support a
  birdseye view.` Same with expanded or virtual memory. ENVIRO shows `use hardware pan/zoom: not used` for VGA:
  the zoom keys evidently need a graphics board with hardware pan/zoom (not in an emulator). Without any display
  list these items say `Display list not installed.`
- **Trap: Ctrl-F5 > Full** reports `Full window calculated and displayed.` but jumped to a tiny window (14 35/64..
  15 29/64 x 10 21/32..11 11/32, the neighbourhood of one curve), in both list types. Use Window > Full instead.
- Ctrl-F5 > Scroll: no message, keypad back in C mode, view looked slightly shifted: open.
- **So to zoom, use Window > In / Out / Full / Base / Pan; this works with or without a display list.**
- Inquire > dispList: expanded: `Display list memory stats:  total: 15106048 bytes  used: 0 bytes  free: ...
  status: enabled`; virtual: `total: n/a  used: 49148 bytes  free: n/a  status: enabled`; off: `Display list memory
  is not being used.`
- Filer > Save > dispList: `Save as what display list file ?` -> `The display list has been saved as:
  \vcad53\v2d\draw\dl1.lst` (`.LST`). With the list off: `Display list memory is not being used.`

### G5 results: Filer (tried)
Menu FILER: Get Save Merge Delete New Crunch List Ext list What dRive Pause sKetch Quit ? help. Names are up to 8
characters, no extension typed; the name field is pre-filled with the last name (Ctrl-End clears the tail).
- **Get** (G): `This option will remove all of the information in the workfile.` `Get what drawing into the
  workfile ?` (no yes/no; Enter alone presumably cancels) -> `The following drawing has been loaded into the
  workfile: \vcad53\v2d\draw\ref1.2d`. Missing: `Cannot find the following drawing:`.
- **Save** (S): menu SAVE: All / Group / dispList / Quit / ? Help; stays open afterwards. All: `The drawing workfile
  has been saved as: \vcad53\v2d\draw\ref1.2d`; over an old name `Drawing already exists, replace ?`. Group with
  an empty group: `There are no objects in the group.`
- **Merge** (M): `Merge what drawing into the workfile ?` -> `Put all objects from the drawing 2dhouse into the
  current group (Y/N) ?` -> `The following drawing has been loaded...`. Objects come in at their own coordinates on
  top of what is there (55 + 19 = 74 objects).
- **Delete** (D): `Delete what drawing ?` -> `Are you sure you want to delete this drawing file ?` y -> `The
  following drawing has been deleted: \vcad53\v2d\draw\tmp1.2d`. No undelete (help 123).
- **New** (N): asks for confirmation (y), empties the workfile (help 124: also saved windows and plot specs).
- **Crunch** (C): `Once the workfile is crunched, no recovery is possible for objects, text or symbols previously
  deleted from this workfile.` `Proceed with Crunch ?` y -> `The drawing workfile is crunched.`
- **List** (L): `Files available:  There is a total of 5 files.` and the names.
- **Ext list** (E): full screen: `Drawings pathname:`, columns drawing name, date last modified, time last modified,
  cumulative drawing time, object total, symbol total; `Press [enter] to continue.` The date column was blank for
  every file here (the DOS clock was in 2026; perhaps the reason, open).
- **What** (W): `Object storage used: 55  available: 4003  drawing time: 2 mins` / `Symbol storage used: 0
  available: 1499  save time: 1 min` / `Drawing name: ref1  Pathname: \vcad53\v2d\draw\`.
- **dRive** (R): `Drawings pathname: \vcad53\v2d\draw\` editable, Enter keeps (help 130: for this session only).
- **Pause** (P): `Time accounting is OFF.`; Q resumes (help 131).

### G5 results: Library and symbols (tried; shots g5/shots lib0, a*, b*, c*, sl, sh*, so, ov*, co, do)
A library is a file `\vcad53\v2d\lib\NAME.2DL` with a fixed number of numbered boxes; a symbol is a copy of a saved
drawing put in one box. On entering LIBRARY: `Current library: demolib`. Menu: Make Active Delete Crunch List
Ext list Overlay Symbol dRive sKetch Quit ? help.
**To make your own symbol:** draw it (the first endpoint of the first object is its handle), Filer > Save > All;
Library > Make (once); Library > Active; Library > Symbol > Add; then Add > Symbol in any drawing.
- **Make** (M): `Name of new library ?` -> `Number of different symbols in this library (1..1000) ?` (field
  holds 100) -> `The library mylib has been made.`
- **Active** (A): `The current library is demolib.` `Name of the new library ?` -> `Active library changed to mylib.`
- **Delete** (D): `Name of the library to delete ?` -> `Are you sure you want to delete this library ?` -> `The
  library tmplib has been deleted.`
- **Crunch** (C): `Proceed with Crunch ?` y -> `mylib has been crunched.` (the active library).
- **List** (L): `Libraries available:  There is a total of 3 libraries.` `cabin demolib mylib`.
- **Ext list** (E): columns library name, date (blank), time, symbols free, symbols used, component total.
  Shipped: cabin (0 free, 10 used, 172 components), demolib (45 free, 55 used, 641).
- **Overlay** (O): draws a contents sheet of the active library into the workfile (the sheet meant for a tablet
  overlay; also the easiest way to see what a library holds). Do Filer > New first. `Number of symbols per rows ?`
  (10), `Number of symbols per cols ?`, then `Boxes numbered ?` `Symbols drawn ?` `Title drawn ?` (Yes, Enter).
  Boxes are numbered left to right, bottom row first. **Trap: it changes the Base window** to the sheet, and
  Filer > New keeps it (Filer > Get of a normal drawing, or Units > Base, restores it).
- **Symbol** (S): menu SYMBOL: Add Delete Handle Outline List dRive sKetch Quit ? help.
  - Add (A): `Name of symbol to add to the library ?` (a saved drawing; field holds the last name) -> `Number of
    the new symbol (1..10) ?` -> `Symbol addition successful.` Occupied box: `There is already a symbol occupying
    that position.` `Do you want to replace it ?` The symbol is named after the drawing.
  - List (L): `Symbols found in mylib:` `1. sym1  2. sym2  3. ...` (10 to a page: `Press [enter] to continue, [esc]
    to abort`).
  - Handle (H): `Enter the symbol number (1..10) ?` -> `Snap handle to endpoints (Y/N) ?` -> the symbol is drawn
    enlarged, `define the handle point of the symbol.` -> `The handle point has been redefined.` (library only).
  - Outline (O): number -> `Change the outline for symbol #1.`, parts flash in turn, menu OUTLINE: YES / No /
    < backward / > forward / Quit. Refused with `You cannot redefine the outline of a symbol that is already in the
    workfile.` (Filer > New first). The effect of Switches > Outline on it was not looked at (open).
  - Delete (D): number, then a confirmation (help 170; not tried). dRive (R): symbol drawing path (help 174).
- **dRive** (R): library path (help 175). sKetch, Quit, ? help.
- Shipped **cabin**: 1 door3, 2 door2, 3 window, 4 window, 5 ksink, 6 stove, 7 ref, 8 shower, 9 bsink, 10 wc.
- Shipped **demolib** (names s1, s2 ...; seen on its overlay sheet, `do.png`): 1-10 doors, bath and kitchen
  fittings, stove, a dimension-like bar; 11-20 pipe / instrument circles; 31-40 electronic parts (lamp, sine source,
  transistors, transformer, FET, capacitor, diode); 51-59 pipe fittings and valves; 71-77 bolt and nut views;
  91-99 weld and arrow marks. Other boxes empty.
- Placing (Add > Symbol, see G1): the menu letter for `Symbol num` is **S** (not N). With a symbol on the cursor:
  Rotate, Image, Factor (`X-axis scaling factor ?`, `Y-axis scaling factor ?`) stay in force for the following
  placements. Absolute coordinates (F1 A) place the handle exactly. Testdata: `SYMREF.2D`.

### G5 results: iNput (tried; shots g5/shots i*, k*, n*, o*)
Menu INPUT: Digitizer / Mouse / Keyboard / Plotter / Overlay / Alt menu / Quit / ? help.
- Mouse: `Graphic input device: mouse` (status letter M).
- Keyboard: `Graphic input device: keyboard` (status K). Arrows / keypad digits move the cursor 2 screen dots a
  press (also with Shift); Home, PgUp, End, PgDn move diagonally (Home up-left, PgUp up-right, End down-left seen);
  **keypad `*` accepts the point** (the "button"). Enter, Space, Ins, keypad 5 do not. A mouse click is ignored.
- Digitizer (not installed): `Cannot select this as your graphics input device.` `Verify that the Input field in
  Enviro displays your type of input device.`
- Plotter (digitising with the plotter's sight, help 252): here `The plotter cannot be used as the graphics input
  device. There was an error while trying to open the plotter port: com2:.`
- Alt menu: `Load what menu file ?` (Enter alone cancels). No custom menu tried (help 424; needs a crunched .MNU).
- Overlay (tablet overlays): menu OVERLAY: Area Get Save Delete List Overlay. List: `Overlays available: There is a
  total of 1 overlay files.` `tab2d`. Get: `Overlays can be used only when the input device is a graphics tablet.`
  Area: menu AREA: Add Delete Replace Tracing Inquire (help 425-433; need a tablet).

### G5 results: help and sKetch
`?` in a menu: `Select the option you want to learn about from the menu.` `Press [esc] to abort.`; press the
option's letter for a full-screen `HELP INFORMATION:` page, `Press [enter] to continue, [esc] to abort.` sKetch (K)
redraws.

## G6. 2D: Output (plot, print, specs, colours), macros and CPL (80 items)

**OUTPUT (menu 7) — from DRAFTING > Output**

- [h] Plotter `P` (help 260)
- [h] pRinter `R` (help 261)
- [x] Create spl `C` (help 271)
- [h] Display `D` (help 450)
- [h] Specs `S` (help 262)
- [h] Units `U` (help 462)
- [h] List spl `L` (help 461)
- [h] sKetch `K` (help 314)
- [h] Quit `Q` (help 22)
- [h] ? help `?` (help 316)

**SPECS (menu 24) — from OUTPUT > Specs**

- [h] Window `W` (help 263)
- [h] Boundary `B` (help 264)
- [h] Factor `F` (help 265)
- [h] Maximum `M` (help 266)
- [h] Get `G` (help 267)
- [h] Save `S` (help 268)
- [h] Delete `D` (help 269)
- [h] List `L` (help 270)
- [h] Quit `Q` (help 22)
- [h] ? help `?` (help 316)

**UNITS (menu 39) — from OUTPUT > Units**

- [h] Units `U` (help 463)
- [h] Factor `F` (help 464)
- [h] Text `T` (help 465)
- [h] Dimension `D` (help 466)
- [h] lineStyle `S` (help 467)
- [h] lineWidth `W` (help 468)
- [h] Arrow `A` (help 469)
- [h] Marker `M` (help 470)
- [h] sKetch `K` (help 314)
- [h] Quit `Q` (help 22)
- [h] ? help `?` (help 316)

**DISPLAY (menu 376) — from OUTPUT > Display**

- [h] Get `G` (help 451)
- [h] Save `S` (help 452)
- [h] Color `C` (help 453)
- [h] Original `O` (help 454)
- [h] Default `D` (help 455)
- [h] List `L` (help 456)
- [h] dRive `R` (help 457)
- [h] sKetch `K` (help 314)
- [h] Quit `Q` (help 22)
- [h] ? help `?` (help 316)

**COLOR (menu 377)**

- [ ] Index `I`
- [ ] Red `R`
- [ ] Green `G`
- [ ] Blue `B`
- [ ] + (add) `+`
- [ ] - (sub) `-`
- [ ] Step `S`
- [h] Manual `M`
- [ ] Patch `P`
- [h] Original `O`
- [ ] Default `D`
- [h] Find `F`
- [h] Quit `Q`

**MACRO (menu 145)**

- [ ] Save `S`
- [h] Delete `D`
- [ ] List `L`
- [ ] dRive `R`
- [ ] Execute `E`
- [h] Quit `Q`

**TEXT (menu 459)**

- [ ] World `W`
- [ ] Device `D`

**LINESTYLE (menu 461)**

- [ ] World `W`
- [ ] Device `D`

**LINEWIDTH (menu 462)**

- [ ] World `W`
- [ ] Device `D`

**MARKER (menu 464)**

- [ ] World `W`
- [ ] Device `D`

**ARROW (menu 466)**

- [ ] World `W`
- [ ] Device `D`

**ARROW (menu 467)**

- [ ] Open `O`
- [ ] Closed `C`

**Macros and CPL**

- [h] Ctrl-F7 CPL (CAD Programming Language) input window
- [h] F9 record macro
- [h] Ctrl-F9 macro menu (save, delete, list, execute)
- [h] F10+key run keyboard macro
- [h] Ctrl-F10 run current macro
- [ ] Supplied .CMD files: DEMO2D, EMS, HATCH (V2D\CUSTOM)
- [ ] Tablet/alternate menu file TAB2D.TAB, colour table V2D.LUT
- [ ] sKetch `K` (in every menu)

### G6 results: Output (tried; shots g5/shots O*, U*, F1, S*, B*, W*, X*, M*, G*, P*, C*, R0, D*, L*)
Menu OUTPUT: Plotter / pRinter / Create spl / Display / Specs / Units / List spl / sKetch / Quit / ? help.
- **Plotter** (P): plots straight to the plotter on the ENVIRO port. With no plotter: `The drawing cannot be sent
  to the plotter. There was an error while trying to open the plotter port: com2:.` `Press [enter] to continue.`
- **pRinter** (R): screen dump to a graphics printer; with `print screen device: not used` it says `Printer is not
  available.` (help 261; also Ctrl-F8).
- **Create spl** (C): `Create what spool file ?` -> `Size of paper:` A (Space/Backspace step, Enter accepts, Esc
  aborts) -> `Pen velocity (inches per second):` 15 -> `Use which plot specs ([enter] for default) ?` name ->
  writes `\vcad53\spool\NAME.SPL` (HPGL for the plotter chosen in ENVIRO) with no further message. Default spec =
  the current screen window filled to the paper (help 260).
- **List spl** (L): `Spools created:   There is a total of 1 files.` `ref1`.
- **Specs** (S): shows `Plot boundary in inches: left: 0"  bottom: 0"  right: 30"  top: 22.5/32"` and `scale =
  inches on paper / inches on screen  factor: 1.0000`. Menu SPECS: Window Boundary Factor Maximum Get Save Delete
  List Quit ? help.
  - Factor (F): `Factor:  inches on paper: 1"  inches on screen: 1"` (type, Enter each) -> `Recalculate the Boundary
    or the Window ?` B/W. 0.25 and 1 with B: right 7 1/2, top 5 17/32, factor 0.2500.
  - Boundary (B): the left and bottom values are typed (1, 1: the window moved to left 1, right 8 1/2, bottom 1, top
    6 17/32; size and factor unchanged, no question asked). Help 264 says it may ask to recalculate factor or window.
  - Window (W): `define the screen window.` menu Move / Scale / PLACE (default) / Unproprtnl. Scale: the box keeps one
    corner (the lower right here) and follows the cursor; click, then `Recalculate the Boundary or the Factor ?`.
    With B: right 4 3/4, top 3 49/64 at factor 0.25.
  - Maximum (M): reads the paper limits from the plotter; here `The maximum limits cannot be read from the plotter.
    There was an error while trying to open the plotter port: com2:.`
  - Save (S): `Save as what plot specs ?` (up to 7 characters, help 268). Get (G): `Get what plot specs ?`.
    List (L): `Specs directory:  There is a total of 1 plot specs.` `quarter`. Delete (D): `Delete what plot
    specs ?` -> `Are you sure you want to delete this plot spec ?`. Specs live in the workfile and drawing file.
- **Units** (U): menu UNITS: Units Factor Text Dimension lineStyle lineWidth Arrow Marker. These say whether sizes
  are meant on paper ("device") or in the drawing ("world"). Defaults seen:
  Units `output device units: inches` (Space: millimeters); Factor `Use which plot specs ([enter] for none) ?` then
  `inches on paper: 1"  inches on screen: 1"`; Text `scale type: world`; Dimension `scale type: device  slash
  length: 1/8"  object offset: 1/16"  outside length: 1/4"  outside chord: 5/32"`; lineStyle `device  pattern
  length: 1"`; lineWidth `device  increment: 1/64"  shift: 0.6250`; Arrow `device  length: 5/32"  arrow type: open
  incl angle: 16.0000`; Marker `device  size: 1/8"`. (Help 462-470.)
- **Display** (D): screen colours per colour number. Menu DISPLAY: Get Save Color Original Default List dRive.
  - Color (C): menu COLOR: Index Red Green Blue + - Step Manual Patch Original Default Find Quit; shows `Red: 255
    Green: 255 Blue: 255  Index: 1  Step: 20`. Index (I): colour number. Red/Green/Blue pick the primary that
    + and - change by Step. Manual (M): type the three values (Enter keeps). Patch (P): a filled sample block.
    Index 2 (red) set to 255,255,0 turned the circle and hexagon yellow at once. Find: not tried.
  - Save (S): `Save as what color LookUp Table ?` -> `The color LookUp Table has been saved as:
    \vcad53\v2d\custom\yellow.lut`. Get (G): `Get what color LookUp Table ?` -> `... has been loaded:`. List (L):
    `LookUp Tables: There is a total of 2 LookUp Tables.` `v2d yellow`. Default (D): `Color LookUp Table (LUT) has
    been set to its default values.` Original (O): `... original values.` (dRive: help 457.)
- Create spl for a LaserWriter (tried): ENVIRO > [2] menu > `O` > Drafting device: Space/Backspace step through the
  devices (from HP 7475 backwards: Western Graphtec MP2000 ... ; names beginning A: AST TurboLaser, AT&T 435, Apple
  LaserWriter; letter `a` steps among them), Enter through port `com2:`, hardware features Yes, limits 8.0000 x
  10.5000 inches, Plot Utility device `Same as above`, spool path; then Enter/`x` to leave. Create spl then asks
  `Enter the number of copies desired (default = 1):` -> `Create what spool file ?` -> `Size of paper:` (AP) -> menu
  ALIGNMENT Portrait / Landscape (`Select the drawing alignment.`) -> `Use which plot specs ...` -> a PostScript
  .SPL (Ghostscript renders it). No pen velocity question.

### G6 results: exporting the 2D drawing (tried; results in testdata `REF1*`)
Translators are DOS programs in `\VCAD53\UTILS` (on the path), run in the drawing folder, not from a menu:
`dlink /d A.2D A.DXF` / `dlink /v A.DXF B.2D`; `ilink /i A.2D A.IGS` / `ilink /d A.IGS B.2D` (run after `loadfix -64`;
not tried without); `vlink A.2D A.TWG /t` / `vlink A.TWG B.2D /d`. All read
back. TWGES kept object types, hatch set and units; IGES turned rectangles into lines and lost hatch set numbers,
decimal inches; DXF brought rectangles and ellipses in as scaled unit symbols (yellow), dimension and hatch as lines,
and changed the base window to the drawing's extents.

### G6 results: macros and CPL (tried unless said)
- **Record**: F9 starts (status line shows `def`), do the commands, F9 stops.
- **Ctrl-F9**: menu MACRO: Save / Delete / List / dRive / Execute / Quit. Save: `Save as what macro ?` ->
  `\vcad53\v2d\custom\mac1.mac`, plain-text CPL (testdata MAC1.MAC). List: `Macro files:  There is a total of 1
  files.` `mac1`. Execute: `Execute what macro ?` replayed it (a circle). Delete: `Delete what macro ?` ->
  `Are you sure you want to delete this macro file ?` -> `The following macro has been deleted: ...a.mac`.
  dRive: not tried.
- **Ctrl-F10**: runs the current (last recorded or run) macro: worked after Filer New.
- F10 then a letter (for a macro named by one letter, A.MAC): did nothing here. Open.
- **Ctrl-F7**: CPL prompt `? ` (menu CPL [enter]/[esc]); Escape leaves. A statement ends with `;`: `2+3*4;` prints
  `14.0000`; without it `Bad statement terminator`. `cmd("AL");` types the keys A, L into the program.
- Functions seen in macros, the shipped command files and the program binary (not each tried): cmd, menu, pmenu,
  menublnk, menutext, menusymb, fkey, nkey, wait(n,'c'), clr, gotorc, getrc, print, input, int, getprops, setprops,
  setsymb, if/then, while, sin, asin, atan, atan2, sqrt.
- Shipped in `V2D\CUSTOM`: DEMO2D.CMD, HATCH.CMD (command areas for a tablet overlay: numbered blocks `{1}...{E}`
  holding CPL), EMS.CMD, TAB2D.TAB, V2D.LUT. .CMD files are compressed; `loadfix -64` then
  `crunch demo2d.cmd /u /c > demo2d.txt` gave readable source (worked on demo2d and hatch). Using them needs a
  digitizer tablet (not tried).

## 3D results (G7 and G9 stage)

### How 3D works (read first; all tried on screen, G7/G9 stage)

- Start: main menu `M`. Menu top left, one viewport, prompts under it, status line at the bottom:
  `M I . T B .   in [ X", Y", Z"]`. 1 input mode (`M` device/mouse, `A` absolute, `R` relative), 2 snap
  (`.` none, `I` increment, `O` object), `T` tracking (F4), `B` blink (Ctrl-F4), and a `D` seven places along after F9.
- **Coordinates**: inches by default. Z is up: a cylinder or cone stands along +Z from its base, and `Add > Box`
  from (0,0,0) to (4,3,2) is 4 along X, 3 along Y, 2 high. The starting view looks from (50,-50,50) at (0,0,0).
- **The highlighted coordinate fields are locked.** At the start Z is highlighted: the mouse moves the point
  in X and Y only. The keys Home/End toggle the X lock, Up/Down the Y lock, PgUp/PgDn the Z lock (message file:
  "home +X, end -X, up +Y, down -Y, pgup +Z, pgdn -Z" / "Home locks the axis while arrow keys are used";
  we saw only the locks toggle, the point did not step). The 3D cursor is three lines through the point,
  parallel to the axes.
- **Typing points** (the reliable way): F1 opens INP MODE: `Device Absolute Relative Quit`. In Absolute mode
  every point prompt shows `Absolute X: / Absolute Y: / Absolute Z:`, each ended with Enter. Letters go into
  the field, so go back with F1, `D` before using menu letters. (Relative mode: not tried.)
- Some prompts want a **screen** pick instead of a 3D point (Find, camera In/Out/Pan, viewport Add/Remove):
  a full-width crosshair appears and typed coordinates do nothing.
- Escape goes back one level; `Q` is Quit. The UPDATE (F6) and WINDOW (F7) menus close only with `Q`.
- The workfile (with the views) survives leaving and restarting, as in 2D.

### 3D function keys (tried)

| key | effect |
|---|---|
| F1 | INP MODE: Device Absolute Relative Quit. Does nothing while the CAMERA menu is up: set the mode first |
| F2 | SNAP: None Increment Grid Object Quit (Increment at start) |
| F3 | REF/ORG: Origin Reference Trace Quit |
| F4 / Ctrl-F4 | tracking `T` / blink `B` off and on |
| F6 | UPDATE: Level Color grp Name Increment Grid Rotation Sides Density Quit (settings for new objects) |
| F7 | WINDOW menu (views; below) |
| F8 | shows `EYEPOINT [..]` and `CENTER [..]` of the current view under the viewport |
| F9 | toggles a `D` in the status line (seen twice). Meaning open; Switches > Hide lines did not show a `D` |
| F5, F10 | nothing visible |
| Ctrl-F2 | snap went to `O` (object) |
| Ctrl-F3 | SCREEN: Text Command System Quit (as in 2D; choices not run in 3D) |
| Ctrl-F5 | LIST: Cursor dispList Inquire Home Zoom inc Quit; message `Keypad now used for display list pan.` (choices not tried) |

### G9 results: views (F7 = WINDOW, tried)

`WINDOW: Camera Isometric Perspect Get Save List Delete Wireframe Quit`. The current projection is shown in
capitals (PERSPECT at the start, although the start view looks nearly isometric).

- **Isometric** (`I`): parallel projection from the same direction. **Perspect** (`P`): perspective.
- **Save** `S`: `Save as what window:` then `Window saved as iso1.` **Get** `G`: `Get which window:` restores
  it (projection included). **List** `L`: `Window directory:  There is a total of 1 window(s) in the
  workfile.` **Delete** `D`: `Delete which window:`, `Continue with the removal of window iso1 (Y/N)?`,
  `Window iso1 deleted.` Saved windows live in the workfile/scene.
- **Wireframe** `W`: redraw.

`CAMERA` (`C`): `Angle Center Eye Distance Full In Out Pan oRbit Quit`

| item | what happened |
|---|---|
| Angle `A` | `Camera angle:` default 60.0000 (degrees); 30 magnified. In Isometric: `There is no camera angle available for isometric views.` |
| Center `C` | `Place cursor and press button to enter a new Center of Interest.` (typed (0,0,0) in Absolute mode) |
| Eye `E` | `... enter a new Eyepoint.`, menu `CAM EYE: X Y Z [enter] [esc]`. Absolute mode: type the three numbers, e.g. 30,-40,40. **`X`, `Y` or `Z` puts the eye on that positive axis, at the same distance, looking at the centre** (X = end view, Y = side view from +Y, Z = plan view, with +X to the LEFT and +Y DOWN). It also leaves that axis locked: unlock with Home/Up/PgUp |
| Distance `D` | `Camera distance:` default shown in units (86 39/64" from (50,-50,50)); typing 40 brought the eye closer. No effect in Isometric (message file) |
| Full `F` | fits all objects in the viewport |
| In `I` / Out `O` | menu `ISO IN` / `ISO OUT` (same names in perspective). `define a handle point on the current window.` (screen crosshair, click), then `define the new position of the window's handle point.`: a rubber-band rectangle; click. In: the rectangle fills the view. Out: the reverse (not checked closely; a tiny rectangle leaves an empty view: use Full) |
| Pan `P` | `ISO PAN`: click a handle point, click where it should go; the picture shifts |
| oRbit `R` | `Enter the direction to orbit the camera:` type a point: the eye moves round the centre, at the same distance, to lie in the direction of that point. (10,0,0) turned the view to look along the X axis |

### G9 results: Viewport (tried)

`VIEWPORT: Add Remove Get Save Delete List Quit`

- **Add** `A`: `ADD VIEW: Horizontal VERITCAL` (sic; the current choice in capitals, Vertical at first),
  `Place cursor and press button to create a new viewport.` A line follows the cursor; click splits the viewport
  there. Both parts show the same view until changed.
- **The current viewport is the one the cursor was last moved into**: F7 > Camera then changes that one only
  (we set the right-hand one to plan view).
- **Remove** `R`: `... select the viewport to remove.`; the viewport under the cursor gets a dashed border;
  move the mouse, click: a neighbour grows over it. A click without first moving did nothing, and sometimes a
  click on the newer viewport did nothing while its neighbour could be removed (message file:
  "This viewport can not currently be removed").
- **Save** `S`: `Save as what screen group:` (a screen group = the whole layout with its views). **List** `L`:
  `There is a total of 1 screen group(s) in the workfile.` **Get** `G`: `Screen group three was loaded.`
  **Delete** `D`: `Continue with the removal of screen group three (Y/N)?`

### G9 results: redraw, Display and shading (tried)

- MODELING > **Wireframe** `W`: all edges. **Backface** `B`: redraws without faces turned away from the eye
  (`Please wait while the back faces are removed...  Press [esc] to abort.`). No overlap test between objects.
- MODELING > **Display**: `Illuminat Shade Hidden Display List dRive Quit`
  - **Hidden** `H`: `Save as what name:`; computes hidden-line removal, draws it, writes `\VCAD53\V3D\SHADE\name.SHD`:
    `The shaded file was stored as solhid.`
  - **Shade** `S`: the same, drawn as filled, dithered shading (same file kind; 10,336 bytes both for our 4 solids).
  - **Display** `D`: submenu `Hidden / Shade`, `Display which file:`: redraws a stored .SHD either as lines or
    shaded, whichever way it was made.
  - **List** `L`: names of the .SHD files.
  - **Illuminat** `I`: `Ambient Source Quit`. `Ambient:` default 100.0000. `Source`: `light source x: y: z:`
    (defaults 50", -50", 50"), then `Intensity of the light (0 - 100) :` default 0.0000. We set ambient 30 and
    intensity 80 before shading.
  - dRive: not tried.

### G9 results: Export to a 2D drawing (tried)

MODELING > **Export**: `Wireframe Backface Hidden Orthograph Delete List Ext list dRive Quit`. Each asks
`Export as what drawing:` and writes `\VCAD53\V2D\DRAW\name.2D`, which the 2D module opens.

- Wireframe / Backface / Hidden: the current view as lines (all edges / back faces removed / hidden lines
  removed). With several viewports it asks to pick one (message file; not tried).
- Orthograph `O`: `X Y Z`: the view along that axis (we exported X and Z).
- List, Ext list, Delete, dRive: not tried (same as the Filer ones by their menus).

Also: screen picks (Find, crosshair prompts) use the same pointer mapping as 2D (`vk.py goto X Y` works). A stored
.SHD redisplays after a restart (Display > Display > Hidden or Shade).

### G7 results: Add (the four solids; tried)

MODELING > **Add**: `Box Cylinder cOne Sphere Wireframe Quit`.

- **Box**: `Enter the first corner of the box.` then `Enter the opposite corner of the box.` Two opposite corners.
- **Cylinder**: `Whole Half qUarter Quit` > `WHOLE CYL` / `1/2 CYL`: `Create Baseline Radius Quit`. Baseline and
  Radius are toggles, shown in capitals when on. **Create** asks `Cylinder length :` and `radius :` (with Radius on,
  `radius1 :` and `radius2 :`: base end and far end, so 1.5 and 0.5 gives a truncated cone). Enter after each; the
  last values are offered again.
- **cOne**: `Whole Half qUarter Quit` > `Create Baseline Quit`; `Cone length :`, `radius :`.
- **Sphere**: `Whole Half qUarter Eighth Quit` > `Create Quit`; `Sphere radius :`.
- After the sizes, menu `CREATE: X rotation / Y rotation / Z rotation / [esc]` (each press turns the new solid by the
  F6 Rotation increment, 90 degrees at first) and `Place cursor and press button to place the object.`; the solid
  follows the cursor.
- **The placement point**: sphere = centre. Cylinder with Baseline off = centre of the base; with Baseline on = a
  point on the rim of the base (typed (6,1.5,0), radius 1: the axis landed at (7,1.5)). Cylinders and cones stand
  along +Z.
- Spheres are drawn open at both poles. Curved solids are flat faces: F6 **Sides** (default 40) sets how many, for
  solids made after the change (8 sides: an octagonal prism). New objects are named `box`, `cyl`, `cone`, `sphere`,
  group `new`, colour 1.
- After placing you are back in the solid's own menu; `Q` twice returns to MODELING.

### G7 results: F6 UPDATE settings (prompts and defaults seen; changing tried for Sides only)

`level:1` / `color:1` / `group name:new` / `increment: 1/4"` / `grid x: 1" y: 1" z: 1"` /
`Incremental rotation: 90.000000` / `sides: 40` / `density: 1.0000`.

### G7 results: Modify (tried)

`MODIFY: Move Copy Rotate Scale Image Delete Undelete Properties Find < backward > forward Wireframe Quit`. It works
on the **current object**, the blinking one. **Find** `F`: screen crosshair, `Place cursor and press button to find
an object.` (`<` and `>` step through objects per the menu: not tried.)

- **Move**: `Place cursor and press button to move the object.` The typed point is the object's new position.
- **Rotate**: `define the pivotal point.` > `define the handle point.` > `Rotate around which axis X, Y, or Z?` >
  `Place cursor and press button to rotate the object around the Y-axis.` Pivot (6,1.5,0), handle (8,1.5,0), to
  (6,1.5,2) about Y = 90 degrees. In Absolute mode the axis letter goes into the coordinate field: F1, D first.
- **Scale**: `define the stationary point.` > `define the handle point.` > `scale the object.` It scales **only along
  the direction from the stationary point to the handle**: (0,0,0), (4,0,0), (8,0,0) doubles X and leaves Y, Z.
- **Copy**: `COPY: FREE Xaxis Yaxis Zaxis Original Place Repeat Erase Quit`, `Place cursor and press button to make a
  copy of the object.` After a copy: `Original Repeat Erase Quit`. **Repeat** > `One dir / Two dir / tHree dir /
  Circular`; One dir: `Total number of copies ?` (**counts the original**: 3 made two new ones), `define the change
  in direction of the copies.`: the typed point is where the first copy goes, and the step is measured from the
  original (original y 1.5, typed y -7: copies at -7 and -15.5).
- **Image** (mirror): `IMAGE: XY PLANE / Yz plane / xZ plane / Copy` (capitals = chosen; Copy is a toggle), `Place
  cursor and press button to define the position of the image plane.` YZ with Copy at (0,0,0) made a mirrored copy.
- **Delete**: at once, `An object has been deleted.` **Undelete**: `UNDELETE: Yes No Quit` for each deleted object.
- **Properties**: `PROPS: Color Level grp Name Obj name Density Klear Update < > Quit`. Each prompt shows
  `color: current: 1 proposed: none` (`Integer number expected as input.`; 2 = red), `object name: current: box
  proposed: none` (`Character string expected as input.`), `density: current: 1.0000` (`Real number expected`).
  A proposal (marked `<`) does nothing until **Update**, which applies it to the current object and moves to the
  next one; the proposals stay, so a second Update changes the next object too. Klear: not tried.

### G7 results: Group (partly tried)

`GROUP: Build Move Copy Rotate Scale Image Properties Delete Undelete Active eXhibit Wireframe Quit`; entering it
says `Group1 is active.`

- **Build**: `New Add Remove Inverse Subset Choose Properties Fence Box eXhibit Quit`. **Box**: two 3D corners
  (typed), `All boxed objects have been added to the current group.` (objects outside the box were left out).
  **eXhibit**: `Press [enter] to quit out of the EXHIBIT option. All options will add objects to the current group.
  All objects will be considered.`
- **Copy**: `GRP COPY: Single / One dir / Two dir / tHree dir / Circular / Wireframe / Quit`. **Circular** (tried):
  `New group name : new`, then `Orbital Rotation: X-Axis` and `Object's Rotation: Y-Axis` (Space steps the axis,
  Enter), then `Orbital Z rotation: 90.0000`, `Total number of copies: 4`, `Object's Z rotation: 90.0000`,
  `Objects's X rotation: 0.0000` (sic), then `define the pivotal point.`, `define the handle point.`, `define the
  offset point relative to the handle point.` Total 4 counts the original: three new copies at 90 degrees.
- **Rotate**: `GRP ROTATE: X-axis Y-axis Z-axis`, `define the pivotal point.` (not completed).
- **Delete**: `Proceed with Delete ?` Yes/No (answered no). **Active**: `Change from group1 to group number:`.
- Move, Scale, Image, Properties, Undelete: open.

### G7 results: Filer (tried unless said)

`FILER: Get Save Merge Delete New List Ext list What dRive Quit`. Scenes are `\VCAD53\V3D\SCENE\name.3D`.

- **Save**: `Save as what scene ?` > `Workfile saved as solids.` **Get**: `The following scene has been loaded into
  the workfile: box3d` (no warning about unsaved work). **Merge**: `Merge what scene into the workfile ?`, adds it
  to what is there (same "loaded" message).
- **New**: `Starting a new workfile deletes all of the information in your workfile. Proceed with New ?` >
  `Scene workfiles have been initialized.` (views reset too).
- **Delete**: `Delete which scene file:` > `Proceed with Delete of file cyl40. (Y/N) ?` > `File cyl40 was removed.`
- **What**: `Total of objects in the workfile: 4 / Scene pathname: \vcad53\v3d\scene\`. **List**: `Scene files
  available: bracket solids`. **Ext list**: table `Scene name / date last modified / time last modified / object
  total` (the date column was blank), `There are a total of 2 scene files. Press [enter] to continue.`
- dRive: open.

### G7 results: Inquire (Object tried)

`INQUIRE: Object Group Increment Zero Quit`. **Object**: `INQ OBJECT: Area Volume Mass mOment Gravity Zero + (add)
- (sub) Find < > Quit`, on the current object. For our 4 x 3 x 2 box:
`Surfaces Area: 49.0000 sq in`, `Volume : 18.0000 cu in`, `Mass : 18.0000`, `Center of Gravity : (2.11/64",1.1/2",1")`,
`Moment: (39.0000,27.0000,18.0000)`, each with a `Total ...` line.

- **Trap: those are wrong** (true area 52, volume 24, centre (2,1.5,1)). **Increment** `increment for Simpsons
  rule: 1"` is the integration step; at its default of 1" the answers are coarse. At 0.1: area 52.0000, volume
  23.3800. Typing .01 was stored as 1/64", after which Volume never appeared in that session (open).
- **+** adds the current object's values to the totals (volume total 23.38, then 46.76). Zero, - and Group: open.

### G7 results: Switches, Units, iNput, Transfer, eXit

- **Switches**: `All levels Levels Keyboard Wireframe Hide lines Quit`. All levels: `all levels: Yes`. Levels:
  `level #: 1` over a row with a Y/N for each level (`Yes No Up Down Jump Quit`). **Keyboard** toggles: `Standard
  keyboard keys: home +X, end -X, up arrow +Y, down arrow -Y, pgup +Z, pgdn -Z` / `Nonstandard keyboard keys: Home
  locks the axis while arrow keys are used for movement.` **Hide lines** toggles `Hidden lines will be dotted.` /
  `Hidden lines will not be shown.` (not shown at first).
- **Units**: `Units Wireframe Quit`. With objects loaded it first says `Save the scene file and Merge it into a new
  scene file defined in units desired. Press [enter] to continue.`, then `dwg units: inches / eq. abbreviation: n/a /
  eq. dwg units: n/a / eq. dwg factor: n/a`, `[space] or [bs] views options, [enter] accepts` (inches, inches as
  feet, inches decimal, ...). Left unchanged with Escape.
- **iNput**: `Device Keyboard Overlay Alt menu Quit` (items open).
- **Transfer** (from the Create editor's workfile; G8): `Merge Objects Wireframe Quit`; with nothing there, Objects
  says `No objects in CREATE work file`.
- **eXit**: `The workfile will be removed unless you press "K" to Keep it intact. If the workfile contains a scene,
  you should save it before you exit. Exit Modeling ?` > `Yes No Keep`.

## G8 results: the object editor (MODELING > Create)

"Tried" = done on screen. "Message file" = wording from the program's own text (`U3DMES.TXT`, not kept here) / `U3DMNU.TXT` only. The editor has its
own workfile (points, surfaces, objects), separate from the scene; it survives leaving Create. Its objects are saved as
`.3DO` files (`\VCAD53\V3D\OBJECT`) and copied into the scene with Transfer.

### The route from nothing to a scene (tried)

Create > Add > Points; Add > Surfaces; Filer > Save (object file); Quit to MODELING; Transfer > Merge; place it;
Filer > Save (scene).

### Typed points in the editor (tried)

F1 `a` gives `Absolute X: / Y: / Z:` at a point prompt **only once the 3D cursor has been shown in the viewport**
(move the mouse first); before that nothing appears and typing does nothing. Escape does not leave Add > Points: F1
`d`, then `q`.

### Add > Points (tried)

`POINTS: Quit`; `Place cursor and press button to enter points.` Each point is a dot; the newest is drawn bigger.
We typed (0,0,0), (4,0,0), (4,3,0), (0,3,0), (0,0,2), (0,3,2).

### Add > Surfaces (tried: nodes and Join)

`SURFACES: Autofill Type Join Erase Planar BOTH FACES Front face Rev face Direction Quit`, prompt `Place cursor and
press button to enter surface nodes...`. Each press (or typed point) picks the **nearest existing point**, drawn
bigger. **Join** `J` closes the polygon into a surface; the node list starts again. A surface is drawn inset (shrunk
towards its middle), dashed on the current one. No outline appears between picks. Six points and five Joins made a
wedge (ramp): quads 1-2-3-4, 1-4-6-5, 2-3-6-5 and triangles 1-2-5, 3-6-4.
- **Type** `T`: `Surface type: 4` = the most corners a surface may have. **A surface takes no more corners than
  this**: with 4, typing six nodes and Join made a surface of the first four only (the other two gave nothing). Set 6
  and Join made six-cornered caps (also a non-convex L outline).
- **Autofill** `A` (toggle, AUTOFILL): prompt becomes `Place cursor and press button to fill in a surface...`; filling
  not tried (message file: `Can't AUTOFILL with this surface type!`, `The nearest set of points are not enclosed by
  the cursor.`, `Not enough visible points for the current surface type.`).
- **Planar** `P` (toggle, PLANAR). Message file: `Warning! surface is not planar...`.
- **BOTH FACES / Front face / Rev face / Direction**: one of the four is chosen (capitals; BOTH FACES at first). Their
  effect was not tried.
- **Erase** `E`: nothing visible after a finished surface; presumably drops the nodes picked so far (open).
- Message file: `This point is already in the surface`.

### Examine (tried)

`EXAMINE: Points Surfaces Objects sKetch Quit`, each then `Choose List sKetch Quit`. **List** asks `Begin list from
what surface number ?` (point / object; Enter = from 1) and fills the screen:
- `List of Points`: `number deleted hidden clipped x y z` (6 decimals), `Number of points: 6`.
- `List of Surfaces`: `number deleted hidden clipped type colr object connectivity...` (**type = number of corners**,
  connectivity = point numbers).
- `List of Objects`: `number name deleted hidden clipped surfaces points` (`default`, 5, 6).
`Press [enter] to continue.` Choose: open.

### F6 UPDATE in the editor (prompts and defaults, tried)

`UPDATE: Object Color rAnge Increment Grid Rotation Quit` (not the scene's list).

| item | prompt and default |
|---|---|
| Object | `Object name: default`, `Scene group name: new`, `Scene level: 1` (three fields) |
| Color | `color: 1` |
| rAnge | `Coalesce range in world coordinate values -- x: 0.015625` (y, z the same): points closer than this are one point (that meaning is ours, from the name) |
| Increment | `increment: 1/4"` |
| Grid | `grid interval -- x: 1" y: 1" z: 1"`, then `grid offset -- x: 0" y: 0" z: 0"` |
| Rotation | `Incremental rotation (degrees): 90.000000` |

Each field wants Enter; Escape does not leave a multi-field prompt.

### Filer in the editor (tried: Save, Get, New, What, Extd list)

`CTE FILER: Get Save Merge New Delete List Extd list dRive What Crunch Quit`.
- **Save**: `Save as what object ?` > `Object file saved as wedge.` (`\VCAD53\V3D\OBJECT\WEDGE.3DO`). The file name
  does not rename the object inside (still `default`).
- **Get**: `WARNING!  This option will clear CREATE work files.` `Get what object file into the CREATE workfile ?` >
  `The following object has been loaded into the CREATE workfile: wedgec`.
- **New**: `Clear all objects from CREATE working files (Y/N) ?` (menu `PROCEED: Yes No`).
- **What**: `Total number of objects: 1  surfaces: 5  points: 6` / `Object pathname: \vcad53\v3d\object\`.
- **Extd list**: table `File Name / date last modified / time last modified / object total / surface total / point
  total / units` (`wedge 29-Dec-2026 1:29 1 5 6 inches`), `There is a total of 1 object files.`
- Merge (`Merge which object file:`), Delete, List, dRive, Crunch: open (message file: `Clear deleted objects from
  CREATE working files (Y/N) ?` / `CREATE work files crunched` is presumably Crunch).

### Transfer (tried)

- **In MODELING** (editor to scene): `TRANSFER: Merge Objects Wireframe Quit`. **Objects** only lists (`Objects
  available: default`). **Merge** asks `Enter object name (no name = all objects):`, then `PLACE: Handle Free X-axis
  Y-axis Z-axis Rotate Next Quit`, `Place cursor and press button to place the object.` Typing (0,0,0) put the editor's
  coordinates where they were. Then back at TRANSFER. Handle, X/Y/Z-axis, Rotate, Next: open.
- **In Create** (scene to editor): `TRANSFER: Get Merge Objects sKetch Quit`. **Merge**: after the name it asked `Place
  each object after it has been transferred (Y/N) ?`; y gave `PLACE: Handle Next FREE X-axis Y-axis Z-axis Rotate`,
  `... to place the points`. Get, Objects: open (Get presumably clears the editor first).

### Modify: picking, and surface Properties (tried)

`CTE MODIFY: Move Copy Rotate Scale Image sWeep Delete Undelete Hide Expose Properties Find > forward < backward
sKetch Quit`. It works on the current **point, surface or object**; choose which with **Find**: `FIND: Point SURFACE
Object Last Quit` (capitals = the kind now), `Place cursor and press button to find surface` (screen crosshair). The
current surface is drawn dashed.
- **Properties** on a surface: `SURF PROP: Color Klear Global Update > forward < backward Quit`. **Color**:
  `color: current: 1 proposed: none` (`Integer number expected as input.`); the menu marks `Color <`. **Update**
  applies it to this surface (it turns that colour) and goes to the next one. Klear, Global: open.
  It keeps the kind chosen with Find. **Last** finds the last one; `,` and `.` step back and forward.
- **Point** + Move: `Place cursor and press button to move the point`; the joined surfaces follow (seen on screen,
  not completed).
- **Object** + Move: menu `MOVE: Handle Detach FREE X-axis Y-axis Z-axis`, `... to move the objects` (not completed).
- **Rotate**: `ROTATE: Detach X-axis Y-axis Z-axis Angle`, `enter rotation pivot point.` then `Rotate around which
  axis X, Y, or Z ?` (not completed).
- **Scale**: `SCALE: Detach Unprop X-axis Y-axis Z-axis`, `enter scale reference point.` (message file: then `enter
  scale handle point.`; not completed).
- **Image** (mirror): `IMAGE: MOVE XY PLANE Yz plane xZ plane Copy INITIAL` (capitals = chosen), `Place cursor and
  press button to locate image plane...`; a square for the plane follows the cursor (not completed).
- **Delete**: at once, `A surface has been deleted.` The item stays in the lists with `deleted Yes` until Filer >
  Crunch. **Undelete**: `UNDELETE: Yes No Quit`; with nothing left `There are no more deleted surfaces.`
- **Hide**: the current surface disappears from view. **Expose**: `EXPOSE: Yes No Quit`, ends with `There are no more
  hidden surfaces.`
- Detach, Handle: open.

### Sweep (surface of revolution; tried)

Modify > sWeep on the current surface (we swept a rectangle drawn in the XZ plane: x 2..3, z 0..1).
1. `SWEEP: EXTRUDE INITIAL [enter] [esc]` (both toggles, on = capitals), `Enter object name (no name = into self):
   default`. Enter.
2. `Place cursor and press button to enter rotation pivot point.` (typed (0,0,0)).
3. `Rotate around which axis X, Y, or Z ?` (`z`).
4. Menu `SWEEP: Sweep ang / Rotation / Wedge ang / Number / EXTRUDE`, text `To define the sweep, select any two
   parameters from: Sweep angle or sweep Rotation, Number of wedges and Wedge angle`.
   - Sweep ang: `Enter the total angle for the sweep [-360.0 to +360.0]:`
   - Number: `Enter the number of wedges for this sweep :`
   - Wedge ang (message file): `Enter the angle for each wedge in the sweep [0.0 to 180.0]:`; Rotation: not tried.
5. **It runs as soon as the second value is entered**; back at CTE MODIFY.
- 360 degrees, 12 wedges: a square-section ring, **48 points, 60 surfaces** (48 side faces and 12 copies of the
  profile inside the ring; the last wedge joins up with the first).
- 180 degrees, 6 wedges: **28 points, 31 surfaces** (24 sides, 7 profile copies, so both ends are closed).
- Turning INITIAL off (`i` at the pivot prompt) gave the same 28 points and 31 surfaces: what it does is open.
  EXTRUDE off: not tried. Sweeping points is refused (message file: `Can't extrude points`).
- A full ring through Transfer and a hidden-line view would show the inner faces; delete them if they matter (not tried).

### Copy with Extrude (straight extrusion; tried)

Find > Object, then **Copy**: `COPY: Extrude Handle FREE X-axis Y-axis Z-axis Repeat INITIAL Quit`, `Enter object name
(no name = into self):` (Enter), `Place cursor and press button to make a copy of the object`. Press `e` (EXTRUDE),
then give the point: it is where the copy of the handle goes (here the handle was the object's first point). On a flat
L outline of six lines, handle (2,2,0), typed (2,2,1.5): 12 points, the six lines, their copies and **six wall faces**
(18 surfaces). It does not add a top or bottom: add those with Add > Surfaces (mind Type). Handle, Repeat (`One dir /
Two dir / tHree dir`): open.

### Group (menus seen; operations open)

`CTE GROUP: Build Move Copy Rotate Scale sWeep Image Properties Delete Undelete Hide Expose Active eXhibit sKetch
Quit`. **Build** says `The active group is: surfaces` and gives `BUILD: New Add Remove Inverse Subset Choose
Properties Fence eXhibit sKetch Quit`. **Active**: `ACTIVE: Points SURFACES Objects Quit` (what a group holds).
sWeep with an empty group: `There are no surfaces in the active group.`

### Import a 2D drawing (tried)

`IMPORT: Get Merge List Extd list dRive Sides Quit`.
- **List**: `Drawing files available: 2dhouse bracket cabin isoflng lshape` (all of `V2D\DRAW`).
- **Sides**: `enter sides for circles, ellipses and arcs:40` then `enter segments for bezier curves: 40` (how finely
  curves are cut up; default 40 each).
- **Get**: `Get which 2d drawing:` > `Enter the constant coordinate for the projection (X/Y/Z): Z` (the plane the
  drawing lies across; Z = flat on the ground) > `Importing the 2d drawing onto the Z plane. Use the drawing's "Z" top
  and bottom values (Y/N) ?`
  - **Y**: each line becomes a **wall** from its Z bottom to its Z top. Our L outline (six lines, top 1", bottom 0",
    set with 2D Properties > Z coord before drawing): 12 points, 6 four-cornered surfaces. No floor or roof.
  - **N**: `Enter the constant coordinate value:` (0): each line becomes a **two-point surface** (6 points, 6).
  Coordinates are the drawing's own (a line from (2,2) imports at (2,2)).
- Merge (`Merge which 2d drawing:`), Extd list, dRive: not tried. Circles, arcs, text: not tried.
- Two-point surfaces are **not** carried into the scene by Transfer (LPRISM: 20 surfaces, 8 polygons in the `.3D`).

### Other

Examine's Choose, Filer > Merge/Delete/List/dRive, sKetch and Quit beyond leaving: open (Quit returns to MODELING).

### Errors seen

`CREATE surface workfile read error occurred!` from Transfer > Merge after surfaces had been deleted and the editor
crunched (twice in a row). Saving the object, loading it again with Create > Filer > Get and transferring then worked.
Once before that, a Transfer also left an empty scene (not looked into). Save the object file before transferring.

## G7. 3D: modelling (scene) menus (307 items)

**MODELING (menu 0)**

- [x] Create `C`
- [x] Add `A`
- [x] Transfer `T`
- [x] Modify `M`
- [x] Group `G`
- [x] Filer `F`
- [x] Inquire `I`
- [x] Switches `S`
- [x] Units `U`
- [x] iNput `N`
- [x] Export `E`
- [x] Display `D`
- [x] Viewport `V`
- [x] Wireframe `W`
- [x] Backface `B`
- [x] eXit `X`

**MODIFY (menu 2) — from MODELING > Modify**

- [x] Move `M`
- [x] Copy `C`
- [x] Rotate `R`
- [x] Scale `S`
- [x] Image `I`
- [x] Delete `D`
- [x] Undelete `U`
- [x] Properties `P`
- [x] Find `F`
- [ ] < backward `,`
- [ ] > forward `.`
- [x] Wireframe `W`
- [x] Quit `Q`

**FILER (menu 3) — from MODELING > Filer**

- [x] Get `G`
- [x] Save `S`
- [x] Merge `M`
- [x] Delete `D`
- [x] New `N`
- [x] List `L`
- [x] Ext list `E`
- [x] What `W`
- [ ] dRive `R`
- [x] Quit `Q`

**PROPS (menu 17) — from MODIFY > Properties**

- [x] Color `C`
- [x] Level `L`
- [x] grp Name `N`
- [x] Obj name `O`
- [x] Density `D`
- [ ] Klear `K`
- [x] Update `U`
- [ ] < backward `,`
- [ ] > forward `.`
- [x] Quit `Q`

**GROUP (menu 18) — from MODELING > Group**

- [x] Build `B`
- [ ] Move `M`
- [x] Copy `C`
- [x] Rotate `R`
- [ ] Scale `S`
- [ ] Image `I`
- [ ] Properties `P`
- [x] Delete `D`
- [ ] Undelete `U`
- [x] Active `A`
- [x] eXhibit `X`
- [ ] Wireframe `W`
- [x] Quit `Q`

**BUILD (menu 19) — from GROUP > Build**

- [ ] New `N`
- [ ] Add `A`
- [ ] Remove `R`
- [ ] Inverse `I`
- [ ] Subset `S`
- [ ] Choose `C`
- [ ] Properties `P`
- [ ] Fence `F`
- [x] Box `B`
- [x] eXhibit `X`
- [x] Quit `Q`

**GRP PROPS (menu 20) — from GROUP > Properties**

- [ ] Color `C`
- [ ] Level `L`
- [ ] grp Name `N`
- [ ] Obj name `O`
- [ ] Density `D`
- [ ] Klear `K`
- [ ] Update `U`
- [ ] Quit `Q`

**BLD PROPS (menu 27) — from BUILD > Properties**

- [ ] Color `C`
- [ ] Level `L`
- [ ] grp Name `N`
- [ ] Obj name `O`
- [ ] Density `D`
- [ ] Quit `Q`

**COPY (menu 21)**

- [x] Free `F`
- [ ] Xaxis `X`
- [ ] Yaxis `Y`
- [ ] Zaxis `Z`
- [ ] Original `O`
- [ ] Place `P`
- [x] Repeat `R`
- [ ] Erase `E`
- [x] Quit `Q`

**GRP ROTATE (menu 25)**

- [ ] X-axis `X`
- [ ] Y-axis `Y`
- [ ] Z-axis `Z`

**IMAGE (menu 185)**

- [x] Xy plane `X`
- [x] Yz plane `Y`
- [ ] xZ plane `Z`
- [x] Copy `C`

**GRP COPY (menu 186) — from GROUP > Copy**

- [ ] Single `S`
- [ ] One dir `O`
- [ ] Two dir `T`
- [ ] tHree dir `H`
- [x] Circular `C`
- [ ] Wireframe `W`
- [x] Quit `Q`

**REPEAT (menu 180)**

- [x] One dir `O`
- [ ] Two dir `T`
- [ ] tHree dir `H`
- [ ] Circular `C`
- [x] Quit `Q`

**TWO DIR (menu 182)**

- [ ] Xy dir `X`
- [ ] Yz dir `Y`
- [ ] xZ dir `Z`

**CONSTRUCT (menu 13)**

- [ ] Change `C`
- [ ] Append `A`
- [ ] Remove `R`
- [ ] Display `D`
- [ ] Quit `Q`

**SURFACES (menu 14)**

- [ ] Bezier `B`
- [ ] b_Spline `S`
- [ ] Construct `C`
- [ ] sPacing `P`
- [ ] Division `D`
- [ ] Quit `Q`

**CHOOSE (menu 26)**

- [ ] Quit `Q`

**INP MODE (menu 30)**

- [x] Device `D`
- [x] Absolute `A`
- [ ] Relative `R`
- [x] Quit `Q`

**UPDATE (menu 34)**

- [x] Level `L`
- [x] Color `C`
- [x] grp Name `N`
- [x] Increment `I`
- [x] Grid `G`
- [x] Rotation `R`
- [x] Sides `S`
- [x] Density `D`
- [x] Quit `Q`

**SNAP (menu 35)**

- [ ] None `N`
- [ ] Increment `I`
- [ ] Grid `G`
- [ ] Object `O`
- [ ] Quit `Q`

**ORIGIN (menu 36)**

- [ ] Clear `C`
- [ ] Quit `Q`

**REFERENCE (menu 37)**

- [ ] Clear `C`
- [ ] Quit `Q`

**REF/ORG (menu 38)**

- [ ] Origin `O`
- [ ] Reference `R`
- [ ] Trace `T`
- [ ] Quit `Q`

**WHOLE CYL (menu 40)**

- [x] Create `C`
- [x] Baseline `B`
- [x] Radius `R`
- [x] Quit `Q`

**WHOLE CONE (menu 41)**

- [x] Create `C`
- [ ] Baseline `B`
- [x] Quit `Q`

**SWITCHES (menu 42) — from MODELING > Switches**

- [x] All levels `A`
- [x] Levels `L`
- [x] Keyboard `K`
- [x] Wireframe `W`
- [x] Hide lines `H`
- [x] Quit `Q`

**LEVELS (menu 43)**

- [ ] Yes `Y`
- [ ] No `N`
- [ ] Up `U`
- [ ] Down `D`
- [ ] Jump `J`
- [ ] Quit `Q`

**UNITS (menu 48) — from MODELING > Units**

- [x] Units `U`
- [ ] Wireframe `W`
- [x] Quit `Q`

**ADD (menu 50) — from MODELING > Add**

- [x] Box `B`
- [x] Cylinder `C`
- [x] cOne `O`
- [x] Sphere `S`
- [ ] Wireframe `W`
- [x] Quit `Q`

**WHOLE SPH (menu 51)**

- [x] Create `C`
- [x] Quit `Q`

**1/2 SPHERE (menu 52)**

- [ ] Create `C`
- [ ] Quit `Q`

**SPHERE (menu 53) — from ADD > Sphere**

- [x] Whole `W`
- [ ] Half `H`
- [ ] qUarter `U`
- [ ] Eighth `E`
- [x] Quit `Q`

**CYLINDER (menu 54) — from ADD > Cylinder**

- [x] Whole `W`
- [x] Half `H`
- [ ] qUarter `U`
- [x] Quit `Q`

**CONE (menu 55) — from ADD > cOne**

- [x] Whole `W`
- [ ] Half `H`
- [x] qUarter `U`
- [x] Quit `Q`

**1/2 CYL (menu 56)**

- [x] Create `C`
- [ ] Baseline `B`
- [ ] Radius `R`
- [x] Quit `Q`

**1/2 CONE (menu 57)**

- [ ] Create `C`
- [ ] Baseline `B`
- [ ] Quit `Q`

**1/4 CYL (menu 58)**

- [ ] Create `C`
- [ ] Baseline `B`
- [ ] Radius `R`
- [ ] Quit `Q`

**1/4 CONE (menu 59)**

- [x] Create `C`
- [ ] Baseline `B`
- [x] Quit `Q`

**1/4 SPHERE (menu 60)**

- [ ] Create `C`
- [ ] Quit `Q`

**1/8 SPHERE (menu 61)**

- [ ] Create `C`
- [ ] Quit `Q`

**INPUT (menu 96) — from MODELING > iNput**

- [ ] Device `D`
- [ ] Keyboard `K`
- [ ] Overlay `O`
- [ ] Alt menu `A`
- [x] Quit `Q`

**OVERLAY (menu 97) — from INPUT > Overlay**

- [ ] Area `A`
- [ ] Get `G`
- [ ] Save `S`
- [ ] Delete `D`
- [ ] List `L`
- [ ] Quit `Q`

**AREA (menu 98) — from OVERLAY > Area**

- [ ] Add `A`
- [ ] Delete `D`
- [ ] Replace `R`
- [ ] Tracing `T`
- [ ] Inquire `I`
- [ ] Quit `Q`

**ADD (menu 99) — from AREA > Add**

- [ ] Drawing `D`
- [ ] Menu `M`
- [ ] Command `C`
- [ ] Quit `Q`

**INQUIRE (menu 127) — from MODELING > Inquire**

- [x] Object `O`
- [ ] Group `G`
- [x] Increment `I`
- [ ] Zero `Z`
- [x] Quit `Q`

**INQ OBJECT (menu 128) — from INQUIRE > Object**

- [x] Area `A`
- [x] Volume `V`
- [x] Mass `M`
- [x] mOment `O`
- [x] Gravity `G`
- [ ] Inertia `I` (not shown on screen)
- [ ] gRation `R` (not shown on screen)
- [ ] Zero `Z`
- [x] + (add) `+`
- [ ] - (sub) `-`
- [ ] Find `F`
- [ ] < backward `,`
- [ ] > forward `.`
- [x] Quit `Q`

**INQ GROUP (menu 129) — from INQUIRE > Group**

- [ ] Calculate `C`
- [ ] Area `A`
- [ ] Volume `V`
- [ ] Mass `M`
- [ ] mOment `O`
- [ ] Gravity `G`
- [ ] Inertia `I` (not shown on screen)
- [ ] gRation `R` (not shown on screen)
- [ ] Zero `Z`
- [ ] + (add) `+`
- [ ] - (sub) `-`
- [ ] Quit `Q`

**TRANSFER (menu 316) — from MODELING > Transfer**

- [ ] Merge `M`
- [x] Objects `O`
- [ ] Wireframe `W`
- [x] Quit `Q`

**UNDELETE (menu 9)**

- [x] Yes `Y`
- [ ] No `N`
- [x] Quit `Q`

**CREATE (menu 49)**

- [x] X rotation `X`
- [ ] Y rotation `Y`
- [ ] Z rotation `Z`

**DEBUG (menu 136)**

- [ ] Dump `D`
- [ ] dump File `F`
- [ ] Rec dump `R`

*Menus not sorted into a command family:*

**OBJ SNAP (menu 31)**

- [ ] Quit `Q`

**EXIT (menu 67)**

- [x] Yes `Y`
- [ ] No `N`
- [ ] Keep `K`

**MACRO (menu 68)**

- [ ] Save `S`
- [ ] Delete `D`
- [ ] List `L`
- [ ] dRive `R`
- [ ] Execute `E`
- [ ] Quit `Q`

**CAM EYE (menu 90)**

- [x] X `X`
- [x] Y `Y`
- [x] Z `Z`

**CAM CENTER (menu 91)**

- [ ] X `X`
- [ ] Y `Y`
- [ ] Z `Z`

**INQUIRE (menu 109)**

- [ ] Quit `Q`

**LEVELS (menu 120)**

- [ ] Yes `Y`
- [ ] No `N`
- [ ] Up `U`
- [ ] Down `D`
- [ ] Jump `J`
- [ ] Quit `Q`

## G8. 3D: Create (object editor: points, surfaces, sweep, import) (357 items)

**CREATE (menu 301) — from MODELING > Create**

- [ ] Add `A`
- [ ] Modify `M`
- [ ] Group `G`
- [ ] Filer `F`
- [ ] Import `I`
- [ ] Transfer `T`
- [ ] Examine `E`
- [ ] sKetch `K`
- [ ] Quit `Q`

**ADD (menu 302) — from CREATE > Add**

- [ ] Points `P`
- [ ] Surfaces `S`
- [ ] sKetch `K`
- [ ] Quit `Q`

**CTE MODIFY (menu 303) — from CREATE > Modify**

- [ ] Move `M`
- [ ] Copy `C`
- [ ] Rotate `R`
- [ ] Scale `S`
- [ ] Image `I`
- [ ] sWeep `W`
- [ ] Delete `D`
- [ ] Undelete `U`
- [ ] Hide `H`
- [ ] Expose `E`
- [ ] Properties `P`
- [ ] Find `F`
- [ ] > forward `.`
- [ ] < backward `,`
- [ ] sKetch `K`
- [ ] Quit `Q`

**FIND (menu 304)**

- [ ] Point `P`
- [ ] Surface `S`
- [ ] Object `O`
- [ ] Last `L`
- [ ] Quit `Q`

**UNDELETE (menu 306)**

- [ ] Yes `Y`
- [ ] No `N`
- [ ] Quit `Q`

**EXPOSE (menu 307)**

- [ ] Yes `Y`
- [ ] No `N`
- [ ] Quit `Q`

**ROTATE (menu 309)**

- [ ] X rotation `X`
- [ ] Y rotation `Y`
- [ ] Z rotation `Z`

**EXAMINE (menu 310) — from CREATE > Examine**

- [ ] Points `P`
- [ ] Surfaces `S`
- [ ] Objects `O`
- [ ] sKetch `K`
- [ ] Quit `Q`

**MOVE (menu 311)**

- [ ] Handle `H`
- [ ] Detach `D`
- [ ] Free `F`
- [ ] X-axis `X`
- [ ] Y-axis `Y`
- [ ] Z-axis `Z`

**SCALE (menu 312)**

- [ ] Detach `D`
- [ ] Unprop `U`
- [ ] X-axis `X`
- [ ] Y-axis `Y`
- [ ] Z-axis `Z`

**ROTATE (menu 313)**

- [ ] Detach `D`
- [ ] X-axis `X`
- [ ] Y-axis `Y`
- [ ] Z-axis `Z`
- [ ] Angle `A`

**COPY (menu 314)**

- [ ] Extrude `E`
- [ ] Handle `H`
- [ ] Free `F`
- [ ] X-axis `X`
- [ ] Y-axis `Y`
- [ ] Z-axis `Z`
- [ ] Repeat `R`
- [ ] Initial `I`
- [ ] Quit `Q`

**CTE FILER (menu 315) — from CREATE > Filer**

- [ ] Get `G`
- [ ] Save `S`
- [ ] Merge `M`
- [ ] New `N`
- [ ] Delete `D`
- [ ] List `L`
- [ ] Extd list `E`
- [ ] dRive `R`
- [ ] What `W`
- [ ] Crunch `C`
- [ ] Quit `Q`

**IMPORT (menu 317) — from CREATE > Import**

- [ ] Get `G`
- [ ] Merge `M`
- [ ] List `L`
- [ ] Extd list `E`
- [ ] dRive `R`
- [ ] Sides `S`
- [ ] Quit `Q`

**SURF PROPS (menu 318)**

- [ ] Color `C`
- [ ] Sheer `S` (not shown on screen)
- [ ] Type `T`
- [ ] Quit `Q`

**RENDER (menu 319)**

- [ ] Points `P`
- [ ] Surfaces `S`
- [ ] Wireframe `W`
- [ ] Outline `O`
- [ ] Big points `B`
- [ ] sKetch `K`
- [ ] Quit `Q`

**RENDER (menu 320)**

- [ ] Points `P`
- [ ] Surfaces `S`
- [ ] Wireframe `W`
- [ ] Outline `O`
- [ ] Big points `B`
- [ ] sKetch `K`
- [ ] Quit `Q`

**OBJ PROPS (menu 321)**

- [ ] Color `C`
- [ ] Sheer `S` (not shown on screen)
- [ ] Name `N`
- [ ] Quit `Q`

**ACTIVE (menu 322) — from CTE GROUP > Active**

- [ ] Points `P`
- [ ] Surfaces `S`
- [ ] Objects `O`
- [ ] Quit `Q`

**CTE GROUP (menu 323) — from CREATE > Group**

- [ ] Build `B`
- [ ] Move `M`
- [ ] Copy `C`
- [ ] Rotate `R`
- [ ] Scale `S`
- [ ] sWeep `W`
- [ ] Image `I`
- [ ] Properties `P`
- [ ] Delete `D`
- [ ] Undelete `U`
- [ ] Hide `H`
- [ ] Expose `E`
- [ ] Active `A`
- [ ] eXhibit `X`
- [ ] sKetch `K`
- [ ] Quit `Q`

**SWEEP (menu 324)**

- [ ] X-axis `X` (not shown on screen)
- [ ] Y-axis `Y` (not shown on screen)
- [ ] Z-axis `Z` (not shown on screen)
- [ ] Extrude `E`
- [ ] Initial `I`

**POINTS (menu 325)**

- [ ] Quit `Q`

**BUILD (menu 326) — from CTE GROUP > Build**

- [ ] New `N`
- [ ] Add `A`
- [ ] Remove `R`
- [ ] Inverse `I`
- [ ] Subset `S`
- [ ] Choose `C`
- [ ] Block `B` (not shown on screen)
- [ ] Properties `P`
- [ ] Fence `F`
- [ ] eXhibit `X`
- [ ] sKetch `K`
- [ ] Quit `Q`

**SURF PROP (menu 327)**

- [ ] Color `C`
- [ ] Klear `K`
- [ ] Global `G`
- [ ] Update `U`
- [ ] > forward `.`
- [ ] < backward `,`
- [ ] Quit `Q`

**UPDATE (menu 328)**

- [ ] Object `O`
- [ ] Color `C`
- [ ] Sheer `S` (not shown on screen)
- [ ] rAnge `A`
- [ ] Increment `I`
- [ ] Grid `G`
- [ ] Rotation `R`
- [ ] Quit `Q`

**OBJ PROPS (menu 329)**

- [ ] Color `C`
- [ ] Name `N`
- [ ] Klear `K`
- [ ] Global `G`
- [ ] Update `U`
- [ ] > forward `.`
- [ ] < backward `,`
- [ ] Quit `Q`

**PLACE (menu 330)**

- [ ] Handle `H`
- [ ] Free `F`
- [ ] X-axis `X`
- [ ] Y-axis `Y`
- [ ] Z-axis `Z`
- [ ] Rotate `R`
- [ ] Quit `Q`

**PLACE (menu 331)**

- [ ] Handle `H`
- [ ] Free `F`
- [ ] X-axis `X`
- [ ] Y-axis `Y`
- [ ] Z-axis `Z`
- [ ] Rotate `R`
- [ ] Next `N`
- [ ] Quit `Q`

**SURFACES (menu 332)**

- [ ] Autofill `A`
- [ ] Type `T`
- [ ] Join `J`
- [ ] Erase `E`
- [ ] Planar `P`
- [ ] Both faces `B`
- [ ] Front face `F`
- [ ] Rev face `R`
- [ ] Direction `D`
- [ ] Quit `Q`

**SNAP (menu 333)**

- [ ] None `N`
- [ ] Increment `I`
- [ ] Grid `G`
- [ ] Point `P`

**INP MODE (menu 334)**

- [ ] Device `D`
- [ ] Absolute `A`
- [ ] Relative `R`

**TRANSFER (menu 335) — from CREATE > Transfer**

- [ ] Get `G`
- [ ] Merge `M`
- [ ] Objects `O`
- [ ] sKetch `K`
- [ ] Quit `Q`

**PLACE (menu 336)**

- [ ] Handle `H`
- [ ] Next `N`
- [ ] Free `F`
- [ ] X-axis `X`
- [ ] Y-axis `Y`
- [ ] Z-axis `Z`
- [ ] Rotate `R`

**SURFACES (menu 338)**

- [ ] Autofill `A`
- [ ] Type `T`
- [ ] Join `J`
- [ ] Erase `E`
- [ ] Planar `P`
- [ ] Both faces `B`
- [ ] Front face `F`
- [ ] Rev face `R`
- [ ] Direction `D`
- [ ] Start `S`
- [ ] Quit `Q`

**POINTS (menu 339)**

- [ ] Start `S`
- [ ] Quit `Q`

**CHOOSE (menu 340)**

- [ ] Quit `Q`

**MOVE (menu 341)**

- [ ] Handle `H`
- [ ] Free `F`
- [ ] X-axis `X`
- [ ] Y-axis `Y`
- [ ] Z-axis `Z`

**GET (menu 344)**

- [ ] X-axis `X`
- [ ] Y-axis `Y`
- [ ] Z-axis `Z`

**BLD BLOCK (menu 347)**

- [ ] Span `S`
- [ ] Add 1 `A`
- [ ] Remove 1 `R`
- [ ] Quit `Q`

**NEXT PAGE (menu 348)**

- [ ] Quit `Q` (not shown on screen)

**SURF PROP (menu 349)**

- [ ] Color `C`
- [ ] Klear `K`
- [ ] Global `G`
- [ ] Update `U`
- [ ] Quit `Q`

**OBJ PROPS (menu 350)**

- [ ] Color `C`
- [ ] Klear `K`
- [ ] Global `G`
- [ ] Update `U`
- [ ] Quit `Q`

**SCALE (menu 351)**

- [ ] Unprop `U`
- [ ] X-axis `X`
- [ ] Y-axis `Y`
- [ ] Z-axis `Z`

**COPY (menu 352)**

- [ ] Free `F`
- [ ] X-axis `X`
- [ ] Y-axis `Y`
- [ ] Z-axis `Z`
- [ ] Repeat `R`
- [ ] Initial `I`
- [ ] Quit `Q`

**ROTATE (menu 353)**

- [ ] X-axis `X`
- [ ] Y-axis `Y`
- [ ] Z-axis `Z`
- [ ] Angle `A`

**DEPTH CLIP (menu 354)**

- [ ] Clip `C`
- [ ] Near limit `N`
- [ ] Far limit `F`
- [ ] Quit `Q`

**CAMERA (menu 355)**

- [ ] Angle `A`
- [ ] Center `C`
- [ ] Eye `E`
- [ ] Distance `D`
- [ ] Full `F`
- [ ] In `I`
- [ ] Out `O`
- [ ] Pan `P`
- [ ] oRbit `R`
- [ ] Quit `Q`

**INQ POINTS (menu 356) — from EXAMINE > Points**

- [ ] Choose `C`
- [ ] List `L`
- [ ] sKetch `K`
- [ ] Quit `Q`

**INQ SURFS (menu 357) — from EXAMINE > Surfaces**

- [ ] Choose `C`
- [ ] List `L`
- [ ] sKetch `K`
- [ ] Quit `Q`

**INQ OBJS (menu 358) — from EXAMINE > Objects**

- [ ] Choose `C`
- [ ] List `L`
- [ ] sKetch `K`
- [ ] Quit `Q`

**IMAGE (menu 359)**

- [ ] Move `M`
- [ ] Xy plane `X`
- [ ] Yz plane `Y`
- [ ] xZ plane `Z`
- [ ] Copy `C`
- [ ] Initial `I`

**REPEAT (menu 360)**

- [ ] One dir `O`
- [ ] Two dir `T`
- [ ] tHree dir `H`
- [ ] Quit `Q`

**COPY (menu 363)**

- [ ] Extrude `E`
- [ ] Free `F`
- [ ] X-axis `X`
- [ ] Y-axis `Y`
- [ ] Z-axis `Z`

**SHOW SURF (menu 365)**

- [ ] Quit `Q`

**SHOW OBJ (menu 366)**

- [ ] Quit `Q`

**SHOW PT (menu 367)**

- [ ] Quit `Q`

**SWEEP (menu 368)**

- [ ] Sweep ang `S`
- [ ] Rotation `R`
- [ ] Wedge ang `W`
- [ ] Number `N`
- [ ] Extrude `E`

**SWP ROTN (menu 369)**

- [ ] Enclosed `E`

**HANDLE PT (menu 370)**

- [ ] > forward `.`
- [ ] < backward `,`
- [ ] Define `D`
- [ ] Find `F`
- [ ] Original `O`
- [ ] Quit `Q`

**IMAGE (menu 375)**

- [ ] Move `M`
- [ ] Xy plane `X`
- [ ] Yz plane `Y`
- [ ] xZ plane `Z`
- [ ] Copy `C`
- [ ] Extrude `E`
- [ ] Initial `I`

**WINDOW (menu 377)**

- [ ] Camera `C`
- [ ] Isometric `I`
- [ ] Perspect `P`
- [ ] Get `G`
- [ ] Save `S`
- [ ] List `L`
- [ ] Delete `D`
- [ ] Render `R`
- [ ] sKetch `K`
- [ ] Quit `Q`

**TWO DIR (menu 378)**

- [ ] Xy dir `X`
- [ ] Yz dir `Y`
- [ ] xZ dir `Z`

**CAMERA (menu 379)**

- [ ] Angle `A`
- [ ] Center `C`
- [ ] Eye `E`
- [ ] Distance `D`
- [ ] Full `F`
- [ ] In `I`
- [ ] Out `O`
- [ ] Pan `P`
- [ ] oRbit `R`
- [ ] cLip plane `L`
- [ ] Quit `Q`

## G9. 3D: viewing - viewports, camera, windows, display (hidden/shaded), export (72 items)

**VIEWPORT (menu 4) — from MODELING > Viewport**

- [x] Add `A`
- [x] Remove `R`
- [x] Get `G`
- [x] Save `S`
- [x] Delete `D`
- [x] List `L`
- [x] Quit `Q`

**EXPORT (menu 6) — from MODELING > Export**

- [x] Wireframe `W`
- [x] Backface `B`
- [x] Hidden `H`
- [x] Orthograph `O`
- [ ] Delete `D`
- [ ] List `L`
- [ ] Ext list `E`
- [ ] dRive `R`
- [x] Quit `Q`

**CAMERA (menu 29)**

- [x] Angle `A`
- [x] Center `C`
- [x] Eye `E`
- [x] Distance `D`
- [x] Full `F`
- [x] In `I`
- [x] Out `O`
- [x] Pan `P`
- [x] oRbit `R`
- [x] Quit `Q`

**WINDOW (menu 47)**

- [x] Camera `C`
- [x] Isometric `I`
- [x] Perspect `P`
- [x] Get `G`
- [x] Save `S`
- [x] List `L`
- [x] Delete `D`
- [x] Wireframe `W`
- [x] Quit `Q`

**DISPLAY (menu 112) — from MODELING > Display**

- [x] Illuminat `I`
- [x] Shade `S`
- [x] Hidden `H`
- [x] Display `D`
- [x] List `L`
- [ ] dRive `R`
- [x] Quit `Q`

**TRACING (menu 113)**

- [ ] Xaxis `X`
- [ ] Yaxis `Y`
- [ ] Zaxis `Z`

**TRACING (menu 114)**

- [ ] Constant `C`
- [ ] Quit `Q`

**ILLUMINAT (menu 123) — from DISPLAY > Illuminat**

- [x] Ambient `A`
- [x] Source `S`
- [x] Quit `Q`

**ORTHOGRAPH (menu 126) — from EXPORT > Orthograph**

- [x] X `X`
- [ ] Y `Y`
- [x] Z `Z`
- [x] Quit `Q`

**DISPLAY (menu 137) — from DISPLAY > Display**

- [x] Hidden `H`
- [x] Shade `S`
- [x] Quit `Q`

**LIST (menu 145)**

- [ ] Cursor `C`
- [ ] dispList `L`
- [ ] Inquire `I`
- [ ] Home `H`
- [ ] Zoom inc `Z`
- [ ] Quit `Q`

**ADD VIEW (menu 146)**

- [x] Horizontal `H`
- [x] Veritcal `V`

**SCREEN (menu 124)**

- [ ] Text `T`
- [ ] Command `C`
- [ ] System `S`
- [ ] Quit `Q`

**ROTATE (menu 5)**

- [ ] X-axis `X`
- [ ] Y-axis `Y`
- [ ] Z-axis `Z`

## G10. Bill of Materials (96 items)

**BILL OF MATERIALS (menu 0)**

- [x] Editor `E`
- [x] Load `L`
- [x] Count `C`
- [x] Report `R`
- [x] Filer `F`
- [x] eXit `X`

**EDITOR (menu 1) — from BILL OF MATERIALS > Editor**

- [x] Desc tble `D`
- [x] Labor tble `L`
- [x] Match tble `M`
- [x] Count tble `C`
- [x] Quit `Q`

**MATCH (menu 2)**

- [x] Add `A`
- [x] Modify `M`
- [x] List `L`
- [x] Grow `G`
- [x] Crunch `C`
- [ ] Print `P`
- [x] Sort `S`
- [x] Quit `Q`

**COUNT (menu 3)**

- [ ] Add `A`
- [ ] Modify `M`
- [ ] List `L`
- [ ] Grow `G`
- [ ] Crunch `C`
- [ ] Print `P`
- [ ] Sort `S`
- [ ] Quit `Q`

**LABOR (menu 4)**

- [ ] Add `A`
- [ ] Modify `M`
- [ ] List `L`
- [ ] Grow `G`
- [ ] Crunch `C`
- [ ] Print `P`
- [ ] Sort `S`
- [ ] Quit `Q`

**DESCRIP (menu 5)**

- [ ] Add `A`
- [ ] Modify `M`
- [ ] List `L`
- [ ] Grow `G`
- [ ] Crunch `C`
- [ ] Print `P`
- [ ] Sort `S`
- [ ] Quit `Q`

**MODIFY (menu 10)**

- [x] Edit `E`
- [x] Delete `D`
- [x] Find `F`
- [x] Jump `J`
- [x] List `L`
- [ ] < backward `<`
- [ ] > forward `>`
- [x] Quit `Q`

**DELETE (menu 11) — from FILER > Delete**

- [ ] Match `M`
- [ ] Count `C`
- [ ] Descript `D`
- [ ] Labor `L`
- [ ] Quit `Q`

**FIND (menu 12)**

- [x] New `N`
- [ ] Same `S`

**FILER (menu 15) — from BILL OF MATERIALS > Filer**

- [x] List `L`
- [ ] Delete `D`
- [x] dRives `R`
- [x] Quit `Q`

**LIST (menu 16) — from FILER > List**

- [ ] Drawings `D`
- [ ] Libraries `L`
- [x] Tables `T`
- [x] Quit `Q`

**REPORT (menu 18) — from BILL OF MATERIALS > Report**

- [x] Specs `S`
- [x] Generate `G`
- [x] Print `P`
- [x] List `L`
- [ ] Delete `D`
- [ ] dRive `R`
- [x] Quit `Q`

**SPECS (menu 22) — from REPORT > Specs**

- [x] Tble names `T`
- [ ] Printer `P`
- [x] Heading `H`
- [x] sect Info `I`
- [ ] Get `G`
- [x] Save `S`
- [ ] Delete `D`
- [ ] List `L`
- [ ] dRive `R`
- [x] Next form `N`
- [x] Quit `Q`

**SORT (menu 26)**

- [x] Alphabetic `A`
- [ ] Numeric `N`

**MACRO (menu 31)**

- [ ] Save `S`
- [ ] Delete `D`
- [ ] List `L`
- [ ] dRive `R`
- [ ] Execute `E`
- [ ] Quit `Q`

**SCREEN (menu 34)**

- [ ] Text `T`
- [ ] Command `C`
- [ ] System `S`
- [ ] Quit `Q`

### G10 results: how to get a bill of materials (tried; shots g10/shots b*, l*, c*, r*, g*, e*)

**What is counted: symbols placed from a library (.2DL), nothing else.** Each is identified by library name + symbol
number. There are no attributes on objects or groups: descriptions, costs and so on live in separate tables, looked
up by the "code" you give each symbol. A drawing with only lines gives `No entries or accumulations were made to the
Count Table from the drawing file.` Scale, rotation and Image make no difference (5 doors in SYMREF.2D, two at factor
2, one rotated, one mirrored, counted as 5).

Start: `B` at the main menu (text screens). Main menu `BILL OF MATERIALS`: Editor Load Count Report Filer eXit.
The order that works: draw with library symbols (2D) -> Load -> Editor > Match tble > Modify (fill prices) ->
Editor > Labor tble and Desc tble -> Count -> Report > Specs (name the tables, Save) -> Report > Generate.

**1. Load** (library -> match table): `Please enter a name for the Match table:` -> `Please enter the name of the 2D
Symbol library:` -> `2 entries have been made to mymatch.` / `Are you done loading symbol libraries (Y/N) ?` (N loads
more into the same table). One record per occupied box, with CODE = symbol name, SIZE = symbol number, LIBRARY, SYMB.

**2. Editor** > table: `Which Match table will you be working on ?` (same for Count, Labor, Description). A new name
gives `Do you want to create this table (Y/N) ?` then `What is the maximum number of entries that this table will
contain ?` (an empty Enter gives up). Table menu: Add Modify List Grow Crunch Print Sort Quit.
- Fields and widths (from the entry forms): **Match**: Code 10, Size 16, Unit Cost 99999.999, Unit Weight 9999.99,
  Unit Labor 999.9, Labor Grade 3, Library 8, Symbol 3. **Count**: the same without Library/Symbol, plus Units.
  **Description**: Code 10, Description 40. **Labor**: Labor Grade 3, Labor Wage 999.999, Type of Labor 16.
- Add: a form; `[enter] accepts a field, arrows move through fields, [f1] accepts the record`, [esc] aborts the
  current record. F1 saves and opens the next blank record; Esc on it goes back to the table menu.
- Modify: shows `Current Record / Records used / Records available`, menu Edit Delete Find Jump List < > Quit.
  Edit: typing overwrites in place (clear the rest of a field with Ctrl-End), F1 accepts and moves to the next record.
  Delete: `The current record will be deleted. Proceed with Delete (Y/N) ?` -> `Record 3 has been deleted.`
  Find > New: `Field to search in ?` (Space/Backspace step through the fields), then the pattern; jumps to the record.
  Jump: `Jump to what record number ?` (prompt seen).
- List: columns CODE SIZE UNIT COST UNIT WT LABOR GRADE (+ LIBRARY SYMB, or UNITS), `page 1 of 1`.
- Grow: `How many entries to you want to add to this table ?` Asked for 5, got 20 more (it grows in blocks).
- Crunch: `Crunch will remove all empty records and trim the file. Proceed with crunch (Y/N) ?`
- Sort: Alphabetic or Numeric, then `[sp] or [bs] views fields, [enter] accepts. Field to Sort ?`. Sorted by SIZE.
- Print (tables): not tried.

**3. Count**: `Please enter the Match table file name:` -> `Please enter a Count table file name:` -> `Please enter the
2d drawing file name:` -> `2 unique symbols have been counted.` `Are you done counting symbols from all drawings
(Y/N) ?` N asks for another drawing and **adds** to the same table (SYMREF twice: 10 doors, 2 marks). An existing
table gives `Count table mycount already exist. Proceed with Replace (Y/N) ?` (N asks for another name).
Symbols not in the match table are listed after the last drawing: `The following were errors found while creating
two:` `Entry demolib, 3 is missing from the Match table.` ... `A total of 2 errors were found.`
**Press Enter on that screen** before typing anything else.

**4. Report > Specs**: a form with Table Names (Count, Labor, Description), Printer Config (Width 80, Feature
Enable, Feature Disable; printer codes as `#nnn`, from the message file; Printer not tried), two Heading lines
(default `Bill of materials` / `Report`). Menu: Tble names, Printer, Heading, sect Info, Get, Save, Delete, List,
dRive, Next form, Quit. sect Info = a table of columns with `Show on Report` (Yes/No) and `Order`: Code 1, Size 2,
Grade 3, Description 4, Units 5, U Wt 6, Ex Wt 7, U Cost 8, Ex Cost 9, Type of Labor 10, U Lbr 11, Ex Labor 12,
U Wage 13, Ex Wage 14 (changing them: not tried; F1 accepts, Tab next column, "duplicate number" is refused per
message file). Next form made no visible change. Save: `Save as what spec ?`. Get/Delete/List of specs: not tried.

**5. Report > Generate**: `Please enter the name of the spec file:` -> `Please enter a name for the report file:` ->
`Please set the paper to top of the form. Press [enter] when ready.` -> screen totals:
`Units = 6, Extended Cost = 610.750, Extended Weight = 202.000, Extended Labor = 8.000, Extended Wages = 236.250`
(checked by hand: 5x120.5+8.25; 5x40+2; 5x1.5+0.5; wages = units x labour x wage of the grade).
The `.BRP` file is plain 80-column text (CR LF, form feeds): headings, date, then the columns split over three
"pages". Report > Print `myrep`: same paper prompt, then returned to the menu (no printer here to show output).
Report > List: `There is a total of 1 Report file(s).` with time; date column blank. Delete and dRive: not tried.

**Filer**: List > Tables shows paths and every table with its type (Count, Description, Labor, Match). dRives shows
and edits the pathnames: Count tables `\vcad53\vbm\report\`, Descrip, Labor, Match `\vcad53\vbm\tables\`, Drawings
`\vcad53\v2d\draw\`, Libraries `\vcad53\v2d\lib\`. Filer > Delete (menu: Match Count Descript Labor) and List >
Drawings / Libraries: not tried.

**Files**: `.BMT` match, `.BCT` count (in the report folder), `.BDF` description, `.BLA` labour (in tables), `.BSP`
report spec (tables), `.BRP` report (report), `REPT.ERR`. The table files are fixed-width text records behind a
binary header. Copies of ours are in `testdata/` (`MY*`); `MYCOUNT.png` is the count table listed after a restart.

Open: Print of tables and printer codes, sect Info changes, spec Get/Delete/List, Filer Delete, Macro / CPL menus in
BOM (menu files list them; no key to them was seen), a match table loaded from DEMOLIB (error text "No entries were
made from this library" etc. from the message file).

## G11. Main menu, installing, configuration, utilities and translators

Marks as above. Shots: g10/shots main*, en*, em*, d2-d4, mm1, bb*, v1-v4, x1, c1x, c2x, sh*, ou.

### What a person needs
- Install from disks 1-5 (disks 6-10 are samples): `a:install c:` (boot drive is a required parameter, COMMAND.COM must
  be in its root). No serial number, password or key is asked for.
- Start: `VCAD53` at the DOS prompt (`C:\VCAD53.BAT`: `cd \vcad53`, `ega` = the screen driver TSR, `vrun`).
- In DOSBox-X: the installer's own VGA 640x480 choice should need no special machine type (not run here); the 800x600 entry we added needs
  `machine=svga_s3` (see how-to.md). Input device `Microsoft Bus Mouse` works with DOSBox-X's built-in mouse, no
  mouse driver; capture the mouse first. Display list (instant zoom/pan, off as installed): ENVIRO menu 3 >
  `Drafting display list` -> Expanded memory or Virtual memory.

### Main menu (C:\VCAD53\VRUN.BAT + *.MNU screens)
- [x] `D` Drafting (2D): `v2d /l /e\vcad53`
- [x] `M` Modeling (3D): `v3d /l /e\vcad53`
- [x] `B` Bill of Materials: `vbm /l /e\vcad53`
- [x] `O` Output Utilities, `T` Translators, `C` Customization: menus whose items run `vprompt` (below)
- [x] `E` Environment: `enviro`, then a screen `The Drafting system environment is configured to use the following
  peripheral device files:` (input .ovt, output .ovp, plot utility .ovp, screen .com, graphics printer .ovl), `Press
  any key to continue`
- [x] `S` System: DOS shell (`To return to the VersaCAD DESIGN menu type "exit".`)
- [x] `X` eXit to DOS: `Exit VersaCAD Design (Y/N) ?`

### Output Utilities, Translators, Customization (tried with a good VPROMPT.EXE)

`VPROMPT.EXE` asks a few questions, shows the command it built as `C> ...`, runs it, `Strike a key to return to
menu`. An empty answer takes the default in [brackets]. All prompts below are from the program's own strings; tried:
F1 plot to a spool file, DXF F1, Uncrunch menu (F6).

**Output Utilities** (F1-F7, Q):
| key | job | asks |
|---|---|---|
| F1 | 2D drawing to a plotter | drawing name; plot spec name [full paper plot]; pen velocity [fastest]; spool file name [direct plot]; paper size [A]; `Check the plotter paper and strike a key when ready` |
| F2 | 2D to dot matrix printer | drawing, plot spec, spool file, paper size |
| F3 | 2D to laser printer | drawing, plot spec, `Align the drawing for a portrait print [y]?`, `Enter number of copies [1]?`, spool file, paper size |
| F4 | spool file to serial port | spool file name; `Enter the serial communications port [com1:]` (runs `vspool`) |
| F5-F7 | 3D shade file to plotter / dot matrix / laser | shade file name, spool file, paper size, then as the device allows: `Draw hidden line view only [y]?`, `Inverse the shading of the polygons [n]?`, `Shade polygons with solid colors [n]?`, `Trace the polygon edges [n]?`, `Paper alignment (portrait or landscape) [p]?`, number of copies, pen velocity |

Run seen: `vplot \vcad53\v2d\draw\ref1.2d /e\vcad53 /v... /c\vcad53\spool\10.spl /pA` -> `Plotting Utility Program,
Version 5.3 ... Sending drawing ... to spool file ... Work done: 100%`. (The answer typed for velocity is passed on
unchecked.)

**Translators**: `[T] TWGES  [I] IGES  [D] DXF  [Q]`.
- TWGES: F1 2D drawing -> TWGES, F2 3D scene -> TWGES, F3 shade file -> TWGES-shade, F4 shade file -> 2D drawing,
  F5 TWGES -> 2D, F6 TWGES -> 3D scene, F7 TWGES-shade -> shade file. F1-F3 ask `Use the short ... format [y]?`
- IGES: F1 2D -> IGES, F2 3D scene -> IGES, F3 IGES -> 2D, F4 IGES -> 3D object. Exports ask `Use CR character for
  line termination [y]?` and the same for LF.
- DXF: F1 2D -> DXF, F2 DXF -> 2D. Seen: `Enter 2D drawing name:`, `Enter DXF file name [ref1]:`, `C> dlink /d
  \vcad53\v2d\draw\ref1.2d \vcad53\v2d\draw\ref1.dxf`, `Work done: 100%`.

**Customization** (F1-F9, Q): create a menu / message / command file from text, stroke file from a text or drawing
file, uncrunch menu / message / command / stroke file. Asks for full path names; uncrunching asks `Text file's full
path name [display]`. Seen: F6 ran `crunch \vcad53\vbm\vbm.mnu /m /u > \vcad53\bom.txt`.

### The programs in VCAD53\UTILS (on the PATH; run from DOS)

Version 5.3, copyright 1987 Versacad Corporation. Options below are from each program's own messages; run with no
arguments they print a one-line complaint (`Illegal number of parameters`, `Missing option /d or /v for dlink`).

- [x] **dlink** (DXF): `dlink /d <2D drawing> [<DXF>]` export, `dlink /v <DXF> [<2D drawing>]` import. No other options.
- [x] **ilink** (IGES): export `ilink <2D or 3D file> <IGES> /i`, import `ilink <IGES> <2D or 3D file> /d` (both names
  with extensions). `/3` 3D format (a `.3d` scene out, a `.3do` object in); `/Eyy` CR+LF (default), `/Eyn` CR only,
  `/Eny` LF only, `/Enn` neither; `/Bvalue` bytes per IGES line; `/Svalue` sides of a circle in a 3D object.
- [x] **vlink** (TWGES): `vlink <drawing file> [<TWGES>] /t` out, `vlink <TWGES> [<drawing file>] /d` in; `/2` 2D
  (default), `/3` 3D scene, `/s` shade file, `/x` shade file to 2D drawing, `/l` long format (short default), `/o`
  override "bad first record", `/db` debug (record numbers).
- [x] **vplot** `<drawing or shade file> <options>`: "sends drawings to the plotter defined by the environment data
  file". `/?` help, `/v` velocity, `/p` paper size (`/pOTHERl,r,b,t` with limits, e.g. `/pOTHER3.0,6.0,1.0,2.5`),
  `/a` alignment (LaserWriter), `/n` copies, `/s` plot spec name, `/e` environment file path, `/c` create spool file,
  `/t` trace polygon edges, `/h` hidden lines, `/i` inverse shading, `/d` do not advance film or paper, `/f` solid fill.
- [h] **vspool** `<spoolfile> <options>`: `/?`, `/p` port (COM1:-COM4:, LPT1:-LPT3:).
- [x] **crunch** `<source> <target> <options>` / `crunch <source> <options>` (uncrunch): `/?`, `/a` allow any
  character, `/m` menu file, `/o` old (5.1) menu format, `/c` command menu, `/t` strokes from text, `/d` strokes from a
  drawing, `/u` uncrunch (with `/m`, `/c`, `/d`; alone for message/help files; redirect to save). No option = make a
  message or help file.
- [h] **conv3d** `<5.0 3D scene> <5.3 3D scene>` ("Versacad 3D 5.0 to 5.3 conversion program").
- [x] **prelink** (IGES cleanup) `prelink <in.igs> <out.igs> [/eyy|/eyn|/eny|/enn]`: rewrites the line ends; the two
  names must differ.
- [x] **txtdmp** `<files>`: prints a text file with `<CR>` `<LF>` marks.
- Also in VCAD53: `enviro [/e<path>] [/c<path>]` (option letters from the earlier list, not tried), `getch`, `batlook`
  (used by the installer), screen drivers `*.COM`.

Tried this stage (all from DOS, results in testdata): `ilink box3d.3d box3d.igs /3 /i /eyy` and back `/d /3`;
`vlink box3d.3d box3d.twg /3 /t` and back `/3 /d`; `vlink solshd.shd solshd.twg /s /t` and back `/s /d`;
`vlink solshd.shd shd2d.2d /x`; `prelink pre.igs post.igs /eyn`; `txtdmp pre.igs`. Each re-import was opened in the
program and looked like the original (3D: same box and dimensions, read3d.py / read3do.py; shade: same 239 polygons).
`vlink /d` looks for the TWGES file in the current directory unless given a path.

### ENVIRO (environment configuration; `[N]` next menu, `[X]` exit, `[esc]` aborts all changes)

A field is changed by the menu's letter, then `[space],[bs] changes field; [tab], [a..z] skips`, `[enter] accepts`.
- [x] MENU1 `[I] Input Device`: device, notes, port, left/right/bottom border (inches; 1.0, 6.0, 0.0 for a mouse),
  top border calculated. 45 choices.
- [x] MENU2 `[O] Output devices`: Drafting device (port, use hardware features, right/top limit "collected from
  device"), Plot Utility device (`Same as above`), spoolfiles path. 65 plotter/printer choices.
- [x] MENU3 `[S] Screen configuration`: device, port, use hardware features, hardware pan/zoom, Drafting display list
  (none / Expanded memory / Virtual memory), Modeling display list (`Disk`), grid / cursor / menu / border /
  background colour, palette, monitor, print screen device and port. 177 screen entries.
- [x] MENU4 `[D]` Drafting, `[M]` Modeling, `[B]` Bill of Materials environment, each a set of submenus (`[N]` next,
  `[Q]` quit):
  - Drafting 1 Workfile: number of objects 4000, different symbols 100, symbol components 1500. 2 Program file
    pathnames (`v2d.wrk .lib .mes .hlp .hat .trg .fnt .mac .cpl .pat`). 3 User file pathnames: drawings, libraries,
    macros, commands, overlays, fonts, menus, LookUp Tables. 4 Startup files: macro, command, overlay, menu, LookUp
    Table, button.
  - Modeling 1 Workfile: number of points 800, Create environment memory (Expanded memory), use hardware polygon fill.
    Menus 2-4 not opened.
  - Bill of Materials 3 Startup files (macro, command `vbm`, menu `vbm`), 4 Report Printer: port `lpt1:`. Menus 1-2
    (paths) not opened.
- [ ] the `/e` `/c` options of enviro.

**Device lists** (all titles with their driver files: the program's own text (`devices.txt`, not kept here), from ENVIRO.CFG and IODOS.CFG)
- Input: mice: AT&T 6300, HP Vectra, Kraft Micromouse, Logitech C-7/R-5/R-7, Microsoft Serial, **Microsoft Bus**,
  Mouse Systems, SummaMouse, SummaMouse 445, Tandy Digi-Mouse, Torrington Manager; **Keyboard**; digitizers:
  Calcomp 2000/2100/2500/9100, Complot 7000, Geo-Graphics, GTCO, HP (HP-HIL and SketchPro), Hitachi, Houston
  Instrument Hipad/PC Pad/True Grid, Kurta, MUTOH CX, Numonics 2200, Pencept, Summagraphics.
- Plotters: None, Apple LaserWriter (PostScript), AST, AT&T, Benson, Bruning Zeta, Calcomp, C.Itoh, Data Products,
  Enter Sweet-P, HP 7220/ColorPro/7470/7475/7550/7580/7585/7586/DraftPro/DraftMaster/7510 film recorder, Houston
  Instrument DMP and PC 595/695, Imagen, IOLINE, JDL, KMW, LaserMaster, MUTOH, Numonics, Roland, United Innovations,
  Western Graphtec. Printer dumps: HP PaintJet, Tektronix 4696, HP LaserJet, Epson FX-80, JDL, Okidata.
- Screens: 1987 graphics boards from CGA 640x200 and Hercules 720x348 to 1280x1024 (CGA, EGA, VGA, PGA and many CAD
  boards), single or dual screen.

### Installer
- [x] `install.bat`: `[F1] Standard configuration with 640K total memory` / `[F2] Exit`; copies to `\vcad53`; offers
  (F1/F2) to add `files=40` to CONFIG.SYS and `path=\vcad53\utils` to AUTOEXEC.BAT (backups .BAK); runs ENVIRO for
  input, plotter, screen and printer, `[Y]/[N]` to confirm; copies only the chosen drivers; asks `Install the 3D
  Module (y/n) ?` and `Install the Bill of Materials Module (y/n) ?`; disks are asked for as `Master Disk #2..#5`.
- [h] `reinstal.bat` (from disk 1): copies the device drivers again after a change of hardware and rewrites
  `vcad53.bat`. Read, not run.

### The damaged VPROMPT.EXE and the good copy (2026-12-29)
Disk 1 of the WinWorld 5.3 set has 57,824 bytes of noise as `VPROMPT.EXE` (directory date 1987-11-23). A good file of
the same size and date is in a BBS file dump indexed by DiscMaster: item 29988, `wbiz0041.tar/wbiz0041/VERSA-09.ZIP`
(with CRUNCH.EXE and V2D.HLP, both byte sizes matching 5.3),
`https://discmaster.textfiles.com/file/29988/wbiz0040-0049/wbiz0041.tar/wbiz0041/VERSA-09.ZIP/VPROMPT.EXE`.
The downloaded file's CRC-32 `b3eda8bc` matches the entry in the ZIP (which uses the old "reduce" method that
unzip and 7z cannot unpack); SHA-256 `aaf4c97f526d9be3e3682a94ef7cac47293d9193de7ec9f7bd8177313b1e9d73`.
Kept in `~/work/versacad/g10/search/v09/vprompt_dm.bin`, used only in the g10 copy; `original/` and the master
are unchanged. Also seen listed, not downloaded: VersaCAD 5.4 as Teledisk images (`wbiz0026.tar/VCAD54-1..9.ZIP`),
`VCAD547C.ZIP` (ibm0011), `VCAD386A.ZIP` (wbiz0082).
