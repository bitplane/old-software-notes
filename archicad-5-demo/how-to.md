# ArchiCAD 5.0 PL demo: how to start, drive and stop it

Runs in Wine in the box. See ../try.md for installing (locale pl_PL.UTF-8 is needed).

Work folder: `~/tmp/oldcad-box/oc-learn-archicad-5-demo` (in the box `$HOME/tmp/oc-learn-archicad-5-demo`;
another one: `WORK=...`). Display 178 (`DPY=...`). Program: `C:\ArchiCAD 5.NEW\ArchiCAD.exe`
(`PlotMaker.exe` beside it). Scripts in `tools/`, each run as `tools/box timeout 90 bash SCRIPT ...`
from the workshop root (give the script's full path):

1. `up.sh`   Xvfb 1024x768 + openbox.
2. `run.sh`  ArchiCAD in the sandbox (no network). Wait ~25 s.
3. `x "c 295 183" "w 3"`  OK on the welcome box "ArchiCAD wita!".
4. `fit.sh`  resize the small main window to fill the screen. Do **not** use the maximise button:
   the maximised window reaches below the screen and hides the status bar.
5. `x ...`   clicks, keys, screenshots (`s name` -> WORK/shots/name.png). Usage in its first line.
6. `stop.sh` ends what up.sh/run.sh started.

## Driving traps
- **Never press Escape to close a menu** (xdotool in Wine): the menu bar stays in menu mode, no other
  menu opens and only a restart helped. Close a menu by clicking its title again.
- Fitted window: menu bar y=11 (Plik 14, Zmiany 53, Opcje 99, Obraz 142, Przelicz 189,
  Wyświetlanie 256, Okna 317, Tekst 357, Pomoc 401).
- The arrow clicked on empty plan starts a selection rectangle: finish it with a second click before using a menu.
- Fitted window: control box flyouts for the line tool at (350,103) arrowheads, (380,103) geometry; they stay open until
  an icon is clicked. Menu Zmiany: Podział y=223, Wyrównanie 238, Wykończenia linii 186. Display menu x=274.
- Toolbox: two columns x=18 and x=46; rows from y=108 (arrow, marquee).
- The bottom status bar (y=735) says in Polish what the program waits for: read it.

## Extracted texts (in WORK/text, not in the repository)
`help.txt` (the whole ArchiCAD.hlp, 10,000 lines, Polish; topics start `=== <English topic id> <n>`),
`ArchiCAD-dll-menus.txt`, `-dialogs.txt`, `-strings.txt`, `PlotMaker-dll-*.txt`, `addons/`, `readmes.txt`
(all .wri files of the program and add-ons). Made by `tools/hlp.py` and `tools/dump.py`:
`python3 -I tools/hlp.py "<install>/ArchiCAD.hlp" > help.txt` and
`python3 -I tools/dump.py <folder with pe.py> "<install>/ArchiCAD.dll" OUTDIR NAME`.
- Number fields in dialogs: `d X Y` (double-click selects the field's text), then `t 0,9` (decimal comma).
- Hover to open a submenu: `c MENU_X 11` `m 140 ITEM_Y`, then click in the submenu to the right.
- Plan scale at the start (1:100, 83 %): about 31.5 pixels per metre; the house in shots/ has its outer
  corners at (300,500) and (615,249).
- Several screenshots on one sheet: `montage a.png b.png -tile 2x -geometry 768x576+3+3 sheet.png` (in the box).

## Added in the finish stage
- `tools/house.sh`: restarts and builds the 8 x 6 m house (walls, door, window, slab), ending on the roof settings dialog. Run with `tools/box timeout 200 bash <path>`.
- Door and window clicks must be on the wall's reference line, or nothing happens.
- PlotMaker: stop.sh, up.sh, then `run.sh 'C:\ArchiCAD 5.NEW\PlotMaker.exe'`; OK on the sheet-size box twice; resize its window with xdotool as fit.sh does.
- A test copy of import-r12.dxf is left in the work folder's install directory as test.dxf.
