# Autodesk Home Series Landscape R2: what was explored

Menu texts and macros: `menu.txt` (all 27 pages of `LANDSCAP.MNU`, box characters stripped). Program help: `help.txt`
(text pulled out of `HELP.H!`). `[x]` tried to completion, `[ ]` open, (help) = from the help only.

## For the writer
Tried: DRAW, TEXT, DIMENSION, the CHANGE commands, SURFACES, all 120 symbols, save/load/DXF/DWG. Test files are in
`../testdata/` (19 drawings, all reopened). Screenshots were not kept, except those pictures.

See review.md for what was done later (Mark Crnrs, Align Home, X Markers, all sidings, printing now tried).
Open, most useful first: Mark Crnrs / Align Home / X Marker / Remove X's; Siding other than Brick (see trap);
printing to a file (Quick Prnt, Cntrl Prnt screens 1-5); Area Move; HELP ALIGN buttons; X Marker placing of doors;
Sym Prev; CHNG STYLE Door and Garage applied; shop list to WK1/CSV; a 3D view of a house; Re-Name, QUIT, F2-F4,
F9-F12, units, layers and colours (no menu for them: none found in the menus, and typed commands do nothing).

Traps:
1. Save keeps the drawing's name: DXF/ACAD Save still offer UNTITLED after a Save. An existing file asks (O/R).
2. Load adds to the drawing on screen. Wipe Out first.
3. SIDING picked straight from the menu asked for line and boundary but drew nothing (tried Wood 1-Composite in one
   run, then Brick and Rock 1 alone; DXF had no hatch). Picking the pattern through **Preview** worked (Brick). A
   second run through Preview for eight patterns went wrong after the first (screen stayed on the preview picture).
4. Doors and windows: pick a wall line, or the symbol jumps to the last point. The click is one end of the opening.
5. Shop List is slow; wait. It counts only symbols with attributes (plan trees and the like), not doors or windows.
6. If the machine stops while 3D Plan is running, the next start asks "Shell file detected. Restore session (Y/N)?"
7. Typed two-letter commands do nothing. Units and layers cannot be set from the menus.
8. Large hatched or planted drawings take several seconds (up to 40 for hatch) to DXF Save.

## Basics
- [x] Start `landscap` in `\LANDSCAP`. Screen 640x480: top line "LANDSCAPE R2  HORIZONTAL n  VERTICAL n", side menu
  right, two prompt lines below, "* Select a command with the mouse *  Press F1 for Help". Title bar: GCADD.
