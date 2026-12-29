# Drafix 1.00 exploration checklist

A checked item has been performed. An open item followed by “opened” reached its prompt or options during Start and still needs a focused test. A bare open item was read from its linked menu strip. In the Atari application, click each successive name in the horizontal menu strips. “Verify” prompts often use the mouse buttons described by the vertical legend at lower left. Screenshot and startup conventions are in [how-to.md](how-to.md).

## For the writer

Write stage done: [guide.md](../guide.md) and [review.md](review.md); review.md has the current list of what is open. The paragraphs below are from before it.

Last exploring round done (29 December 2026). `[x]` = done in the running program; [draw-workflows.md](draw-workflows.md), [edit-workflows.md](edit-workflows.md) and [file-workflows.md](file-workflows.md) hold the first session's steps. No manual and no on-screen help were found, so nothing comes from a manual. Items quoted only from program text say "Executable".

This round added: Modify Trim (Edge, Intsect, Divide, Break, Channel), Round, Bevel, Stretch Line and Region; Copy Align, Mirror, Rotate, Scale; the linetype list; the drawing [MODCOPY](../testdata/MODCOPY.DWG).

**Seen in the menu, not tried** (write them up as such; the open items below say what prompt appeared, if any): Ptmark (all five); Symbol Align, Scale, Angle, Save, SelLib; Modify Symbol Undo/Replace and Modify Shape Fill, Close, Undo, Smooth, Edges (Fill and Close were tried from Draw > Shape); Shape Undo; Group Path, Save > Indraw/SelLib; Mask Item, Region, Layer; Dimen Rotate, Contin, Ordin; Hatch Angle, Space, other patterns; Params (Layer, Units, Scale, Sheet Origin/Size, Grids settings, Color, Dimens); Display Zoom; Check Area, Symbol, Symlist, Disk; sidebar Pen #, Lintyp, Layer lists, Coord, Polar, Endpt, Intsec, Midpt, ArcCen, OnItem (as point modes); File Merge, Delete, SelLib, Symbol, Slide Delete/Dir/SelLib, Library Delete/Close, Plot Setup/Fit/Scale, Print Setup, End. Plot Start gave no output and was left. No drawing yet holds an indrawing symbol, a second hatch pattern or a linetype other than Solid.

### Traps (seen live; put these in the guide)

- **Three mouse actions on a two-button mouse.** The legend at lower left has three columns: left button, right button, and **both buttons together** (Flip, Move, SetRad, Setang, Setoff, SetBev, SetDis, Radius, Project, Filled, Diamtr, Side, Blank, Open).
- **`Set / Okay` value prompts** (angle, radius, offset, note height): type the new value and press Return. Right button (Okay) keeps the old value. Pressing the left button (Set) with nothing typed also just keeps it.
- **Modify > Round / Bevel choose the side from where you pick.** Look at the preview before accepting; Round has Flip, Bevel does not (see their items).
- **Stretch > Line asks for the target point before the line.**
- **Copy Mirror/Rotate/Scale/Align** end with All / Group / Region / Item and then Copy / Exit / Move.
- A drawing reloaded after a restart still showed its last group highlighted (MODCOPY).
- Typing a number at the pen or linetype list prompt did not select it (pen went to 0 = White, invisible on a mono screen).
- **The file-name field keeps the last name** and typing adds to it. Erase it with Backspace. Escape only seems to clear it: the old characters came back into the saved name (`SHAPES` became `SHAPESOLLINETOOL.dwgL…`). `already exists. Verify update` asks Update / Cancel.
- Each `.DWG` stores its own path (`C:\NAME.dwg`) inside. The two odd ones (LINETOOL, SHAPES) hold only Atari drive-C file names; nothing of the host is in them, so they were not remade.
- Draw > Line starts from the last point used, wherever that was.
- Draw > Shape > Path adds a poly and leaves the source lines underneath.
- Erasing can leave ghost images of notes on screen; Display > Redraw clears them.
- Notes showing as Block after reload is the Fast font display mode, not lost data (see Font > Mode).
- Under EmuTOS a `Panic: Bus Error` screen appeared once while the linetype list was open, after the automated pointer had been thrown about; an earlier session saw one with the marker list. Seen under emulation only, cause unknown.

## Group 1. Geometry creation

Draw menu. For each operation, make small original test drawings that can be compared at the coordinate and entity levels. Include open and closed results where offered.

For the tested workflows and EmuTOS-specific pointer details, see [draw-workflows.md](draw-workflows.md).

### Draw > Ptmark

Ptmark strip

- [x] Select. Opened `Marker type  0 - Cross +`. The first popup appeared blank and Drafix returned to GEM with a bus error. Retried with a longer wait and saw the full Cross + through Crosshair list. First attempt · Successful popup Round 3: picked Circle from the list, no crash. sheet
- [x] Enter. Opened `Select marker position`. Screen Round 3: placed one circle; a second pick placed none. sheet
- [ ] Align. Opened `Select line or arc`. Screen Round 3: picked a line, preview with Okay / Cancel / Flip, canceled. sheet
- [x] Angle. Opened `Marker angle - 0.000°`. Screen Round 3: typed 45; effect not visible on a circle. sheet
- [x] Size. Opened `Marker size - 0.125"`. Screen Round 3: 0.5 gave a 0.5" circle. sheet

