# ARKEY CAD 1.30 demo (Atari ST): what has been explored

## For the writer
**Tried to completion:** all menus; Rectangle, Polygon, Circle, 3D Line, Cont. Line, Dim Line, Text; heights; Numeric; Delete; **Translate, Copy**; **components (Start Comp, Save Comp, Draw > Component, Proj. Lib)**; **Part List, Summ. Prod, Summ. Lib**; **Elem Info**; New Draw; Load Draw; Survey Layers; Plan / Perspect / Parallel; eye and view point; View angle; Window, Reduce, Total View; Grid off; Save Degas; Save Hidd (checked against a box of known size, `format.md`).

**Second session (29 Dec):** Rotate, Mirror, Repeat, Chnge Prop, Angle, layers on/off/protect/active, New Origin, Shift/Pan, New Centre, Scale, <<, Opt. Horizontal: tried to completion. Shots [a_..q_] in `$W/run2/shots`.
**Open:** Arc (draws nothing); Edit > Point/Group, component Insert / Undo Ins. / Split Comp; Opt. Intersect..Mid-point; Mid point; Main Lib; Add Draw; Load Tab; Quit; HIDDEN.TTP; ARQUANT.PRG; PLOT.PRG.

### Order of clicks (all picks are left clicks; points snap to 100 mm)
| command | order |
|---|---|
| Rectangle | Draw > Rectangle; index number; Return; corner; opposite corner; right click ends |
| Circle | Draw > Circle; index; Return; centre; point on the circle; right click |
| Exact size | while a command waits for a point: Opt. > Numeric; X distance, Return; Y distance, Return (Esc first empties the field). Again for the next point, measured from the last one |
| Heights | Par1 > Height u (or l): asks lower, then upper; set them BEFORE drawing |
| Delete | click the element's reference point (dotted); click it again |
| Rotate, Mirror | 1 reference point; 2 again; 3 one point (angle / mirror line) |
| Repeat, Chnge Prop | 1 reference point; 2 again; then the boxes, each closed with Return |
| Angle | corner; point on one leg; point on the other |
| Copy, Translate | 1 click the reference point (element turns dotted); 2 click it again (solid, a small diamond: selection accepted); 3 click the point to move FROM; 4 click the point to move TO (the result appears then) |
| Elem Info | click the reference point (dotted); click it again; three boxes, each closed with Return |
| Start Comp | Comp > Start Comp; `Select Componenttype !` Type 0..5, Return; click the reference point; draw the parts with the Draw commands |
| Save Comp | `Number to store Component?` (Esc, number, Return); `Component Name?`; `Place Component in layer?` (prefilled 0) |
| Insert a component | Draw (or Comp) > Component; `Component number or name?`; click where the reference point goes, again for more copies; right click ends |
| Part List | Util > Part List; file selector `*.PRD` (product file, prices); second selector `*.LST` (type a name, Return) |

### Refusals of the demo, in its words
Only two kinds seen: greyed menu entries (Save Draw, Plotter, Screendump, Save View, Reserve, Change CNr/CNa, Del Comp, Init Lib, Del Draw, Del Plot) and `Drawing has been changed! Changes will not be saved!`. Save Comp and Prsp > Save View say nothing and write no file.

**Traps (all seen):**
- The program is slow to react: a dialog can come many seconds after the menu click, and clicks made while it is busy are lost. Wait until the screen is quiet.
- `Select Index !` (and `Select Componenttype !`): close with **Return**. Clicking `OK` with the mouse also places the first point (save test).
- With no index ever chosen, a first rectangle did not appear (seen once; cause not proven).
- The warning `Drawing has been changed!...` has **Cancel** as its default button: click OK.
- New Draw and Load Draw bring back the grid and the drawing's own settings (heights 0 again after a restart).
- `Save Degas` saves the screen with remains of the file selector's frame in it (`../testdata/SHAPES.PI3`).
- `Save Hidd` from the plan view writes an empty export. Use Perspect or Parallel.
- `View > Reduce` in a parallel view left the screen blank.
- Nothing saves the drawing (demo). The demo DOES write part lists (`.LST`), `.lin`/`.pln` and `.PI3`.