- [x] **Free clicks draw lines**: with no command chosen, each click adds a joined solid line; Esc ends the chain.
- [x] **Typed two-letter commands do nothing** here (tried li, re, za, dx, mo, zw, upper and lower case). The first
  letter appears at the bottom right and vanishes with the second. Only menus, function keys and the mouse work.
  (The save test's "typing li draws a line" was this free drawing.)
- [x] Points by keyboard, at any point prompt (and to continue a free chain): `80',0` = 80 ft right of the last point,
  `0,50'`, `-80',0`, `10',6'`, `4',0` for a circle radius point. `'` is feet, plain numbers are inches. Values are
  relative to the last point. (help: `12'6`, `12'6"`, `110'5,<45` length and angle; angle draw overrides it.)
- [x] Right button / F10 = snap to nearest point (help, READ.ME; F10 not pressed by itself).
- [x] Function keys (`MACROCMD.FIL`, READ.ME): F1 help [x], F2 undo, F3 redo, F4 view area, F5 view all [x], F6 view
  half [x], F7 refresh [x], F8 angle draw on/off [x], F9 intersection clean-up (not in any menu), F10 nearest snap,
  F11 load, F12 save, Shift-F1 reload side menu (READ.ME).
- [x] Angle draw (ortho) is ON at start; lines, leaders and dimension lines snap to 0/90. F8 toggles. (help: Ctrl held
  toggles it temporarily.)
- [x] F1 opens a text-mode help viewer ("Landscape Help", F10 Exit, F1 Help, arrows "More"); F10 then Esc returned.
  F7 inside it shows an Option Menu (colours, video snow, composite monitor, save setup).
- [x] Start view is about 63 ft wide (8.5 px per foot); the origin 0,0 is at the lower left corner.

## DRAW
- [x] SOLID Line: "Starting point >", "Enter next point on line >". One segment from the menu, then the command ends.
- [x] SOLID Rectangle (2 corners), Circle (centre, point on it), Arc (end, point on arc, other end).
- [x] DASHED Line, Rectangle, Circle, Arc: line type 44; drawn white dashed.
- [x] DASHED Contour: green, dash-dot-dot (line type 127, colour 10); keeps taking points until Esc. Turn F8 off first.
- [ ] Mark Crnrs (places X markers along a property line), [ ] Align Home, [ ] X Marker, [ ] Remove X's
- (help) After a dashed or contour line the default for free lines stays dashed until a SOLID Line is used.

## CHANGE
- [x] Locators (toggle; shows `*` at symbol and text points)
- [x] Erase Objt "* Pick the object to Erase *" (a rectangle is four lines; one goes). [x] Area Erase, two corners.
- [x] Move Objct (pick, from, to). [ ] Area Move.
- [x] Copy Objct: "Pick object >", from, to, "Enter number of copies (1 - 99) >" (3). [x] Area Copy: two corners,
  from, to, count (1).
- [x] Area Rot: two corners, rotation point, "Enter the angle >" 45 (counter-clockwise).
- [x] Stretch: two corners round one end, from, to. [x] Break: pick line, start of hole, end of hole.
- [x] Trim/Extnd: click first line then second; they met in a corner/T.
- [x] Chnge Size: pick, "Enter number to multiply current size by" 2.

## ASSIST
- [x] Oops, Redo ("The last operation was Oops'd" / "Redone"; one step per click, several in a row work).
- [x] Refresh, x 1/2, Full (F5/F6/F7). [ ] Area. [ ] 45°, 90°, U-Pick. [x] (°) On/Off (as F8).

## SURFACES and SIDING (not elevations by themselves: fills of areas you click round)
- [x] Earth, Grass, Concrete: click the corners, click the first again, **Finish**. Bricks, 2 X 4 Deck, 2 X 6 Deck:
  first "* Pick Line *" to align to, then corners and Finish. All six drawn (SURF01).
- [x] Preview: "EXAMPLES OF SURFACES" / "EXAMPLES OF SIDING PATTERNS", "Select choice from screen. To ABORT this
  option, pick a POINT in the blank area to the right." (Esc does not abort.)
- [ ] SIDING menu: Wood 1, Wood 2, Brick (worked through Preview, SIDE01), Cinder Blk, Rock 1, Rock 2, ROOFS Wood
  Shake, Composite. See trap 3. (help) To abort: Esc, then Finish.

## CHNG STYLE
- [x] Window: "Change to: Sliding Plain  Double Hung  Double Hung Divided  Picture  pIcture Divided" (press the
  letter). H changed the elevation window (STYLE02); colour turned magenta.
- [x] Door prompt: "Change to: Wood  Plain  pAnel  Lite  Glass" (not applied). [ ] Garage (help: Plain, Plain
  w/windows, Short box, Long box, Cross). Every symbol of the kind changes.

## TEXT
- [x] TEXT SIZE Small 12", Medium 24", Large 48", U-Pick ("Enter desired Text Height >>_", tried 6). Also sets the
  size of dimension text and of the shop list.
- [x] Start Text: "* Pick Text starting point *", "* Enter Text *", Enter ends (one line per use).
- [x] Edit Text: "* Pick text to edit *" (click its start point), then `> old text_`; typing adds at the end.
- [x] TEXT STYLE Hand Write (default, ARCHITEK.FNT), Profesionl (ROMANC), Bold (HELVET).
- [x] TEXT ROT U-Pick ("Enter Desired Text Rotation >>_", tried 90, 45, 0; message "Text Rotation is 90°"), U-Show
  (two clicks give the angle).
- Text at small sizes is unreadable on screen at full view; zoom.

## DIMENSION
- [x] DIM SIZE: same as text size.
- [x] Horizontal / Vertical / Aligned: "Enter first point", "Enter second point", then `# = 23' 6 3/8"` with `> #_`
  (the `#` is the measured value; Enter accepts, or type other text - help/GCADD), then "Enter location of
  dimension", then `<RET> to accept`. **Two Enters are needed.**
- [x] Area: "* Pick corners of area to dimension *", click corners, **Esc** to show the area, "* Pick location of
  dimension *" (click), Enter. Gave "340 sq ft". (help: not associative.)
- [x] Point/Note: "Enter Note >", click the thing, click where the note goes. Angle draw keeps the leader level.
- [x] MEASURE Length (starts "Enter starting point"), Angle (3 points: "The angle is 328°"), Area ("Area: 340 sq ft");
  nothing is drawn.
- (help) Stretching a dimension updates its value.

## FILE
- [x] Save: "Save file as >> UNTITLED" → NAME.GCD in \LANDSCAP. If it exists: "File exists, Overwrite or Rename old
  file to *.BAK (O/R) >". **Save does not rename the drawing**: DXF/ACAD Save still offer UNTITLED.
- [x] Load: type name, then "Enter an insert origin > Press <RET> for 0,0 origin". It **adds** the file to what is
  on screen: Wipe Out first. Load does set the drawing name. View is fitted.
- [ ] Re-Name (name in memory only, help)
- [x] Shop List: "Output list to: ( Screen )  .WK1 File  .CSV File" (help says DBF; the program offers CSV). Screen:
  "* Place List in Drawing *", click; the list is text in the drawing at the current text size, also written to
  INVOUT.DOC. Lists only plan-view symbols that carry attributes: trees "1  Deciduous Tree A  $" ... "Palm Tree E".
  A plan with only doors and windows gave the heading alone. **Wait for it** (it took several seconds); typing or
  clicking meanwhile spoils it. The one CSV try left an empty PLAN01.CSV (probably for the same reason); WK1 open.
- [x] 3D Plan: saves 3DTEMP.GCD and starts 3DPLAN.EXE (640x350). See below.
- [x] DXF Save: "Save file as >> NAME.DXF". AutoCAD DXF with blocks and inserts. Big drawings take several seconds.
- [x] ACAD Save: "NAME.DWG", writes AutoCAD AC1009 (R11/R12) DWG. Not opened elsewhere.
- [ ] Quick Prnt (would print at once: fit view, then plot). Cntrl Prnt screen seen [x]: "Output menu for:
  Standard Medium Res / 1) Start Printing 2) Port (COM1, COM2, LPT1, LPT2, LPT3): LPT1 3) Page size: (Length: 10.000,
  Width: 8.000)" 4) Options (Configure Printer) 5) Page setup / ESC) Return to drawing". Nothing printed [ ].
