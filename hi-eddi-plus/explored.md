# Hi-Eddi Plus (C64, "HI-EDDI+ 1985 BY HANS HABERL"): explored

Disk "bestell-nr.90136" m & t. Marks: **[x]** tried in VICE (screen seen), **[c]** read from the program's machine code, menu
file or BASIC listings but not tried, **[ ]** open. Screens: `~/work/hi-eddi-plus/shots/NAME.png` (work folder).

## For the writer
The guide is written (`../guide.md`); what is tried and what is not is in `review.md`. Corrections found while finishing
(they overrule the lines below): **SPACE shows the tablet but a second SPACE does not leave it** (a command key does, HOME
included); the crosshair step at start is 8×8; you start on picture 2; SHIFT+HOME and the "Clear" field only home the
crosshair (both tried); a key held 0.2 s or more repeats (use HOLD=0.1 in `drive.sh`).

## Printing  [x]  (C=+P "Print")
Driver `over2` (VC1525/MPS801) from the program disk. Prompts seen: `BILDNUMMER:` 1, `DRUCKEN (J/N)?` J, `BILDUNTERSCHRIFT:`
(typed a caption), `NOCHMAL (J/N)?` N, back to the picture. VICE with `-iecdevice4 -device4 1 -pr4drv raw -pr4output text
-pr4txtdev 0 -prtxtdev1 FILE` caught 9465 bytes (shots pr1-pr8). Other drivers: `drucker` (BASIC), see the guide.

## ext and menuemaker
- [x] `ext`: C=+L, G, `EXT` installs it (picture comes back empty); the next C=+L shows "***** EXTENDED DISK-SYSTEM *****"
  (G B F A K L P D Z S M). Its loaders were not tried.
- [c] `menuemaker` (BASIC, listing read with petcat): asks for a disk with `MENUE.PIC`, steps through the fields, renames
  `menue` to `menue.alt`, saves `menue`, `Noch eine Kopie (j/n)`, ends.

## Reopen and remade test files  [x]
All test files loaded again in a fresh start and compared by eye with the reader's renders: they match
(`../testdata/reopened/`). `circle`, `sprite1`, `text`, `rectfill` made anew.

## Other files on the disk  [c]
`ext` ("***** extended disk-system *****": loads G, bitmap compander, F, adventure-grafik-system, Koala, Blazing Paddles, Paint Magic,
Doodle, Z, S, macro), `pic-loader` / `get picture` (BASIC: show a picture from own programs, `SYS 900,"NAME"`), `*.zs` character
sets (load with Z), `*.cs` (33-block pictures of fonts), `*.pic` samples, `3d-clips`, `netzgrafik`, `bmc-$9e00`, `ags`. Side B: `al.syndr.`, `gg`.

## German texts, as shown
`FARBE (J/N)?` colour (yes/no)? · `MENUE (J/N)?` menu? · `LOESCHEN (J/N)?` erase? · `G=GRAFIKBILD` hi-res picture · `F=FARBBILD` colour
picture · `S=SPRITE` · `Z=ZEICHENSATZ` character set · `FILENAME:` · `COMMAND:` · `SEQUENZ:` sequence · `SCHRITTWEITE F1 :` step width.

## Start  [x]
`LOAD"HI-EDDI+",8,1`-style start (autostart), title "HI-EDDI+   1985 BY HANS HABERL", then, answered with J or N:
`FARBE (J/N)?` (colour?), `MENUE (J/N)?` (load the menu tablet, file `menue`, 37 blocks, ~25 s), `LOESCHEN (J/N)?` (clear the
picture memories? N keeps what is in RAM). With MENUE J the tablet is on the screen after loading.
(Shots q2-q4. The save test, which answered N, was asked only two questions: with FARBE N the MENUE question does appear in the code
for both; see Open.)

## The menu tablet
- [x] It is **picture memory 1** (file `menue`, loaded at start). **SPACE** shows it, SPACE again leaves it. In the text tool, fire opens it.
- [x] While it is shown, any command key leaves it and runs the command; fire on a field does what the field's key does.
- [c] 20 × 12 fields of 16×16 pixels; the key of each field is stored in the picture's bottom 8 pixel rows ($3E00), with the mark
  "CBM80" at $3FE0. `menuemaker` makes new ones. Table below ("Tablet fields") is decoded from the file (`tools/menukeys.py`).

## Cursor, fire, modifiers  
- [x] Fire = **RETURN** or the joystick button (port 2). Move: **cursor keys** (SHIFT = the other way) by the step of the current
  step set, or the joystick (pixel by pixel, speeding up). [c] A proportional mouse/paddles on the port are read too.