### Draw > ArcCir

ArcCir strip

- [x] 3ptArc. Start, end, point on arc; preview offers Accept / Cancel / Flip (both buttons). Accepted: half circle centre (−2.5, 0) r 2.5. [ARCS](../testdata/ARCS.png)
- [x] 2ptArc. Both buttons = Setang: `Arc included angle - 180.000° :`; type 90, Return. Then start, end, Accept / Cancel / Flip. Drawn at 180° and at 90°; Flip mirrors the arc about its chord. [ARCS](../testdata/ARCS.png)
- [x] Cen2pt. `Arc center`, `Arc starting edge and radius`, `Arc ending edge direction`, then Accept / Cancel / Flip. Quarter arc centre (−5, −3) r 2. [ARCS](../testdata/ARCS.png)
- [x] Circle. Centre, then Accept. Legend Coord / Cancel / SetRad; SetRad (both buttons) shows `Circle radius - 0.500" :`, type 1, Return: radius 1. [CIRCLE](../testdata/CIRCLE.png) · [ARCS](../testdata/ARCS.png)
- [x] 2ptCir. `Circle center or diameter point`: left = Center (then `Circle radius` point), both buttons = Diamtr (then `Circle diameter`, the opposite end). Both ways accepted. [ARCS](../testdata/ARCS.png)
- [x] Offset. Setoff (both buttons): `Arc offset distance - 0.250" :`, typed 0.5. Picked a circle; preview concentric, Accept / Cancel / Flip; accepted the outer one. [ARCS](../testdata/ARCS.png)
- [x] Parato. Picked a circle (drawn thick), then `Parallel arc point`; concentric circle through that point, Accept. [ARCS](../testdata/ARCS.png)

### Draw > Line

Line strip

- [x] Single. `Connected lines`, legend Draw / Cancel / Move. The line starts at the current pen position (the last point used). Move (both buttons) puts the pen at the pointer without drawing. Left draws to the pointer and continues; right ends. [START](../testdata/START.png)
- [x] Double. Entered `Double line parameters`. Confirmed both width and offset fields, picked two points in `Connected double lines` and ended with a long right press. Two parallel tracks appeared. The test used the current offset of 0.000 inches. Parameter prompt
- [x] Tanto. `Select first arc or circle`, `Select second arc or circle`; tangent line, Accept / Cancel. Which tangent follows from where the circles are picked. [LINETOOL](../testdata/LINETOOL.png)
- [x] Perpto. Picked a line (drawn thick), `Perpendicular line startpoint`; line from that point to the reference at 90°, Accept. [LINETOOL](../testdata/LINETOOL.png)
- [x] Parato. Picked a line, `Point on parallel line`; a parallel line of the same length through it, Accept. [LINETOOL](../testdata/LINETOOL.png)
- [x] Offset. Legend Select / Cancel / Setoff. Setoff: `Line offset distance - 0.250" :`, typed 1, Return. Picked just right of a line: parallel copy 1" to the right, Accept / Cancel. [LINETOOL](../testdata/LINETOOL.png)
- [x] Angto. Set angle (both buttons): `Angle offset - 0.000° :`, typed 45. Picked a line, then `Direction of line` with Left / Cancel / Right: the line starts at an end of the reference, at 45° to it on the chosen side, length set by the pointer; Accept. [LINETOOL](../testdata/LINETOOL.png)

### Draw > Shape

Shape strip

- [x] Box. First and opposite corner, then `Open or Filled?`: left Open, right Cancel, both Filled. [BOX](../testdata/BOX.png)
- [x] Poly. List Triangle, Square, Pentagon, Hexagon, Septagon, Octagon, 10-, 12-, 16-, 24-, 32-sided. `Polygon center or side`: left = Center, then `Polygon side endpoint or midpoint` (Endpt / Cancel / Midpt); both buttons = Side. Then Open / Cancel / Filled. Pentagon drawn and filled (both buttons); Midpt and finishing Side mode not tried. [SHAPES](../testdata/SHAPES.png) Round 3: Side mode (both buttons) drew a hexagon; Midpt still not tried. See [round3-b.md](round3-b.md).
- [x] Ellipse. `Ellipse axis startpoint`, axis endpoint, `Point on side of ellipse` (Normal / Cancel / Skew), then Open / Cancel / Filled. Normal and Filled tried; saved as a 24-point poly. Skew not tried. [SHAPES](../testdata/SHAPES.png) Round 3: Skew (both buttons) drew a tilted ellipse. See [round3-b.md](round3-b.md).
- [x] Path. `Beginning of path`, Make / Break. Make (left) on a line of a closed triangle of lines: a new poly of the three corners is added and the three lines stay. Did it twice, got two polys. Break not tried. [SHAPES](../testdata/SHAPES.png)
- [x] Fill. `Select poly to fill or blank`, Solid / Exit / Blank (both buttons). Blank on the filled ellipse emptied it.
- [x] Close. `Select shape to open/close`, Close / Exit / Open (both buttons). Open on the ellipse left one edge out. [SHAPES](../testdata/SHAPES.png)
- [x] Undo. `Pick poly to explode`, Pick / Exit. Picked the edge of a filled pentagon once; the saved file still held it as a poly. Retry on an unfilled poly. Round 3: tried from Modify > Shape > Undo: Pick, then Accept / Reject; poly became lines. See [round3-b.md](round3-b.md).

