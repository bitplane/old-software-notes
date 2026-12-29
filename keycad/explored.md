# Key CAD Complete 6.0 (DOS, 1993) - what was explored

"Key CAD Complete, Version 6.0, Softkey Software Products Inc.; a trademark of SoftKey Products
International B.V.; (C) Copyright 1993" (Query > Metrics panel and KEYCAD.EXE).
Sources: the program (screens in `$W/shots/`, names below), KEYCAD.HLP (decode: `tools/helpdec.py`),
strings of the unpacked EXE (`tools/unlz91.py`). `[x]` tried, `[ ]` open, (help) = only from the help.

## For the writer
Guide written (../guide.md) and checked; see review.md. The list below is from before the writer stage:
Erase, Quit, Config, Animate, ISO and PERP are now tried (see "Writer stage" at the end).
Tried: all Draw, Complex (with Adjust), Modify, View, Pen; nearly all Edit, Auto and Library; most of
Option; most panel buttons; all 8 exports, 6 imports. Sources for the rest: help.
Seen in the menu, not tried (most useful first):
1. File: Erase, OShell, Quit, Config Baud/Default/Save Config, Plot Clip/Eject/Image.
2. Imports: PCX scan line, PRN text, PRN XY, BIN, FNT primary/secondary. (BIN re-import failed twice.)
3. Library > Animate (Get Play Step Reset Quit); Edit > Warp (envelope seen, not moved).
4. Option: Macro (dialog seen, nothing recorded), Reference (tick mark type chosen, effect not seen),
   Colors (dialog seen, not changed). Auto: Dimension ORDINATE/HORIZON and other arrows; Query Angle/Area.
5. Panel S (de-select), Shift/F keys (synthetic Shift-F1 and Shift-F3 did nothing).

Traps (all seen):
- Editing has WINDOW and PICK modes (panel buttons W / P, help: F4; F4 did nothing from xdotool). PICK is
  the start-up mode. The dark button is the one that is on. After a WINDOW selection press Esc once to apply
  (Offset needs no Esc). In PICK mode Esc ends the picking. MultiPT needs no Esc after the pick.
- Points typed as x,y also pick objects in PICK mode (most exact way).
- Many menus and submenus stay drawn after a command has finished. Some commands repeat (Erase, Copy)
  until Esc.
- Dialogs often put the pointer on CANCEL: Enter then cancels. Use the red letter.
- Warp and Adjust > Control show "CONTROL: Modify envelop, Press ESC to exit": keyboard Esc did not
  leave; the right mouse button did.
- Modify > Fill and Hatch ask for the pattern first, then for the objects.
- Save over an existing name asks "VERIFY  REPLACE / CANCEL" (press r; y does nothing).
- Save dialogs ignore the first key typed. Loading a missing name: "File Not Found  ACCEPT / CANCEL".
- File > Transfer > Export > PLT only says "Use PLOT to FILE to Create HPGL file".
- The BIN export is written as NAME.SCR.
- After File > Load the zoom read "170.276 x" although the view looked like 1.000 x.

## Screen
Menu bar: File Draw Complex Edit Modify View Option Library Auto Pen (menu?.png, s_pen.png). The top line is
also the prompt line. Right panel: HELP, CALC, In, All, Out, Pan, (window view), Last View, W P A S,
GRID, SNAP, ISO, ORTHO, ATCH, "Oops! UNDO", PERP, DIR (arc direction); below `[ x,y ]` and zoom `1.000 x`.
Green rectangle = the sheet. Origin bottom left of the sheet; units feet by default, 1 ft = 1 inch on paper.

## Draw (menu1.png)
- [x] Line `d l`: "LINE: Press ENTER for start, ESC to exit", then "Next:Press ENTER for Pt (or Type
      Coordinate), ESC to exit"; lines chain. Typed `1,1` `4,2` (l5.png).