- [x] While drawing, **SHIFT (or C=, CTRL) held at fire erases** in draw tools [c: `$028D` non-zero]; in Paint SHIFT fills with a 50 % chequer [x].
- [c] SHIFT/C=/CTRL are read when the program *gets to* the key, so keys typed ahead during a paint or a disk access can lose them [x seen].
- [x] **HOME** cursor to the top left. **SHIFT+HOME** does the same (screen not cleared). **C=+HOME clears the picture** (bitmap only, no question, no undo).
- [x] No undo anywhere. A spare picture is the undo: C=+n copies picture n into the current one.

## Tools (a key selects, fire uses)
- [x] **D** freehand dot (hold fire and move). Screen d/p2.
- [x] **SHIFT+D** freehand with a thick pen (3 px). p3.
- [x] **L** line: fire at start, fire at end. d1.
- [x] **R** rectangle: two opposite corners. d2.
- [x] **C** circle: centre, then a point on it; drawn round on the TV (horizontal radius corrected). d3, d4. (C=+C = disk command.)
- [x] **P** paint from the cursor; SHIFT+fire = chequer pattern; slow (several seconds); [c] RUN/STOP breaks it off. p1. (C=+P = print.)
- [x] **J** spray: hold fire; a square cloud about 32 px. p4. [c] with SHIFT it erases dots.
- [x] **T** text: type at the cursor, see "Text" below.
- [x] **M** move/copy block: fire at one corner, fire at the other (the block snaps to 8×8 cells, shaded), then fire where the copy's
  top left goes; the original stays. v1-v3. Further fires place more copies.
- [x] **↑** recall the last M block to place it again (switches to the picture it was taken from). v4. Without a block it shows picture 1.
- [x] **G** get: 24×21 pixels at the cursor into the sprite buffer (frame shown). g1.
- [x] **S** stamp the buffer (replaces what is under it). g2.
- [x] **A** append: stamp with OR (both stay). g5.
- [x] **E** erase the 24×21 area under the cursor. g6.
- [x] **SHIFT+M** mirror left-right, **SHIFT+T** turn by 180°: the **whole picture** (g3, g4: all drawings moved), not the G buffer.
  [c] After an M block has been defined they work on that block instead.

## Pictures in memory
- [x] **2 … 6** show picture 2 … 6 (the current one is swapped away, nothing lost). Picture 1 is the menu tablet if loaded.
- [c] Without colour there are 7 pictures (key 7). [x] With colour, key 7 did nothing; [c] picture 7's memory holds the colours of the others.
- [x] **C=+n** copy picture n into the current one.
- [x] **X** then n: exclusive-or picture n into the current one; **O** then n: OR; **U** then n: AND ("und"). Screens l0-l3.

## Text (tool T)
- [x] Characters go at the cursor, then the cursor advances by the **current horizontal step**: with 1 px steps they pile up. Choose
  **C=+F3** (8 px) first. t1.
- [x] **Commands need CTRL** in this tool: CTRL+L = line tool, CTRL+Z = rotate, CTRL+5 … (any plain or SHIFT key is typed). HOME,
  C=+HOME, cursor and F keys work as usual.