## Group 2. Text, symbols, dimensions and hatches

### Draw > Note

Note strip

- [x] Enter. Type a line, Return, empty Return, pick basepoint, then Okay (left) / Cancel / Move (both). [TEXT](../testdata/TEXT.png) · [NOTES](../testdata/NOTES.png)
- [x] Align. Text, basepoint, `Select note alignment direction`, Okay. Saved angle 0.381 rad (the direction picked). [NOTES](../testdata/NOTES.png)
- [x] Angle. At `Note angle - 0.000°` typed 30, Return. Saved angle 0.524 rad. [NOTES](../testdata/NOTES.png)
- [x] Height. Typed 0.5, Return. Saved height 0.5. [NOTES](../testdata/NOTES.png)
- [x] Just. List Left side, Centered, Right side; chose Centered for two notes. Whether the text moved about the basepoint was not measured.
- [x] Font. List Block, Slant, Santura Bold, Century Bold, Century Bold I, Cursive Bold, Greek / Math, Gothic Bold, Santura, Century, Century Italic, Special. Chose Greek / Math: two notes drew as Greek and saved font number 6. After restart and Load they showed in Block letters (seen once).

### Draw > Symbol

Symbol strip

- [x] Select. Select a disk symbol as the current one; see [file-workflows.md](file-workflows.md). Screen Round 3: From Drawing also works: pick an insert, Okay. sheet Write stage: From Disk loaded VALVE.SYM after a restart and Enter inserted it.
- [x] Enter. Pick insertion point, preview, Accept / Reject, right-click to finish; done with the two-line symbol. Preview
- [x] Align. Opened `Select method to pick symbol`. Screen Round 3: basepoint, both buttons (Align), direction point, Okay. sheet
- [x] Scale. Opened `Current symbol scaling factor is - 1.0000`. Screen Round 3: Set asks from size and to size; factor = to / from. sheet
- [x] Angle. Opened `Current symbol rotation angle is - 0.000°`. Screen Round 3: typed 90 and 30 with Return. sheet
- [x] Save. Opened `Select items to be used` with `Use Group` or `Use Visible`. Screen Round 3: saved an in-drawing symbol (no disk file). See round3-a.md. sheet
- [ ] SelLib. Opened `Select symbol path`. Screen Round 3: not tried again. sheet

### Draw > Dimen

Dimen strip

- [x] Angle. First line, second line, `Select point on dimension arc`, `Select location for dimension text`, then the text (Return), empty Return, Accept / Reject. [DIMS](../testdata/DIMS.png)
- [x] Horiz. Picked extension points (−2.250, 2.750) and (5.750, 2.750), dimension line at y = 4.000 inches, and kept computed `8.000"` text. Return twice, wait for Accept/Reject, then left-click to accept. Computed text · [Reopened](../testdata/DIM.png)
- [x] Vert. Bottom and top extension points, dimension line position, Return, Return, Accept: `3.000"`. [DIMS](../testdata/DIMS.png)
- [x] Parlel. Two ends of a sloping line, position of dimension line, Return, Return, Accept: dimension parallel to the line. [DIMS](../testdata/DIMS.png)
- [x] Rotate. `Rotation angle 0.000° :`, typed 30, then two extension points, line position, Return, Return, Accept: `3.098"`. [DIMS2](../testdata/DIMS2.png)
- [x] Contin. Chain after a Horiz dimension asks only the next extension point; `2.875"` added. With no linear dimension before it (last was a diameter) it gave `Panic: Bus Error` (once; clicks were also made during the text prompt). Baseln not tried. [DIMS2](../testdata/DIMS2.png)
- [x] RadDia. Radius (left) / Cancel / Diamtr (both). Radius: picked circle, `Select angle and location of dimension`, text `R 1.500"`, Return, Return, `Accept text location , or move`. Diamtr: `Select Terminator location on Arc or Circle` (In / Cancel / Out), point on circle, angle/location, `D 1.000"`, accept. [DIMS](../testdata/DIMS.png) · [DIMS2](../testdata/DIMS2.png)
- [x] Ordin. Left = Start, both = Set origin. Origin, point, `Select text point and x-y direction` above the point, Return, Return, Accept: x ordinate `2.125"`. A y ordinate was not made. [DIMS2](../testdata/DIMS2.png)
- [x] Leader. Annotation text first (`LEADER`), Return, empty Return, `Select startpoint for Leader dimension`, text point, Accept / Cancel / Move. [DIMS](../testdata/DIMS.png)
- [x] Cenlin. Select / Cancel / Align. Select on a circle: dash-dot centre lines both ways, Accept / Reject. Align not tried. [DIMS](../testdata/DIMS.png)

