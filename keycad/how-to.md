# How to run and drive Key CAD Complete 6.0 (DOS)

Scripts in `tools/`. The image is one floppy (`original/KeyCAD35.img`): installing = unzipping KEYCAD.ZIP.

## Start
    export WS=<workshop folder>   W=~/work/keycad
    $WS/programs/keycad/new/notes/tools/start.sh 2736     # Xvfb :2736 + DOSBox-X, PIDs in $W/pids
    N=2736; . $WS/programs/keycad/new/notes/tools/drive.sh
    type_ keycad; key Return
Needs `$W/shots`. Screen is 640x480 at +192+184 in the Xvfb screen; `crop NAME` shoots it,
`pc X Y` clicks a program pixel, `pm` only moves.

## Stop
Kill the two PIDs from `$W/pids` by number. DOSBox-X ignores a plain `kill`: use `kill -9` for it, and
check with `ps -p` that both are gone.

## Driving
- Menus: press the first/red letter of the title (f d c e m v o l a p), then the red letter of the item.
- Enter = left mouse button, Esc = right button. **Enter therefore clicks whatever the pointer is over**:
  move the pointer into the drawing (`pm 250 250`) after using a panel button.
- A click needs a pointer movement first (the program warps its pointer in dialogs); `pc` does that.
- Points: at any point prompt just type `x,y` (real units, feet by default) and Enter. A box
  "Enter Point Coordinate - (A)bs, (R)el, (P)olar, (B)ear, (T)raverse." opens. Helper `pt 1,2`.
- `esc` (4 x Esc) gets back to the bare menu bar.
- File dialogs swallow the first key: `key f`, type the name, Enter, click SAVE / LOAD at (297,232).
  Helpers `kc_file s NAME`, `kc_file l NAME`, `kc_new` (blank sheet, default size).
- Circle, Multigon and Text open a submenu (PLACE / SETUP): `key d c p`, `key d m p`, `key d t p`.
- Saving onto an existing name asks "VERIFY REPLACE / CANCEL": `key r`.
- Warp/Rubber/Tween "CONTROL" mode: leave with the right button (`xdotool mousedown 3; sleep .3; xdotool mouseup 3`), not the Esc key.
- `corner`, `selall`, `kc_exp`, `kc_imp` in drive.sh: see the comments there. PCX/BIN/WPG export ask more (see explored.md).

## Reading the program's own texts
- `python3 -I tools/helpdec.py KEYCAD.HLP > help.txt` (the help has bit 7 set on letters = "space + letter").
- `python3 -I tools/unlz91.py KEYCAD.EXE keycad.unp; strings -n 3 keycad.unp` (menus and messages).

## More helpers
- Points in feet to screen pixels on the default sheet: x = 11 + 52.3 X, y = 459 - 48 Y. Pointer clicks land
  a little off (about 0.15 ft right, 0.4 ft low); type x,y where exactness matters.
- Menu letters are the red ones (listed per menu in explored.md). Adjust: `key c a` then m, d, j or c.
- Panel buttons (program pixels): HELP 566,32; CALC 613,32; In 558,70; All 590,70; Out 621,70; W 554,128;
  P 578,128; GRID 566,158; SNAP 613,158; ISO 566,198; ORTHO 613,198; ATCH 566,238; UNDO 613,238;
  PERP 566,278; DIR 613,278.
- In a shell loop do not use `k` as the variable: `key` and `esc` overwrite it.

## Making and checking many drawings
- After File > Load the coordinate box at bottom right shows `[NAME ]` until the pointer moves a point in:
  a script can OCR it (crop 90x12+552+434 of the 640x480 screen) to check that the right file is open.
- Under load the program needs 30 s or more to start: wait for the screen to stop being black.
- Layer, fill, style, text and symbol-scale settings stay after File > New; some are saved in the next file.
- Array, Scale, Rotate and Mirror dialogs, window select: click W (554,128), pointer back in the drawing.
