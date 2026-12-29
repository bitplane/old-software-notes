# tbxCAD 2.23 demo (Atari ST): explored, 29 December 2026

## For the writer
(updated by the finish stage, third session; its results are marked "F")
**Tried to completion:** everything the second session listed, plus F: Line Polyline, Vertical, Angled, Perpendicular, Parallel (Offset), Tangent (point to circle), XY, Join; Trim to Corner and to Intersection; Files New; Zoom All; the Trim, Tangent, Zoom and Specific Location menus.
**Only from help or the program's strings:** Trim to Length / Specific Loc, line Break, the arcs except a Fast Arc clicked blind, Open Ellipse, Rotate result, Mirror, Scale, Project, Move to Layer, layers beyond the working layer, grid, line style and thickness, other dimensions and Edit Dim, label move/edit/delete/parameters, Specific Location in use, hatch spacing/angle/delete, blocks, Zoom IN/OUT/Scale/Default, pans, Calculator sums, Purge, High-Lite, Display "Not Visible" entries.
**Printing:** the demo has no print entry in any menu; the help says the print functions are in a separate utility that is not included.
**Traps:** as below, plus F: the Panic trap after Trim.

### F: results (pictures sheet `finish-*.png` in shots/)
- Pop-up ("magic") menus drag along with the pointer when it leaves them. The program often puts the pointer back after a choice.
- While drawing, X/Y at top right are measured from the LAST point digitized (click (100,0) after (0,0) reads 100.0, 0.0); ANGLE and LENGTH appear at the bottom right while a line is stretched.
- Polyline: clicks chain; prompt `Press:  Left Button==> Digitize  Right Button==> Exit`; right button returns to the LINE menu.
- Vertical: `VERTICAL: Starting from what point?  Right Button ==> Exit`, `Enter the length of the line...` 80 Return (a click here gives the length too), `In which direction is the line to be drawn?`; then asks for the next start.
- Angled: `ANGLED LINE : starting from what point?`, point, `Specify Angle Desired ( Keyboard Entry / Digitize)` 100 Return, `What is the length of the line to be drawn:` 60 Return; no direction question. 100 = anticlockwise from the right.
- Perpendicular: `Insert line perpendicular to... (select line with mouse). Right Button==>Exit` (line turns dotted), `Starting from what point?`, length, direction. A right click at the length prompt is taken as a length.
- Parallel: `Insert line parallel to (select line with mouse).`, box `Standard` / `Offset`; Offset: `Enter the Offset value to be used to draw the Parallel line:` 30 Return, then click the side; same length as the original.
- Tangent: `Select on which circle, ellipse or arc a tangent is to be created...` click it, then menu `TANGENT:` `circle to circle`, `digitize on circle or ellipse`, `point to circle`, `point to ellipse`. point to circle: `Select point where tangent is to begin...`; two marks appear; `Select which point to use for tangent ...` click near one.
- XY: `XY or xy :Enter first coordinate pair (ie.X5 Y13)-->` X50 Y-100 Return, `Enter second coordinate pair (ieX66 Y23)-->` x100 y-50 Return: capitals absolute, small letters relative to the first point; then the LINE menu.
- Join Entities: `Select first entity, of two, that will be joined...`, `Select second entity that will complete the joining...`: on two lines that did not meet it drew a new line between the two places clicked (once).
- Trim menu: `Main Menu, Previous Menu, Trim to Intersection, Trim to Length, Trim to Corner, Trim to Specific Loc`.
  - Corner: `Digitize First Line to be Trimmed to a Corner or Right Button to Exit.`, `Digitize Second Line to be Trimmed to a Corner...`: two lines that did not meet were lengthened to the corner.
  - Intersection: `Select line to be trimmed ...`, `Select second entity in intersection...`, `Select section to be trimmed...` (that part goes), `Use Left Button to Select another line for Trimming, or Right to Exit`. Same line twice: `Intersection not possible. Same entity selection.`
  - **Panic trap:** twice EmuTOS `Panic: Address Error` (same pc) after using Trim to Intersection, leaving with the right button and Main Menu (second case: after the "Same entity" message; first: on then picking a line for Trim to Length). The drawing is lost.