### Draw > Hatch

Hatch strip

- [x] Build. Grouped the entire closed box with Group > Region and All. Build generated the default single diagonal hatch. Left accepted the preview. Without a group it reported `Nothing in group to shade.` DFXPORT shows 91 new ordinary lines. Preview · [Reopened](../testdata/HATCH.png)
- [x] Pattrn. List opened: Iron (31), Steel (32), Brass (33), Plastic (34), FireBrick (35), Glass (36), Insulation (37), Aluminum (38), Clay, Diamond, Grate, Square grid, Triangle, Dashed, Dotted. No pattern other than Iron built. Round 3: Square grid chosen and built: HATCH2.DWG. See [round3-b.md](round3-b.md).
- [ ] Angle. Opened `Crosshatch angle - 0.000°`. Screen Round 3: typed value did not appear (tried twice). Still open. See [round3-b.md](round3-b.md).
- [ ] Space. Opened `Crosshatch spacing - 0.100"`. Screen Round 3: typed value did not appear (tried twice). Still open. See [round3-b.md](round3-b.md).

### Params > Font and Dimens

Font strip and Dimens strip

- [x] Font > Select. Same font list as Draw > Note > Font; chosen from there (see Note).
- [x] Font > Mode. Fast font (default) redraws every note in the current font, so a reloaded drawing looks all Block; Detailed font draws each in its saved font (seen with Block, Gothic Bold, Greek / Math).
- [x] Dimens > Lengths. Opened `Select length to Set`. Lists terminator size, break length, extent overrun and leader length. Screen Round 3: terminator size 0.25 set; extent overrun 0.25 crashes (twice). sheet
- [x] Dimens > Termtyp. Opened `Select dimension terminator type`. The popup includes crosses, geometric marks and arrows. Screen Round 3: Solid box applied to a dimension. sheet
- [ ] Dimens > Centyp. Opened `Select centermarker`. Same marker names as the terminator selector. Screen Round 3: same list as the markers; a choice's effect was not checked. sheet
- [x] Dimens > Txtsize. Opened `Dimension text height - 0.188"`. The exported dimension note measures 0.187500 inches. Screen Round 3: 0.25 applied. sheet
- [x] Dimens > Txtang. Opened `Select Unidirectional or Aligned text`. Screen Round 3: Aligned chosen; no visible difference on a horizontal dimension. sheet
- [x] Dimens > Txtloc. Opened `Text placement along dimension line -- In`. The popup offers Above and In. Screen Round 3: Above (left button) applied. sheet

## Group 3. Editing, selecting and transforming

### Erase

Erase menu

- [x] All. Confirmed `** Do you really want to erase all items ?`. After clearing the working group first, the drawing area showed no geometry. A grouped line had remained visible on the first trial. Prompt · Result
- [x] Group. Grouped one line and pressed Yes at `** Do you really want to erase the group ?`. The grouped line disappeared. Prompt · Result
- [x] Region. Picked two enclosing corners and chose All at `All in region or Limit -`. The ungrouped line disappeared while the grouped line remained visible. Choice · Result
- [x] Item. Picked the upper segment of START and it disappeared immediately. Right ends picking. Screen
- [x] Last. Drew two connected segments in an empty drawing. Last removed the second segment and left the first visible. Before · After
- [x] Restore. Immediately after Erase > Item, Restore brought back the same segment. Screen

### Modify

Modify menu