Legend: [x] tried, [~] tried in part, [ ] open. "msg" = from ARKEY.MSG, not seen on screen. Menu tree from ARKEY.RSC (`tools/rsc.py`). Screenshots of the second explore run: `$W/run2/shots` (names given as `[xx]`; the work folder may be cleared).

## The screen
White drawing area with grid dots, origin marked by a large X, cursor cross, X/Y in mm bottom right, the current command's name at the right of the menu bar. Menus drop on hover. Default scale 1:50.

## File
- [ ] Save Draw: greyed (demo).
- [x] New Draw: after some seconds `Drawing has been changed! Changes will not be saved!` [OK] [Cancel] (`shots/not-saved-warning.png`). OK clears, grid comes back on [z1]. After only loading a drawing it showed no warning and left some markers on screen [q0].
- [x] Load Draw: same warning, then the GEM file selector on `*.LYR` (`shots/file-selector.png`). `MODEL\MODEL.LYR` loaded: a plan with grid-like lines and the text `ARKEY CAD`, `Arcade O.Harris`.
- [x] Proj. Lib: GEM selector `ITEM SELECTOR` on `*.DIR` (selection prefilled `COMPLIB.DIR`). Folder KITCHEN has FRIESLND, MONZA, PLAN. MONZA loaded; component `2010` (a sink, lettered `2010`) could then be inserted [q3, r1].
- [ ] Add Draw.  [ ] Main Lib.
- [~] Load Draw of `KITCHEN\\KITCHEN.LYR` (no library loaded first): only point markers showed, also after Total View [k1]. Its Survey Layers shows layers 1,3,4,20,30,32,34,60,70 without [ ] (probably: the ones that hold something), 101-103 off.
- [ ] Plotter, Screendump: greyed.
- [ ] Save View: greyed here (see Prsp).
- [x] Save Hidd: selector on `*.LIN`; writes NAME.lin + NAME.pln of the current 3D view.
- [x] Save Degas: selector on `*.PI3`; 640x400 picture of the screen. msg: `Degas-file allready exists! Overwrite?`
- [ ] Load Tab (msg: `No existing .TAB file with that name!`). ARKEY.TAB is the hatching table: per index 1-40 a monitor "arc" and "pen" and a plotter arc and pen, for POLYGON, RECTANGULAR, CIRCLE. ARKVIEW.TAB is the same for perspective.
- [ ] Quit (msg `Do you really want to QUIT?`; save test saw the not-saved warning).

## Draw
Rectangle, Polygon and Circle open `Select Index !`: buttons 1-40, OK, Cancel (`shots/select-index.png`); the last choice stays marked. The index picks the hatching from ARKEY.TAB (no hatching was seen on screen with index 1). Elements get the current lower and upper height (Par1). Right click ends a command.
- [x] Rectangle: two opposite corners.
- [x] Polygon: click the corners; right click closes it back to the first.
- [x] Circle: centre, then a point on the circle. Both stay marked with `+`.
- [x] 3D Line: `Select Index !` first, then two points; ends marked with `x`.
- [x] Cont. Line: chain of points (no index dialog seen); right click ends.
- [~] Arc: no index dialog, every left click leaves a small diamond; tried 5 distinct points, and 3 points + right click, then Redraw and Total View: nothing drawn [h_*, i_*]. Given up.
- [x] Dim Line: two points give a horizontal dimension with arrows and the length in mm (`2700`) (`shots/text-and-dimension.png`).
- [x] Text: click the start, click a second point (direction), then `Edit Text:` dialog. `TEST TEXT 123` appears in the program's line lettering with `+` at both points. Par1 > Textind (4) and RefTHght (50.0) presumably set its index and height (open).
- [x] Component: see Comp. Insert Cmp not tried separately (same prompt by msg).

