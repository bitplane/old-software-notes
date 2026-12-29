# ArchiCAD 6.0 R2 demo: how to start, drive and stop it

Runs in Wine 11.0 in the box. No locale, key or serial needed.

Work folder `~/tmp/oldcad-box/oc-learn-archicad-6-demo` (in the box `$HOME/tmp/oc-learn-archicad-6-demo`;
another: `WORK=...`). Display 178 (`DPY=...`). Installed to `C:\ArchiCAD 6.0 Demo` (`ArchiCAD.exe`, `PlotMaker.exe`).

## Install (done once)
1. Copy `original/*` to `WORK/unpack`; `wineboot -i` a prefix `WORK/wine` in the sandbox.
2. `run.sh /home/user/tmp/oc-learn-archicad-6-demo/unpack/setup.exe`; Next, **Custom** (all components are already ticked:
   ArchiCAD 6.0, PlotMaker, Library, Digitizers, Plotters, Add-Ons, Graphisoft Shell Extension), Next, Next,
   "PlotMaker Personalization" (Name, Company: neutral words), Yes, Finish.

## Drive (scripts in tools/, each `tools/box timeout 90 bash SCRIPT ...` from the workshop root)
1. `up.sh`   Xvfb 1024x768 + openbox.
2. `run.sh`  ArchiCAD in the sandbox (no network). Wait ~30 s.
3. `x "c 280 196" "w 12"`  OK on "Welcome to ArchiCAD!"; then "Choose Action" (Create a New Project): `x "c 634 370" "w 10"`.
4. `fit.sh`  resize the main window to fill the screen.
5. `x ...`   clicks, keys, screenshots (`s name` -> WORK/shots/name.png).
6. `stop.sh` ends what up.sh/run.sh started.

## Extracted texts (WORK/text, not in the repository)
`ArchiCAD-menus.txt`, `-dialogs.txt`, `-strings.txt`, `PlotMaker-*.txt` (`python3 -I tools/dump.py tools <dll> OUT NAME`),
`ArchiCAD-Shortcuts.txt`, `GDL-Syntax.txt` (from the two .htm files in Help; there is no .hlp).

## Driving traps and positions (window fitted by fit.sh)
- After "Create a New Project" the plan window is not visible (grey area). Click the Full Screen icon (toolbar, 933,35), then the same icon at (1003,40) to return; click the small plan window's maximise button (340,132). Close QuickViews first if it is in the way (376,62).
- Then arrange palettes by dragging: toolbox title `drag 190 61 940 140`; Coordinates palette by its left strip to the bottom (`drag 12 118 400 690`); Info Box by its left strip `drag 12 120 12 620` (so flyouts open on screen).
- Menu bar y=11: File 14, Edit 46, Tools 82, Options 126, Image 174, Calculate 227, Display 285, Window 335, Help 379. Close a menu by clicking its title again.
- Flyouts open only while the button is held: `x "md X Y" "m X2 Y2" "mu"`.
- Toolbox after the drag, columns x=937 and 973; rows y=180 (arrow, marquee), 204 wall/column, 226 window+door/object, 248 slab/roof, 270 mesh, 293 dimension/text, 317 zone/fill, 340 line, 362 section/camera.
- Units: Options > Preferences submenu > length unit meter. Scale: Options > Floor Plan Scale, 100. Display > Actual Size: 37.8 px per metre.
- Delta button left of the x field (553,685) = typed values relative to the last point. The test house: outer corners (250,500) and (553,273).

## Round 2: what helps
- Keyboard: Ctrl+7 stories, Ctrl+3 3D, Ctrl+2 plan, Ctrl+A / Delete. Options > Preferences: click Options (126,11), Up, Right, Return.
- After fit.sh: status-bar icons at y=705: zoom area in x=204 (two clicks), x=227 also starts a zoom area, Fit x=274.
- A DXF opens by double-clicking it in the Open dialog: put it in the install folder, choose the type with the
  mouse (combo 508,442; DXF 404,564; DWG 404,578), Return in the DXF dialog, Skip font (374,248). Typed paths did
  not reach the File name field. Open a DWG only as the first Open after a start.
- A wrong click leaves a selection rectangle or wall half drawn and greys the menus: Cancel button (727,685).

## Proof round: what else helps
- Xvfb must be started with `-extension MIT-SHM` (up.sh does).
- Flyouts (geometry methods, door, layer): hold, then move in two or three small steps, release on the item
  (`"md 180 113" "m 182 111" "m 240 50" "mu"`). Layer popup in a dialog: `"md 498 521" "m 540 521" "m 578 522" "mu"` picks "0".
- If the Info Box is missing it lies under Coordinates: `"drag 12 112 12 650"`.
- The Δ button toggles and may already be on: look before clicking.
- Pause between calls: STOP/CONT the process tree of the sandbox pid; end it before stop.sh by CONT.
- For a new drawing after an import, restart: File > New keeps the layers.
