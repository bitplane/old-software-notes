# FloorPlan Plus: what was explored (two explore rounds, 29 Dec 2026)

## For the writer
**Read:** `how-to.md`; then take the texts out of the program (commands there): the 2.0 help has 175 topics and covers
every tool, the 2.0 PDF User's Guide (3,300 lines) the same with a tutorial and glossary, the 1992 help 106 topics with
one per command. Work folder `work/` has them already. Help says "Dream House", `.dh2`, a 3D viewer and roof editor:
2.0 writes `.FP2` and has **no** 3D or roof command in its menus (the strings and a "View Floorplan in 3D" dialog are
left in the EXE; so are "Load 3D Symbol" texts).

**Tried (2.0), two rounds:** all drawing tools; save, open after restart; DXF, metafile, estimator, materials export;
select, move, copy, paste, cut, delete, undo, redo, rotate, scale, flip, adjust lines, edit text, adjust walls, send to
back / bring to front, convert lines to walls; symbol libraries (create, rename, delete, save symbol, load, edit
dialog, delete symbol, break, catalog, import a 1992 library); default style lists, adding and deleting a style; option
boxes of stairs, spiral stairs, railing, door, window, wall; layers, levels, view scale, grid, snap, zooms, status
bar; bars and tool bar; measure area; reference point; print to a PostScript file.
**Tried (1992):** line, wall, save, reopen after restart, DXF export.

**Seen in the menu, not tried (2.0):** File > Close, Import DOS drawing / DOS library, Load and Save default styles,
changing Preferences; Help > Contents and Using help; choosing another maximum drawing size; Printer setup beyond the
first box; print with "Selected area", a 1"= scale or colour; Dynamic text sizing; Shift+click multi-selection and
Shift proportional scaling (help only); Edit button on a saved symbol's options was opened but nothing changed.
**Not tried (1992):** everything beyond the lines above.

**Writer's pass (29 Dec) added** (details in `review.md`): Load default styles clears the drawing; Save default
styles, Edit... on a default style, Preferences (fractions, cursor, backup minutes, metric; kept in `FP2.CFG`),
Dynamic text sizing, File > Close, Space/Enter while drawing a wall all tried. Levels: DXF holds one level; print
and metafile from level 2 include level 1's walls; "All levels" works in the materials list. 1992 DXF export
**does** ask All/Visible layers (the line below saying otherwise is wrong). Double-click does not close a filled
shape (seen twice). Paste leaves the copy on the cursor until a click.

**Behaviour worth telling the user (tried):**
- Moving: click or drag an object, then it follows the cursor ("MOVE: Move to desired location") until you click.
- Paste drops the copy centred on the cursor (Ctrl+V with the cursor over the spot; the Paste button also is there but
  was not seen to work from the ribbon, because the pointer is then on the ribbon).