- [x] Layer. Chose range 0–15, then layer 2, picked Item in the scope strip, and selected one line. Reopened LAYER2.DWG and verified its layer; geometry was unchanged. Scope strip also lists All, Group and Region. Screen
- [x] Pen. Click a row of the list, then All / Group / Region / Item: pen 3 set on a line (checked in a saved copy). Typing a number instead gives pen 0 (White).
- [x] Lintyp. Click a row of the list, then Item: linetype 2 Long dash set on a line (checked in a saved copy). Typing the number does not select.
- [x] Stretch > Line. **Target first**: `Select point to stretch to`, then `Select line to stretch` (Stretch / Cancel / Project). Stretch moves the line end near the pick to the target; Project (both buttons) lengthens a horizontal line until it is level with the target (to x = 4). Accept / Reject. The target stays for the next line. sheet
- [x] Stretch > Region. `Start basepoint -`, `End basepoint` (second point), two `Region corner -` points, then Normal / CANCEL / Revers. With Normal, a line end inside the box moved by (end basepoint − start basepoint) while the other end stayed. Legend stayed up; right button left, and the change remained. Revers not tried. sheet
- [x] Bevel. `Select first line to bevel` (Pick / Cancel / SetBev); SetBev = `Bevel offset - 0.250" :`, typed 1. After the first pick the legend is Trim / Cancel / Add (applies to the second pick), then Accept / Reject. Add keeps both lines and draws the bevel; Trim shortens them. In both accepted or previewed cases the bevel lay on the far side of the corner along the vertical line (at (7,4), with the line going down, the bevel ran (6,4)-(7,5)). Trim on that corner twice gave no preview; on another corner it did. Check the preview. sheet
- [x] Round. `Select first line or arc to round` (Pick / Cancel / Radius); Radius = `Round radius - 0.250" :`, typed 1. Two picks, then Accept / Reject / Flip. Pick each line **close to it, slightly inside the corner**: picks exactly on the lines gave a fillet outside the corner that Flip did not cure; inside picks gave a 270° arc and Flip gave the quarter round. Accept trims both lines to the arc. sheet
- [x] Trim > Edge. `Select edge line or arc`, `Select line or arc to trim` (pick the part to keep), Accept / Reject. More lines can be trimmed to the same edge; right ends. sheet
- [x] Trim > Intsect. `Select first line or arc to trim`, second: legend Both / Cancel / First (both buttons). Both left a clean corner, keeping the picked parts. Accept / Reject. sheet
- [x] Trim > Divide. First and second line, Both / Cancel / First, Accept / Reject: splits at the intersection (marked with an x). Both chosen. sheet
- [x] Trim > Break. `Select line to break` (Line / Cancel / SetDis), then `Select break point`: a gap centred near the point, Accept / Reject. SetDis (both buttons): `Break distance - 0.250" :`. sheet
- [x] Trim > Channel. `Select first channel point`, `Select second channel point`, then `Select line to cut`: the part of each picked line between the two points is removed, Accept / Reject after each; right ends. sheet
- [ ] Symbol > Undo. Opened `Select symbol to be undone`. Canceled. Screen
- [ ] Symbol > Replace. Opened `Select symbol in drawing to be replaced`. Canceled. Screen
- [ ] Shape > Fill. Opened `Select poly to fill or blank`. Canceled. Screen
- [ ] Shape > Close. Opened `Select shape to open/close`. Canceled. Screen
- [x] Shape > Undo. Opened `Pick poly to explode`. Canceled. Screen Round 3: exploded the 24-point ellipse into lines after Accept. See [round3-b.md](round3-b.md).
- [ ] Shape > Smooth. Opened `Select poly smooth or straighten`. Canceled. Screen Round 3: Smooth / Exit / Edge; tried twice, no visible or saved change. Still open. See [round3-b.md](round3-b.md).
- [ ] Shape > Edges. Opened `Select poly to show or hide edges`. Canceled. Screen Round 3: Show / Exit / Hide; no visible change. Still open. See [round3-b.md](round3-b.md).

### Group

Group menu

- [x] Clear. Removed the thick group highlight and left the original lines in place. Screen
- [x] Item. At `Select items to add or remove`, left-clicked a line to show it thick. Right exited and kept the group. Screen
- [x] Region. Chose two corners around BOX, then left-clicked for All in region. The box was grouped for hatching. Screen
- [x] Path. Opened `Select starting line or arc in path`. Screen Round 3: one pick took the connected line and arc too. See [round3-b.md](round3-b.md).
- [x] Save > Ondisk. Grouped two lines, picked basepoint, typed a name: wrote a `.SYM` file (other session, [file-workflows.md](file-workflows.md)). [LINES.SYM](../testdata/LINES.SYM)
- [ ] Save > Indraw. A group with one line reached `Select basepoint for indrawing symbol -`. Empty group reports `Nothing to save.` Prompt
- [ ] Save > SelLib. Opened `Select symbol path`. Canceled. Screen

### Copy

Copy menu

- [x] Align. `Select align from basepoint`, `from direction point`, `to basepoint`, `to direction point`, then All / Group / Region / Item and Copy / Exit / Move. The copy is moved from-base to to-base and turned so the two directions match (checked numerically). sheet
- [x] Mirror. `Mirror axis basepoint -`, `Mirror axis endpoint -`, All / Group / Region / Item, then `Copy or move group items -` Copy / Exit / Move. The copy becomes the group. sheet
- [x] Move. Picked origin and (3.875, 0) inches, selected Group, then left-clicked Copy. Reopened COPYX.DWG with one displaced duplicate; source stayed in place. Screen
- [x] Rotate. (Copy) Basepoint, then **typed** `Rotation starting angle -` 0, `Rotation ending angle -` 45 (Return each), scope, Copy: turned 45° anticlockwise about the basepoint (checked numerically). sheet
- [x] Scale. (Copy) Basepoint, then typed `Scale items from size -` 2, `Scale items to size -` 1, scope, Copy: half-size copy about the basepoint (factor = to / from). sheet

