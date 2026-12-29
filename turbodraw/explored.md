# TurboDraw: what was tried (29 Dec 2026)

Sources: `TBDRAW.DOC` (user's manual, "Last Revised 09/09/89"), `READ.ME`, in-program Help page, menu strings in
`EZCAD.COM`. `[x]` tried to the end here, `[ ]` open. Screenshots in `shots/`; drawings in `../testdata/`.
By Daytron Electronics Inc., Richardson, Texas. Title screen registration price $69.

## For the writer
The guide is written (`../guide.md`, see `review.md`). Settled in the writing stage, shots in the work folder only:
- write Tif and Print: the opening screen comes back; **press Enter** and the output is complete. That was the whole
  TIF puzzle.
- Quit: "Abandon drawing (Y/N)?". Exit: writes to the file last loaded or saved; unnamed: "Save file name:", and Esc
  there leaves **without saving**.
- Load with a drawing on screen: "Clear current drawing (Y/N)?" (y replace, n merge; after merging the current name
  is the merged file's). cleaR and sheet change: "Drawing will be cleared, (Y/N)?" (only if there is a drawing).
- plOt works once INSTALL (menu 3) has set plotter type, model and COM port; DOSBox-X `serial1=file`. Default file
  SPOOL.0. HP 7475A: pen = colour+1; 7510A: pen 1 only.
- TBSYMB works (menu 2). `.CFG`: `load draw tbdraw my.cfg`. The demonstration runs.
- Del, Copy, select Object, rotate Y, pan, FLOW/MECH.LBR: tried, work. Print with no driver does nothing.
- W2/W4 show 22X14 / 44X14 in the status column.
**Open**: reduce 84.7%, enlarge 118%; sheets C D W3 B' C' D' E' W' W2' W3' W4'; keypad cursor keys, Ctrl, Alt;
INSTALL's other drivers; CVTOLD, FNTTXT, TXTFNT, EZPRINT, EZMODE, EZMOUSE.
**Traps**
1. Fill patterns, Grid, Snap, Trim do nothing (registered version). No message says so.
2. Colour choice toggles (see Style).
3. A right click on the main menu after drawing picks up the last shape; another throws it away.
4. Line tools need two right clicks to leave, shape tools one.
5. Keys run menu commands when no prompt box is open.
6. Arrows, dimensions, `+` in circles are loose lines, not single entities.
7. Draw icon names are ours; the program shows pictures only.

## Start and screen
- [x] DOS menu from `DRAW.BAT`: 1 Start drawing. Registration screen, "Press <Enter> to continue".
- [x] Main menu: Draw, Edit, Config, File, Style, Help, Library. Below it "11x8.5" (sheet) and, while pointing,
      X / Y in inches (X from left, Y from bottom of the printable area).
- [x] Select = left button (manual: also Enter, F1). Cancel = right button (also Esc, F2).
- [x] Single keys: D E C F S H L open the menus; the capital letter inside a submenu picks the item (`c r y` clears).

## Draw (icon grid 7 columns x 7 rows; 49 icons, names are mine: the program shows icons only). shot m_draw
Column 1 (all two clicks, except polyline):
- [x] rectangle (two corners)
- [x] rounded rectangle
- [x] diamond
- [x] triangle
- [x] circle: centre, then a point on the radius. A `+` marks the centre and is part of the drawing
- [x] ellipse (two corners of its box)
- [x] multi-segment line: each click adds a corner; right click ends, second right click leaves
Column 2 (line types, two clicks):
- [x] plain line  - [x] arrow at end  - [x] arrows both ends  - [x] dot at end  - [x] dots both ends
- [x] open circle at end  - [x] "hop" (line jumping over another): fixed size, one click
Column 3:
- [x] curve from start, control point, end (3 clicks); the curve does not pass through the middle point
- [x] half circle: start, end, drawn clockwise   - [x] quarter circle: start, end
- [x] arc: centre, start (sets radius), end; clockwise. A dotted full circle stays on screen until a redraw
- [x] curve with two tangents (Bezier): **4 clicks** = start, point giving the start direction, point giving the end
      direction, end (shots/curve3.png). With only 3 clicks nothing is drawn
- [x] curve with arrow head at the end: 3 clicks
- [x] corner (rounded elbow): 3 clicks
Column 4:
- [x] "long wavy line": any number of points, then right click twice. Smooth, stays well inside the points
- [x] "wavy line": same input, passes closer to the points
- [x] perpendicular: first click on a line, second sets the length; the new line is at right angles to it
- [x] dimension: two clicks; draws |<-- 1.94 -->| with the measured inches. While placing, bottom left shows
      angle (000°) and the x, y distance (+1.95, +0.00)
- [x] TEXT: click, type; Enter starts a new line; Ctrl-Z ends the block; then right click to leave.
      Manual: Ctrl-C aborts; Backspace/Delete deletes; 256 characters a block; typing always inserts
- [x] horizontal-line fill, vertical-line fill: nothing happens (see below; 23 fill icons = these 2 + 21)
Columns 5-7:
- [x] 21 fill patterns: **no effect in this copy**. All 23 fill icons were tried, each inside its own rectangle:
      nothing drawn, nothing saved (`FILLS.DRW` holds only the 92 lines). "Pattern fill" is listed on the title
      screen among the features of the registered version. Manual: click inside a closed area.

## Style. shot m_style
- [x] Small / Regular / Large font
- [x] sIngle / Double / Triple / dOtted / dasHed line (keys 1-5 set line and font together: 1 single+regular,
      2 double+small, 3 triple+large, 4 dotted, 5 dashed)
- [x] White Blue Green Cyan rEd Magenta Amber: stored for plotting; the screen stays white
- Manual says an asterisk marks the current choice; none seen.
- [x] **Colour trap:** choosing a colour XORs its number (white 0, blue 1, green 2, cyan 3, red 4, magenta 5, amber 6)
      into the current one instead of replacing it. From white you get the colour you pick; to get back to white pick
      the same colour again. Picking White does nothing. Blue then Green gives cyan's number, and so on. Seen in two
      runs; line type and font replace normally.
- [x] "cHange style" applies the current line type: pick the style (key 1-5), then select.

## Edit (20 items). shot m_edit
- [x] Edit text (e e): click the start of the block; cursor appears **at the start** (manual says the end); arrow keys
      move, typing inserts, Ctrl-Z ends. `OLD TEXT` + 3 x Right + `ER` gave `OLDER TEXT`
- [x] select elemeNt: click near a control point; dotted box, `?` cursor; click again to confirm; a second element
      sharing the point is offered next (shot el3). Saving the result: not tried
- [x] select Object: click on a rectangle selects all of it, `?`, click to accept
- [x] select Section: two corners; you are back on the main menu with a dotted box. A right click then only deselects
- [x] reduce 70.7% (`ED_RE70`), enlarge 141.4% (`ED_EN141`): about the centre of the selection, stays selected
- [ ] reduce 84.7%, enlarge 118.0%
- [x] rotate X, rotate Z: dotted cross through the centre with two rays; move the pointer to set the angle, click.
      Z turns the selection; X shrinks its height (`ED_ROTX`)   - [x] rotate Y (width shrinks)
- [x] cHange style: with nothing selected gives a crosshair; mark two corners; takes the current line type
- [x] Trim: does nothing (registered version only, by the title screen)
- [x] Cut  - [x] Paste (click = top left corner of the box; repeats until right click)
- [x] Move: after selecting, click the new place
- [x] delete Last obj (removed the whole last shape)   - [x] Deselect (used to put selections back before saving)
- [x] Redraw (e r): repaints; removes the arc's guide circle
- [x] edIt obj name: box "Object name:", type, Enter. With a selection made first (`OBJNAME`, record type 5)

## Config (27 items, 3 columns). shot m_conf
- [x] sheets B, A', E: the start-up banner comes back ("Press <Enter> to continue") and the drawing is empty; status
      shows 8.5x11, 44X34. On E the screen shows half scale (stored numbers are double; manual says 70.7%)
- [ ] sheets C D W W2 W3 W4 B' C' D' E' W' W2' W3' W4'
- [x] Full view: reverse-video thumbnail of the sheet at top left (shot full)
- [x] cleaR: "Drawing will be cleared, (Y/N)?" (corrected: "Clear current drawing" is Load's question)
- [x] border Lines (triple-line frame)   - [x] iNfo box (title block bottom right, sheet letter in it); both are
      ordinary lines and text in the file (`BORDER`)
- [x] Grid: no dots appeared. [x] Snap to grid: the next line's ends were not snapped. Both registered version only
- [x] vIew = 1/2 (shot half)   - [x] view = X 2 (shot x2; after two X2 from 1/2)   - [ ] View = 1:1

## File (14 items). shot m_file
- [x] Read into cut: "Load file name:", then Paste-style box, click to place (`PART`)
- [x] Write from sel: "Save file name:", writes only the selection (`PART.DRW`)
- [x] write pcX file   - [x] write Tif file: worked in the save test; here, "Image file name:", `shapes`, Enter, two
      tries (without and with printer driver) wrote no file; the second ended on the start-up banner. Open
- [x] load liBrary: `elec` replaced the Library grid with the 32 symbols of ELEC.LBR
- [x] Load: adds to what is on screen (manual: merges); keeps the current sheet size (SIZE_E on A shows at twice size)
- [x] Save: "Save file name:", `.DRW` added, old file kept as `.BAK`
- [x] dIr: "DIR" box, Enter, lists names and sizes over the drawing area (shot dir1)
- [ ] Del  - [ ] Copy (prompts from EZCAD.COM: "File to be deleted:", "Source file name:", "Destination file name:")
- [x] Print to a file (save test, needs a printer driver; here EZCAD.TMP holds the drawing)
- [ ] plOt: "Device name: SPOOL.0"; Enter, or a file name (save test), gives "Device offline or not supported" and an
      empty file, with the HPGL driver loaded. Tried twice, open (INSTALL with an HP plotter and port not tried)
- [ ] Quit ("Abandon drawing (Y/N)?" seen in save test)  - [ ] Exit

## Help
- [x] one page of single keys (shot m_help): 1-5 styles, G snap on/off, O absolute/relative coordinates,
      Ctrl show contents of dotted box, Alt stretch dotted box, upper-case letter picks a menu item.

## Library (icons, DRAW0.LBR). shot m_lib
- [x] place symbols: pick icon, click; fixed size; one right click leaves (`LIBRARY`: transistor, resistor, NAND)
- [x] load ELEC.LBR  - [ ] FLOW.LBR, MECH.LBR
- Grid positions: column c x=96+32c, row r y=36+24r; DRAW0.LBR shows 4 rows of 13, 13, 13, 11.

## Keys and mouse behaviour
- [x] auto-delete: a right click on the main menu after drawing picks the last object up as a dotted box; a second
      right click throws it away; a left click drops it (as often as you like).
- [x] auto-select: a click in the drawing area with no tool reopens the last submenu
- [x] O (relative coordinates): no change seen; G/snap, Ctrl drag and Alt stretch are on the registration list
- [ ] pan at the edges, keypad cursor keys, Ctrl, Alt

## Other programs on the disk
- [ ] TBSYMB (symbol library builder)  - [ ] DRAW menu 4 demonstration (`.CFG` scripts)  - [ ] INSTALL (configure)
- [ ] CVTOLD, FNTTXT, TXTFNT, EZPRINT, EZMODE, EZMOUSE (from READ.ME / manual)
- DXF converters DRWDXF / DXFDRW and DRWPAR (parts list): READ.ME describes them; not on this disk.
