# FLASH! CAD 1.8 (menu says "Rel. 1.89"): how to run and drive it

## Set up
1. Unzip `original/top1117.zip` into `W/un/flashcad`, where W = `~/work/JOB`.
2. Copy `tools/drv.sh`, `gen.sh` and `set*.sh` to `W/s/`.
3. First time: `tools/box timeout 120 bash W/s/drv.sh start "t:d:" "t:cd flashcad" "t:install c" s:8 k:space s:2 k:space s:3` (installs to C:\FLASH!).
4. Run: `... drv.sh start go s:2 k:Escape s:3`. Name prompt takes the default `ARCHI`. If the manual viewer is up, Escape and wait (it "searches" to the end first).
5. Stop: `... drv.sh stop`. Settings: `JOB`, `D` (display, default 260).

## Drive it by keyboard, not mouse
With a mouse in DOSBox-X the cursor jumps by hundreds of feet and drifts. The config therefore sets `[dos] int33=false`; the program says
"Mouse driver not found.  Please use the keyboard." and everything works:
- arrows move the cursor (about 8 screen px across, 6 down per press), Return = left click, `.` cancels, Home centres.
- F10 (send keycode 76) asks HORIZONTAL then VERTICAL: exact position. F7 (keycode 73) switches it between relative and absolute.
  In drawing functions and TEXT it also places the point (in DIMENSION press Return after it). In INCHA a plain number is inches.
- `1` = menu of the current area (twice = status table), `5` = construction area / groups area, `2`/`3` = zoom out/in.
- F1 (keycode 67) = overview of the whole drawing; `6` goes back to the work screen.
- Menus: `M:X,Y` in drv.sh homes the cursor and walks to screen position X,Y (of the 640x400 picture), then `e` = Return.
- After a restart the last screen contents come back by themselves. Before testing a load: groups menu GRPS/CONST,
  pick CONST and GROUP, DO IT.

## Save and load
Only groups are saved: in the construction area use ALLVECTORS first. Groups menu SAVE FILES > SAVE > name > description.
LOAD FILES > NEW > name. The drawing may load outside the view: press F1.

Every script ends by pausing DOSBox-X (SIGSTOP). The box's timeout must be inside `tools/box`.

## Start-up timing
On a loaded machine DOSBox-X needs about 8 s before the first typed command (drv.sh `start` waits that long). Too short, and the program is
not started and the keys go to the DOS prompt: check the first screenshot.
`one.sh NAME...` makes one drawing per fresh start (it deletes MEMORY.TMP and TABLE1.TMP by their literal paths; edit them for another JOB);
`set1.sh` holds the drawings; `verify.sh` reopens them. `gen.sh` in earlier use is superseded by `one.sh`.

## Added by the second round
- Copy also `tools/fresh.sh` (restart with empty tables), `r.sh SHEET ACTIONS...` (actions, then a sheet of the shots),
  `kinds.sh NAME...` (one test file per fresh start, about 80 s each), `room3.sh` (the worked drawing) to `W/s/`.
- `M:X,Y` positions are those of the 640 x 350 picture (the program's window, at 192,184 on the screen); list in explored.md.
  The menu must be open first (`k:1`).
- Exploring scripts run over 180 s: give the shell call a long timeout, and keep `timeout` inside the box.
- The manual as text: `man.sh` (in the box; program showing the manual at line 33 after pages 1 and 17 were shot as
  `shots/h2`, `h3`, with `h1`) pages through and saves pictures to `W/man/`; then `W=... python3 -I ocr.py` and `ocr2.py`
  (the glyph order in ocr2.py was read off `man/glyphs.png`), then `extract.py` wrote `from-manual.md`.

## Added by the third round
- `tools/lib.sh` (helpers: `new`, `rect`, `m X,Y` menu button, `keep NAME`, `save NAME`, `clr`), `base.sh` and `dim.sh` (the worked
  drawing with a correct dimension). Source `lib.sh` in a script in `W/s/` and run it in the box.
- For points in the drawing, Home is at about (320,171) of the picture, not (317,180): add 9 to y in `M:X,Y`.
- `F10` (in drawing functions, DIMENSION, FILLET, BEVELS) places a point exactly: the surest way to pick.
- A script over 180 s goes to the background; one that changes many things takes 3 to 5 minutes.

`drv.sh` needs `SHOP` set to the workshop folder (it calls `tools/sandbox` there).
