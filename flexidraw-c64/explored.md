# Flexidraw 5.5 (C64): what was explored, 29 December 2026 (two passes)

## For the writer
Two explore passes, then a finish stage and the guide (`../guide.md`; what was and wasn't tried: `review.md`).

Finish stage (screens seen in VICE, work folder `shots/`):
- [x] Add Color: input device -> calibration -> "Loading Pen Palette Color Program" -> Pen Palette Filer. Loaded
  `circle`, pots A-W, colour bar with FORE/BACK (flips after each colour), painting whole cells, `?`, EDIT
  (RETURN, ZOOM, ABORT CHG'S), F8 = filer, 3 "SAVING COLOR ARE YOU SURE?" y -> `circle.gp`, reloaded with colours.
  `C` only lights up. Paint landed about 2 cells up-left of the pen. (n02-n13)
- [x] Show Picture (from the System Menu), Send Picture Over Modem (= transmission system), 1520 plotter, sprite
  editor, sprite animator (both via "Sprite System Loader"): first screens. `transgraph`/`show picture` autostarted
  on their own ended at the System Menu. (sp_*.png)
- [x] Shade again, saved and reopened after restart (testdata `shade`).
- [x] Filer 5: "file name to erase:", y -> "01, FILES SCRATCHED". 6: "new disk name,id:", y -> "00, OK", empty disk.
- [x] Load after restart leaves Pixel + Point. Missing name: "62, FILE NOT FOUND", page kept. Existing name:
  "63, FILE EXISTS". SHIFT+CLR wipes; second Left-arrow draws the line; right/middle button do nothing; F1 chequers.

### Exact steps (Point mode: third word `Pixel` or `Grid`, fourth word `Point`)
Touch the fourth word until it says `Point` (Draw -> Point -> Rubbr). "Arrow" = where the pen last touched; "cross" =
first point. The Left-arrow key (VICE: host End) drops the cross at the arrow and shows the second word set.
- **Line:** touch point 1, press Left-arrow, touch point 2, then EITHER press Left-arrow again OR touch `Line`.
- **Box:** touch corner 1, Left-arrow, touch corner 2, touch `Box`.
- **Arc / Ellps / Circl:** touch point 1 (centre for Circl), Left-arrow, touch point 2, touch `Curve`, then the word.
  Arc = quarter ellipse leaving point 1 horizontally; Ellps = inside the rectangle; Circl = through point 2.
- **COPY** (Grid): touch top left of the block, Left-arrow, touch bottom right, touch `COPY`. Cells are 8x8.
- **PASTE:** touch the top left of the destination, touch `PASTE`. Row 8 chooses the mode (touch to cycle):
  `Test` = XOR (paste twice at the same spot removes it), `With` = adds to what is there, `Over` = replaces the block.
- **Shade** (Grid): mark the block like COPY, touch `Shade`, touch a pattern. The pattern is ANDed with the ink in the
  block: black areas become patterned, lines become dashed, white stays white. (The palette's `Edges` word: no effect seen.)
- **Fill:** touch inside an area, touch `Fill`, touch a pattern (or type a character to fill with it).
- **Zoom:** touch the spot, touch `Zoom`, touch big pixels, `RETURN`.
- **Text** (Grid): touch the start cell, type.
- **Rubbr:** Left-arrow drops the cross at the arrow; each touch moves the line from the cross to the new spot (the old
  one disappears); Left-arrow again keeps it. Starting with Left-arrow then: touch point 1 first.

### Using a symbol library
1. F8, `2`, type `schematic.lib` (or `architect.lib`, `math.lib`; side 2 in the drive), RETURN, key, `7`.
2. Touch the third word to get `Grid`. Mark a symbol between its corner dots and `COPY` (tried: AND gate, cells x 120-151, y 32-47).
3. Touch `Page1` to get `Page2`, touch the destination, `PASTE`. The copied block survives the page change.
The library load replaces the current page, so load the library first, or save your drawing and load it on the other page.

### Fonts
F8, `3`, type the file name, RETURN; `FONT ONE OR TWO:1` shows with the cursor on the 1: type 1 or 2 over it (do not
delete), RETURN; wait for `DISK STATUS: 00`, any key, `7`. Then touch row 11 to choose `Alpha` (built-in lower/upper
case), `Font1`, `Font2` (whatever was loaded in that slot; with nothing loaded Font2 typed horizontal bars) or `Symbl`
(the C64 capitals/graphics set; Shift gives graphic signs). `gothic` in Font1 works as ordinary one-cell letters.
**Times is 2x2 cells a letter:** load `/times` into 1 and `^times` (C64 up-arrow key) into 2. In Font1 type the letter
then Shift+letter (top halves), on the next line in Font2 the same two keys (bottom halves). `old english` is named the
same way, so presumably works the same (not tried).

### Printing
Touch `Print` (row 12): the menu changes to `1X 4X`; touch a size. The border turns red while it prints. 1X tried
with Commodore 1525/801: graphics mode (CHR$(8)), 1:1 pixels, the 272x200 canvas with a 104-dot left margin.
VICE: needs `-device4 1 -iecdevice4 -pr4drv raw -pr4output text -pr4txtdev 0 -prtxtdev1 FILE` (with `-virtualdev4`
nothing was written). `tools/render_1525.py FILE out.png` draws the capture. Sample: `../testdata/box.print-1525.*`.

### Traps
- In Point mode a second Left-arrow draws a line from the cross to the arrow. Use it only if you want that line.
- Line/Box/Curve/COPY/Shade are hidden until Left-arrow; the menu flips back after each shape.
- Typing does nothing unless the third word says `Grid`. After loading a picture it said `Pixel` again.
- Grid mode also snaps points: a Line touched at x 20 and 250 was drawn from x 24 to 248.
- SHIFT+CLR/HOME wipes the page at once. Saving under an existing name: "63, FILE EXISTS".
- Loading a name that is not on the disk: "62, FILE NOT FOUND", old page stays.
- Saving takes 30 s or more at normal speed; wait for `DISK STATUS`.
- Set Preferences: after choosing Commodore 1525/801 (and, from the listing, 1526) the colour-printer question shows
  `No / Yes` instead of printers (a bug in the program: it reads the cable question's list) and writes `colcccc.obj`.
- The master disk is nearly full: save to another disk. Leave VICE with Alt+Q.

## Start and system menu (tried unless marked)
- [x] System Menu: Draw Picture, Add Color, Send Picture Over Modem, Show Picture, Copy Flexidraw, Set Preferences
  (cursor keys + Return). Draw Picture and Set Preferences used.
- [x] "Select Input Device:" Mouse, Joystick, Touch Pad, Light Pen. Light Pen asks "Please touch the pen to the
  line:". After touching it the pen is pixel exact in VICE.

## Screen
Canvas 272 x 200 at the left, a column of words at the right (rows 0-12 below). Touch a word to use it.
Arrow = pen position (tip at lower left). Cross = the first point for shapes.

## Menu words
- [x] 0 `Page1`/`Page2`: two separate pictures in memory; touching switches.
- [x] 1 `Invrt`: inverts the page; again restores.
- [x] 2 `Pixel`/`Grid`: Grid works on 8x8 cells and enables typing, COPY and Shade.
- [x] 3 `Draw` -> `Point` -> `Rubbr` -> `Draw`.
- [x] Left-arrow key (host End): flips between the two sets of rows 4-8.

### Draw mode
- [x] Drag the pen to draw (two straight drags gave exact straight lines). Row 4 `Sktch`/`Spray` toggles.
- [x] `Spray`: sets pixels only at the sampled pen positions, not joined: a drag gives a dashed or dotted trail, holding still
  gives one dot (testdata `spray`). `Sktch` joins the positions into lines.

### Point and Rubbr modes, first set
- [x] 5 `Fill`: opens "Fill" with 14 patterns (2 columns x 7). Put the arrow inside an area, choose Fill, touch a
  pattern: the area fills, visibly, line by line. **Any typed key fills with that character instead** (Left-arrow
  filled a box with arrows).
- [x] 6 `Zoom` (around the arrow): big pixels, real-size preview top left, bar `ABORT RETURN << up down >> INVERT`.
  Touching a cell set a pixel; `>>` scrolls; `RETURN` keeps the changes. ABORT, INVERT, unsetting: not tried.
- [x] 7 `PASTE` (Point mode only): pastes the copied block at the arrow's cell.
- [x] 8 `Test` -> `With` -> `Over` (-> back): paste mode: XOR / OR / replace (testdata `paste`; see For the writer).

### Point mode, second set: two points
Move the arrow to point 1, press **Left-arrow** (the cross jumps there), touch point 2, touch the word.
- [x] 4 `Line`: cross to arrow; then the cross moves to the arrow (when the second set is shown again).
- [x] 5 `Box`: rectangle with cross and arrow as opposite corners.
- [x] 6 `Curve` opens `Arc`, `Ellps`, `Circl` (rows 4-6):
  - [x] `Arc`: quarter ellipse, leaves the cross horizontally, arrives at the arrow vertically.
  - [x] `Ellps`: ellipse inside the rectangle cross-arrow.
  - [x] `Circl`: centre at the cross, radius = distance to the arrow; arrow level with the centre gave rx 60,
    ry 45 pixels (drawn round for the screen's pixel shape). Arrow off the horizontal: not tried.
- [x] 7 `COPY` (Grid only): copies the block of cells between cross and arrow. Worked with PASTE.
- [x] 8 `Shade` (Grid only): opens `Edges` + 14 patterns; ANDs the pattern with the ink in the marked block.

### Rubbr mode
- [x] Second set shows only `Line`. Rubber band from the cross to each new touch; Left-arrow keeps it.
  (Touching the word `Line` here: not tried.)

### Bottom rows
- [x] 9 `Cross`: dotted full-screen crosshair through the arrow, on/off.
- [x] 10 `Filtr`: highlights when on; smooths freehand strokes a little (same zigzag twice: slightly lagging,
  kinked corners with it on). Older library pictures show the word as `AVERG`.
- [x] 11 `Alpha` -> `Font1` -> `Font2` -> `Symbl`: character set used for typing.
- [x] 12 `Print`: `1X 4X` submenu; 1X printed (see For the writer). [ ] 4X.

## Typing (Grid mode)
- [x] Touch where the text should start, type. A cursor shows at that cell. Letters are lower case, SHIFT gives
  capitals, RETURN goes to the left margin of the next line. Cleared nothing else.

## Keys
- [x] F8 (SHIFT+F7) filer. SHIFT+CLR/HOME clears the page. F3 changed the border colour.
- [ ] F1 chequered background, F7 scrolling (RUN/STOP leaves): from try.md. F5: unclear.

## Filer (F8), "*** flexidraw filer ***  do you wish to:"
- [x] 1) save a picture file: "file name to save:", then "saving NAME / disk status: 00, OK,00,00 / hit any key
  when ready:".
- [x] 2) load a picture file: replaces the current page.
- [x] 3) load a font file: "font file name to load:", "font one or two:". `gothic`, `/times`, `^times` loaded, each `00, OK`.
- [x] 4) list the directory (scrolls past, then "disk status" and a key). [ ] 5) erase, 6) format ("new disk name,id:", "are you sure? (y/n)").
- [x] 7) return to flexidraw. [x] 8) exit: "please verify quit command: *** are you sure? (y/n)", then "insert the flexidraw
  master disk and press return", then the System Menu.

