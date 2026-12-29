# T-CAD-Y: what was explored

## For the writer
Sources: the program (tried 29 Dec 2026, Hatari, two sessions), its manual `T_CAD_Y\READ_ME.NOW` on the disk ("by T. S. Rose. V 295020",
written in GFA BASIC 2.0; read in full), and menu/prompt strings in `T_CAD_Y.PRG`. Screenshots of the second session: `notes/screens/`.
**Tried to completion:** every DRAW and MEAS PAT tool, all CONFIG entries incl. sheets (overlay, transparent load, ANIM, clrS), move, BLANK,
Tur (placed), Mag (drawn in), both mirrors, cr/wire, concrete/glass/timber lengths, PRINT to screen, disc and printer.
**Only from the manual or the program's texts:** MAT items bricks, blocks, both sheets, plastic lengths, T&G, ROOF (prompts); PEN width;
grid metric sizes other than 13.9; screen blanking; POLY limit 127; steps limit 45.
**Open:** HAR1 (redraws the screen again and again, nothing reached the printer), har2, PRINT `ser`.
**ST_CAD** (`ST_CAD\ST_CAD.PRG` + `ST_CAD.DOC`) is a different program that is on the same disk: ST CAD 1.2 by Yaron Kidron, a shareware
drawing program with typed commands. Not part of T-CAD-Y (it has its own guide in programs/st-cad-kidron).

**Traps**
- Loading a name that is not there: alert `Error # -033` / `PC>$000000` / `Abort`, program ends (seen once, MORE > poly L).
- SAVE replaces an existing file without asking; no extension is added. A left click at END's prompt returns to the drawing.
- The preserved image needs 4 bytes repaired (how-to.md) or the program stops with `Error # -033`. Medium resolution only.
- Files are pictures: nothing can be selected or edited as an object. No scale or units are stored. No DXF/HPGL export.
- Picking a GRID clears the sheet (manual) and draws dots that become part of the picture and the saved file.
- CLEA clears at once, without asking (UNDO brings it back, per the manual).
- UNDO restores the sheet as it was before the **last menu selection** (manual): saving after a mistake loses the undo.
- Right button leaves most tools; the top menu is missing while a tool is running, and the time counter stops. Prompts appear top left.
- An empty Return leaves F/shape and TEXT (F/shape: at width and again at height); F/shape then places a shape of size 0 (a dot).
- COP/MOV move: move the pointer between the two corner clicks; clicking both at once did not move anything (seen once).
- The file selector starts at A: every time.
- Slow input: a short click can be missed. In continuous line, the click after a pinned point was swallowed (click twice). Seen on this setup only.
- DESK > ABOUT C.A.D shows the author's name, postal address and phone number (keep the last two out of the guide); right button leaves.
- Manual: the screen blanks after about 5 minutes on the menu; press the mouse.