- Selecting a single object by clicking often missed (a triangle's edge, a placed door); a drag box round it worked
  every time. Straight after placing a door or window it is selected, and Edit... opens its options.
- Each building level shows the walls of lower levels in grey; lines on other levels are not shown, and DXF export and
  printing from level 1 (both "All layers") left out the line on level 2. So export each level separately (inference).
- "Layers" means kinds of object. Unticking Walls also greys out Doors and Windows. The setting stays until View All.
- Send to back does work, but between two shapes of the same colour you cannot see it.
- A symbol library is one `.LIB` file in the program folder; copying one in makes it appear in Load symbol (tried with
  ours, after a restart). "Import > Floorplan Plus/Windows library" reads 1992 `.WOL` files, asks for a new `.LIB`
  name, and says "Library imported successfully." (tried with `F1.WOL`).

**Traps found:** file names over 8 characters do nothing on Enter, without a message. A click for a door must be on the
wall itself, which lies to one side of the line you clicked when drawing it. Stairs, wire, text: click, move, click
(dragging did not finish the wire or the stairs). Open zooms to the drawing's extents, so Ctrl+O gives some room.
The default style list boxes (File > Edit default styles) do not close on Escape: use their OK button.

## 2.0: screen
Menus File, Edit, Draw, Options, Symbols, View, Help; ribbon (top), style bar (style name, Color, Line, Fill, Edit...),
tool bar (left), status bar with H (help) / S (status) buttons. S shows `L:01`, `1" = 8'`, `Grid: 1'`, Snap, View.
H shows the current prompt, quoted below. Title: `FloorPlan Plus 2.0 - name.fp2`. About box: "FloorPlan Plus for Windows
2.0, By IMSI, Copyright (c) 1995" (`shots/about.png`). 16 colours in the Color list.

## Draw (each saved as the testdata file named; picture `../testdata/reopened/NAME.png`)
- [x] Wall (WALL): "WALL: Set start point (LEFT) or reference point (RIGHT)"; "Set end point, SPACE=Flip, ENTER=Enter wall,
  Length: 17'"; with auto dimensioning on, "Set location of dimension line, ESC to abort". Tool stays on. Two walls end to
  end join at the corner (WALLCORN). Enter/Space not tried.
- [x] Door (WALLDOOR): "DOOR: Click on a wall", then "MOVE: Move to desired location", click. Default "Door : Int. Left
  Hinge 2'8\"". The wall is broken and a swing arc drawn.
- [x] Window (WALLWIN): same way; default "Window : Double Pane 6'".
- [x] Wire & Pipe (WIRE): "Set end point, Length: ..."; default "PVC Pipe".
- [x] Area (AREA): "AREA: Set points with (LEFT), close with (RIGHT), ESC to abort"; default "Carpeting".
- [x] Line (LINE): two clicks. "LINE: Set start point (LEFT) or reference point (RIGHT)".
- [x] Rectangle (RECT): two opposite corners.
- [x] Polygon (POLY, POLY6): centre, then a corner. Default 5 sides.
- [x] Arc (ARC): centre, start, end.
- [x] Circle (CIRCLE): centre, radius point. [x] Ellipse (ELLIPSE): centre, then a point giving half width and height.
- [x] Filled shape (FILL): points, right click closes ("FILLED SHAPE: Set points with (LEFT), close with (RIGHT)"). Help
  says double-click; a double-click did not close it here (seen once). Came out solid with the default Fill then shown.
- [x] Freehand (FREEHAND): "Press and hold (LEFT) to draw".
- [x] Text (TEXT, TEXTVERT): base point, direction point ("TEXT: Set text direction"), box "Enter text" OK/Cancel/Help,
  Enter. With Dynamic text sizing on there is a height click in between (help, strings); it was off.
- [x] Floor (FLOOR): points, last on the first; default "Cement slab". No right click was needed.
- [x] Straight stairs (STAIR): click start, click end ("STAIRS: Set end point, Length: 17'"). Arrow shows up.
- [x] Spiral stairs (SPIRAL): centre; "Set stair diameter"; "Set bottom step"; "Set top step and UP direction, Angle: ...".
  On screen only the circle and arrow showed; the DXF holds more (4 polylines, 2 lines).
- [x] Railing (RAIL): two clicks; default "Standard Railing".

## File
- [x] New: asks "File untitled has changed. Save changes?" Yes/No/Cancel when unsaved.  [ ] Close (same id as New)
- [x] Open (box like Save)  [x] Save as ("Save drawing": Filename, Directory, Files, Directories, OK, Cancel; `*.fp2`,
  starts in `C:\FP2`)  [ ] Save
- [ ] Import: DOS drawing, DOS library, [x] Windows drawing (save test, `../try/`), [x] Windows library (below)
- [x] Export DXF, Metafile ("All layers / Visible layers", then file name)  [x] Estimator file (`.CSV`),
  [x] List of Materials (`.TXT`) - same two steps, the choice probably All/Current level
- [x] Printer setup, Print drawing: see "printing and import" below
- [x] Edit default styles: see Styles below  [ ] Load default styles  [ ] Save default styles
- [x] Preferences, dialog seen (`shots/preferences.png`): Undo levels 20; Metric/U.S.(on); Fractions (on); Decimal places 1;
  Auto backup (to backup.tmp) Enabled, every 5 minutes; Colors Foreground, Background, Cursor, Selection; Cursor
  Small/Medium/Large(on), Aiming rectangle; Door library doors.lib, Window library windows.lib, Load... Changing not tried.
- [x] Exit

## Edit
Screenshots of this round are sheets in `shots/r2/`. Scripts: `tools/round2-*.sh`.
- [x] Select (tool bar arrow): "SELECT: Click to select, Drag to move or select multiple"; with something selected it adds
  ", (RIGHT) for Edit Tools". Selected objects turn red (filled shapes show as outlines). Drag box selects what lies
  wholly inside it. (`edit-move-undo`, `edit-copy-flip-tools-delete`)
- [x] Move: drag the object; "MOVE: Move to desired location"; click to place.
- [x] Deselect all (Alt+E, L)  [x] Select all
- [x] Undo, Redo (ribbon): took back a move, then did it again.
- [x] Copy (Ctrl+C; also key C per help, tried with nothing selected only) and Paste (Ctrl+V)  [x] Cut (Ctrl+X)
- [x] Delete (Del); Undo brought the shape back.
- [x] Right-click "Edit Tools" box: Rotate, Scale, Adjust lines, Edit Text, Flip Horiz, Flip Vert, Save, Delete, Copy, Cut
- [x] Flip horizontal (H), Flip vertical (V): mirrors the selection within its own box.
- [x] Rotate (R): click the centre, move; status "ROTATE: Rotation Angle: -54"; click. (`edit-scale-rotate`)
- [x] Scale (S): eight handles, "SCALE: Click on control point to adjust", click a handle, move ("SCALE: Width: 20',
  Height 15'"), click. (`edit-scale-adjust-text`) Shift for proportional: help only.
- [x] Adjust lines (A): "ADJUST: Click on point to move, (RIGHT) when done"; moved one corner of a rectangle.
- [x] Edit text (T): box "Text" / "Enter text" with the old text selected; changed it. (`edit-adjust-cut-walls`)
- [x] Save symbol: see Symbols.
- [x] Send to back (Alt+E, B), Bring to front (Alt+E, F): red rectangle went behind a blue filled shape and came back
  (after Ctrl+R). (`send-back-front`) Help: works within the redraw groups (walls and floors on lower levels, floors,
  areas, walls, doors and windows, symbols and lines, text and dimensions).
- [x] Convert lines to walls: box "Enter minimum wall length" (1'); a selected rectangle became walls
  (`shots/walls-converted.png`)
- [x] Adjust walls (Edit menu, or the ADJST ribbon button): "WALL: Click on wall end point", click near an end, move,
  click. The tool stays on.

## Styles
- [x] Style bar Edit... on a selected object opens its options (`stair-options`, `door-window-options`):
  - Wall Options: Height* 8', Thickness 6", Color Blue, Line style Solid, Fill style 75%; description greyed.
  - Straight Stair Options: Width 3', Total rise* 8', Total run 21', No. of steps 10, Color Yellow, Line style; Railing
    Left side / Right side, "Railing options..."; calculated Rise 8 3/4", Run 2'1 3/16", Angle 20.85 degrees.
  - Spiral Stair Options: Pole height* 10', Pole diameter 6", Stair height* 8', Stair diameter 10', Min step angle 15,
    Riser height* 8", Starting angle 0, Ending angle 90; Up direction Clockwise / Counter-clockwise (on); calculated Step
    angle 41, No. of steps 11, Headroom 4'4 13/16" (read at half size); "Add railing", "Railing options...".
  - Door Options: Symbol list, "Change orientation" (not clicked), Color, Line style, Width 2'8", Height 7',
    "Constrain to width of wall".
  - Window Options ("Window : Double Pane 6'"): Symbol list, Color Lt Cyan, Line style Solid, Fill style Hollow, Width 5'
    (as shown, despite the 6' in the name), Height 4'.
  - Railing Options: Height 3'6", Handrail width 4", Handrail thickness 2", Opening size 4", Color Lt Blue, Line style.
  - "*Used when exporting to Floorplan Plus 3D."
- [x] File > Edit default styles (Alt+F, E, then A areas, D doors, F floors, R railing, W walls, I windows, P wire):
  lists with Add..., Delete..., Edit..., OK, Help (`style-default-lists`). Areas: Carpeting, Floor Tile, Grass, Hardwood
  floors, Linoleum, Walkway. Floors: Cement slab, Decking. Railing: Standard Railing. Wire/Pipe: Copper Pipe, Phone
  Cable, PVC Pipe, Standard 120 Volt Wire, Standard 220 Volt Wire. Doors: Add greyed. Walls, windows: longer lists.
- [x] Add (floor): "Floor Options": Description, Part number, Category, Height 8', Thickness 6", Color Black, Line style
  Solid, Fill style Horizontal; added "Test slab". [x] Delete: asks `Delete style "Test slab"?` (`style-delete-door`)
- [ ] Edit... on a default style  [ ] Load default styles  [ ] Save default styles

## Options
- [x] Style bar, Ribbon bar, Status bar (Alt+O, S / R / B): each hides and shows (`opt-bars-size`)
- [x] Tool bar > Disabled (D), Floating (F: a small two-column palette), Left side (L)
- [x] Maximum drawing size: 325 x 325 (on), 650, 1300, 2600, 5200 feet; help/dialog texts give metric 100-1600 m.
  Another size not chosen.
- [x] Polygon sides: "Enter number of polygon sides (3-16)". Alt+O then **O** (P is Measure area)
- [x] Auto wall dimensioning (off: no dimension step)  [ ] Dynamic text sizing
- [x] Measure a distance (ribbon DIMEN): two points, box "Measure", Length 17', "Add dimension line" / Cancel / Help
- [x] Measure area and perimeter (Alt+O, P, Enter; ribbon AREA): points, right click; box "Area and Perimeter":
  "Perimeter is 40'", "Area is 96.0 sq ft" (`opt-area-refpoint`). Nothing is added to the drawing.
- [x] Set cursor reference point (Alt+O, P, P, Enter): click; box "Select which distance to display": Horizontal (X),
  Vertical (Y), Straight line (D, default). The crossed circle marks the point.
- [x] Display reference distance (Alt+O, F): ticked by default; the D= box at bottom right of the help bar.

## Symbols
- [x] Create library (Alt+S, C): "Library description", then a file box (`*.lib`, `C:\FP2`). (`sym-create-save`)
- [x] Save symbol (Alt+S, S, or E): "Symbol Options": Description, Part number, Category, Length 8', Width 5', Color,
  Line style, Fill style; then "Select Symbol Library". (`sym-options-pick`)
- [x] Load symbol (ribbon LOAD): Symbol, Libraries (Appliances/Fixtures, Cabinets, Doors, Furniture, Landscaping, Misc.,
  Windows, plus yours), preview, "Show preview"; then "MOVE: Move to desired location". (`sym-saved-load`)
- [x] Write symbol catalog (Alt+S, W): pick library, file name; plain text (`../testdata/OURSYMS.TXT`)
- [x] Break symbol (Alt+S, B): the parts then select and move separately (`sym-break-scale`, `sym-rename-edit`)
- [x] Rename library (Alt+S, R): pick, "New library description" (`sym-rename-edit`)
- [x] Edit symbol in library (Alt+S, E): "Edit Symbol" list; opened, no symbol edited.
- [x] Delete symbol from library (Alt+S, D): "Remove symbol from library?" (`sym-delete`)
- [x] Delete library (Alt+S, Y): "Remove entire library contents from disk?"; the .LIB file went.

## View
- [x] Zoom out (Ctrl+O)  [x] Zoom in (Ctrl+I: 1"=8' became 1"=4')  [x] Extents (Ctrl+E: 1"=2'10")
- [x] Window (Ctrl+W): two corners (1"=1'8 3/16") (`view-zoom-grid`)
- [x] Current view scale (Ctrl+Z): "Enter view scale"; 4' gave 1"=4'
- [x] Grid size (Ctrl+D): "Enter distance between each grid point", set 2'; status "Grid: 2'"
- [x] Snap to grid (Ctrl+S), View grid (Ctrl+G): the Snap and View buttons of the status bar turn from red to black (off)
- [x] Status mode (Ctrl+T): L:01, scale, Grid, Snap, View  [x] Display help mode (Ctrl+H)  [x] Redraw (Ctrl+R)
- [x] Layers (Ctrl+L): Areas, Dimensions, Doors, Floors, Lines, Lower levels, Rails, Stairs, Symbols, Text, Walls,
  Windows, Wire & pipe, View All, View None. Unticked Text, Walls; View All restored them. (`view-layers-levels`)
- [x] Building levels (Alt+V, B): level list, Height 8', Description, "Higher building levels will display this level
  as", "Enable this level". Chose 2: status "L:02", level 1 walls grey. (`view-level2`, `../testdata/LEVELS.FP2`)

## File: printing and import (this round)
- [x] Printer setup: "Select Printer", Apple LaserWriter II NT on FILE:, "Setup Printer..." (`print`)
- [x] Print drawing: "Print Options": Region Entire drawing (on) / Selected area; Layers All (on) / Visible; Color
  conversion Use color / Map to black (on); Print scale Fit to page (on) / 1"= . Then "Print To File", "Output File
  Name:". Result `../testdata/LEVELS.PS` (walls print as black hatched bands).
- [x] Import Windows library (1992 `.WOL`): see For the writer. (`load-import`)

## Help
- [ ] Contents  [ ] Using help  [x] About

## 1992 version (short section for the guide)
Title `Floorplan Plus - name`; About resource: "Version 1.0e, Copyright (c) 1992 by ComputerEasy International Inc.,
Product Development Manager Jerry Foster" (box not opened). Black background; menus File, Edit, Draw, Options, Objects,
View, StatusBar, Help; a Color / Layer / Style / Opts bar; prompts like "LINE: Enter Draw Point (LEFT) or Reference Point
(RIGHT)". Differences from the menu resources and help: symbols are "objects" in `.WOL` libraries; numbered layers (not
named by kind) and no building levels; setup files (`.DEF`) with Load/Save Configuration, wall, wire and area types in
menus; File has Export to MetaFile, DXF, Convert Old Drawing/Library, Generate Estimator File, Materials List, Print Object
Catalog, Quit; Edit has Select, Undo, Adjust Wall, Cut Wall; no floors, stairs, railings, doors or windows as tools (they
are objects). Ctrl+G is grid size and Ctrl+V view grid (2.0: Ctrl+D, Ctrl+G); Ctrl+C toggles a colour bar.
- [x] Line, Wall ("Standard Exterior Wall - 6\""; "Use <Space>, <Enter> or Choose End Point, Length"), Save As (`.FPW`),
  Open after restart, Export DXF (no layer question: Enter, then name), Zoom out, Quit
- [ ] everything else; [x] 2.0 imports its drawings (File > Import > Floorplan Plus/Windows drawing, `../try/`)

Menu and dialog lists in full: `work/fp2_menu.txt`, `fp2_dialog.txt`, `old_menu.txt`, `old_dialog.txt` (from `neres.py`).