- [x] WIPE OUT: 'Do you really want to "Wipe Out" the current drawing? (Y/N)'; also resets the view.
- [ ] QUIT

## 3D Plan (3DPLAN.EXE; menus `3DPLAN.MNU`, help `3DPLAN.HLP`)
- [x] Opens from FILE; first "Identify Walls - Click line to deselect * Click again to reselect * ENTER when done".
- [x] Menu: FILE, VIEW, DISPLAY, ACTION, COLOR, Quit. Status "File: 3DTEMP, Display: OUTLINE, View: FLOORPLAN,
  Action: LOOK"; "Set Location - Show your location with the mouse".
- [x] COLOR: BASIC Ceil/Sky, Floor/Grnd, Walls, Door/Win, Trim, Hardware; FURNITURE Surfaces, Legs, Misc; INDOOR
  Cabinets, Counters, Appliances, Fixtures; OUTDOOR; TINTS (colour numbers 0-15).
- [x] Quit → "Quit  Continue >>", Q returns to Landscape with the drawing intact.
- [x] VIEW: Floorplan, Overview, Eye-Level; Area, Full, x 2, x 1/2, Refresh, Location. ACTION: LOOK / MOVE / CIRCLE,
  each Left and Right. Lines drawn white show dim until chosen as walls.