## Comp
- [x] Start Comp: `Select Componenttype !` [Type 0]..[Type 5] [OK] [Cancel]; chose Type 1, Return. Next click sets the reference point (drawn as a star); then draw [e1-e4]. What the six types mean is open.
- [x] Save Comp: `Number to store Component?` (0), `Component Name?`, `Place Component in layer?` (0). Answered 7, BOX1, 1: the parts vanish from the screen, no file is written, but the component stays in memory [f1-f4].
- [x] Draw > Component: `Component number or name?`, `7`; each left click places a copy with a star at the reference point; right click ends [g1-g5].
- [ ] Insert Cmp.  [ ] Chnge Comp.
Msg: `A Component can't be placed in itself!`, `Another component is still active!`, `Component buffer is full!`.

## Edit
- [ ] Point / Element (checked at start) / Group: what the edit commands act on. All tried with Element.
- [x] Translate: four clicks as in the table above; a circle moved to the 4th point [v1, v2]. No X/Y dialog came up (msg `Translation X-direction? (mm)` belongs to some other route, perhaps Opt. > Numeric or Repeat: open).
- [x] Copy: same four clicks; the circle stayed and a second one appeared [x1-x4, y1].
- [x] Mirror (second session): reference point, again, then ONE point: the element is mirrored about the line from its reference point through that point (tried horizontal and 45 degrees) [c_*, d_diag].
- [x] Rotate: reference point, again, then ONE point: turns about the reference point, clockwise, by the bearing of that point from straight up (point to the right = 90 degrees) [a_*, b_*, c_rot90].
- [x] Repeat: reference point, again; then `Translation X-direction? (mm)`, `Translation Y-direction? (mm)`, `Translation Z-direction? (mm)`, `Rotation during repetition? (degrees)`, `Repeat factor?`. 2500,0,0,0,2 gave two copies 2500 mm apart [d_p*, e_*, f_*].
- [x] Chnge Prop: reference point, again; then `Index:`, `Height of lower surface in mm:`, `Height of upper surface in mm:`, `Change layer to ?` (prefilled with present values) [f_c*, g_*].
- [x] Delete: click the element's reference point (circle: its centre); it turns dotted; click there again and it is gone. A right click instead keeps it (also in Translate). A click on a circle's rim did not pick it.
- [ ] Component: Insert, Undo Ins., Split Comp.

## View
- [~] Redraw: redraws (slow with the grid on).
- [x] Total View: fits the drawing to the screen; the command name at top right does not change.
- [x] Reduce: zooms out to half (1:50 to 1:100). In a parallel view the screen went blank.
- [x] Window: click two corners, that part fills the screen.
- [x] Shift/Pan: `Select Direction:` box with arrow buttons, `C`, `OK`, `Cancel`; arrow then OK moves the view by about a screen (the drawing can leave the screen; Total View brings it back) [k_p1, l_pan*].
- [x] New Centre: click a point, it becomes the middle of the screen [k_nc].
- [x] Scale (menu shows `1: 29.3`, the present scale): `Scale 1 : ?`; 100 gave 1:100 [k_sc*].
- [x] <<: back to the previous view [k_prev].

## Prsp
- [x] Eye point: shows the plan; click the eye position (marked `+`), then `Height of eye-point? (mm)`, prefilled `1700.0` (Esc empties a field). msg also has X and Y prompts.
- [x] View point: same, `Height of point of vision? (mm)`, `1700.0`.
- [ ] Mid point (msg `X-coord. mid-point? (mm)` ...).
- [x] View angle: `View angle? (degrees)`, `53.1`; choose the view again to see the change (`shots/view-angle.png`).
- [~] Semi Hidd: a setting with a check mark (click toggles); no difference seen on two plain boxes. msg `Store Semi-Hiddenfile as:`.
- [ ] Reserve: greyed.
- [x] Plan / Perspect / Parallel: switch at once; 3D views are wire frames of all edges, seen from the eye towards the view point.
- [~] Save View: from the save test: asks a `*.LYR` name, writes nothing.
- [x] Save Hidd: as in File.