### Mask

Mask menu

- [x] Clear. Restored visible geometry after Mask > Group. Screen
- [x] Item. Opened `Select item to mask`. Canceled. Screen Round 3: picked item hidden (shows after Redraw). See [round3-b.md](round3-b.md).
- [x] Group. Grouped one line, then hid it with Mask > Group. Screen
- [x] Region. Opened `Region corner -` / `Select grid coordinate`. Canceled. Screen Round 3: corners, All, then Mask: hidden. See [round3-b.md](round3-b.md).
- [x] Layer. Opened `Select layer to mask or unmask`. The mouse legend is Mask, Cancel, Unmask. Screen Round 3: masked layer 0, everything hidden; Clear restored. See [round3-b.md](round3-b.md).

## Group 4. Setup, navigation, measurement and left-hand controls

### Params

Params menu

- [x] Layer > Range. Opens `Select range to be renamed`, with sixteen ranges from 0–15 through 240–255. Options Round 3: renamed range 16-31. sheet
- [x] Layer > Name. Opened `Select layer to be renamed`, starting with the sixteen layer ranges. Screen Round 3: named layer 17. sheet
- [x] Project. Stepped through Title, Project, Company, Draftsman, Drawing # and Revision # with Return, retaining their values. Screen
- [x] Units > Angular. Degrees, Deg Min Sec and Radians. Default Degrees. Screen Round 3: Deg Min Sec and Radians seen on the dial. sheet
- [x] Units > Linear. Inches, Feet, Feet-inches, Meters, Centimeters, Millimeters, Inches fraction, Feet fraction, Ft-in fraction. Screen Round 3: Millimeters seen on the dial. sheet
- [x] Units > Precision. List 1 to 0.0000001; default 0.001. Screen Round 3: 0.1 applied. sheet
- [x] Units > DecPt. Period and Comma; default Period. Screen Round 3: Comma applied. sheet
- [x] Units > Leading. Yes and No; default Yes. Screen Round 3: No shows ,500. sheet
- [x] Units > Dial. Absolute x,y; Relative x,y; Absolute Polar; Relative Polar; Dial off. Screen Round 3: all formats tried. sheet
- [x] Scale. `Scale [Drawing : Actual] - 1.000000 : 1.000000`, Set or Okay. Screen Round 3: set 1:4. sheet
- [x] Sheet > Origin. Lower left, Center or Select. Screen Round 3: Lower left, Select and Center tried. sheet
- [x] Sheet > Size. A through E, A4 through A0, Special size. Default B, 11 × 17. Screen Round 3: A4 and B applied; Special size 10,6 accepted but no change seen. sheet
- [x] Sheet > Margins. Stepped through the margins with right-click Okay, retaining their values. Left is 0.750 inches and top is 0.500 inches by default. Screen
- [x] Grids > On/off. Picked Hide grids at `Set grid visibility`. The dots disappeared, and the geometry and sheet border remained visible. Result
- [x] Grids > Origin. `Set grid origin` / `Select grid coordinate`. Screen Round 3: moved the dots only. sheet
- [x] Grids > Aspect. `Grid aspect ratio (y : x) - 1.000000` / `Enter y grid distance`. Screen Round 3: y 2, x 1 applied. sheet
- [x] Grids > Lock. `Grid lock spacing - 0.125" :`. Screen Round 3: 0.5 applied. sheet
- [x] Grids > Hilite. `Grid hilite spacing - 1.000" :`. Screen Round 3: 2 applied. sheet
- [x] Grids > Dot. `Grid dot spacing - 0.125" :`. Screen Round 3: 0.5 applied. sheet
- [x] Grids > Curlock. `Set gridpt cursor locking`, Free cursor or Lock cursor. Screen Round 3: Free cursor tried. sheet
- [x] Color > Backgnd. `Select View background color`, Black or White in monochrome. Screen Round 3: Black (after Redraw) and White. sheet
- [x] Color > Grid. `Select grid and sheet outline color`, Black or White in monochrome. Screen Round 3: White hides grid and outline. sheet
- [x] Color > Menu. `Select menu text color`, Black or White. One survey later returned to GEM with a bus error near this prompt. Screen Round 3: text colour chosen, then asks background colour; no crash. sheet
- [x] Color > Prompt. `Select prompt text color`, Black or White. Screen Round 3: text colour chosen, then asks background colour. sheet
- [x] Color > Pen. List of pen numbers 0–15. In the initial monochrome setup pen 0 is White and 1–15 are Black. Screen Round 3: pen 2 picked, then Black / White. sheet
- [ ] See Group 2 for the `Font` and `Dimens` commands.

### Display

Display menu