- [ ] A real 3D view of a house was not made. (READ.ME: Landscape walls are single lines; lines drawn white need
  choosing as walls.)

## SYMBOLS (120 on the menus; `tools/symbols.py` places them all; testdata SYM01-SYM08 lists name and place)
Placing: choose it, then click. Wall kinds first ask "* Pick Wall *" then "* Pick Location *"; the HELP ALIGN menu
comes up before the last click.
- [x] HELP ALIGN menu seen: Flip 180°, <--Swap-->, Change Align, 45° per Click, View Area, View Full, x 1/2, LAST MENU
  (buttons themselves not pressed [ ]).
- [x] SWING DOOR 30/36/42" plan and elevation (D30 D36 D42, DW30E DW36E DW42E). Plan doors break the wall line.
- [x] SLIDING 36/48/60/72" plan (S36..S72) and elevation (S36E..S72E)
- [x] GARAGE 8/10/16' plan (G8 G10 G16) and elevation (GP8E GP10E GP16E)
- [x] WINDOWS 24..84" plan (W24..W84) and elevation (WS24E..WS84E). Plan windows show yellow.
- The click is **one end** of a door/window, not its middle; which way it runs follows the direction of the wall line.
  (READ.ME: if no wall is picked, the symbol jumps to the last point entered.)
- [x] DECIDUOUS plan A-D (DEC1-4), Dec Hedge (DHEDGE), Grnd Cover (GCOVER), elevation A-D (DEC1E-4E)
- [x] EVERGREEN plan A-D (EVG1-4), Palm (PALM), Evg Hedge (EHEDGE), elevation A-D, Palm (EVG1E-4E, PALME)
- [x] SHRUBS plan Dec a-c, Evg a-c (DSHRUB1-3, ESHRUB1-3), elevation the same (..E1-3), default 1 ft
- [x] IRRIGATE sprinklers Full 3/4 2/3 1/2 1/3 1/4 (SP360 SP270 SP240 SP180 SP120 SP90), Square, Cntr/End/Side Strip
- [x] MISC 1' and 9' Fence, 1' and 8' RR-Tie, Brick Row, Rnd/Hex Stone, Flagstone, Hose Bib (on a wall), North Arow,
  Wind, Sunrise, Sunset
- [x] YARD Lawn Chair, Lounge, Picnic Tbl, Umbrella, Spa, Gazebo, Grill, Grnd Light, Car, Rect/Oval/Kidny Pool
- [x] GAMES Badminton, Basketball key, Hoop, Deck Tenis, Horseshoes, Shufflebrd, Swing Set, Tenis Sgls/Dbls,
  Tetherball, Volleyball
- [x] SHEDS Flat / Gable / Gambrel, each Plan, Front, Side
- CMP files not on a menu: MARKER (the X), DOORS, GARAGES, WINDOWS, LLOUNGE.
- [x] Trees/shrubs/sprinklers open a size menu before placing ("* Pick location or change its size *"); defaults tree
  5 ft, shrub 1 ft, sprinkler radius 10 ft. Sizes: tree 5 (default),10..40; shrub 1..10; sprinkler 5..45 (menu file:
  5..40). [x] picked tree 20' (scale 4, SIZE01).
- [ ] Sym Prev (preview macros per group)
