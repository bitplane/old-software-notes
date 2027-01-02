# How to run and drive Autodesk Home Series Landscape R2 (DOS)

## Install
See `../try.md` (three disks, `install`, copy `DISK.ID` at each swap). The result is `C/LANDSCAP`.

## Start, drive, stop (all inside the box)
Work folder `W` with `C/`, `shots/`. Copy `tools/dosbox.conf` to `W/dosbox2.conf` and write the real path in place of `W`.

    tools/box env W=... SHOP=<workshop> bash .../new/notes/tools/start.sh      # display 540 (D=n for another)
    tools/box env W=... bash .../new/notes/tools/m.sh SHOT ACTION ...          # drive; pauses DOSBox-X at the end
    tools/box env W=... bash .../new/notes/tools/stop.sh

`m.sh` actions: `menu:ROW` (click the side menu), `pt:X,Y` (left click at a point of the 640x480 screen), `at:X,Y`,
`t:TEXT` (type and Enter), `kc:TEXT` (type, no Enter), `k:KEY` (X keysym or keycode), `s:SECONDS`, `shot:NAME`, `full:NAME`.

## Mouse
With `autolock=false` DOSBox-X passes the pointer position through. On a 1024x768 display (window at 191,164) the
guest screen starts at 192,201 and: host x = 192 + X/0.845 (capped at 831, which is inside the menu), host y = 233 + Y.
So Y over 447 can't be reached. No homing is needed.

## Menu rows
Row of a menu item on the screen: y = 7 + 16 * n, where n is the line number in `LANDSCAP.MNU` counted after the
`* PAGE` line (blank lines count). Every page can be driven without screenshots. Main page: DRAW 55, CHANGE 71, TEXT 87,
DIMENSION 103, FILE 119, ASSIST 135, SURFACES 199, SIDING 231, CHNG STYLE 263, SYMBOLS 327. "LANDSCAPE" (back) is 343
on the FILE, DRAW, TEXT and SYMBOLS pages.

## Keys
F1..F10 are keycodes 67..76, F11 95, F12 96 (send by keycode). F1 help (F10 then Esc leaves it), F5 view all, F6 view half,
F7 refresh, F8 ortho on/off. Use lower case in `kc:`; the first capital of a burst was sometimes lost.

## Test drawings
`python3 tools/symbols.py sym01` ... `sym08` (run from outside the box; it calls `run.sh`-style: copy `m.sh` to `W` and
make `W/run.sh` call `tools/box timeout ${T:-150} bash W/m.sh "$@"`) place every menu symbol in a grid, save GCD and DXF
and wipe. It expects the main menu and an empty drawing, and **no file of the same name** (an overwrite prompt stops it).
`tools/dxf_inserts.py FILE.DXF` lists the blocks in a DXF.

## One-of-each drawings (testdata/fine), exact typed points

`tools/drawings/`: `lib.py` (turns absolute inches into the relative values the program wants), `make.py NAME...` (one
drawing per name: draw, Save, DXF Save, ACAD Save, picture, quit to DOS and start `landscap` again), `reopen.py NAME...`.
Run from a work folder with `lib.py`, `make.py` in `s/`, a `run.sh` that calls `m.sh` in the box (as above, `D=552`),
`C/` and `shots/`. DOSBox-X at `cycles=fixed 70000`; about 40 s a drawing.

- After `landscap` starts, the last point is 0,0, so the first typed point is absolute.
- A typed first point for DRAW > Line needs the arrow over the drawing (`at:200,300`); on the menu the line starts at 0,0.
- A point given to Pick Line or Pick Wall does not move the last point.
- Menu clicks and Wipe Out can leave the last point somewhere else: restarting the program is the clean way.
- A file that exists stops Save with "(O/R)", and everything typed after it goes astray: move old files away first.
- Press F8 (keycode 74) before drawing slanting lines.
