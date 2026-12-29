# Home Design 3D, evaluation version 2.0 (RiverSoft, 1995): what was explored

## For the writer
The guide is written (`../guide.md`); `review.md` says what was and was not tried. A second session (29 Dec) closed most
open items and corrected four statements below (marked **corrected**).

`[x]` tried to the end, `[ ]` open, **(help)** = only from HDW3D.HLP or README.WRI. Screenshots are in `shots/`.
Screen: Windows 3.1, 800x600. Menu and toolbar positions below are points on that screen.

## Screen
- [x] Title "Home Design 3D - [Untitled 1]", menu File Edit Tools Plan Options Window Help, toolbar, white plan with a dot grid,
  scroll bars, status bar (`Floor 1` | `X: 33.33 Ft  Y: 19.25 Ft` | hint text). `01-start-screen.png`
- [x] Scale on screen at the start: 1 pixel = 1 inch at zoom 1 (12 px = 1 ft); grid dots every 24 in. Origin = top left of the plan.
  Right of the plan a dashed line (page edge).
- [x] Toolbar in 2D, x of each button (y 53): New 14, Open 38, Save 62, Print 86, Undo 118, Cut 142, Flip 166, Paste 190,
  Rotate 214, 3D 246, Pick 279, Scroll 303, Origin 327, Floor 351, Wall 375, Roof 398, Window 422, Door 446, Dimension 470,
  Text 494, Help 526. **The button of the current tool is drawn greyed**, so it looks disabled but is the active one.
- [x] Pointing at a toolbar button shows its hint in the status bar ("Tool to select and edit objects", "Opens windows library").

## File menu (`02-menus.png`)
- [x] New Design Ctrl+N: opens `Untitled 2` over the first.
- [x] Open... Ctrl+O: dialog "Open Design", "List Files of Type" Home Design 3D, lists `deck.hd3 garage.hd3 gazebo.hd3`; all three open
  (`21-sample-garage-open.png`, `23-window-tile.png`). Other types in the program's strings: `Old Home Design 3D *.dg3`, `Costing *.cst`.
