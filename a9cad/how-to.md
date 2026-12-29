# A9CAD 2.2.1: how to run and drive it

Wine 11 in the box, display :110, sandboxed (no network). Work folder `$HOME/work/a9cad` (`$HOME/work/a9cad` inside the box). A9CAD is installed there already.

## Start and stop
Copy `tools/*.sh` to `WORK/scripts/`, then:

    tools/box bash ~/work/a9cad/scripts/x-up.sh     # Xvfb + openbox on :110
    tools/box bash ~/work/a9cad/scripts/start.sh    # A9CAD; wait 15 s
    tools/box bash ~/work/a9cad/scripts/stop.sh all # stop only what these started

From nothing: x-up.sh, prefix.sh, winxp.sh (the prefix must say Windows XP), copy `original/A9CADV2Setup.exe` to `wineprefix/drive_c/inst/`, install.sh.
(`install.sh` is a tidied copy of what was run, not run in that exact form.) `cleanupa9caddll.dll` not found: OK carries on.

## Driving
- `x.sh "c X Y" "k ctrl+o" "t text" "w 2" "s name"`: click, key, type, wait, screenshot to `shots/`.
- `t.sh TAG X Y input...`: click a tool (X = `M`: Draw menu item at height Y), type each input and Return, screenshot the command window after each (`TAG_cmd.png`). `RC` = right click on the drawing.
- `new.sh`, `save.sh NAME` (zoom extents, then Save As `C:\t\NAME.dwg` and `.dxf`), `close.sh`.
- Coordinates typed at the command line as `x,y` work for nearly every prompt.
- Screen positions (window 1024x768, maximised): menus y=38: File 32, Edit 62, View 94, Draw 130, Modify 170, Window 217, Help 259.
  Draw toolbar x=13: point 101, line 122, rectangle 143, arc 164, circle 185, ellipse 207, polyline 228, text 249, image 269, dimensions aligned 297, vertical 318, horizontal 339, angular 360, diameter 381, radial 402.
  Modify toolbar x=39: select 101, deselect 122, erase 143, move 164, copy 185, scale 206, rotate 227, explode 249, trim 270, extend 291, fillet 312, offset 333, break 354, mirror 375, join 396; object snaps 424-550, clear 570.
  Top toolbar y=66: zoom window 310, extents 332, previous 354, all 376, in 398, out 420, pan 442.
  Status bar y=757: SNAP 222, GRID 258, ORTHO 298, OSNAP 341.
- Traps when driving: a toolbar click straight after using a menu is sometimes eaten (move the pointer first, or use the menu). A Save As dialog left open swallows later typing.
- Ctrl+O did nothing on xdotool: open through File > Open (32,38 then 62,79). `reopen.sh` restarts and photographs every DWG in C:\t.
- Save As over an existing name asks to confirm, which the scripts do not answer: remove the old file first.
- Zoom Extends by toolbar is often eaten once: click it twice. The same goes for other toolbar buttons (move the pointer to the drawing, click, wait, click again).
- Property values: click the value cell (column x about 940), Ctrl+A, type, Enter. The object must still be selected.
- Keep each box script under its `timeout`; opening and photographing 10 drawings takes over 200 s.
- Snap icons are toggles: click once, leave on; Clear (39,570) resets. Intersect needs two clicks per point. The first toolbar click after start is eaten. Move onto the point slowly; the screen needs View > Regen after. With a maximised drawing, zoom extents of the guide's plate puts (0,0) at pixel (177,553), 81.7 px per unit.
- A box script over 180 s is moved to the background by the calling tool: keep the box `timeout` at 170.