## Par1
- [x] Layers on / off: `Layers on?` / `Layers off?`, type a layer number, Return: its elements vanish / return [o_off, o_on]. The active layer gives `This layer is active!` [RETURN].
- [x] Act.Layer: `Number of active layer?`.
- [x] Survey Layers: `SURVEY OF LAYERS`, boxes for layers 1-118 (100 up shown as `[00]`..`[18]`), inverse = on, `A` = active, `OK` (`shots/survey-of-layers.png`).
- [x] Grid x (`Gridsize in X- direction? (mm)`), SnapAcc (`Snap accuracy? (mm)`), Textind (`Textindex? (1 - 40)`): dialogs seen [l_*], closed without a new value. Grid y, Accur, RefTHght not opened.
- [x] Height l / u (0 / 0 at start): clicking either asks `Height of lower surface? (mm)` then `Height of upper surface? (mm)`.
- [x] New Origin: click a point; the big X moves there, X/Y count from it [m_no].
- [x] Prot. Layers On: `Protection On for layers:`; Delete then did not pick an element on that layer [p_prot]. Active layer refused (`This layer is active!`). Prot. Layers Off: same kind of box.

## Par2 (check marks at start in brackets)
- [x] Grid (on): grid dots off makes redraws much faster.
- [~] Hatching (on), Display XY (on), Texts (on), Dim Lines (on), Ref. Pnts (on), MainLib (off), Total Comp (on), Add Layers (on), Add Param. (on): check marks. Elevation (off) switched on once on a flat drawing: no visible change [o_elev].
- [~] Immed.Redr (off): switched on once; no effect seen.

## Util
- [x] Elem Info: on a 3000 x 2000 rectangle, heights 0/2500: click its first corner, click again; box `Surface:  6.000 m2` [OK], Return: `Volume element:  15.000 m3`, Return: `Perimeter/Length:  10.000 m` [z6-z8].
- [x] Angle: three clicks, the FIRST is the corner, then one point on each leg; box `Angle:  90.000  degrees` [OK] [j_*].
- [x] Summ. Lib: dialog `SUMMARY LIBRARY`: `Componentnumber:`, `Componentname :`, up and down arrows, OK. Empty, even after Save Comp and before any library was loaded [h1, h2].
- [ ] Change CNr, Change CNa, Del Comp, Init Lib: greyed.
- [x] Part List: selector `*.PRD`, then selector `*.LST` for the output. With MONZA.PRD and our drawing (one sink `2010`) it wrote `OURKIT.lst`: quantity, code, description, price, amount, and a total (`../testdata/OURKIT.lst`). A second component (U120) asked for just before did not get placed, so the list has one line.
- [x] Summ. Prod: selector `*.PRD`, then `SUMMARY PRODUCT FILE`: `Comp.No:`, `Code :`, `Price:`, `Descr. :`, arrows, OK. Empty at first; the down arrow showed `2011`, code `2011`, price `272.00` (description blank) [t2, t3].
- [ ] Del Draw, Del Plot: greyed.

## Opt.
- [x] Numeric: while a command waits for a point: `Distance X-direction? (mm)`, then `Distance Y-direction? (mm)`; first point 0,0 lands on the origin, the next is relative to it. 0,0 then 3000,2000 gave a 3000 x 2000 rectangle [z1].
- [x] Horizontal: pick it between the two points of a line: the second point keeps the first one's Y [q_hor].
- [~] Vertical: the next point kept the previous X (marker straight above it), no line was seen (once) [q_ver].
- [ ] Intersect, Tangent Pt, Perpendic., Parallel, Relatif Pt, Mid-point.
- [x] Interrupt: drops the running command.
- [~] Grid Lock (on), Clockwise (on), Relative (on), Polar (off): toggles with check marks. Relative off: X/Y from the origin. Grid Lock off and Polar on: no difference seen in the read-out [o_*].