## Set Preferences (tried)
"Select Printer for Flexidraw:" (the list below) then "Select Color Printer for Pen Palette:", cursor keys + Return, back
to the System Menu. Writes the SEQ files `fp` (printer driver name) and `pp` (colour driver) on the disk. The disk as
found had `DMP1526.OBJ`. "Are you using a Victree Cable:" (No/Yes) comes first for names other than the two Commodores (listing).

## Other programs on the disks (one look: started with LOAD"name",8 and RUN for 14 s)
- [x] `sweetp plotter`: "SWEET-P 100 DUMP", "reset plotter and insert paper", "picture name:?" (prints a picture file on a Sweet-P plotter).
- [x] `flexcopy`: "Make Flexidraw Work Disk", copies the master, "approximately 20 minutes" a side, "hit any key".
- [x] `backup flex 1541`: "Flexidraw fast backup for 1541 drive only", "insert source disk, hit return".
- [x] `flexiplot`: returned to `READY.` with no screen of its own (purpose unknown).
- [ ] `transgraph`, `1520 plotter`, `show picture`, `sprite editor`, `sprite animator`: still loading after 14 s; wait longer.
  From their listings: sprite editor has `f8:quit` and "please verify quit command"; sprite animator "'end' to exit to the
  system menu". Names suggest: 1520 plotter = dump to the Commodore 1520; transgraph = modem transfer (guess).