## Screen
Menu bar `DESK GRID DRAW MEAS PAT CONFIG MORE MAT` (drop on hover). Sheet 550 x 175 pixels. Right panel: while drawing, `Y` and `X` size at top
(feet'inches'', or metres labelled "mm"), lower two numbers the Y and X length in horizontal-pixel units (Y = lines x 2.236). Top line while drawing: `X= Y= x= y=`
(start and current), circle `Dia=` (shows the radius: 60 for a 60 pixel radius), polygon `R= Deg`, `A=` points. Bottom bar: free memory, sheet size,
`Ft.`/`Me.`, fill pattern, line sample with `cr.` and mode letters (`F` fill, `I` invert, `P` pat), free disc space after DISC FRE, a time counter.

## Checklist ([x] tried to completion, [ ] open; screenshot names are in testdata/reopened/ where one exists)
### Start
- [x] Title screen "T-CAD-Y (C) T.S.ROSE. 1990 By Terry"; a key leaves it.
- [x] DESK > ABOUT C.A.D (see traps).
### GRID (entry 0..5)
Inch: `91.0*65.0 45.0*32.0 22.0*16.0 15.0*10.0 11.0*08.0 09.0*06.0` (feet). Metric: `27.6*19.6 13.9*9.80 6.90*4.90 4.60*3.30 3.40*2.40 2.75*1.95`.
- [x] All six inch sizes picked. One horizontal pixel = 2, 1, 1/2, 1/3, 1/4, 1/5 inch; one line = 2.236 times that. A 120 x 40 box reads
  20'0"x14'10", 10'0"x7'5", 5'0"x3'8", 3'4"x2'5", 2'6"x1'10", 2'0"x1'5". Start-up is 45.0*32.0 without dots (box.png, box22.png).
- [x] 91.0*65.0 shows `1 display *1|*2|*3|*4` at the right. Holding the left button on `*4` changed the status to `364 * 260 Ft.` (short clicks did nothing).
- [x] Metric 13.9*9.80 (boxmm.png). [ ] other metric sizes.
### DRAW
- [x] BOX: click corner, click opposite corner, right button leaves. Both buttons on the menu entry: rounded corners (box.png, rbox.png)
- [x] CIRC: click centre, click a point at radius distance horizontally (circ.png)
- [x] ELLI: click centre, click the corner of the enclosing box (elli.png)
- [x] LINE: two clicks (line.png). Both buttons: continuous line, each click pins a point, right button leaves and drops the unpinned piece (cline.png)
- [x] POLY: click each point (`A=` counts, manual: max 127), right button leaves; the outline stays open (poly.png)
- [x] CLEA: clears at once
- [x] PEN: hold left and move; dotted marks when moved fast (pen.png). [ ] width with S line; manual: picked with both buttons, a thick line is horizontal
- [x] ARCH: click both ends, move above/below to bend, click, right button (arch.png)
- [x] TRIA: three clicks (tria.png)
- [x] PARA: three clicks (para.png)
- [x] `29`, `30`: two empty entries between PARA and INVERT (they count as menu places)
- [x] INVERT: on/off, `I` in status; drawing inverts what is under it (invert.png). Manual: switches FILL off
- [x] PAT: on/off, `P` in status; the rubber band leaves its trail, giving fans of lines
- [x] UNDO: directly after a line it removed the line
- [x] S FILL: click inside an area to fill it with the current pattern, right button leaves (sfill.png). Manual: transparent
- [x] F/shape: prompt `box/cir/ell/diam?`, then `width`, `hight` (inches or mm); the shape follows the pointer, left click places, asks again. box (fshape.png).
- [x] F/shape `cir`: asks `radius`; `ell` and `diam`: ask `width`, `hight`. Radius 48 drew a circle 96 across; diam 96/96 a diamond 96 across and 43 lines high
  (true to shape on screen). After placing it asks for the size again (screens/s28b.png; testdata SHAPES.TEX).
### MEAS PAT
- [x] inch / [x] mm: tick shows the current one; picking mm redraws the grid in metric; picking inch gave 45.0*32.0 with a clean sheet
- [x] measure: click start, move, click; sizes show, nothing is drawn
- [x] FILL: on/off, `F` in status; closed shapes are drawn filled (fill.png)
- [x] PATERN (spelled so): 10 patterns at the right, left click picks; both buttons on the entry: another 10
- [x] cr/wire: ticked (on) by default; on = dotted hair lines across the whole sheet through the pointer while drawing, `cr.` in the bottom bar;
  off = neither (screens/s12a.png)
- [x] S line: list of 6 styles; left click = style, right click = width, taken from the height of the click (top = 1) (wide.png, dashed.png)
- [x] steps: prompts `width TREAD?`, `hight RISER?`, `NO.off STEPS?` (manual: max 45), shows `angle = 38.66` for 10/8; `\ left button` or `/ right button`
  chooses direction, then move and left click to set (steps.png)
- [x] bricks: panel `square / left to right`; click bottom left, move to top right, click; right leaves (bricks.png)
- [x] ERASE: hold left and drag, right leaves (erase.png)
- [x] TEXT: `do you wish to change type` (y/n); with y: `enter type No.`, `enter angle of print` (tenths of degrees: 900 = upwards),
  `enter size of print` (13 used), then `?` for the text; it follows the pointer, click places, asks `?` again; empty Return leaves (text.png, text90.png)
### CONFIG
- [x] sheet s: panel `SAVE sheet 1..5 CANCEL`, `clrS` and `OVERLAY` at the bottom; click a sheet (memory drops about 24k the first time)
- [x] sheet l: panel `LOAD sheet 1..5 CANCEL`, `right trans`, `left over`, `ANIM`, `OVERLAY`; left click on sheet 1 brought it back
- [x] sheet overlay: sheet s > OVERLAY asks `No. of overlay sheet`, type 1..5 Return: that sheet shows together with the working one, `OVERLAY 1` in the
  bottom bar (screens/s03b.png). sheet l > OVERLAY takes it off again; the overlaid box went, what was drawn stayed.
- [x] sheet l transparent: right button on a sheet number adds it over the working sheet; left button replaces (screens/s05b.png)
- [x] ANIM: shows the saved sheets one after another, over and over (3 sheets tried); right button stops, the last one stays (screens/s07b.png)
- [x] clrS (in sheet s panel): empties all five; free memory went back from 3732000 to 3805000; loading a sheet afterwards does nothing
- [x] SAVE: GEM selector `*.TEX`; type a name, Return
- [x] LOAD: same; typed name + Return works (all drawings)
- [x] part S: draw a box (`square / left to right`), then selector `*.PEX` (part1.png)
- [x] part L: selector; the part follows the pointer, left click places
- [x] COP/MOV: box an area, move, left click places a copy, right leaves. move (both buttons on the entry): box the area, move, click: gone from the old place (screens/s10d.png)
- [x] BLANK: with FILL on, status `F B`; a box drawn then is white inside and without outline, wiping what was there
- [x] Tur/Mag, plain: box top left to bottom right; the area, turned 90 degrees anticlockwise, follows the pointer; right button dropped it. left click places the turned copy (original stays; proportions corrected for the pixel shape).
  The box corners need pointer movement between the two clicks.
- [x] Tur/Mag, both buttons: a small box follows the pointer over the sheet, click selects, the enlarged area appears at the right.
  a square frame at the right shows the pixels enlarged; holding left there set pixels on the sheet (screens/s19a.png),
  both buttons left. Manual: right button erases.
- [x] DISC FRE: shows free bytes of the disk in A: (`83970`) in the bottom bar
### MORE
- [x] poly S: selector `*.POL` (POLY.POL)
- [x] poly L: polygon follows the pointer, left click places (poly-pol.png)
- [x] H-MIR-V, plain click: box an area; it was flipped top to bottom. Manual calls plain click "Horizontal", both buttons "Vertical". both buttons on the entry: flipped left to right (screens/s17c.png)
- [ ] HAR1/har2: screen dump to a Panasonic KX-P1123 (manual; the author had not tested har2). HAR1 tried: the screen slid and redrew over and over,
  no prompt seen, nothing printed. Program strings: `full or quater F/Q`, `No, of passes`, `text y/n`.
### MAT
Entries: `concrete glass bricks blocks timber sheet, plastic sheet, timber lengths, plastic lengths, T&G. LAP, ROOF, 68..77 (empty), CLR MAT, PRINT, END`.
- [x] concrete: `TYPE (eg. readymix) ?`, `SIZE (eg. depth not shown on drawring in Ft.) ?`, price (`per qu.yd`), then draw the area as a box
- [x] glass: TYPE plain, SIZE 0, PRICE 00.68, then a box (7'5" x 8'4") with two clicks, right button: `63 s.ft £00.68 £42.84`
- [x] timber lengths: TYPE, SIZE 4*2, PRICE 00.44, then a line 25 ft long: `25 ft £00.44 £11` (both in testdata/GLASS.MAT)
- [ ] other materials. Prompts from the program's strings (metric wording in brackets):
  glass: TYPE (4oz. plain), `SIZE=0`, PRICE per sq.ft (sq.meter). bricks/blocks: TYPE, SIZE (Single or Double skin), PRICE (per 100).
  timber sheet: TYPE, SIZE (96*48 / 3660*1530), per sheet. plastic sheet: same (72*30 / 3050*1085). timber lengths: SIZE (4*2 / 100*50), per ft (meter).
  plastic lengths: SIZE (4*dia / 100*dia), per ft (meter). T&G. LAP: SIZE (6*1/2 / 100*12), per ft (meter). ROOF: SIZE (18*24 / 457*610), per 100.
  Manual: enter pence with a leading 0 (00.32); where a `*` is asked for it matters; some drawing only works left to right, bottom to top.
- [x] PRINT: prompt `dis/pri/scr/ser`. `scr` shows the table TYPE SIZE AMOUNT COST TOTAL, then `COMPUTER FREE !!!!!!!!!!!!  R.Mo.`
  (readymix 0.5, 1 q.yd, £50, £50). `dis` asks for a `*.MAT` name. `pri` sent the same text to the printer. [ ] ser
  Menu entries: concrete..ROOF, ten empty ones 68..77, CLR MAT, PRINT, END.
- [x] CLR MAT picked (the empty list was not printed to confirm)
- [x] END: `if you wish to leave press right mouse button`; right button returns to the GEM desktop