- New: `Create a new drawing?` YES/NO; then with a changed drawing `Warning!!! Changes have been made to this drawing. Do you wish to save the changes?` YES/NO; NO clears the screen.
- Capture box: prompt `Select Type of Capture Desired...`, `WINDOW` / `DIGITIZE`.
- Specific Location menu (menu bar while drawing): `Intersection, End Of Entity, Relative To Loc, Last Specific Loc, XY, Digitize Point, Tangent To Arc, Centre Of Entity, On Entity`.
- Zoom menu confirmed; Zoom All fits the drawing. Display > Edge Panning Off shows a tick and stops the view moving.
- Not reached: Rotate, Mirror, Scale (the driver's `home` dropped a menu on the way and spoiled the run; `drive.py` now goes home along the bottom and left edges).

### Traps
1. **Do not use Esc**, although the help says it aborts a command. Twice the program died afterwards: Esc at the `LINE` menu, then `Tools > Rectangle`, gave EmuTOS `Panic: Address Error`; Esc at `Enter the length of the line...`, then the menus, the same. Leave with `Main Menu` or the right button. Not checked on original TOS.
2. No saving: a drawing made in the demo is lost. `Save`, `Block Save` and `METAfile` show only the About box.
3. To get your own drawing in: DXF, then `TBX_DXF.PRG`, then `Files > Load`. **The converter drops each file's first TEXT** (put a throw-away one first) and **carries empty entries over into the next conversion** of the same run (convert one file per start). More in `format.md`.
4. **Edge panning:** the view moves when the pointer is pushed to a screen edge (seen; `Display > Edge Panning Off` is the switch; whether one click turned it off in our test is unclear).
5. One `Panic: Address Error` after `Setup > Grid Options > Show Grid` in the first session: seen once, possibly from clicking while the program was still starting. Not retried.
6. Scripts: the program moves the pointer back after many pop-up choices (see `how-to.md`).

### Order of clicks
Positions are Atari screen pixels. Menu titles at y=8: Files 90, Tools 145, Edit 200, Setup 260, Extras 310, Display 400. A pop-up menu opens at the pointer; with `Main Menu` first, it is at pointer+(50,10) and the entries follow every 16 (a separator takes one). Two-entry boxes (`WINDOW/DIGITIZE`, `DRAG/DIGITIZE`, `PROCEED/CANCEL`, `MORE COPIES/CANCEL`, `Continue/Modify Bezier`): first at +(30,10), second +(30,26). The right button ends a command; in most tools that brings the tool's pop-up back, where `Main Menu` leaves.

| command | clicks and prompts (exact, spelling as shown) |
|---|---|
| Rectangle | `Tools > Rectangle`; `Digitize one corner of Rectangle...(Right button to Exit)` click; `Digitize opposite corner of Rectangle...` click; asks for the next; right button ends |
| Polygon | `Tools > Polygon`; `Select type of Polygon :` pick; `Digitize center of Polygon...`; `Now digitize where one of the corners will be located...`; then back to the main menu |
| Fast Circle | `Tools > Circle > Fast Circle`; `Digitize center of circle...`; `Now digitze radius of circle...`; circle menu returns |
| Standard Circle | `... > Standard Circle`; `Enter center of CIRCLE...` click; `Enter length of radius...` type, Return |
| 3-Point Circle | `... > 3-Point Circle`; three clicks (`Digitize second point...`, `Digitize third point...`) |
| Break Circle | `... > Break Circle`; `Select circle or arc to break...` click it (turns dotted); `Select location of break ( or type number for equal # of divisions)...` type `4`, Return; `Where is the first break to occur...` click: four arcs |
| Fast Arc | `Tools > Arc > Fast Arc`; `Digitize center of arc...`; `Digitize where arc is to begin...`; `Now digitze end of arc...` |
| Fast Ellipse | `Tools > Ellipse > Fast Ellipse`; `Digitize center of ellipse...`; `Digitize horizontal axis of ellipse...`: this one click gives both half-axes (a corner of the box round the ellipse). Level with the centre: `Ellipse not specified correctly.` |
| Closed Ellipse | `... > Closed Ellipse`; `Specify center of Ellipse...` click; `Specify horizontal axis...` 50 Return; `Specify vertical axis...` 25 Return; `Enter Slope of major axis (degrees):` 30 Return |
| Bezier | `Tools > Bezier` (no menu first); `Enter starting point of bezier...Right Button ==> Exit` click; click the END point; `Enter first control point of bezier...`; `Enter last control point of bezier...`; box `Continue` / `Modify Bezier`. Modify: `Digitize control point to be modified...` click near one, the curve follows, click to drop it |
| Fillet | `Tools > Fillet`; `Select (digitize) first line to bracket fillet...`; `Select (digitize) SECOND line to complete fillet...`; `Enter radius of fillet...` 20 Return; lines are trimmed and the arc drawn; right button ends |
| Horizontal line | `Tools > Line > Horizontal`; `HORIZONTAL: Specifiy starting point.  Right Button ==> Exit.` click; `Enter the length of the line...` 80 Return; `In which direction is the line to be drawn?` click that side |
| Capture (Edit, Xhatch) | box `WINDOW` / `DIGITIZE`; `Enter top left corner of Window...`; `Enter bottom right corner of Window...`; what is taken turns dotted |
| Delete | `Edit > Delete`, capture, `Proceed With Deletion ?` `PROCEED`. A dotted ghost stays on screen. `Extras > Undo` brings it back |
| Copy | `Edit > Copy`, capture, `Select Type of Copy Desired...` `DRAG` / `DIGITIZE`; DRAG: `Click on LEFT button to complete copy...` click (the pointer holds the lower right corner of the block); `Do you wish Another Copy ?` `MORE COPIES` / `CANCEL` |
| Move | the same: `Select Type of Move Desired...` DRAG; hand pointer; `Click on LEFT button to complete move...` |
| Rotate | `Edit > Rotate`, capture, `Select a center of rotation for the captured block...` click; `Enter degrees of rotation (counter clockwise):` 90 Return; `Do you wish to delete the original?` `PROCEED` / `CANCEL` |
| Label | `Tools > Label > Insert Label`; `Digitize where Label is to be Placed...` click FIRST; `Enter Label to be Inserted.  Press Right button to Exit.` type, Return: the text starts at the click, to the right and above it. A click then brings the Label menu back |
| Dimension | `Tools > Dimension`: menu bar `DIMENSIONING  Insert Dim  Edit Dim  Extras` (Insert Dim x=195, Edit Dim x=290). `Insert Dim > Angled`: `Select where ANGLED DIMENSION LINE is to begin...`; `Where is the ANGLED DIMENSION LINE to end...`; `Digitize where DIMENSION will be placed...` |
| Xhatch | `Tools > Xhatch > Enter Xhatch`, capture the closed outline with WINDOW; `Capturing...`; hatch drawn |
| Working layer | `Setup > Layer Options > CHANGE working:0`; `Enter New Working Layer:` 1 Return; the menu bar shows `Layer: 1` |
| Point to Point | `Extras > Measure > Point to Point`; `Specify starting point of measurement:` two clicks; `The distance measured is 200 units.` |

Pictures (in: `draw-*.png`, `line-menu-horizontal.png`, `arc-ellipse-menus-bezier.png`, `edit-*.png`, `label-*.png`, `dimension-angled.png`, `xhatch.png`, `layer-options.png`, `zoom-menu.png`, `measure.png`, `extras-menu-status.png`, `block-load-about.png`; first session: `menus.png`, `submenus.png`, `line-menu.png`, `commands.png`, `dxf-converter.png`; loaded drawings in `../testdata/*.png`. In `edit-rotate.png` some frames were taken before the screen had caught up.

## The screen
[x] Menu bar `Desk Files Tools Edit Setup Extras Display`, then a box showing the line style, a box `| ⇧ |` (help: move the pointer to the arrow to pan upwards without dropping a menu) and `Layer: 0`. Black prompt line at the bottom, starting `>`; when idle it shows the folder or file, e.g. `\TBX\LINE.TBX`. Small `+` = origin; the larger cross is the pointer (an arrow or a hand at some prompts).
[x] While a command runs, the menu bar changes to `Desk  Specific Location  Extras` and shows the pointer as `X: -175.0  Y:  153.0`. Desk then holds only `About tbxCAD`.
[x] Pop-up menus appear at the pointer, with `Main Menu` first and highlighted. A click beside one takes the highlighted entry or moves the box (both seen), so click on the entry.
[x] Small `+` marks stay at circle, arc, polygon and Bezier points.

## Start
[x] Box: `tbxCAD / Demo Version: 2.23 / programming by Tony Biasutti / (c) tbxEngineering 1992, 1993 / Full version and manual available from ABC Solutions (416) 824-8484 or ask your Atari retailer. / Duplication of Demo Permitted`. A click closes it. While loading the prompt line shows `Opening file draft.dat` (and normfont.dat, from strings).
[ ] Strings: needs medium or high resolution ("This Application Needs |Medium or High Resolution| Screen Setting."); `Warning: Font file too large. Some characters may be lost.`

## Desk
[x] `About tbxCAD`: the start box again
[ ] `Accessories` (string: `Desk Accessories Not Available | on this Resolution.`)

## Files
[x] `New` (F; string: `Create a new drawing?`; changed drawing: `Warning!!!|Changes have been made to this|drawing. Do you wish to save|the changes?` YES/NO)
[x] `Save`: About box only, nothing written (`../try/save-refused.png`)
[x] `Load`: file selector, `Select file to be Loaded:` `*.TBX`; type a name, Return. Loading replaces the drawing; the view is then the default, not fitted. String: `Not a tbxCAD file.`
[x] `Block Load`: selector `\TBX\*.BLK`. No `.BLK` file exists and `Block Save` is refused, so symbols (blocks) cannot be made in the demo. Placing one: only strings (`Select Type of Block Placement Desired...`, `Do you wish more copies?` More Copies / Done)
[x] `Block Save`: About box only
[x] `Save Settings`: writes `TBXCAD.DEF` (87 bytes) without asking (string `Saving settings...`)
[x] `METAfile`: About box only
[ ] `Quit`: asks `Are you sure you|wish to quit tbxCAD` YES/NO (dialog seen in save test)

## Tools
`Line`: `Select Option for LINE insertion:`; the menu, exact: `Main Menu, Simple, Polyline, Horizontal, Vertical, Angled, Perpendicular, Parallel, Tangent, XY`, separator, `Join Entities, Break, Trim` (entries at y=41 (Main Menu), 57, 73, 89, 105, 121, 137, 153, 169, 185, then 217, 233, 249 when opened from the menu bar)
[x] `Simple`: `Select start point of line...  Right Button ==> Exit`, two clicks; right button goes back to the LINE menu. (End prompt `Select end point of line...`, from strings.)
[x] `Horizontal`: see the table; 80 gave an 80-unit line to the clicked side.
[x] `Polyline` (F)  [x] `Vertical` (F)  [x] `Angled` (F)  [x] `Perpendicular` (F)  [x] `Parallel` (F)  [x] `Tangent` (F)  [x] `XY` (F)  [x] `Join Entities` (F)  [ ] `Break`  [x] `Trim` (F: Corner, Intersection)
From strings: Vertical/Angled ask as Horizontal does; Angled `Specify Angle Desired ( Keyboard Entry / Digitize)`; Parallel `Type of PARALLEL entry:` with `Offset` (`Enter the Offset value...`, `Digitize where the Parallel line is to be drawn.`); XY `Enter first coordinate pair (ie.X5 Y13)-->`; Break `Break to Length`, `Break to Specific Loc`, `Break Equally Divided`; Trim `Trim to Intersection`, `Trim to Length`, `Trim to Corner`, `Trim to Specific Loc`; Tangent `circle to circle`, `point to circle`, `point to ellipse`.

[x] `Rectangle`: see the table. Help also mentions fast and standard rectangles; no such menu appeared.
[x] `Polygon`: menu `Main Menu, Triangle, Square, Pentagon, Hexagon, Octagon, User Defined`. [x] Hexagon tried; centre gets a mark. [ ] the others (string `Enter the number of sides...`)
`Arc`: menu `Main Menu, Fast Arc, Standard Arc, 3-Point Arc, Break Arc, Trim Arc`. [ ] `Fast Arc` (clicked through, result hidden)  [ ] `Standard Arc` [ ] `3-Point Arc` [ ] `Break Arc` [ ] `Trim Arc` (strings: centre, radius, `Where is the arc to begin...`, `...to end...`)
`Circle`: menu `Main Menu, Fast Circle, Standard Circle, 3-Point Circle, Break Circle`. [x] all four (table). After the break the four arcs stayed drawn dotted until the end of the test.
`Ellipse`: menu `Main Menu, Fast Ellipse, Closed Ellipse, Open Ellipse`. [x] Fast [x] Closed [ ] Open (strings: start and end angle). A failed Fast Ellipse left a flat line on screen.
[x] `Bezier`: table. No menu before the first curve.
[x] `Fillet`: table. String: `Lines are parallel, fillet not possible.`
`Label`: menu `Main Menu, Insert Label, Move Label, Delete Label, Edit Label, Alter Label Para.`, separator, `Height     : 12`, `Rotation   : 0`, `Font Type  : Normal`, `Font Modify: None` (strings: or Draft; or Skewed). [x] Insert [ ] Move [ ] Delete [ ] Edit [ ] Alter
`Dimension`: [x] the first session saw `Do you wish tbxCAD to select the optimum dimension height for your current drawing?` Yes/No; with `MIXED.TBX` loaded it did not appear (twice). `Insert Dim` menu, exact: `Parallel, Horizontal, Angled, Vertical`, separator, `Radius, Diameter, Angle` (y = 33, 49, 65, 81, 113, 129, 145).
  [x] `Angled` between the ends of the 200-unit line: `200.00`, arrow heads, dash-dot extension lines. [ ] the other six.
  `Edit Dim` (strings only): [ ] `Height` [ ] `Arrow Size` [ ] `Arrow Direction` [ ] `Follow Line` [ ] `Auto/Non-Auto Loc.` [ ] `Scale Dimensions` (`Inches to Millimeters`, `Millimeters to Inches`, `Feet to Inches`, `Inches to Feet`, `User defined Scale`, `Restore Original Scale`) [ ] `Delete` [ ] `Move` [ ] `Fix` (decimal places). Extras in this mode (strings): Redraw, Zoom, Zoom All, Pan, Measure; `Main Menu`.
`Xhatch`: menu `Main Menu, Enter Xhatch, Delete Xhatch, Xhatch Spacing: 20, Xhatch Angle  : 45` (help: -90 to +90). [x] Enter: a circle filled with 45° lines, 20 apart; the outline shows dotted; menu returns. String: `Select area to be filled.  Must be totally enclosed.` (not seen). [ ] Delete [ ] Spacing [ ] Angle

## Edit
[x] Capture by `WINDOW`. The label was taken when its start point was in the window although the text reached beyond it (seen once). Help: a window takes only entities wholly inside.
[ ] Capture by `DIGITIZE` (`Press LEFT button to select entity(s) - RIGHT to end`, seen first session)
[x] `Copy` (DRAG; [ ] DIGITIZE, strings `Select an origin for the copy within captured block...`)
[x] `Move` (DRAG)
[ ] `Move to Layer` (`Enter new layer for captured block of entites:`, `Do you wish to make layer # visible?`)
[x] `Delete`
[ ] `Rotate`: table; after `CANCEL` (keep the original) no rotated copy could be seen, not repeated. Strings also name `Single Rotation` / `Multiple Rotation`; that box was not caught in a picture.
[ ] `Mirror` (`Insert mirror (line)...`): only the capture box seen
[ ] `Scale` [ ] `Scale X` [ ] `Scale Y` (`Enter Scaling factor:`; `Delete Original Entities?`)
[ ] `Project` (`Select focus for Projection...`, `Do you wish projection rays to be shown?`)

## Setup
`Line Style`: [ ] six styles, drawn in the menu (solid ticked, dashed, dotted, dash-dot, wide-spaced dashes, dash-dot-dot) and [ ] `Line Thickness` (`Enter new line thickness value (1 to 15) :`)
`Grid Options`: [ ] `Show Grid` [ ] `Snap ON` [ ] `Grid Spacing: 10` (string `Grid too small to show`)
`Layer Options`: `Select Layer Option...`; menu `Main Menu, INSTALL visible layer, INSTALL active layer, REMOVE visible layer, REMOVE active layer, CHANGE working:0, VIEW layer status`
  [x] `CHANGE working` (the entry then reads `CHANGE working:1`; the menu comes back)
  [ ] `INSTALL active`: only its prompt `Enter layer number for Active Status (Enter -1 for all layers):`  [ ] the rest. Help: up to 254 layers; visible but not active layers cannot be edited.

## Extras
Menu, exact: `Zoom, Zoom All, Zoom Default, Vector Pan, Window Pan [Help], Measure, Redraw [Clr Home], Undo [Undo], Calculator, Status, Purge System, High-Lite Entity` (y = 31, then every 16).
`Zoom`: `Select Zooming Action:`; menu `Main Menu, Zoom IN, Zoom All, Zoom OUT, Zoom Scale, Zoom Default, Set Default`. [ ] `Zoom OUT` asks `Enter top left corner of Window...`; we gave the second corner with the right button and the drawing was then off the screen. [ ] the others
[x] `Zoom All` (the main entry): fits the drawing to the screen.
[ ] `Zoom Default`  [ ] `Vector Pan`  [ ] `Window Pan [Help]`
`Measure`: `Select type of measurement desired:`; menu `Main Menu, Length of Line, Horizontal Distance, Vertical Distance, Point to Point, Angle Between Lines, Fix` (help: Fix = 0 to 8 decimals). [x] `Point to Point`. [ ] the others
[ ] `Redraw [Clr Home]`
[x] `Undo [Undo]`: brought back a deleted circle; `Actions` then 0. After a Break Circle one Undo changed nothing visible (once). Help: repeatable without limit.
[ ] `Calculator`: opened only: keys 0-9 . = + - * / AC, a square root key, two other symbol keys and a display. Help: also both mouse buttons at once.
[x] `Status`: box `ITEMS  Entries  [Max]`: `Lines, Circle, Ellipse, Bezier, Dimension, Labels, Actions`. Empty drawing: all 0, maxima 33210 / 11070 / 3690 / 369 / 1845 / 1845. `Circle` counts arcs too. After loading a converter file without dimensions, `Dimension` shows `-1`. A click beside the box closes it.
[ ] `Purge System` (string: `System purged of deleted entities. No undo possible.`)
[ ] `High-Lite Entity` (`Digitize entity to be highlited...`, shows `Entity Type:` `Layer No:`)

## Display
Menu seen: `Labels Not Visible, Xhatch Not Visible, Dims Not Visible, Edge Panning Off` (y = 31, 47, 63, 79). [ ] none checked for effect. Help: with edge panning the view moves when the mouse is pushed to an edge.

## Specific Location (while drawing; help: also the space bar). None tried
[ ] `Intersection` [ ] `End Of Entity` [ ] `Relative To Loc` (X,Y or polar R,0) [ ] `Last Specific Loc` [ ] `XY` (`Enter X,Y (Absolute X23 Y14) or x,y (Relative x-23 y16):`: capital X Y absolute, small x y relative) [ ] `Digitize Point` [ ] `Tangent To Arc` [ ] `Centre Of Entity` (help: mid point of a line) [ ] `On Entity`

## Keys (help, `TBX_CAD.TXT`)
[ ] Undo, Clr Home (redraw), Esc (abort: see trap 1), arrow keys (move the view), Space (specific locations), Help (window pan), both mouse buttons (calculator).

## Price and ordering (help)
$69 Cdn or $59 US plus $5; ABC Solutions, 4040 Creditview Road, Unit 11-151, Mississauga, Ontario L5C 3Y8. The full version prints through a separate utility (Epson 9/24 pin, or GDOS) and writes GEM METAfiles (needs GDOS).

## Write stage (third session)
Guide written (`../guide.md`); what was checked afterwards is in `review.md`. New results: `[x]` Show Grid (dots, ticked; no crash), Line Style menu seen (headed Main Menu), VIEW layer status (`LAYER STATUS`, `0 VA`), Insert Dim Horizontal, dimension-bar Extras (`Main Menu, Redraw, Zoom, Zoom All, Pan, Measure`), Zoom Default (returns to the start view), Measure menu and Fix prompt, Load of OFFICE, TRAIN, BEV_GEAR, Quit box.
