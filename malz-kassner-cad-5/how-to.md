# Running Malz++Kassner CAD 5 Professional (5e, 2001, English edition)
Wine 11 in the box, openbox, no Wine desktop, screen 1280x900. Work folder `$W` = `~/work/malz-kassner-cad-5` (inside the box).

    T=~/oldcad-data/programs/malz-kassner-cad-5/new/notes/tools
    tools/box timeout 280 bash $T/boot                      # start, click the four start boxes, maximise; shot $W/shots/boot.png
    tools/box timeout 90  bash $T/x "c 14 11" "w 6" "s a"   # drive
    tools/box timeout 90  bash $T/open 'C:\t\file.t4g' name # File > Open + screenshot
    tools/box timeout 60  bash $T/stop                      # or "stop app"

Settings in `tools/env.sh` (W, D=174, PREFIX=wp). `boot` uses fixed click positions and long waits; check its screenshot.

## Install
New prefix in `$W/wp`, German locale (`localedef -i de_DE -f UTF-8 $W/locale/de_DE.UTF-8`, LOCPATH set inside the sandbox; setup stops without it). `wineboot -i` in `tools/sandbox`, copy `MKCAD5ProEnglish.exe` to `C:\setup`, then `DIRC=setup bash $T/start 'C:\setup\MKCAD5ProEnglish.exe'`. Clicks: Complete Installation (alt+m), Continue (Return), Yes (alt+y), wait ~3 min, Skip the unlock disk (alt+s), Skip shortcuts (alt+s), OK. Then append to `$W/wp/user.reg`:

    [Software\\Wine\\X11 Driver]
    "GrabPointer"="N"

`$W/prefix-fresh` is the prefix as installed, never started.

## Driving
- Menus: File 14, Edit 46, Configure 92, Shape 147, Draw 190, Construction Aid 255, Trimming 340, Text 385, Library 426, Extra 469, Help 506; y=11. Menu items every 17 px from y=30. After a menu, Escape, click in the drawing, Escape before opening another, or the next click only closes it.
- `x` has `R TITLE` (raise a box hidden behind the main window) and `M` (maximise; needs wmctrl in the box).
- Open: Ctrl+O, double click the name field (540,545), End, shift+Home, type, Return. Check the dialog is there first: otherwise the path runs hotkeys.
- Import: `m 700 400`, `k ctrl+i`, then 2 EMF, 3 WMF, 4 bitmap, a coordinates. Export: `k ctrl+e`, 2 or a, Shift+click two corners (`kd shift`, `c`, `c`, `ku shift`), then the file box.

## Drawing by script (second pass)
In the work folder, `h.sh` and `s/t*.sh` hold helpers: page point (mm) to screen is `sx = 401 + 2.59*X`, `sy = 840 - 2.59*Y` once units are mm and the 10 mm position grid is on (see explored.md, Setup). Prompt = crop `815x20+461+850`. Hotkey popups: move to the drawing, `k k` then `k 1`. Menus without one: click the title (Shape 147, Draw 190, Trimming 340, Text 385, Library 426; y=11), then the item (Draw: Regular Polygon 81, Ellipse 132, Elliptical Arc 149, Bezier 183, Freehand 209, Spline 226, Curve 243, Surface 260, Equidistant 277; Shape: Scale 158, Rotate 175, Reflect 192, Distort 209), then the entry's number. Keep each script under 170 s.

After a clean exit (File > Exit) the next `boot` can leave the expiry "Message" box open behind the main window (hotkey popups then misbehave): `x "R Message" "w 4" "c 638 552"`. Check with `xdotool search --onlyvisible --name Message`.
