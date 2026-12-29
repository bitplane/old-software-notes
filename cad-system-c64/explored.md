# The CAD System V3.0D (Stephen P. Nye, 1984), C64: what was explored (29 Dec 2026)

## For the writer
Sources: `caddoc3.txt` on the program disk (the program's own full manual), the program's BASIC files (detokenize with `petcat -2`; every
command is a BASIC program on the disk), and trials in VICE 3.9 x64sc. `[x]` tried to completion, `[~]` partly, `[ ]` not tried.

**Not tried:** 1350 mouse; SG-10 print routines and MPS `h`; stamp `x`, `v`, CLR; placing a copy with `W`; £ rotate; SPACE,
DEL, shift-RETURN in `t`; RLE positions other than top left; `!`/`*` after a save or load; one-drive use; Figure Draw load,
DEL, CLR and references other than `l`; FastCAD beyond help menu and `Q`; whether the `>` command and new speed-0 value took.

Traps and corrections, most useful first:
- **An RLE file comes back inverted.** C=e loads it with the 256x192 area lit and the drawing dark; `#` puts it right and
  turns the unloaded margin solid (tried).
- **A full data disk gives no error.** A 1541 disk holds 20 hires pictures (33 blocks each, 664 blocks). The 21st and 22nd saves
  ran to "Press a key" or a blank screen and left `0 *prg` entries: the picture is lost.
- **Wait while it draws or loads.** Discs are filled column by column in BASIC (20 s or more); keys pressed meanwhile act late or
  are lost. A command saved too early holds a half-drawn shape (testdata `disc-erased`).
- **Large filled discs have gaps**: one-pixel black vertical stripes at radius 40 (100 columns are drawn, more are needed); radius 30
  is solid.
- Names are cut: `border-on-grid` was saved as `border-on-gri.hr` (C=b and C=a cut to 14 characters, then add `jj`).
- **Polar R is in inches** (screen says "Enter R in inches and Theta in degrees."), not dots as one might think from the manual.
  R=50 gives "R value is too large. Hit any key to continue." R=1, theta 30 from (160,100) drew a line up and to the right.
- Circles and discs are squashed by 0.83 vertically so that they look round on a C64 screen and printer.
- GRID warns first: "NOTE: An overlaid grid cannot be erased. Do you wish to continue?" (`y`). Then "Enter X-axis width in dots.
  (72 dots per inch.)" (default 36) and "Enter Y-axis width in dots. (60 dots per inch.)" (default 30).
- BROKEN LINES asks "Enter the line segment length in dots. (Sixty [60] dots per inch.)" and the space length; defaults 3 and 3.
- Vertical and horizontal waveforms: "a --> horizontal sinewave", "b --> vertical sinewave", "c --> squarewave".
- WINDOW does not use two markers: a small box (24x21, one sprite) is the cursor; fire picks up, fire again places, F1 saves what
  was picked up as a figure (asks drive, then "Filename:", one letter, saved for `f` and `t`).

## Start and screen
- [x] `boot`: title, "Files are on which drive ?" (RETURN = the other drive; 8 or 9), credits, loads usrpkg, syspkg, syspkgii,
      "Erase the present screen ?" (`y`; any other key keeps the last screen).
- [x] Cursor: joystick port 2; steps 1-9 dots, 0 = 25 (value changeable in Disk functions, `s`). Default step 6. Coordinates
      0-319 x 0-199, origin top left (ENQUIRE shows them). 1350 mouse per the manual only.
- [x] Fire places a marker (small cross); RETURN or any command key leaves a routine; unknown keys bring the main menu.

## Keys that work in most routines
- [x] CLR (clear screen 1: "--Screen cleared--" in the menu)  - [x] DEL (undo last draw: a line disappeared)
- [x] `#` invert: line-inverted
- [x] `=` then CLR, a new box, `!` (screen 2 = the copy), `!`, `&` (both together): all as the menu says (G2-G4)

## Main menu (m, M, C=m reach the other menus)
- [x] `b` box: two corners, inclusive (40,40)-(120,100). testdata box
- [x] `B` solid box. boxfill
- [x] `c` circle by diameter: not saved separately; `C` circle by radius: centre then radius point: circle
- [x] `C` with `+` before the first marker: centre mark. circle-mark
- [x] `d` disc by diameter. disc, disc-small
- [x] `D` disc erase. disc-erased (saved before the erase had finished)
- [~] `e` erase line: run on a sine wave, result not inspected closely (sine-border)
- [x] `E` erase box: corners (210,120) (260,170) removed the solid box; DEL brought it back (A0,E1,E2)
- [x] `F` freehand: fire held while moving right then down-right drew the stroke (F1)
- [x] `l` line: line
- [x] `Q`: straight to the BASIC start screen; LOAD"BOOT",8, RUN, erase `n` kept the picture

## More drawing routines (m) and Even more (M)
- [x] `a` arc: quarter circle anticlockwise from marker 1 (140,100) to marker 2 (100,60): arc
- [x] `A` broken lines (10 and 5): one horizontal, one vertical; a diagonal pair drew nothing: dashed
- [x] `h` hexagon: two markers (60,100),(140,100) gave a whole hexagon: hexagon (manual says three markers; two were enough)
- [x] `i` indicators on: tick scales on left and bottom edges with position marks; key returns. [~] `I` off: scales gone (screen blank)
- [x] `j` vertical fanout: origin (100,40), then each fire draws down and across: fan-vert
- [x] `J` horizontal fanout: fan-horiz
- [x] `k` ellipse, three markers (60,100),(180,100),(120,60): ellipse
- [x] `K`: markers on both ends of the slanted line, fire for start, fire for end: a parallel line (K1). Source: a horizontal
      or vertical reference is refused
- [x] `L` continuous lines: polyline
- [x] `n` enquire: after two fires shows X1 Y1 X2 Y2, "Border color is 11", "Background color is 14", "Cursor color is 0",
      "Plot color is 1", "Program drive is 8", "File drive is 9", "9447 bytes free", "Press any key to continue."
- [x] `o` zoom: left arrow (host End) magnifies, fire toggles dots, left arrow writes back (z1-z4). Digit keys and other keys
      drop to the menu
- [x] `O` stamp: `p` picked up a box corner; nothing in default AND on empty screen; `o` OR stamped; `h` mirrored; `i` inverted;
      RETURN gives "Press a key." (O1-O4)
- [x] `p` parallelogram, three corners (60,60),(140,60),(170,120): parallelogram
- [x] `P` polar line: polar
- [x] `r` recti-linear (horizontal then vertical): rectline  - [x] `R` radial: radial
- [x] `s` snap: (40,40)-(120,60) became horizontal, (40,80)-(60,150) vertical: snap
- [x] `t`: spacing 2, line 30; `j` drew figure j repeatedly, cursor-down and £ turned/moved (t0,t2)
- [x] `u` / `U`: large box, fire draws a frame just outside 256x192; `U` at the same place removes it (u0-u2)
- [x] `w` waveforms: sine-h, sine-tall, sine-vert, square
- [x] `W` window: picked up and saved figure `a.fig`
- [x] `f` figures: "File disk is in drive: 9" (press 9/8 or RETURN), key `a` loads `a.fig`; it becomes the cursor; fire stamps it;
      pound sign rotates. figures (the figure was cut from a solid box, so the stamp barely shows)
- [x] `x` crosshatch: "Horizontal or Vertical (h,v)" (v default), "Displacement (1-5-9)": hatch-h, hatch-v
- [x] `G` grid (20, 20): grid  - [x] `y` / `Y`: ticks on the left / bottom edge of screen 2 (Y1)
- [x] `z` border: white frame at the screen edge: sine-border  - [x] `Z` removes it (Z1,Z2)

## Special functions (C=m)
- [x] `C=w` save hires: "SAVE Hires", "$ for directory.", "File Name: ?", adds `.hr`; then "Press a key", "'!' to save screen 2",
      "'*' to retry". `C=r` load: see testdata
- [x] `C=s` save Doodle (adds `dd`); `C=l` load
- [x] `C=b` save compressed Doodle (adds `jj`); `C=a` load
- [x] `C=f` save RLE: a large corner-marked box (256x192) shows the area, fire, then name, adds `.rle`; `C=e` load
- [x] `C=c` colours: press the F key at the menu itself (any other key, SPACE too, leaves); F1 border, F3 background,
      F5 plot, F7 crosshair each stepped one colour (k1-k4)
- [x] `C=d` disk functions: "c Change drive assignments, s Change Speed 0 value, d File disk directory, > Send command to
      file drive, x Exit to CAD", prompt "(c,s,d,>,x):". `d` listed the data disk with "256 blocks free."  `c` took 8 then 9, `s` asked "Speed 0 is presently 25 / New value:", `>` showed `9 >`, `x` left
- [~] `C=p` "Print menu": SG-10: s single screen/single density, S single/double density, d double screen/single density,
      D double/double, c compressed single screen; 1525/MPS-801: p print screen vertical, h horizontal. `p` asks "Screen Link
      (Y/N) ?", `n` then "Print at Left, Center, or Right ?", `c` printed. Captured in the second round with the MPS-803 ROM
      (how-to.md): the screen turned a quarter turn clockwise.

## Other programs
- [x] FIGURE DRAW: the copy in CADV3.ARC is damaged (ends in $1A padding, no end-of-program bytes) and hangs after LOAD.
      Repaired copy (cut after the last whole line, add 00 00, see the guide) ran: reference `l`, fire sets dots, F8 saves
      `k.fig` to drive 8; CAD `f` stamped it
- [~] FastCAD (FASTCAD.ARC, by Brian Eddy). Its first file shows "FAST CAD V1.0 by Brian Eddy ... To Load Fast Cad Type:
      LOAD"FASTBOOT",8 and press return, then RUN; documentation: LOAD"FASTSEQREAD",8, then FASTCADDOCS or CADV3.0DOCS".
      Starting `fastboot` shows "FAST CAD VERSION 1.1 by Brian Eddy / Orginal program by Stephen P. Nye Copyright 1984 /
      With help from: Betty Knight, Jake Lund, Ray Bowman, Bob Onda, Wayne Schmidt, Steve Sileo, Brent Dane, Guy Molinari /
      Which drive are files on (8/9)?" Not taken further. Its docs (PETSCII, in the archive) say common commands (lines,
      boxes, circles, discs, erase box) stay in memory and some keys changed. `cbmconvert` crashes on this .ARC: unpack with
      `unar` and write the files to a d64 with `c1541` (lower-case the ASCII names).

      Second round: drive prompt takes a digit 8/9, loads, "Erase the present screen (Y/N)?", RETURN = help menu, shift-Q = BASIC.