- [x] Rectangle `d r`: "BOX: Press ENTER for corner", "Opposite Corner:..." (r*.png).
- [x] Circle `d c`: submenu "PLACE:Radius / SETUP". PLACE: "CIRCLE: Press ENTER for center", then a point on
      the circle (c3.png). [ ] SETUP: Radius / Diameter / Point (3 points; help, strings also "Ellipse").
- [x] Text `d t`: "PLACE / SETUP / EDIT". SETUP = box "TEXT DEFAULTS (FT)": Height 0.250, Width 0.200,
      Angle 0.000, Space 1.200; Left (on) / Center / Right / Fit; "1:nfont" (on), "2:" (t2.png).
      PLACE: "LEFT: Press ENTER to define location", then box "ENTER TEXT", Enter; repeats until Esc (t1.png).
      [ ] EDIT (help: pick a string; it is edited in the top line with Insert, Delete, Home, End, arrows).
- [x] Arc `d a`: "ARC: Press ENTER to define center", start, "ARC: Press ENTER to define END ( clockwise )"
      or "( Counter Clockwise )". Direction = DIR panel button (help: Shift-F3 too; my synthetic Shift-F3 did
      nothing). From (7,4) to (5,6) about (5,4): cw 270 deg, ccw 90 deg (a5.png, b3.png).
- [x] Multigon `d m`: "PLACE:TRIANGLE / SETUP". SETUP "REGULAR SIDED POLYGON": TRIANGLE, SQUARE, PENTAGON,
      "Sides" with arrows, ACCEPT, CANCEL (g2.png). PLACE: centre, then "PENTAGON:Press ENTER for START
      vertex" (g6.png).
- [x] Bezier `d b`: "BEZIER START", end, "BEZIER MID: Press ENTER for Pt" (z4.png).

## Complex (menu2.png)
- [x] Polyline `c p`: "COMPLEX: Press ENTER to Define start", points, Esc ends (p3.png).
- [x] Spline `c s`: same prompts; the curve goes through every point (q2.png).
- [x] Freehand `c f`: "FREEHAND: Press ENTER - Pen is UP...   ESCAPE to stop"; Enter puts the pen down,
      moves draw, Enter lifts (f2.png).
- [x] Tape `c t`: box "TAPE WIDTH ?" (0.125), points, Esc; a closed double line (u3.png, width 0.5).
- [x] Generate `c g`: box "FUNCTION GENERATOR": X(t) `2*SIN(13*t)`, Y(t) `2*COS(13*t)`, START(t) 0.000,
      END(t) 360.000, ITERATE 50, ACCEPT/CANCEL; then "PARAMETRIC: Indicate Starting Position of
      Function" (h1.png, h3.png).
- [x] Adjust > Control `c a c`: "MODIFY  Put PICK box on top of object"; pick, Esc -> square handles, "CONTROL:
      Modify envelop, Press ESC to exit". Hold the left button on a handle, drag, release: vertex moves (D16).
      A click, move, click did not move it. Right button leaves.
- [x] Adjust > MultiPT `c a m`: pick the object, then "PLACE WINDOW AROUND CONTROL POINTS" (two corners),
      "MODIFY: Press ENTER for FROM Position", "...TO Position": all boxed vertices move together (E16-E19).
- [x] Adjust > Double `c a d`: pick, Esc, box "Enter Width of Complex Line" (0.5): a parallel copy at that
      distance, joined to the original at one end (D12). Right after it the menu stays open.
- [x] Adjust > Join `c a j`: pick the lines in order, Esc: one path (JOIN.KCF).

## Auto (menu9.png)
- [x] Dimension `a d`: "Place / Setup". Setup "Orientation -- Arrow": PARALLEL (on), ORDINATE, HORIZON; arrow
      list showing "Notch" (strings: Notch, Delta, Wire, Half, Slash), ACCEPT (e1.png). Place: "LINEAR:
      Press ENTER for Start", start, end; text along the line, e.g. "5.099 FT" (d4.png).
      [ ] ORDINATE, HORIZON, other arrows.
