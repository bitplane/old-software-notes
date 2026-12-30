# MacDraft 1.2b: what was tried (29 December 2026)

## For the writer
guide.md is written. Worth a retry, most useful first:
1. Reopen pictures: only linebox, arc, arrow, circd, dashed and pictout.pict were seen opened again. The other testdata
   files have only NAME.drawn.png (screen before or at saving).
2. The last two tools (copy, stretch); the P/C letter of the rounded rectangle; arc method 3; Metric; Set Scale applied
   (every try left 1 to 1); Show Size (no label seen); Show Rulers; zoom; Align dialog; Page Setup; Print; Lock; Flip;
   Split Poly Handle; Smooth; text styles.
3. MiniCAD+ 1.0 (job try-minicad-mac-1) was NOT started.

Tried: [x] new, save, save as, close, open, quit prompt; MacDraft and PICT format
[x] arrow, text, + line, line, rectangle, rounded rectangle, circle D and R, arc R, oval, polygon, free entry
[x] select all, clear; group; rotate; Reshape > Round Corners; Gray fill; Thick, Thin Dashed, Double Arrow
[x] dialogs seen, then left: Set Scale, Set Grid, Drawing Size, Set Size Units, Reshape
From the program's resources only: everything else in the guide (menu names and messages: tools/rsrc.py, tools/res2.py).

Traps: line/fill settings persist; polygon needs a dragged first side; click the letter to change a tool's method;
four windows at most (scripts that "close" a cascaded window by its first position miss it).

## 30 December: the commands never tried (shots in oc-try-mac-two/shots, sheets sh12-sh36)
- [x] Worked example (plate2): draw, save, quit, restart, open: same picture (sh18, sh19 q2).
- [x] Line menu: fifth end type "XX" is the dimension line, not Double Arrow (menus.png, sh13).
- [x] Deselect: click/drag on empty paper keeps the selection; double-click clears it (sh14, sh16).
      Picking a tool keeps it too (sh15). The tool stays picked after drawing.
- [x] Duplicate button: copies the selection at once, small offset (sh20, sh21). Cmd-D, move, Cmd-D
      repeats the step (sh22 q4).
- [x] Stretch: click, box round right side, drag corner 1 inch: square became 2"x1" (sh22 q2).
- [x] Letter P/C: P radius proportional, C constant ~1/4" (sh23, sh25). Arc 3: press, drag to
      middle, release, click end (sh23 q3). Letters D/R, R/3 toggle.
- [x] Set Scale: check radio, OK. 1/4"=1': 3" drag reads 12' 0" (sh27). Earlier "stays 1 to 1" was
      a driving fault. Objects keep real size; larger scale may say "will not fit" (sh29, sh35).
- [x] Show Size: X= Y= box while dragging (sh28 q1). Show Cursor Position: title bar (sh28).
      Show Rulers: feet (sh27 q4). Metric: 1:200 list; Convert Units 12' 0" -> 3650mm (sh28, sh29).
- [x] Zoom Out 2X, Home (sh32 q2). Reshape > Smooth (sh31 q1). Flip Horizontal (sh31 q3).
- [x] Lock: handles become x, drag does not move it (sh31 q4). Align Left Sides (sh32 q4, sh34 q1).
- [x] Text Bold on selected text (sh34 q2); style with nothing selected changes the A icon only.
- [x] Page Setup, Print: "That can't be done without a printer file on the disk." (sh36)
- [ ] Split Poly Handle: no visible effect in two tries (sh31 q2, sh32 q1).
- [ ] Scale/Unscale Text, Edit Pattern, Distribute on Line, Show Area, Scale/Standard Rulers.
