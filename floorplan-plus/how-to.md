# How to run FloorPlan Plus (2.0 and 1992)

## Work folder
`~/work/floorplan-plus` (set `B=` for another one):
- `c/` = Windows 3.1 hard disk with both programs installed (`C:\FP2`, `C:\FPWIN`); test files go in `c/T` = `C:\T`.
- `cdd/` = drive D:, the 2.0 CD's three files and the 1992 zip in `cdd/V92/`.
- `work/` = extracted texts (menus, dialogs, strings, help, PDF). Remake them with the tools below.

To build it again: copy a prepared Windows 3.1 disk to `c/`, then in Windows File > Run `D:\SETUP.EXE` (2.0, to `C:\FP2`;
decline the Acrobat licence) or `D:\V92\INSTALL.EXE` (1992, to `C:\FPWIN`). The 1992 installer left a broken
`C:\WINDOWS\FPWIN.INI` once: replace it with the zip's, with `DefaultSetup=C:\FPWIN\FPUS.DEF`,
`UserFiles=C:\FPWIN`, `SystemFiles=C:\FPWIN` (CRLF line ends).

## Start, drive, stop (scripts in `tools/`)
    tools/start.sh 2        # or 1992, or none; DISP=2730 by default
    sleep 25
    source tools/drive.sh   # DISP=... first for another display
    grabmouse               # once after each start, else no clicks arrive
    ...
    key alt+f x             # File > Exit (1992: File > Quit)
    tools/stop.sh           # kills only the DOSBox-X and Xvfb that start.sh started
Points are guest screen points on the 800x600 screen, the same as in `shot` pictures.
`sheet out.png a.png b.png ...` puts screenshots two across at half size.

- Tool bar, x=14, y: select 111, wall 138, wire 165, area 191, line 218, rectangle 244, polygon 272, arc 299, text 326,
  circle 353, ellipse 380, filled shape 407, freehand 434.
- Ribbon, y=55, x: floor 27, straight stairs 58, spiral 89, rail 121, door 159, window 190, load symbol 221, adjust 260,
  zoom in 299, out 330, window 364, extents 395, dimension 431, area 462, paste 501, undo 539, redo 571.
- Style bar, y=85: style name list ~x=280, colour arrow 372, line 465, fill 551, Edit... 602.
- Menus: use keys (`key alt+f a` = Save as). Draw and Options letters clash, see `explored.md`.

## Traps when driving
- **File names must be 8.3.** With `WALLNODIM` in the Save box, Enter and OK do nothing and no message appears; later
  clicks and typing then go into the box.
- "File untitled has changed. Save changes?" comes on New/Open: `key n`. After a save there is no prompt.
- Picking from a drop-down (colour): click the arrow, then move relatively (`rel -18 171; btn` = red) - `clk` first moves
  the pointer to the corner and the pick is lost.
- A wall is drawn to one side of the two points clicked: to put a door on the wall from (200,300) to (400,300),
  click (290,291), not (290,300). Click once to take it, once more to drop it.
- Stairs and dimension: click, move, click (dragging does not finish them).
- After "Add dimension line" the dimension tool is still on: Escape.
- A shell function called `mv` once broke file renaming: the pointer helper is `moveto`.

## Texts from the program files
    python3 -I tools/neres.py .../FP2WIN.EXE menu      # or dialog, string, accel
    python3 -I tools/hlptext.py .../FP2.HLP            # Windows help as plain text (also FPWIN.HLP)
    pdftotext -layout .../FP2.PDF out.txt              # the 2.0 User's Guide
The 2.0 help is headed "Dream House" in places and speaks of `.dh2` files; the program writes `.FP2`. The PDF says
"FloorPlan Plus 2.0 User's Guide", 9/15/95, IMSI.
- The work copy was last used with auto wall dimensioning switched off and polygon sides set to 6; check the Options
  menu, in case the program kept either.

## From the second round
- `tools/round2-{edit,sym,st,vw,op,pr}.sh` record what was clicked for each menu (set `NEW=` to the program's `new/`
  folder). They are records to copy from, not one-shot tests.
- Actual guest pointer = the point asked for plus about 6 pixels each way; grid snap then rounds it.
- Select things with a drag box; single clicks on an edge often miss.
- **Never send Alt+F4 to close a dialog**: with no dialog up it quits the program ("Save changes?").
- Export (Alt+F, T, D): Return for the "All layers" box first, wait 2 s, then type the file name.
- Alt+O then P is shared by two items: `key alt+o p Return` = Measure area, `key alt+o p p Return` = reference point.
- The work copy was left with `OURSYMS.LIB` in `C:\FP2`; grid and view scale may be 2' and 4'.