- [x] Coordinate `a c`: "COORD:Press ENTER to define point:" -> text "(3.000 FT, 3.000 FT)" (d8.png).
- [x] Radius `a r`: "RADIUS: Press ENTER for Start" = centre, then the edge (f1.png).
- [x] Diameter `a i`: two ends of the diameter (f2.png, DIAMETER.KCF); text "4.000 FT" on the line, arrows.
- [x] Angle `a a`: "ANGLE: Press ENTER to define center", two points; follows the DIR setting, so clockwise
      from (6,3) to (6,5) about (3,3) measures the long way round (e9.png).
- [x] Leader `a l`: "LEADER: Press ENTER to define TIP", one more point; arrow line with a shelf, no text
      asked (e5.png). Add the note with Draw > Text.
- [x] Boundary `a b`: "BOUNDARY DIMENSION  Put PICK box on top of object"; pick, ".. Found 1 object(s)",
      Esc dimensions it (f3.png, f4.png).
- [x] Query > Length `a q l`: two or more points; status "Total Length: 5.000 FT, Segment Length: 5.000 FT"
      (f6.png). [ ] Angle, Area.
- [x] Query > Metrics `a q m`: "Elements: 8 of 32000, Symbols: 0 of 100, Undo: 10 (0.100%), Video: VGA,
      Printer: Epson FX80 [9p], LIM Ver 4.0, DOS/EMS memory, n87: ACTIVE" (f5.png).

## Edit (menu3.png)   selection first: "Place WINDOW around object(s)" / "Put PICK box on top of object"
Letters: c Copy, m Move, e Erase, s Scale, r Rotate, x Xtend, a Array, i Mirror, t Trim, b Break, o Offset,
f Fillet, h Chamfer, p Explode, u Rubber, w Warp, n Tween, d Undo.
- [x] Copy: select, Esc, "FROM:Indicate point, Press ENTER", "TO  :Indicate point, Press ENTER.. (ESC to
      Cancel)"; keeps asking TO for more copies (S4-S6). [x] Move: the same with "MOVE FROM:", "TO :" (w*.png).
- [x] Erase: after selection ".. Found 1 objects", "CONFIRM CHOICE  ERASE / CANCEL" (press e) (U6); then asks
      for the next selection.
- [x] Scale: after selection "Modify Scaling Factors", box "Set SCALE Defaults" X 1.000, Y 1.000, "Half x
      0.5", "Dble x 2.0", "Invert", "Reset= 1.0", Local, Fit, Accept, Cancel. d then a, then "SCALE:Indicate
      Reference pt": box (1..2, 2..4) about (2,2) became (0..2, 2..6) (S1-S3). [ ] Local, Fit, Invert (not tried).
- [x] Rotate: "ROTATE: Specify Angle (+ = Counterclockwise)", box "Select or Enter Angle": ROTATE 90.000,
      135 90 45 180 SGN 0 225 270 315; a = ACCEPT, "ROTATE: Select Center of Rotation". 90 about (2,2) turned
      box (2..4, 2..3) into (1..2, 2..4) (R1-R3).
- [x] Mirror: "Place Vertical Reflection Line", then "FLIP or MIRROR ?"; MIRROR keeps the original (y1.png).
- [x] Array: "TYPE LINEAR CIRCULAR SWEEP 3d TRACE / OPTIONS TOTAL 1 ANGLE SCALE 1.000 ROTATE 0.000" (ANGLE
  showed 1.570, later 90.000). LINEAR, TOTAL 3: three copies, spacing = FROM->TO (z4.png). [ ] others.
- [x] Offset: "Enter Offset Distance" (0.410), window, "Indicate Point on Side to Copy" (OFFSET.png). Our window
  round the vertical line offset the horizontal one - retry.