- [x] Reset. Returned the panned view to its unpanned position at the current scale. Screen
- [x] Redraw. Redrew the loaded drawing and grid at the same scale. Screen
- [x] Zoom. `Zoom screen view`, with In, Cancel and Out mouse actions. Screen Round 3: In = two corners of a window; Out = both buttons. See [round3-b.md](round3-b.md).
- [x] Pan. Picked `Pan view from` then `Pan view to`. The drawing shifted with the viewport; geometric coordinates remained the same. Result
- [x] Last. Restored the previous display after Extent. Screen
- [x] Save. Opened `Select View to save` and selected View #0. Slots run #0–#7. Screen
- [x] Recall. Chose View #0 after going back to Reset. Restored the earlier panned view. Slots run #0–#7. Result
- [x] Full. Hides the command strips and opens the bigger drawing view. Left click restored the menus. Full view
- [x] Extent. Magnified COPYX to fill the view with the three lines. Screen

### Check

Check menu

- [ ] Area. Blank drawing returned `No area found`. Prompt Round 3: `No area found` again with a grouped rectangle. Still open. See [round3-b.md](round3-b.md).
- [x] Angle. Set Gridpt and sidebar Angle 3pt. Picked (3, 0), (0, 0), (0, 3) inches in that order. Result `315.000°`. Result
- [x] Coord. Picked the drawing origin and read `Coord x 0.000" y 0.000"`. Screen
- [x] Dist. Set Gridpt and sidebar Dist 2pt. Picked (0, 0) and (3, 0); result `Distance = 3.000"`. OnItem instead prompted `Select point on line or arc`. Result
- [x] Item. Picked the changed line on LAYER2; inspector gave type Line, pen 1, layer 2 and endpoints (−4.750, 1.750) and (0, 0) inches. Screen
- [ ] Symbol. Opened `Select item in symbol`. Prompt
- [ ] Symlist. Blank drawing returned `No symbols present in drawing` / `Push any key to continue`. Prompt
- [x] Disk. Opened `Select drive`. Prompt Round 3: C: gave `536870912 bytes available on drive C:`. See [round3-b.md](round3-b.md).

### Persistent tools and indicators

[Main display with sidebar](../testdata/START.png)

- [x] Pen #, Lintyp, Layer open pick lists. The initial values are pen 1 Black, linetype 0 Solid, layer 0. Pen · Type · Layer Round 3: chose from all three lists and drew; saved values confirmed (LTYPES.DWG). See [round3-b.md](round3-b.md).
- [x] Coord, Rel, Polar. In Draw > Line, Rel gives `Enter relative coordinate >`; a single number gives `Values must be separated by a comma` / `Push any key to continue.` A completed `dx,dy` entry was not tried (nor Coord, Polar). sheet Coord · Rel · Polar Round 3: all three completed (type, Return, then left to accept). See [round3-b.md](round3-b.md).
- [x] Gridpt. Default highlighted point mode. Used to choose both grid positions in `START.DWG`.
- [ ] Endpt, Intsec, Midpt, ArcCen, OnItem. Each highlighted on selection. OnItem passed its line/arc selection prompt through to Check > Dist. Endpt · Intsec · Midpt · ArcCen · OnItem Round 3: Endpt, Intsec, Midpt, ArcCen gave coordinates; OnItem only its prompt. See [round3-b.md](round3-b.md).
- [x] Angle heading and 2pt, 3pt, Item. All rows clicked. Sidebar 3pt changed the method used by Check > Angle. 2pt · 3pt · Item Round 3: 2pt gave 45.000°, Item gave a line's angle. See [round3-b.md](round3-b.md).
- [x] Dist heading and 2pt, Item. Both methods highlighted on click. Sidebar 2pt changed the method used by Check > Dist. 2pt · Item Round 3: Item gave a line's length. See [round3-b.md](round3-b.md).
- [x] Button legend. Tested `Save`/`Cancel`, `Okay`/`Cancel` and `Draw`/`Cancel`/`More`. The labels change with the command and describe which button to press, including when the pointer is hidden.
- [ ] Drafix1 logo at the left end of the lower menu strip. Clicked with the pointer directly over it. No command or view change observed. Screen
- [ ] GEM icon at top left. A click from a neutral editor left no submenu selected and did not show a dialog. See Desk menu notes for the specifically observed accessory menu. Screen
- [x] Bottom bar shows keyboard prompts and an x/y dial in the current units. Drafix showed 3606K free on the blank 4 MB test machine and a running clock. Other symbol glyphs remain unidentified. Screen

## Group 5. Files, libraries, print and plot

### File > Drawing

File menu and Drawing strip

- [x] Load. Reopened `START.DWG` after a fresh Hatari launch. `Select file name - C:\*.dwg` takes a wildcard; exact `START.DWG` in place of the wildcard also displays a selectable list. Selecting the list item loads the drawing. When an existing document is active, verify `** VERIFY load drawing. You have an active drawing`. Also opened archive example `ATARI.DWG`. Load prompt and file list
- [x] Save. `** VERIFY save drawing`, left mouse button, `Drawing file name -`, type `START` and press Enter. The generated `START.DWG`, 923 bytes, survived a full restart. Save verification and filename prompt
- [ ] Merge Round 3: angle, scale and origin prompts completed; nothing appeared on screen (twice). Still open. See [round3-b.md](round3-b.md).
- [x] Delete Round 3: confirmed and file removed. See [round3-b.md](round3-b.md).
- [x] Dir. `Select file name - C:\*.dwg`, Return: lists the drawings with `Directory of 'C:\*.dwg'` / `More?`. Screen
- [ ] SelLib. `Select drawing path` with a path list was opened; no path chosen. Screen