- [x] Open Library... Ctrl+L: dialog "Open Library", type `Home Design 3D Library *.lib`, only `furnitur.lib` shipped. `13-open-library.png`
- [x] Close: **closes a changed drawing without asking** (no save question, although the string "%s has been changed. Do you want to
  save it?" is in the program).
- [x] Save Ctrl+S: greyed on an empty design; otherwise refused (text below).
- [x] Save As...: refused (save test).
- [x] Print Preview...: window "Print Preview", a portrait page with the current floor's drawing, one button Ok. `17-print-preview.png`
- [x] Print... Ctrl+P: greyed on empty; refused (save test).
- [x] Print Setup...: dialog "Select Printer" (combo "Printer and port", Ok, Cancel, Setup). Here `Apple LaserWriter II NT on FILE:`,
  which is this Windows installation's printer, not the program's. `18-print-setup.png`
- [x] Costing...: refused.
- [x] Exit Alt+F4: leaves at once, no question.
- Refusal, exact: title "Home Design 3D - Information", text "This feature is only available in the full/registered version
  of this program. Call (913) 651-3201 for help or (800) 391-7582 to order the full version.", button OK. `12-refusal.png`

## Tools and drawing
- [x] Wall: press, drag, release. While dragging: thin line, status `Length: 24.00 Ft`. Result: a filled band 8 in wide centred on the
  line, default cyan, handles at the four corners. The tool stays on. `04-wall-while-dragging.png`, `05-walls-and-floor.png`
- [x] Wall, type Open (set first in Options > Object Attribute > Wall): handles also at mid length. With Pick, dragging the middle
  handle sideways makes a gap (drag from x=240 to 300 on a 24 ft wall gave a gap of 5 ft from the middle). `09-open-wall-with-opening.png`
- [x] Floor/Slab: click each corner, double-click the last. Pale yellow fill, a handle at each corner. **The tool stays on: the next
  click anywhere on the plan starts a new polygon.** Escape does not cancel it, clicking a toolbar button does not either (it only
  adds rubber lines); finish with a double-click, then Ctrl+Z. `20-stray-floor-polygon.png`
- [x] Roof (default Hip/Gable, 3/12, elevation 120 in): drag a rectangle left to right; red outline, ridge up-down, handles at
  corners and ends of the ridge. `06-pitched-roof-selected.png`
- [x] Roof drawn right to left: the ridge runs side to side. `31-roof-drawn-right-to-left.png`
- [x] Flat roof (Options > Object Attribute > Roof > Flat): a red rectangle with corner handles, no ridge (help says dotted outline).
- [x] Dragging a ridge handle: the end of the ridge moved in and the gable became a hip. `32-ridge-dragged-to-hip.png`
- [x] Window tool and [x] Door tool: both refused (evaluation has no window or door library).
- [x] Dimension: drag; a line with arrow heads and the length written by itself above it (`24.00 Ft`). The help says you type the
  measurement; in this version you do not. `10-dimension-line.png`
- [x] Editing a dimension line: **corrected**: a double-click does open the "Dimension" box, as Change Attribute does. Handles at both ends;
  dragging one turns/lengthens the line and the figure follows (`24.33 Ft`).
- [x] Text: click the place, dialog "Text": Text box, "Text font/color" Set, "Text background" Opaque/Transparent (default),
  "Border width" 0, "Border color" Set, Ok/Cancel/Help. `ROOM A` + Enter placed it (serif font, black). `11-text-dialog.png`
- [x] Double-click on a text with Pick: the same dialog with the old text selected.
- [x] Pick: click selects, showing handles. **Corrected:** a click inside a wall's band selects it, and a click or double-click
  anywhere inside a roof selects the roof (over floor and room). Earlier "outline only" was wrong.
- [x] Moving: drag the edge of a wall with Pick (no Scroll tool needed, whatever the help says). Ctrl+Z undoes it.
- [x] Resizing by a handle: **corrected**: works; press exactly on the black square (wall 24 ft to 30 ft).
- [ ] Shift+click (add to selection), Ctrl+click (object underneath) (help).
- [x] Scroll tool: dragging moves the view.
- [x] Origin tool: click; the status bar X/Y are then measured from that point (no origin lines seen, though the help mentions
  them). `24-origin-and-measure.png`

## Edit menu
- [x] Undo Ctrl+Z: menu text names the step ("Undo add", "Undo paste" after a library drag, "Undo rotate").
- [x] Cut and Copy: enabled in the menu with a selection, but refused when chosen. Paste stays greyed.
- [x] Paste From...: refused.
- [x] Copy To... > Upper Floor: copies the selection to floor 2 in the same place. Lower Floor greyed on floor 1.
- [x] Move To... > Upper Floor: the selection leaves floor 1 and appears on floor 2. Menu keys: Alt+E, M, U.
- [x] Flip > Horizontal, Vertical: a selected bed turned over (pillows from top to bottom). Help: walls and roofs cannot be flipped.
- [x] Rotate... / toolbar: the pointer becomes a cross with a curved arrow, status `Angle: 0.00 degrees`; dragging on the object turns
  it in steps of the Options > Rotation angle (45 by default). **The mode stays on and menu shortcuts did nothing while it was on;
  Escape ends it.**
- [x] Change Attribute...: opens the dialog of the selected object (same as a double-click).
- [x] Select All Ctrl+A: handles on every object.
- [x] Delete (Del key): "Home Design 3D - Confirm": "Do you want to delete selected objects?" Yes/No. (The help says a `k` key; not tried.)
- [x] Delete All Ctrl+Del: "Do you want to delete all objects?" `28-delete-all.png`

## Double-click dialogs
- [x] Wall (same fields as the Options one). [x] Library object: "Library Object": Elevation 0 in, Height (bed: 21 in). `16-library-object-dialog.png`
- [x] Floor ("Floor": Elevation, Height, Color Set; `27-floor-dialog.png`). [x] Roof (double-click its outline). [x] Text.
- [x] "Set" beside a colour: the Windows "Color" box, Basic Colors, Custom Colors, Define Custom Colors... `30-color-set.png`

## Furniture library (`14-furniture-library.png`)
- [x] The library is a window at the left: `FURNITUR`. Items: Chair, Glass table, Full Size Bed, Bush, Kid's desk set, Stove - cooktop,
  and the note "These are just a few of the over 150 objects included with the full version of this program. Hundreds more
  objects are also available separately."
- [x] Drag an item from it into the plan and release: a copy to scale, selected. `15-after-library-drag.png`. While the library window
  is active the toolbar is mostly greyed; click in the plan window to draw again.
- [ ] Copy / Select all from the library window's control menu (help).

## Options menu (`03-option-dialogs.png`)
Object Attribute dialogs, defaults (all have Ok, Cancel, Help):
- [x] Wall: Type Close/Open; Thickness 8 in; Elevation 0; Wall height 120; Opening height 84; Color (cyan) Set.
- [x] Floor: Elevation 0 in; Height 0; Color (pale yellow) Set.
- [x] Roof: Type Hip/Gable or Flat; Pitch 3/12 (14 deg), 4/12 (18), 6/12 (27); Elevation 120 in; Height 8; Color (red) Set.
- [x] Dimension: Text font/color Set; Text background Opaque/Transparent; Line color Set.
- [x] Text: as the Text dialog without the text box.
- [x] Undo...: "Undo levels" 16. Range 0 to 16380 (string).
- [x] Rotation...: "Rotation angle" 45. Range 0 to 359 (string).
- [x] Scaling...: "Scaling to a foot": 1/32", 1/16", 1/8" (default), 1/4", 1/2", 1". In metres: 0.25, 0.5, 1, 2, 4, 8 cm (resources).
- [x] Grid > Spacing...: "Grid spacing" 24 in.
- [x] Grid > Type > Solid Line: ruled squares. Grid > Display: hides/shows it. [x] Grid > Align: ends of new walls jump to the grid dots; kept across restarts.
- [x] Tool Bar > Position > Left and Top. [ ] Right, Display. [x] Status Bar: hides/shows it.
- [x] Measure Unit > Meters: status `X: 8.97 M  Y: 7.49 M`; Feet puts it back. `25-metres-toolbar-left-solid-grid.png`
- [x] Measure Area: pointer is a cross with a ruler; drag a box: `W: 12.00 Ft H: 8.00 Ft Length: 14.42 Ft Area: 96.00 Sqr Ft`
  (Length = diagonal). **Corrected:** **Escape ends Measure Area**; while it is on, a click on the menu bar is
  taken as measuring and no menu opens. No add/clear question on the second use. A second box (4 x 4 ft) showed `Area: 16.00 Sqr Ft`, **not a running total** as the help says (once).
- [x] Reset Origin: X/Y measured from the top left again; greyed when already there.
- These Options settings stay for the session, for new drawings too.

## Plan menu
- [x] Floors > Floor 1/2/3: shows only that floor's objects; status bar `Floor 2`. [x] Floor 3: empty plan, status `Floor 3`.
- [x] Mode 2D/3D, Reposition: see 3D.
- [x] Zoom > In 2X / Out 2X: the pointer becomes a magnifier; each click on the plan zooms 2x about that part, and the mode stays
  on (two clicks = 4x) until Escape. No toolbar buttons for it, though the help lists them.

## 3D (`07-3d-view.png`)
- [x] Press the 3D button: the pointer is an eye. Press on the plan where you stand, drag the way you look, release; the view draws
  in a few seconds. In 3D the toolbar is: New, Open, Save, Print, Flip, 2D (152,53), eye = Reposition (174), Help, then
  turn left (238), forward-left, back-left, step left, forward (334), back, step right, back-right, forward-right, turn right (454).
- [x] Keys: Up/Down forward/back, Left/Right sidestep, Home/PgUp forward-left/right, End/PgDn back-left/right,
  **Ctrl+Left/Right turn** (the help says Shift; Shift with an arrow moved the view only slightly, as did Ctrl+Shift+Left/Right:
  by the key table these are small steps and small turns).
- [x] Vertical scroll bar: changes the viewing height a step per page click.
- [ ] Horizontal scroll bar. [ ] Right button or Escape stops a long drawing (help).
- [x] In 3D the Edit menu still offers Copy, Move To, Copy To and Undo; Options lacks Object Attribute. 2D button returns.
- [x] Furniture shows in 3D as solid shapes (bed with pillows). `29-furniture-in-3d.png`

## Window menu
- [x] Tile: windows side by side. `23-window-tile.png`. [x] Close All: closes everything, no questions.
- [x] Cascade (`35-cascade.png`). [ ] Arrange Icons (no minimized window tried). Open windows are listed at the bottom of the menu (`02-menus.png`).

## Help menu
- [x] Contents: Windows help "Expert Home Design 3D Help" (Menu Commands, QuickStart, Basics, Using the Toolbar Buttons).
  `22-help-contents.png`
- [x] Customer Service: "Call RiverSoft at (913) 651-3201 for help or (800) 391-7582 to order the full version." The menu calls it
  Customer Service; its hint string says "Display listing of the Expert product line".
- [ ] QuickStart, Using Help (their topics are in the help text).
- [x] About Home Design 3D...: "Home Design 3D (R) Evaluation Version 2.0, Copyright (C) RiverSoft 1995. All Rights Reserved." Ok.
  `19-about.png`. [ ] Credits button (resources).

## Second session, other facts
- A wall is drawn to one side of the dragged line (left to right: above it; clockwise round a room: outside).
- Settings are written to `C:\\WINDOWS\\HDW3D.INI` on exit and survive restarts. The colours of a new installation are pale cyan
  walls, pale yellow floor, red roof; wall type Close; roof Hip/Gable 3/12.
- F1 tried twice more in 2D: no window. Help > Contents works.

## Messages the program holds (from its string table, not all seen)
"Not a Home Design file!", "Unknown file format!", "Error when opening or reading from file!", "%s has been changed. Do you want to
save it?", "Do you want to delete selected objects?", "Do you want to delete all objects?", "There is nothing to print!",
"Maximum number of windows opened. Unable to open another!", "Some undo information may be lost. Continue?", range messages for
grid spacing, rotation angle, undo levels, thickness, elevation, height, opening height.
