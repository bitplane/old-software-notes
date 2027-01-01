# X-CAD Designer 1.0 (Amiga, 1989, Cadvision International): what has been tried

## For the writer

**Tried to completion:** starting, sheets, typed coordinates, mouse drawing and picking, menus and option boxes,
position words, grid and snap, every DRAW command (not every option), dimensions (6 types) and their settings,
change/explode dimension, text, hatching, layers and layer colours, line styles, the edit commands, symbols, views,
zoom and scroll, list, measure, verify, plots (Epson, HPGL, IFF, scale, rotate), save, close, open.

**Proof stage (1 Jan 2027):** the items marked open below were then tried; `review.md` has the results and what is still open.

**Traps, all seen here**
- The form is `VERB NOUN options:positions` then Return. Words complete on space; the capitals shown are the
  shortest form (`DRaw CIrcle`). Letters that fit no word are refused, so a wrong word can turn into another:
  `draw line string:` became `DRaw LIne T:` (tangential). A joined line is `draw string:`.
- After a space a panel may open or a file load; letters typed at once are lost. A lost `iso` gave a 17 x 22 in
  sheet; a lost "typ" turned `type` into EXPLODE, and the dimension was drawn as loose lines and text.
- After a position, `x` = taken, `\` = not (nothing there, or off the sheet).
- **A position word stays in force.** After `end`, every later point, clicked or typed, is taken as "the end of
  what is here" and gets `\` on empty space. `loc` goes back to free points (so does the Next button).
- **`scr ` at a position is SCROLL**, not "screen": two clicks move the picture from the first to the second.
  A black drawing area means the sheet is scrolled out of sight: `zoom all`.
- `close drawing` asks for a name to save under. `close drawing quit` asks "All modifications made to this
  drawing will be lost." OK / CANCEL, and swallows typing until answered (Return answered it).
- `open drawing` over an unsaved or open drawing asks "The current drawing will not be saved." OK / CANCEL.
- Anything reaching off the sheet or view gives "X-CAD DATABASE ERROR 1000: Attempt to move or create an entity
  outside of its viewport extents." (CONTINUE / CANCEL). Seen with symbols scaled up and text of a dimension
  near the edge.
- "Insufficient locations entered" after ending `stretch window` (or a failed `define viewport`) is harmless.
- The title reads "No drawing active." for a new unsaved drawing; after hatching, dimensions or a plot option box
  it can show garbage characters. After opening it reads `DRAWINGS:name`.

**Dongle:** nothing asked. Save, open, symbols and plots worked. (The disk is a third party's de-dongled copy;
"Please place dongle in" is in the text of some overlays.)

**Compared with X-CAD 2000:** typed syntax matches its guide where tried. Differences not established; do not copy
its lists of colours or options without trying.

## Mouse, menus, positions, grid (second round; pictures `shots/`, test files `../testdata/`)

**Mouse.** At a "Location" prompt a left click gives a point (an `x` appears, a red mark and a rubber line).
The box at top left holds **Return** (finish), **Next** (end this chain, start another; also drops a position
word), **Rub Last** (takes back the last point, shown as `\`), **Quit** (ctrl+q, shown `^Q`). Tried with `draw line:`.
Clicked points are not rounded unless the grid is shown.

**Menus.** Right button: File, Draw, Text, Symbol, Dimension, Edit, Display, View, Layer, Plot, Verify (75
commands, `shots/menus.png`). Choosing one types the command and opens its option box (e.g. DRAW CIRCLE: LAYER
RADIUS DIAMETER TANGENTIAL PARALLEL FONT / STYLE WEIGHT WIDTH SPACING / FILLED; greyed = not allowed now).
A number option opens a keypad "Enter a real value ..." (finish with `space`). The box says "Enter ACTION after
all options have been chosen ...": the **Action** button is the `:` . Whole circle done by mouse: DRAW CIRCLE,
RADIUS, 2, 0, space, Action, click, Return.

**Grid.** `select grid size 10` draws the dots at once. `list grid`: "Xpitch 10.000000 Ypitch 10.000000  echo on."
**Clicks snap to the grid while it is shown** (`echo grid on`): clicks at (83.6,176.1) and (166.6,134.3) became
(80,180) and (170,130). With `echo grid off` they stay raw. Typed coordinates are never snapped.
`gridoff ` at a position gave raw clicks with the grid shown. `gridon ` with the grid hidden did **not** snap.
Once, `gridon` in a drawing with no grid selected was followed by clicks that did nothing (probably a scroll, not
established).

**Position words** (the program's own list, in `xslovly/glib`: X Y IX IY LORG IA ARRAY REF LOC END ORG MID INTOF
GENERATE CHAINLOC XLOCK YLOCK XYLOCK NOLOCK GRIDON GRIDOFF). Type the word and a space at "Location".

| Word | What it did |
|---|---|
| `x 100 50 ` | mm from the sheet's bottom left |
| `ix 40 0 ` | dx dy from the last point (`X 20 Y 150`, `ix 40 0` -> 60,150) |
| `iy 30 ` | dy only (-> 60,180) |
| `end `, `mid `, `org ` | "ENd Ent": click near a line's end / middle / a circle (its centre) |
| `intof ` | click two crossing things: the first shows `.`, the second `x` |
| `loc ` | free points again |
| `lorg ` + point | sets the local origin (red corner mark). `ix 7 7` right after `lorg x 100 100` gave (107,107) |
| `ia 90 ` | a point = the last point turned 90 deg about the local origin ((150,100), origin (100,100) -> (100,150); with no lorg the origin is 0,0) |
| `ref ` + point | reference for `ix`: `ref x 200 150 ix 5 5` -> (205,155). Typed `x y` stay absolute |
| `xlock `, `ylock ` + point | later **clicks** take that x / y (`ylock x 0 50`: clicks gave y = 50). Typed points are not changed |
| `nolock ` | releases |
| `generate ` | "GEnerate Ent": click a line: points at its two ends |
| `chainloc ` | "CHainloc Ent": on one line the same two ends |
| `array ` | answered `\` at once; not understood |
| `xylock` | not tried |
| `scr ` | transparent scroll, two clicks (ZOOM_WINDOW, ZOOM_ALL, REDRAW_DISPLAY are in the same list, not tried) |

Tried with `draw cpoint:` and `measure distance:` (which prints "Location of digitises: x .. y .., x .. y ..").

**At an "Entity" prompt** (`delete entity:`): `window x 0 0 x 50 210 ` picks what lies wholly inside
("6 ents found"); `window cross ` only what crosses the edge; `window outside ` what is wholly outside;
`window include line ` only lines. `cross` / `outside` without `window` get `\`. `window exclude cpoint` asked
"Entity" again (more types?): not finished. `chainent` (first round) takes a whole outline. Quit (ctrl+q) leaves
without deleting. The list also has VIEWPORT and INSIDE (not tried).

## Dimension settings

Three places: `draw dimension dimparams <setting> type horizontal:` (this one only; options box LAYER TYPE
DIMPARAMS TEXTPARAMS EXPLODE), `select dimension parameters <setting>` (default; box ENTITY / PARAMETERS; seen,
not run), `change dimension <setting>:` click the dimension, Return, Return. Type defaulted to horizontal when
omitted. Tried settings (all drawn, `../testdata/dims.xdr`):
- `suppresslead first|second|both|none` (first and both tried)
- `leadgap 6`, `leadext 10`
- `arrowhead closed|filled|open|dash|none`, then `length 8 ratio 0.5`
- `text position horizontal|align|manual` (manual not tried)
- `text precision 1` (50.500 -> 50.5)
- `text trailzero off` (50.500 -> 50.5); `on` is the default
- `text format decimal|imperial`, `fractions 16`: accepted and stored, the figure on a mm sheet did not change
- `font style|weight` (not tried); `textparams height 8` (also HEIGHT WIDTH ANGLE SLANT SPACING LINESPACING
  JUSTIFY FONT)
- `explode dimension:` prompt "Dimension", click, Return: three lines, two strings (arrows) and a text.
Default values: gap 2, extension 4, arrow closed length 5, ratio 2.5 (width 2), aligned text, 3 places.

## Plots

Box options: **HPGL** TO PENSPEED SCALE ORIGIN ROTATE SHADEPITCH NOFILL MONO; **Epson** TO DENSITY SCALE ROTATE;
**IFF** TO. Type the file after `to ` (a path such as `Results:p1.hpgl` works), Return.
- `plot hpgl to F`: "Maximum required plotting area is: 297 x 210 MM." OK / CANCEL. 40 units per mm, **1:1** on
  the sheet's own origin ((10,10) -> 399,399). `IN; PA; VS 23; SP 1; PU PD PA; CI; SP 0`.
- `scale 2 `: area 594 x 420, coordinates doubled. `penspeed 5 `: `VS 5`. `rotate ` takes no value: a quarter turn
  anticlockwise. `origin ` asks LOWER_LEFT or CENTRE; rotated with CENTRE the plot is turned about the sheet's
  centre, which is 0,0 (area 210 x 297). SHADEPITCH NOFILL MONO not tried.
- `plot epson to F`: 8-pin, `ESC * 5` (72 dots per inch), **1:1**; `scale 0.5 ` halves it. `density ` asks HIGH /
  LOW: HIGH is 24-pin `ESC * 39` (180 dpi). At scale 0.5 it worked; at scale 1 the file held only line feeds, and at
  scale 2 (low) too, with "Failed on creating plot file.".
- `plot iff to F`: a 640 x 235 picture of the screen (sheet, console, button strip), not a scaled plot.
- `plot preferences`: no box, dumps the screen to the Amiga's printer; here "Dump failed, error: -1." (no printer).
- Reader for Epson pictures: `tools/epson.py FILE [OUT.pbm]`.

## Checklist
`[x]` tried, `[ ]` open. Pictures: `shots/` (s = screen, m = command lines stacked), `../testdata/screen/`.
Points below are millimetres on an A4 sheet. Prompts are quoted as shown.

### Screen
White sheet with a red cross; window "Console" with `command:` below it; status bar Layer, Viewport, Height,
Width, Units, Mem; a strip of 20 buttons at the right (SHEET GRID LINE RECT PARA CIRCLE HATCH TRIM STRETCH MOVE
MO-COPY MIRROR MI-COPY ROTATE RO-COPY ZOOM ZO-ALL SCROLL REDRAW DELETE: file `menus:tutorial`, each types a
command; buttons not clicked). Typing a command opens a box at top left: Return, Action, Rub Last, Quit (ctrl+q
quits), with the options (`shots/s04`); numbers get a keypad with `space` (`s36`). Panel title "Enter RETURN
after all options have been chosen ...". The Console window can be moved and enlarged (`s30`).

### Sheet, files
- [x] `define sheet iso a4` Return. ISO A0-A4 (`s05`); then VERTICAL can be chosen. Also BS, ANSI, CUSTOM
      (WIDTH, HEIGHT, UNITS mm cm m km in ft miles) [ ].
- [x] `save drawing` Return: panel "Select drawing name", Directory `DRAWINGS:`, file list, Filename, OK CANCEL.
      Says "Total database size = 2440 bytes for 13 entities." Existing name: "DRAWINGS:symbols.xdr already
      exists, OK to overwrite ?"
- [x] `open drawing` Return: same panel.
- [x] `close drawing` Return (asks for a name; CANCEL keeps the drawing), `close drawing quit` (above).
- [ ] `exit xcad`, `open menustrip name menus:tutorial`, `close menustrip`.

### Draw
- [x] `draw line:x 20 20 x 120 20 ` Return. Prompt "Location".
- [x] `draw line rectangle:x 20 40 x 80 80 `: four lines.
- [x] `draw line parallel 10:` line, side, start, end. Prompts "Entity", "Side Start/End point"; then "Entity"
      again for the next, Return ends.
- [x] `draw line angle 30 length 60:` line to measure from, one start point.
- [x] `draw line perpendicular:` line, start, end.
- [x] `draw line tangential:` (by accident) prompt "Entity"; with no circle hit, nothing. [ ] properly.
- [x] `draw line font style N:` 1 fine dots, 2 dots, 3 short dashes, 4 long dashes, 7 dash-dot (others [ ]);
      `font weight 3:`, `5:` thicker; `font width 4:` hollow band; `font width 4 filled:` solid (`screen/styles`).
- [x] `draw string:x 20 100 x 40 130 x 60 100 x 80 130 ` Return: one object. Also PARALLEL RECTANGLE CLOSED [ ].
- [x] `draw circle radius 20:x 150 60 `; `diameter 40:` (typed, off-sheet test only); prompt "Location".
- [x] `draw circle radius 15 tangential:` pick two lines ("Entity").
- [x] `draw circle parallel 5:` "Arc/Circle" (click on the outline, not the centre), then "Side".
- [x] `draw arc radius 20 startang 0 endang 90:x 200 40 `: prompt "Origin". PARALLEL [ ].
- [x] `draw ellipse majordiam 50 minordiam 24:x 150 100 `. STARTANG ENDANG ROTATE [ ].
- [x] `draw spline:` points, Return: curve through them. CLOSED [ ].
- [x] `draw polygon:` corners, Return: filled black.
- [x] `draw fillet radius 10:` pick two lines; both are trimmed; Return ends. NOTRIM [ ].
- [x] `draw cpoint:` small cross at each point.
- [x] `draw arrow:` two points: a small arrowhead only, at the first. Options ARROWHEAD OPEN CLOSED FILLED,
      LENGTH, RATIO, EXTENSION [ ].
- [x] `draw xhatch distance 5 angle 45:chainent x 180 40 chainent x 232 45 ` Return: `CHain Ent`, a row of x
      for each shape found; the second is a hole (`s17`).

### Text
- [x] `draw text text "HELLO" parameters height 10:` place. Also `height 7 width 8 angle 20 slant 15` (`s21`).
      [ ] RECTANGLE, SPACING, PROPORTIONAL, UNIFORM, LINESPACING, JUSTIFY LEFT CENTRE RIGHT, FONT.
- [x] `draw label arrowhead filled text "Hole" parameters height 6:` arrow tip, bend, end of tail; Return.
- [x] `edit text:` pick (prompt "Text"; box has "Next"), Return: "TEXT EDITOR" field, OK CANCEL QUIT (`s27`).
- [x] `change text height 14:` pick, Return, Return.
- [x] `list text`: "Height: 6.000 Width: 4.000 Angle: 0.000 Slant 0.000 / Spacing: Proportional Line spacing:
      1.500 Justify: Left" (`m17`).
- [ ] `select text`.

### Dimension
- [x] `draw dimension type horizontal:` end, end, place of the figure; `vertical:` same.
- [x] `type linear:` end, end, place (measured along the line: 59.999).
- [x] `type angular:` corner, end of one leg, end of the other, place (four points; three gave nothing): 30.000.
- [x] `type diametric:`, `type radial:` "Arc/Circle" then "Location": Ø24.000, R20.000 (`s21`).
- [x] `list dimension`: "Leader line gap: 2.000 / Leader line extension: 4.000 / Arrowhead type: closed height:
      5.000 width: 2.000 / Text positioning is aligned / Precision is 3 decimal places".
- [x] `change dimension`, `explode dimension` ([ ] `select dimension` run): see "Dimension settings". Words (options from the program's word list:
      SUPPRESSLEAD LEADGAP LEADEXT ARROWHEAD LENGTH RATIO TEXT POSITION HORIZONTAL ALIGN MANUAL BREAK
      PRECISION TRAILZERO FORMAT DECIMAL IMPERIAL FRACTIONS).

### Edit (pick, then `:` to go on; prompts in quotes)
- [x] `delete entity:` pick, Return. [x] `undo last` brought it back.
- [x] `move entity:` pick `:` "From, To"; Return ends. `move entity copy:` leaves the original.
- [x] `mirror entity copy:` pick `:` "Axis" two points. Without copy [ ], NOTEXTMIRROR [ ].
- [x] `rotate entity copy angle 30 ntimes 3:` pick `:` "Origin". NOTEXTROTATE [ ].
- [x] `scale entity scale 2:` pick `:` "Origin". NOTEXTSCALE NODIMSCALE NOFONTSCALE [ ].
- [x] `stretch window:` two corners, then "From, To": ends inside the window move.
- [x] `trim entity against:` the line that cuts, then the line to cut, **on the part to throw away**.
- [x] `trim entity intersection:` two crossing lines, each on the part to throw away. LENGTH [ ].
- [x] `change font style 3 weight 3:` pick "Entity", Return, Return.
- [x] `change xhatch distance 10 angle 135:` pick "Xhatch", Return, Return.
- [x] `change symbol scale 0.5:` pick, Return, Return. [ ] `change layer`, `colours`.
- [ ] `break entity`.

### Symbol
- [x] `define symbol name symbols:peg :` `window x 180 40 x 220 80 ` ("5 ents found"), `:` "Origin" point,
      Return: "Total symbol size = 298 bytes for 5 entities." File `symbols:peg.sym`.
- [x] `draw symbol name symbols:peg :` places; `... parameters mirrorx scale 1.5 angle 30 :` place.
      A placed symbol shows a small mark at its handle. [ ] MIRRORY ABSLAYER EXPLODE.
- [x] `explode symbol:` pick, Return: plain lines and circles (pick where the symbol's handle is).
- [ ] `update symbol`.

### Layers
- [x] `select layer layer 1:` (status bar shows it). [x] `select laycolour colour 2 layer 1:`: 2 red, 3 blue
      (0 black by default; other numbers [ ]). Panel: RESET, COLOUR, LAYER, LAYERNAME, LAYERLIST, ACTIVE, ALL.
- [x] `echo layer excluding layer 1:` (the console showed `Excluding 1:`) hides it after `redraw display`;
      `echo layer all` was then given before saving.
- [x] `list layer`: "Active layer: 0 / Visible layers: 0-255". [ ] `define layer`.

### Display, views
- [x] `zoom window:` two corners; `zoom up` magnifies, `zoom down` reduces; `zoom all`; `scroll window right`
      (the picture moves right); `redraw display`.
- [x] `define viewport name plan scale 50 units metres :x 20 20 x 220 180 x 20 20 ` Return (two corners on the
      sheet, then the origin): dashed frame.
- [x] `select viewport viewport plan :` and `select viewport sheet` Return. Status bar: PLAN, 8 x 10, M.
- [x] `move viewport:` click inside (shows `PLAN`, "From To", **no colon**), from, to, Return (`viewport-moved`).
- [x] `delete viewport viewport plan :` Return: the view and what is in it go.
- [x] `list viewport`: "Viewport: SHEET / Width: ... Height: ... Units: millimetres Scale: 1.000000 / Origin:
      ... / Viewport sheet origin: ..."
- [x] `select grid size 10`, `echo grid on|off`, `list grid`, snap: see "Grid" above. [ ] XPITCH YPITCH ISO XAXIS YAXIS.
- [ ] `select environment`: panel UNDO (BUFFERSIZE, LIST), AUTORETURN, BORDERS (seen on screen; no picture kept).

### Verify
- [x] `measure distance:` two points: "Distance: 80.000000 millimetres, delta x: 80.000000 delta y: 0.000000"
      (metres in a metre view).
- [x] `measure angle:` two points: "Absolute angle is: 9.826147 degrees."
- [ ] `measure area:`: one click inside a shape gave "Not enough data points." (needs points; `entity` option).
- [x] `verify entity:` pick: "Index, Type, Viewport, Layer, Database size, Graphics data size", then each data
      block, e.g. "Arc parameters ... Radius: 12.000000 Start angle: 0.000 End angle: 360.000" (`s30`).

### Plot
- [x] `plot hpgl`, `plot epson`, `plot iff`, `plot preferences`: see "Plots" above. [ ] SHADEPITCH NOFILL MONO.