- [x] Fillet: window both lines, Esc, "Specify Radius of Fillet" 0.500, ACCEPT (FILLET.png).
- [x] Chamfer: "Set Corner Chamfer Options" A Length, B Length (0), MEET, ACCEPT (CHAMFER.png).
- [x] Break: "BREAK: Select Line", "Press ENTER for FIRST (#1) pt", second point (B5.png).
- [x] Xtend: boundary, Esc, "XTEND LINE: Select One or More Line(s)", Esc, "Select Type of Intersection
  INNER / ANYWHERE" (XTEND.png).
- [x] Trim: "TRIM BOUNDARY: Select cutting lines" (".. Found 2 object(s)"), Esc, "TRIM LINE: Touch Line on
      side to trim": each touch cuts off that side up to the boundary; Esc ends (T8-T13, TRIM.KCF).
- [x] Explode: "CONFIRM EXPLODE / CANCEL": box -> 4 lines (EXPLODED.png).
- [ ] Warp: "WARP: Select Items with WINDOW, .... EXPLODE TEXT OBJECTS PRIOR TO USE!", then an envelope with
      corner handles (C3.png). Seen, not moved.
- [x] Rubber: "RUBBER: Select Object End points with WINDOW, press ENTER" (two corners round the end points),
      "Indicate FROM Position, Press ENTER", "Press ENTER for TO position, ESC to cancel": two lines sharing
      the boxed end stretched together (B17-B21). On a rectangle, a window round one corner just ended the command.
- [x] Tween: pick two lines, Esc, "TWEEN: Specify options when creating blended objects": OBJECT TYPE LINE
      (ticked) / SPLINE, OPTIONS TOTAL 1, POINTS 10, ACCEPT: one line half-way between (N1-N6). [ ] SPLINE.
- [x] Undo `e d`: takes back the last action (a drawn rectangle; an erase comes back); repeatable. The panel
      "Oops! UNDO" button does the same (U1-U3, U10-U11). Shift-F1 (help) did nothing from xdotool. Help: about
      100 steps.

## Modify (menu4.png) - change existing objects
- [x] Style `m s`: "STYLE: Select objects", Esc, "Line Styles : Pick From #1 of 11", then "MODIFY LINE STYLE
      OPTIONS" NONE SLIM THICK FAT, SPACE 0.125, ACCEPT: rectangle saved as DASHED, THICK (M3-M5).
- [x] Hatch `m h`: "Hatch Styles" list first, then "FILL: Select Complex Objects": rectangle hatched "Cross"
      (M19, M20). [x] Fill `m f`: "FILL- Choose Bitmapped fills" + "Select Fill Pattern" opens first (M21);
      not applied.
- [x] Units `m u`: "UNITS:Select object", Esc, box "Unit Type / Fix Digits" MM METER KM INCH FT.IN FEET YARD
      MILE NONE, FIX 3, ACCEPT: the dimension "3.000 FT" became "36.000 IN" (M13, M14).

## View (menu5.png)   letters r w l d h e p u
- [x] Redraw. [x] Window: "WINDOW: Press ENTER to define first corner", two corners; the zoom read "2.031 x".
- [x] Double (2.000 x), Half (back to 1.000 x), Extents (1.000 x, all of the sheet), Last (previous view).
- [x] Pan: "PAN:  Press ENTER for FROM", then TO; the view shifts (V7, V8).
- [x] User View: shows the view set with Option > View Define (before that, the whole sheet) (V9, P3).

## Option (menu6.png)   letters g e a f h s u m r v c l
- [x] Grid: "GRID SETTINGS (FT)" GRID, SNAP boxes, X 1.000, Y 1.000, H 0.250, V 0.250, ACCEPT (o6.png).
      Settings not changed; the panel GRID and SNAP buttons were used (below).