### File > Symbol, Slide and Library

Symbol strip, Slide strip and Library strip

- [x] Symbol > Save. Round 3: Use Visible, basepoint, name VALVE wrote [VALVE.SYM](../testdata/VALVE.SYM). sheet
- [ ] Symbol > Delete
- [ ] Symbol > Dir
- [ ] Symbol > SelLib
- [x] Slide > View. Selector `*.pic`, click the file: full-screen picture, a button returns. [file-workflows.md](file-workflows.md) · [LINES.PIC](../testdata/LINES.PIC)
- [x] Slide > Save. `** VERIFY save slide`, `Slide file name -`: writes a 32,000-byte screen `.PIC`. [LINES.PIC](../testdata/LINES.PIC)
- [ ] Slide > Delete
- [x] Slide > Dir Round 3: `There were no files that matched C:\*.pic`. See [round3-b.md](round3-b.md).
- [ ] Slide > SelLib
- [x] Library > Create. Drive C, `Enter library name -` `\CADLIB\`: made a directory. Without the trailing backslash: `Improper library name`. [file-workflows.md](file-workflows.md)
- [ ] Library > Delete
- [x] Library > Open. Type (Drawing library), drive, path `C:\CADLIB\`. [file-workflows.md](file-workflows.md)
- [ ] Library > Close Round 3: opens `Select library type` list; nothing was open to close. See [round3-b.md](round3-b.md).

### File > Plot, Print and End

Plot strip and Print strip

- [x] Plot > Setup. `Select Preference to Set`: Line types, Font types, Text fill, Poly fill, Pens; Pens gives Map, Width, Velocity. Nothing changed.
- [ ] Plot > Fit
- [ ] Plot > Scale
- [ ] Plot > Start. `Load 17.00 x 11.00 paper, <Enter> plot <Space> abort`, then `Preparing plotter, Please wait! <Space> to abort`. No bytes reached the emulated serial port in 20 s (the configured HP 7475A on "COM 2" probably waits for a reply); Space aborts. No plot file obtained.
- [ ] Print > Setup Round 3: clicked; no prompt appeared (once). Still open. See [round3-b.md](round3-b.md).
- [x] Print > Screen. `Check Printer and verify print screen`, Print / Cancel; Print returned to the editor. No printer output file appeared in the emulator, so the printed result is unseen.
- [x] End. Opened `** VERIFY session end. You have an active drawing` and canceled. Prompt Round 3: End accepted; back to the GEM desktop. See [round3-b.md](round3-b.md).

## Group 6. Utilities, version and formats

- [x] `DFXPORT.TOS` booted under the launcher, advertises `dfxport ver. 1.00c - ASCII <-> Drafix drawing file interchanger`, `copyright (C) 1986 foresight resources`. At `(E)xport ... or (I)mport ... (I/E)?`, press E without Enter. Enter `START.DWG` and `START.ASC` at the next two prompts. The 157-byte CRLF output gives two exact line endpoints. Utility prompts
- [x] DFXPORT Import. At the I/E prompt, I accepted by pressing `i` and then Return at `Optional blank template file (ENTER for none):`. Entered `START.ASC` and output `ASCII.DWG`. This produced a 923-byte DWG with metadata differences from the original. Opening it showed the same two segments. Import prompts and [reopened result](../testdata/START-ASCII.png). The effect of a supplied template and import of more entity types remain open.
- [x] `DFXSETUP.TOS` 1.00. System choice, then menu A–G and X; all opened, G saved `DFX.CNF`. See the table in [file-workflows.md](file-workflows.md).
- [ ] Native format and portability. The new DWG's leading bytes say `Drafix-II gpsi/lgp`, followed by version 100 (`00 64`) and binary fields. Work out big-endian record values against DFXPORT and the other original drawings. Record which versions open and any limits on inputs.
- [ ] Additional output types identified by the File investigations. Save examples and test reloading where the software can read them.
- [ ] On-program help. No help file or documentation text is shipped. Look for key- or GEM-accessible help. `DFXINIT.BAT` is a DOS boot convenience and the other auxiliary files are fonts, configuration, desktop setup and seven drawings.
- [ ] Period documentation to consult for the guide. The archive metadata links to the contemporaneous [ST-Log review of Drafix 1.0](https://www.atarimagazines.com/st-log/issue30/80_1_REVIEW_DRAFIX_1.0.php). The supplied archive listing contains no manual. Attribute claims to the review or to the live Atari build as appropriate.