- [ ] Add Color: from the System Menu it asks "Select Input Device:" like Draw Picture; not taken further.

## From the disk files (not run)
- Libraries (side 2 `architect.lib`, `math.lib`, `schematic.lib`; side 1 `clip art`, "by P. Hughes") are ordinary
  pictures: furniture, bathroom, stairs, walls; integrals, roots, Greek; resistors, gates, transistors; icons.
  Small corner dots frame each symbol. Intended use is evidently: load, COPY in Grid mode, change Page, PASTE.
- Add Color = Pen Palette. Side 2 `tutor1`-`tutor5` are its on-screen course (render them with
  `tools/render_sheet.py`): lettered "pots" are foreground/background pairs; recolouring a pot recolours all cells
  painted with it. Its filer: load picture, save edited picture, save color file, directory, rename, print, return, exit.
- Printer list: C.Itoh 8510 Prowriter, Canon PJ-1080A, Commodore 1525/801, Commodore 1526/802, Diablo
  C150, Epson MX-80, Epson FX-80/RX-80, Gemini-10/15, Gemini-10X/15X, Okidata 84, Okidata 92/93, Quadram Quadjet,
  Radix-10/15, none; "Victree cable" yes/no; a separate colour printer choice.
- Other programs: transgraph, flexiplot, 1520 plotter, sweetp plotter, show picture, flexcopy, backup flex 1541,
  preferences (side 1); sprite editor, sprite animator (side 2).
- Makers: Inkwell Systems, (C) 1987; program file also says "dwight e. phillips / penware".