- [x] Enable: "Global Options" COORD MARK TEXT MONO FILL STYLE, OK (MARK TEXT FILL STYLE ticked). Not changed.
- [x] Attach: "SELECT ACTIVE ATTACH POINT": END (ticked) / MIDDLE, ACCEPT, CANCEL (O_a). [ ] MIDDLE.
- [x] Fill: "Select Fill Pattern", Blank, Solid + patterns, Opaque/SeeThru, NONE, "0 of 40"; picked Box.
- [x] Hatch: 10: Brick Cross Grid Horizontal Parque Plus Rectangle Slash-Left SlashRight Vertical.
      Fill and hatch replace each other. NONE under Fill clears both.
- [x] Style: "Line Styles" 11: SOLID DASHED HIDDEN PHANTOM DOT DASHDOT CROSS DBL-SLASH SLASH FENCE FENCE2, then
      "MODIFY LINE STYLE OPTIONS" NONE SLIM THICK FAT, SPACE 0.125, ACCEPT/CANCEL.
- [x] Units: MM METER KM INCH FT.IN FEET YARD MILE NONE, "Fix Digits" FIX 3 (o4.png). Seen only.
- [ ] Macro: "Enter macro sequence ; Assign ALT-A,B,C,D,E . . ." slots 1-6, boxes A-E, OK, CANCEL (O_m).
- [ ] Reference: "Select Type of Tick Mark": TICK MARKS Cross x (ticked), Plus +, Box b, ACCEPT (O_r).
- [x] View Define: two window corners; View > User View then shows that window ("2.539 x") (P2, P3).
- [ ] Colors: submenu Menu Letter Hilite Prompt Screen Active Inactive BackGnd; Screen opens a 16-colour box
      with Fore / Back, +CLR+, OK (P4).
- [x] Calc: "Calculator" with keypad; click the field, type 2*35+5, Enter: 75.000 (P1).

## Library (menu7.png)   letters u m d e r a
- [x] Make: select, Esc, "Enter Symbol Name ?", "SYMBOL: Indicate Reference pt".
- [x] Use: "Select Symbol From List , #1" (8 to a page, with pictures); click the NAME bar above a picture (a
      click on the picture did nothing); "Scale and Orientation (BLOCK)": SCALE 1.000, ROTATE 0.000, 90 180
      270 0, a = ACCEPT; then "TO  :Indicate point" with the outline on the pointer; repeats (L28, PLACED.KCF).
- [x] Delete: "DELETE: Library contains 1 symbols.", click the name: gone, list then reads "#0" (L27).
- [x] Explode: select a placed symbol, Esc: it becomes ordinary objects (L30, L31).
- [x] Reset: "DISCARD SYMBOL LIBRARY ?  YES / CANCEL" (cancelled).
- [x] Animate: see Writer stage.

## Panel buttons (right side)
- [x] HELP: "Help Topics" list, 61 topics. [x] CALC: the calculator. [x] In (2.000 x), All, Out, window view
      (four squares: "WINDOW: Press ENTER to define first corner"). Pan and Last View: as in the View menu.
- [x] W / P: window or pick selection. [ ] A / S: add or remove from a selection (help: F5).
- [x] GRID: dots on the sheet. SNAP: points jump to 0.25 ft (a line saved from (1.25,2.75) to (4,3.75)).
- [x] ORTHO: the line came out exactly horizontal. ATCH: a click near an end of a line started exactly on it.
- [x] ISO: see Writer stage.
- [x] PERP: see Writer stage.
- [x] UNDO: as Edit > Undo. DIR: arc direction (see Draw > Arc).

## Pen (s_pen.png)   letters a d p c m r
- [x] Active: "Active Layer: Pick From #1 of 16": 1 LT-GREEN, 2 COBALT, 3 SKY-BLUE, 4 SCARLET, 5 PURPLE,
      6 YELLOW, 7 WHITE, 8 SMOKE... [x] Color: "Color Layer" list, EXIT (colour not changed).
- [x] Display: "Press ENTER to ENABLE/DISABLE Layer,  or   ESC to Continue", ticks, ACCEPT. Unticking layer 1
      (the active one) left its line on screen (Q6, Q7).
