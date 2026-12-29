# CAD-M (C64), by Mike Milroy, Loadstar #64, (C) 1989: what has been explored

Screenshots named below are in `~/work/cad-m-c64/shots/`. The manual is `cad-m.docs` (PRG, PETSCII) on
the disk; a plain-text copy is `.../unpack/docs.txt`. "help" = from that manual, not tried.

## For the writer

**State after the finishing run (29 Dec, evening; screenshots in the work folder's `shots/`, this run's saves on its `disk.d64`).**

- **Tried and working:** start; MENU #1/#2/#3/DISC layout; COORDS, PUT PNT, ENTER; CURSOR, SLIDE, ROTATE (90 degrees turns the
  status from FRNT to LEFT), MAG (pull towards you: bigger), CLOCKWS; BOX, CIRCLE, CUBE; DRAG (`DRG`), TIP, STRTCH (`STR`,
  HOROZ/VERT = width/height, the big flashing point stays), GROW, MOVE 1, ADDPNT, DELPNT, DELPLN, DUPLCT; `+`, O & +, `-`;
  COL 1-3, COLCHG, 1 FACE, ABFACE, 2 FACE; views LEFT, TOP, BACK, DEFLT; HIDE (also hides the world box's back walls),
  SHOW, DOTS, BNDRY, PERS 0/3; NEW; SAVE, LOAD, MERGE, DIRECTY; NOTES, NEWCOL, range, decimal point; EXIT and `CAD` back.
- **The old face trouble was the script:** `drive.sh` counted column 3 of MENU #2 one line low, so its "2 FACE" was ABFACE
  and its "COLCHG" was 1 FACE. Fixed in the work folder's copy.
- **Colour** is in the top two bits of a polygon's flag byte; two-faced is 0x10 (see `format.md`).
- **Checked against the guide in a fresh start:** the whole first-drawing walkthrough by keyboard; then `2 FACE` solid from the
  back, a right-angled CUBE (6 polygons, save `cube4`), selection with O ONLY + DELPLN, a BASIC program (CAD stays in effect
  until XX, so later lines must not repeat CAD).
- **From the manual only:** T/F COOR, ENCLOS, ALL, FOLLOW, CENTER, F DRAG, SCRATCH, SAV&REP, NEWDISC, SKETCH,
  RIGHT/UNDER/FRONT, PERS 1, CTRL steps, SHIFT+CLR/HOME, the BASIC command list, printing the manual, enhanced demo.
- **Traps:** keys held too briefly are lost when the host is busy (a COORDS value then comes out wrong); a shorter file name
  keeps the tail of the old one; NEW needs fire held; a file saved last stays `*seq` until the drive is used again or VICE quits.
  In the VICE default layout the C= key is Tab and CTRL is left Ctrl. Typing `:` or `"` by xdotool needs Shift held.

## MENU #1 (3x3, readouts, status)

```
ENTER     MENU 2   COORDS    X+00000.  FRNT  1
PUT PNT   CURSOR   MAG       Y+00000.  T P2  2
SLIDE     ROTATE   CLOCKWS   Z+00000.  M 09  3
```
Push toward an item, press fire; the menu cursor returns to CURSOR. Yellow items take four directions, grey two (help).
Status: view (FRNT, LEFT), T/F coordinates, perspective P0-P3, magnification M 09, active colour 1-3.

- [x] MENU 2: opens MENU #2 (`menu2.png`).
- [x] COORDS: X sign starts flashing; typed `+04000`, the field moved to Y by itself; `+02000-00000`, RETURN: `+` at
  X 4000, Y 2000 (`c2`, `c4`). SHIFT+CRSR DOWN goes up a field. X right, Y up, Z toward the viewer.
- [x] PUT PNT: a `P` appears over `+`; points are joined by lines (`p1`). With the O cursor it searches (`o3`).
- [x] ENTER: `ENT` over the cursor, the polygon closes itself (`p2`). The polygon goes on flashing as selected.
- [x] CURSOR: fire held, push: moves `+` (with CIRCLE on, "down" grows the circle, `g1`). Moving `+` freely by
  joystick was done in the save test (`new/try.md`): 0.35 s a short step, 1 s to the edge.
- [x] SLIDE, ROTATE, MAG, CLOCKWS: held 1 s each on a square: moved right; turned to LEFT; M 09 -> M 11; turned on screen (`r1`-`r4`).

## MENU #2: CURSOR column (grey)
`T COOR* F COOR F0COOR +* O & + O ONLY - CENTER FOLLOW` and, green, `EXIT EX&CLR`.

- [x] O & +: a flashing O appears; put it on a point, PUT PNT: polygon flashes, `+` on that point (`o1`-`o4`).
- [x] `-`: turns the cursors off (used in scripts; effect seen only as the O then starting at the centre, `A5`).
- [ ] `+`, T COOR, F COOR, F0COOR, O ONLY, CENTER, FOLLOW (`*` marks what is on; help).
- [x] EXIT: `READY.` with the picture kept; `cad` returns to CAD-M (`b0`, `b3`).
- [ ] EX&CLR (help).

## MENU #2: 1 POLYGON
- [x] BOX: `BOX` over cursor, readout `HOROZ +00000. VERT +00000.`; COORDS to the other corner (2000,2000 from
  -2000,-2000) gave `+04000.` both, ENTER saves four points (`b1`, `b2`, file `square`).
- [x] CIRCLE: `CIR` over cursor, `HOROZ +01024. VERT +01024.`; hold fire on CURSOR and push down to grow: 2880 after
  about 3 s. 16 points (`v4`, `g1`, file `circle`).
- [x] CUBE on a flashing square: `CUB` and `A` over cursor, COORDS moves the new end, ENTER: 6 polygons (`u2`, file
  `box3d`; the displacement is new position minus the big flashing point).
- [x] MOVE 1: with apex selected, COORDS 0,4000,3000, ENTER: that point's Z is 3000 (`A3`, file `tri-z`).
- [x] DUPLCT: copy in DRAG mode; COORDS 0,4000,4000, ENTER: copy at Z+4000 (`A4`, file `tri-dup`).
- [x] ADDPNT: at the apex, PUT PNT -4000,4000, ENTER: four points, the new one after the apex (`A6`, `tri-add`).
- [x] DELPNT: square just entered, DELPNT, ENTER: the last-entered point went, 3 points left (`dp1`, save `delp`).
- [x] COL 1, COL 2, COL 3: active colour in the status changes (`k1`).
- [x] COLCHG: COL 2 then COLCHG: polygon and border yellow, flag 63 -> a3 (`c1`, save `colch`).
- [x] 2 FACE: after ABFACE, flag 43 -> 53 (`tf`, save `face2b`). On a front-facing triangle (63) no byte changed (`face2`).
- [x] 1 FACE: in view BACK, the dotted triangle became solid, dotted from the front; 63 -> 43 (`f1a`-`f1c`, save `face1`).
- [x] ABFACE: solid -> dotted, 63 -> 43 (`aba`, save `abface`).
- [x] GROW: CURSOR held, down: grew evenly about the selected point (`B1`, file `tri-grow`).
- [x] TIP: CURSOR held, right: `+030 DEG` (`B3`, file `tri-tip`).
- [x] STRTCH: CURSOR held right then down: `HOROZ +09896.` `VERT +06575.`, apex unmoved (`st1`-`st3`, save `strtch`).
- [x] DRAG: `DRG` shows; COORDS moved the polygon with its big flashing point, ENTER (`dr2`, save `drag`; its base triangle
  had a mistyped point, so not test data).
- [x] DELPLN: two triangles, DELPLN: the one entered last went (`dl0`, `dl1`).
- [ ] ALL, ENCLOS.

## MENU #2: DISPLAY and VIEW
DISPLAY: four unlabelled lines (see above), `BNDRY* PERS 0 PERS 1 PERS 2* PERS 3 SHOW DOTS* HIDE`.
VIEW: `DEFLT LEFT RIGHT TOP UNDER BACK FRONT*`, then `MENU 3, DISC, NEW, F DRAG`.

- [x] LEFT: status `LEFT`, side view with the world box (`v1`). [x] DEFLT: back to front (`v2`).
- [x] TOP, BACK; BNDRY (box off/on), PERS 0 (`P0`), PERS 3 (`P3`), HIDE (box walls facing away vanish), SHOW (all solid), DOTS (`v2`-`v6`).
- [ ] RIGHT, UNDER, FRONT, PERS 1, SKETCH (from the manual).
- [x] NEW: hold fire about 2 s: drawing gone, `+` at 0,0,0 (`e1`), colour 1.
- [ ] F DRAG (help: moves the whole drawing inside the world box; CURSOR or COORDS).

## MENU #3 (`n1.png`)
`TRUE COORDINATE + OR - RANGE`, decimal points `XXXXX.* XXXX.X XXX.XX XX.XXX X.XXXX .XXXXX`, ranges
`08448* 16896 33792 67584` with `(STEP) 1 2 4 8`, `NEWCOL`, `NOTES`, `PRESS RETURN TO EXIT`, colour bar with
`BACKGRD 1 2 3 (COLOR#)`; the two NOTES lines below.

- [x] Range 67584 and XXX.XX: the readout showed Y `+320.00` for internal 4000 (`r2`).
- [ ] The other ranges and decimal points.
- [x] NEWCOL: a `+` marks the colour of each of four rows (BACKGRD, 1, 2, 3); down picks the row, right/left the
  colour, at once on screen; fire ends. Colour 1 set to brown (`w2`, file `tcol`).
- [x] NOTES: typed `TEST TRIANGLE 123`, RETURN; shown under the colour bar and saved (`n2`, file `tnotes`).

## DISC menu
`LOAD SCRATCH RETURN MERGE DIRECTY` / `SAVE SAV&REP - - NEWDISC`, lines `(NAME)` and `(NAME OF CURRENT FILE)`. The
cursor starts on RETURN.

- [x] SAVE: type name, RETURN: `SAVING` (the word stays). RETURN again leaves the menu.
- [x] LOAD: the drawing comes back, front view, no world box (`L1`).
- [x] MERGE: circle + saved `line2`: both polygons (`h1`, file `merged`).
- [x] DIRECTY: the listing scrolls in the upper screen (`h2`). STOP halts it (help).
- [ ] SAV&REP, SCRATCH, NEWDISC, a disk error (file exists, disk full).

## Outside the menus
- [ ] SHIFT+CLR/HOME: front view, cursor centred, MAG 9 (help). CTRL: finer steps (help).
- [ ] Keyboard instead of joystick: cursor keys and CBM key (help).
- [ ] BASIC control: `CAD` then two-letter commands CC CW CO DS DD DH LD M+ M- O+ O- P0-P3 RD RL RR RU SK SD SL SR SU
  VD VB VF VL VR VT VU XC XX (help, chapter "BASIC control"). `enhanced demo` on the disk uses them.
- Limits (help): 252 polygons; 13 bytes + 6 per point each; about 12,800 bytes free; world box -8448..+8448
  (the manual's "each side is 16,896 units").
