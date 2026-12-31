# Running Technobox CAD4 bhv Edition 4.1

DOSBox-X with Windows 3.1, 800x600, 16 colours. German program.

## Start, drive, stop (scripts in tools/)
- Needs a work folder `$W` (default `~/work/technobox-cad4-win`) with `C/` (a Windows 3.1 disk folder,
  WIN.INI `MouseSpeed=0`, CAD4 installed in `C:\CAD4BHV`). Installing: `../../try.md`.
- `tools/start.sh` starts Xvfb (display `$D`, default 2734), openbox and DOSBox-X; pids go to `$W/pids`.
- After about 25 s Program Manager is up. The first click only captures the mouse:
  `tools/d.sh c 400 450 dd 368 245 w 15 s a1` starts CAD4 (group "Technobox CAD4 bhv"). It reopens the last drawing.
- `tools/d.sh` takes many actions per call (`c r dd m drag sc cc k t w s`); coordinates are guest dots.
- `tools/sheet.sh out.png 50 name1 name2 ...` puts screenshots on one sheet.
- Stop: quit Windows or just `kill` the three pids this run appended to `$W/pids`.

- `. tools/lib.sh`: helpers (pt, new, clear_, brk, line, circ, mark, savetcd, saveas for DXF, dim).
- `start.sh` gives DOSBox-X its own HOME under `$W/home`, so nothing goes into the real home folder.

## Sandbox (since 29 Dec)
`tools/start.sh` runs DOSBox-X through `$ROOT/tools/sandbox --display $D $W -- dosbox-x ...`; only `$W` is writable,
Xvfb and openbox stay outside. The pid written as `dosbox` is the sandbox's: stopping it ends DOSBox-X.
Tested: starts, CAD4 runs, screenshots and xdotool work. Give `D=2774` (or your own) to start.sh and d.sh.

## Screen positions (program maximised)
- Menus, y=27: Datei 43, Bearbeiten 111, Parameter 196, Ansicht 270, Fenster 334, Hilfe 389.
- Function line, y=51: arrow 14, Stift (width) list 135, Linienart list 252, sheet 276, redraw 300, zoom window 324,
  bigger 349, smaller 373, origin 401, catch end 430, middle 455, nearest 480, intersection 505, grid 529, keypad 555.
- Toolbox "Zeichnen": columns x=15/38, rows y=82+23*n (n=0..10): Strecke/Polygon, Rechteck/N-Eck,
  Vollkreis/Kreisbogen links, Kreisbogen rechts/Ellipse, Ellipsenbogen links/rechts, Kurve/verkettete Bögen,
  Text/Text unter Text, Parallele/Lot, Trimmen/Fasen, Abrunden/Knacken, Tangente/Tangente an 2 Kreise.
- Toolbox "Bearbeiten": x=18, y=343+23*n: Kopiere, Bewege, Drehe, Vergrößere, Spiegle, Rotiere,
  Lösche Gruppen-Status, definiere Symbol, Schraffur.
- The status line at the bottom says which command runs and what to click next. Shift+right click ends a command (right click restarts it).

## Traps
- Don't press Escape to close a drop-down in the file dialog: it closes the whole dialog.
- One big pointer move lands in the wrong place (d.sh moves in small steps).

## Reading the help and resources
`help.txt` here is CAD4BHV.HLP as text (helpdeco, then `tools/rtf2txt.py`; topics are split by `=====`).
`resources.txt` is the menus, dialogs, strings and accelerators of the EXE and DLLs (`tools/ne_res.py FILE`).

## Notes of the writing stage (29 Dec)
- Run with `export D=2774` (or your own number) before start.sh, d.sh and lib.sh.
- lib.sh `new` now opens Datei > Neu and presses Return (A4 landscape is the default). If the dialog stays open,
  click its OK button (it appears near the pointer). With no drawing open, Datei is at x=17, not 43.
- Do not send Alt+F4: openbox closes DOSBox-X. Quit CAD4 with Datei > Beenden (click 43 27, `k b`).
- DOSBox-X uses F11/F12; open and save from the menu.

## Notes of the fine test drawings (31 Dec)
- Quit CAD4: `c 43 27` then `c 80 337`. Close a drawing: `c 43 27 w 1 c 80 82`. Start again: `dd 368 245`.
- Double-clicking a toolbox button to set a command up, with nothing marked, ends in `Es sind keine Elemente
  markiert!` after OK: press Return, or every later menu click is swallowed.
- Hatch and layer settings belong to the drawing that is open. Layer box: move the mouse to 600,200 before Ctrl+E
  so it opens at a fixed place; the list is re-sorted, so look before clicking a row.
- Alt codes need the keypad by X keycode (0-9: 90 87 88 89 83 84 85 79 80 81) with Alt held; key names type nothing.