- [x] **CTRL+9** reverse characters on, **CTRL+0** off. **DEL** removes the character before the cursor.
- [x] **C=+SHIFT** switches lower/upper case (the C64's own two character sets).
- [x] **RETURN** (fire) opens the menu tablet. [c] without a tablet: zoom.
- [x] **Z** (from the tablet) or CTRL+Z: writing direction turns by 90° each time (4 positions). t2, t3.
- [x] **SHIFT+Z** copy the character set into the current picture (40 characters a row, 6.4 rows) and use *that picture* as the font:
  edit the shapes there. i2. **C=+Z** back to the built-in font [c].

## Colour (answered FARBE J)
- [x] **B** / **F**: each press steps the colour (border shows it) and selects the colour brush for Background / Foreground:
  fire colours the 8×8 cell. f1-f3.
- [x] **SHIFT+B** / **SHIFT+F**: the whole picture's background / foreground takes the border colour. f4, f5.
- [c] SHIFT held while brushing restores the cell's colour from the stored copy.
- [c] Without colour, B and F only change the border.

## Zoom (sprite editor): SHIFT+SPACE (also SPACE without a tablet)
Shows 24×21 pixels enlarged with a life-size view beside it. From tools D…J it edits the picture under the cursor; from G/S/A/E
(and tool numbers ≥ 11) it edits only the buffer [c].
- [x] **G** grid on/off, **M** mirror, **R** rotate 90° (clockwise), **T** turn 180°, **I** invert, **SHIFT+HOME** clear, **SPACE** leave.
  Screens z1-z8. Fire sets a pixel [x].
- [c] SHIFT+fire clears a pixel; cursor→ / cursor↓ shift the content (SHIFT the other way); **O** OR, **U** AND, **X** EXOR with the second
  buffer; **C** swaps with the second buffer; **B** border colour; **\*** blinking cursor.

## Steps and stored positions
- [x] **C=+F1/F3/F5/F7** choose step set 1-4: 1×1, 8×8, 24×21, 160×96 pixels [c values]. Tablet "Step 1-4".
- [x] **H** / **V**: `SCHRITTWEITE F1 :` (step width) changes the horizontal / vertical step of the current set (F1, F3, F5 or F7 is
  named in the prompt). Tried H with 16. h1, h2.
- [x] **SHIFT+F1/F3/F5/F7** store the cursor position, **F1/F3/F5/F7** jump to it. h2, h3.

## Animation
- [x] **SHIFT+W** `SEQUENZ:` (sequence), type the frames, RETURN. [c] Default `ABCDEFGHIJKLMNOPQRSTUVWX`.
- [x] **W** play it (seen once, h5: a window showing other pictures). [c] digits = whole picture 1-7; letters A-X = a quarter of
  picture 1-6 (A-D quarters of picture 1, E-H of 2 …); `@` = pause; the window has the size and place of the last M block;
  **+** faster, **−** slower, SHIFT step/backwards, **RUN/STOP** ends. Playing uses picture 7 (colour: 6) as work space.

## Other keys
- [x] **SPACE** menu tablet on/off (zoom if no tablet was loaded [c]).
- [x] **I** invert the whole picture (tablet "Inv"). c6.
- [c] **←** back to the graphics screen (after a text screen).
- [x] pressed, effect not seen on stills: **\*** cursor blinking on/off (tablet's lamp), **+** / **−** cursor fast / slow.
- [x] **C=+Q** resets the computer at once, no question: everything unsaved is lost. j4. (Plain Q does nothing.)
- [c] Keys with no command: 8, A-Z not listed here (E, G, S… listed), `N` appears in menuemaker's list but not in the program.

## Disk
- [x] **C=+S** save, **C=+L** load: menu `G=GRAFIKBILD  F=FARBBILD  S=SPRITE  Z=ZEICHENSATZ  ?` ([c] without colour `F` is not
  listed), then `FILENAME:`. Device 8. G, F, S, Z all saved [x].
- [x] **C=+D** directory ("Dir"), any key back.
- [x] **C=+C** `COMMAND:` sends a DOS command (tried `i0`); [c] an error message is shown and waits for a key.
- [c] A file loaded with G whose bytes 4-8 are "CBM80" is started at $2005 (program extensions).

## Tablet fields (20 columns × 12 rows of 16×16 px; column,row from 0)
Draw D (0-4,0) · Draw SHIFT+D (0-4,1) · Line L (row 2) · Rec R (3) · Circle C (4) · Paint P (5) · Spray J (6) · Move M (5-7, rows 1-2) ·
Recall ↑ (row 3) · X / O / U (row 4) · mirror SHIFT+M (row 5) · turn SHIFT+T (row 6) · Append A, Stamp S, Get G, Erase E (8-11, rows 1-4)
· Zoom SHIFT+SPACE (rows 5-6) · Text T (12-14, rows 1-2) · turned Text Z (rows 3-4) · Zcopy SHIFT+Z (row 5) · C= symbol C=+Z (row 6)
· Inv I (15-16, rows 0-1) · Clear SHIFT+HOME (17-19, row 0) · + − lamp(*) (row 1) · 2 3 4 5 6 (15-19, row 2) · Copy C=+n, Exor X n,
Or O n, And U n (columns 15-19 = picture 2-6, rows 3-6) · Walk W (0-1, rows 7-8) · Seq SHIFT+W (rows 9-10) · Brush Foreground F (row 7),
Brush Background B (8), Total Foreground SHIFT+F (9), Total Background SHIFT+B (10), columns 2-17 = colours 1,15,7,13,3,14,4,10,8,5,12,6,2,9,11,0
· Step 1-4 = C=+F1/F3/F5/F7 (column 18, rows 7-10) · Hor H (19, rows 7-8) · Vert V (19, rows 9-10) · bottom row: Dir C=+D (0-3),
Load C=+L (4-7), Save C=+S (8-11), Disk C=+C (12-15), Print C=+P (16-19).