- [x] Move: "LAYER: Select objects to move", Esc, pick the target layer: the line turned cobalt (Q9).
- [x] Protect: "Protect Layer" list, ACCEPT; Erase then could not select the line on that layer (Q10).
- [x] Create: "Enter New Layer Name", offers "17-Layer" (not completed).

## File (menu0.png)
- [x] New: "DRAWING SETUP" Real > Ft :1.000, Paper > Inch:1.000 (arrow cycles units), A) 8.5x11 B) 11x17
  C) 17x22 D) 22x34 E) 7.5 x 10, OK, CANCEL. No "discard?" question was seen.
- [x] Load / Save: "Select File... #1 of N", FILE, PATH, list with sizes, SAVE|LOAD, CANCEL.
- [x] Transfer > Export (8): KCF LIB DXF PLT PCX BIN PIC WPG. KCF export not tried. DXF direct; PCX asks
  "Invert Bits at time of saving  REVERSE / CANCEL" (file written after CANCEL); BIN and WPG ask a window.
- [x] Transfer > Import (13): tried LIB, DXF (at original place, grid comes on), PLT ("IMPORT:Indicate Insertion
  Point"), PCX ("PCX HEADER INFO ... Press Any Key", then a point), PIC and WPG (at original place).
- [x] Config > Device: "Select Printer: Pick From #1 of 46" (HP7470 Plotter first; default Epson FX80 [9p]).
- [x] Config > Output: LPT1 LPT2 COM1 COM2, FILE box, OK.  [x] Baud, Default, Save Config: see Writer stage.
- [x] Plot > Print: "Output 7.5\" x 10.0\" , Printer Ready ?" PRINT/CANCEL, then "CONFIRM OFFSETS AND FACTOR"
  X OFFSET 0, Y OFFSET 0, FACTOR 1.016. [ ] Clip, Eject, Image.
- [x] Erase, Quit: see Writer stage. [ ] OShell.

## Writer stage (screens in $W/shots/)
- [x] PERP: line (1,5)-(4,6), PERP on, `d l`, click, click: one line from the foot on the previous line to the second
      click, saved (5.455,6.485) d(0.826,-2.479), exactly square (p6-p8). The first click is not used. Typed points drew nothing (p3, p4).
- [x] ISO: pointer lines came out at exactly 15, 30, 90, -30 degrees (i1, i2; files ISOT, ISOT2); a 2 degree aim gave 15.
      One first segment kept its raw 15.
- [x] Config: `key f c` then e = GLOBAL DEFAULTS (c3), b = baud box (c4), s = writes KEYCAD.CFG (4120 bytes) silently.
- [x] File > Erase: ERASE deletes at once, no confirmation (e2, e3).
- [x] File > Quit: unchanged "Exit to DOS ?" EXIT/CANCEL (w0); changed "Drawing was Modified !" SAVE/EXIT/CANCEL (q1).
- [x] File > New: unsaved work thrown away without asking (d1-d3).
- [x] Animate: needs Option > Enable > MONO (a2); Get, delay 20 default, Play, Step, Reset (no prompt), Quit (a10-a18).
- [x] Typed points: a, r (from last), b (distance,angle from last), p (distance,angle from origin), t (angle turned
      from last line) (COORDS, COORD2).
- [x] Circle SETUP: Radius, Diameter, Point, Ellipse + ASPECT. Point and Diameter drawn right; Ellipse with ASPECT
      0.500 and typed points drew a circle (saved aspect 1.0).
- [x] Text EDIT: pick, Esc, ENTER TEXT box. After PLACE three Esc are needed to reach the menu bar.
- [x] Offset in PICK mode copies the picked line (OFFPICK). Mirror FLIP removes the original (MIRTXT).
- [x] Adjust > Control: keyboard Esc (twice) does not leave, right button does (n1-n3).
