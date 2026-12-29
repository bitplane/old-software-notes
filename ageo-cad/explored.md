# AGeo-CAD 0.78b: what has been explored (29 December 2026)

## For the writer
- It is a **survey-point to terrain** program, not a line CAD. No lines were ever drawn between points.
- Tried: points (add, erase, edit, move, UNDO), Save/Load/New/Quit/About, Interpolation, Theme Chart, Isometric,
  Profile, the Edit menu, all imports (opened), all exports, Program/Project/Printer/Scale windows, zoom.
- Only from the manual or the program's texts: markers, drill holes, Works, Windows toggles, Sub Aerial, User
  DEFined, Item Colours, Catalog's contents, Help key, Save IFF/Print from the previews.
- Open: see review.md. Traps are in guide.md, "Traps, in short".

`[x]` tried to the end, `[~]` tried, result unclear or partial, `[ ]` open. Pictures named are in the work folder
`~/work/ageo-cad/` (`menus.png`, `menus2.png`, `amiga/shots/`; later shots overwrite earlier names).

## Start, project
- [x] Start: from its own drawer, `Stack 60000`, `ageo-cad0.78b`; screen mode PAL 640x512 Interlaced, 16 colours.
- [x] Project > New (Amiga+N): no question; title `Novo Projecto`. From the keyboard it switches to Workbench.
- [x] Project > Save (Amiga+S) / Load (Amiga+L): requester "Save a Taq File:", pattern `#?.Taq`. Reopen after a
  restart checked. Title becomes the file name. Seen once: box "I/O Error / Save failed" (saving `main-i.Taq`
  after interpolating); the next try under another name worked.
- [x] Close gadget of the project window: the program quits at once.
- [~] Project > Quit, About: not opened in this session.
- [ ] Save as > Taq: not run.
- [x] Save as > GDEM, GDSM: box "Info: Not Implemented
  yet". Click the picture button in the box to go on.

## Points (Tools menu: ADD Point, Erasor, Add Marker, Add Element, Add Drill hole (Well), Define Group, Edit Point, Move Point)
- [x] ADD Point (Amiga+D): click on the map; window "Z-value" (slider 0-200, whole-number box, decimal box, a
  counter). Type the height, Return, close the window: it belongs to the point just placed; the label beside the
  point is its height. The box keeps the value for the next point. Status boxes x:, y: show map metres.
- [x] Erasor (Amiga+E): click a point, it is gone (`main-erased.Taq`).
- [x] Edit Point (Amiga+Z): click a point, Z-value window, type, Return, close: height changed (`main-peak160.Taq`).
  The box showed the last value used or 0, not the point's.
- [~] Move Point (Amiga+M): pointer picture becomes a pin; click a point, then a new place: **nothing moved** (once).
  Dragging not tried. Amiga+M from the keyboard may go to Workbench: use the menu.
- [ ] Add Marker, Add Drill hole (Well).

## Groups, lines (the task "how points become lines")
- [x] Add Element (Amiga+G): window "Z-value" with `Group Name`, choices Contour line, Water course, Artificial
  Structures, Geologic Layer, Other motive (preset), No Group, a height scale and a counter `0`.
  Named `ring` / Contour line, closed it, added 4 points; then `stream` / Water course, 3 points; then No Group.
  No line appeared at any stage or after reload. With the window open, clicking existing points, and the picture
  button, did nothing (counter stayed 0). The groups are not in the saved file.
- [~] Define Group: did nothing in the earlier save test (`../try.md`).
- [x] Shipped `PROJECTS/ENCOSTA.TAQ` loads and shows points only, no lines.

## Operations (Interpolation, Theme Chart, 3D Preview, Topo.Profile, Clear Buffer)
- [x] Interpolation (Amiga+I): window "Interpolating..." with `Sub-SET: n %`, `All: n %`, `Scale - 1:10`. 40x30 took
  under 150 s of real time, 20x15 under 90 s. No file is written; Save afterwards writes only the `.Taq` (no
  `.gdem`). Heights at the points are smoothed (150 became 130, a corner 50 became 33). Guide: each cell is an
  average of the five nearest points, weighted by distance.
- [x] Theme Chart (Amiga+H): "Altitude Chart Options": 0/90/180/270 Deg; 25% to 200% in steps of 25, Fit Window
  (preset); "Countor div." slider; Contour (preset), Colour, Optimized, Col.+Cont.; OK, Save IFF, Print, Cancel.
  - [x] Contour, OK: screen "Heights" / "Height map", dotted contours labelled 20 to 120 (`main-contours.png`).
    Close gadget goes back.
  - [x] Col.+Cont., Save IFF: requester (drawer preset `Images`), then "Preview Palette Options" (colour ramp, Copy,
    Move, Range, R G B, OK, Load, Save, Cancel); OK draws the chart with a legend `Altitude, Lowest: 0, Highest:
    200, Scale - 1:10, Zoom - 375%` and writes the file.
  - [ ] Colour, Optimized, other angles and sizes, Print, div. slider.
- [x] 3D Preview > Isometric (Amiga+1): "Model Aspect": 0/90/180/270 Deg, 25% to 200%, Fit Screen, Scanline
  (preset) / Colour, OK, Save IFF, Print, Cancel. Palette window follows, then "Isometric Elevation Model", a
  wireframe block (`main-20x15-isometric.png`).
- [ ] Sub Aerial (Amiga+2), User DEFined, Topo.Profile, Clear Buffer. Guide: Profile needs a selected area.

## Export (after Interpolation)
- [x] Ascii Array (`.asc`): written, faulty (format.md). Before interpolating, nothing happened (try.md).
- [x] Binary Array (`.bin`): correct grid.
- [x] Colour Ilbm (`.iff`): written.
- [x] Gray Ilbm: "Not Implemented yet".
- [x] Vista DEM (`.scape`): writes 2048 bytes, then a system requester `Array Subscript out of Range` and the
  program is gone. Tried once. Save your project first.

## Import (Ascii Array, Binary Array, Colour Ilbm, Ilbm Map, Vista DEM)
- [~] Binary Array: window "Import options": Format, Begin X/Y, Dist. X/Y, Cols, Rows, Max Height, Min Height,
  Default, N Groups, Scale 1:, Division, Zoom (100 %), Fetch (None), button Filename. Chose `main-20x15.bin`
  (same size as the project), closed the window: the points stayed, but the Isometric view showed flat steps and
  ramps instead of the hill. So something was loaded, not faithfully. Seen once; the file was right (format.md).
- [ ] The other four.

## Settings (Program, Project, Statistics, Catalog, Printer, Scale, Item Colours)
- [x] Program (Amiga+Shift+P in the menu's notation; unshifted P gave this window too): "Program Options": RTG sup.
  Unactive, Bitmap in Chip RAM, Preview Display, Preview Width 640, Height 512, Colours 256, OK, SAVE, Cancel.
  Changes not tried.
- [x] Project: "Project window": Place, Survey by (UNKNOWN), Comment; Begin X 0, Begin Y 0, Dist. X 400, Dist. Y 300,
  Grid Div. 20, Taq.pts. 50, Cols 40, Rows 30, Max Height 200, Min Height 0, button Orientation, Scale 1: 1 . 0,
  Units Mts, Show Heights, OK, Cancel. Place and Cols/Rows changed and saved. Guide: units km, m, cm, miles, feet,
  inches, none; Show point number, height, both or none.
- [ ] Statistics, Catalog, Printer, Scale, Item Colours.

## Second session (29 Dec), supersedes the lines above where they differ
Pictures: sheets `s10.png` ... `e6.png` in the work folder (montages; names below).
- [x] ADD Point **stays on** after the Z window is closed: stray clicks added points (`w3.png`, `w4.png` y1).
- [x] Move Point: **drag** the point; saved file has the new place (ed3: (330,240) -> (330,196); `s25.png` h1).
  Click, then click elsewhere does nothing (first session).
- [x] UNDO: removes the last point of the list. After a failed Erase it removed the last added point (`s22.png` g3,
  after-undo.Taq); after a move it removed the moved (last) point instead of moving it back (ed4). Seen twice.
- [x] Quit (menu): quits at once, no question (`w4.png` y2). About: window with version, author, processor,
  chipset, OS, memory (`w3.png` w-about).
- [x] Edit > Select Point: window `Located`: Alt, Lat (=X), Lon (=Y), Element, Layer, a button. Any click closes it,
  also inside it or on the button (`s14`-`s22`). Fields could not be edited.
- [x] Edit > Select distance: two clicks, line, Scaling window `240.000 Mts`, `90.000 Deg` (`s25.png` h3).
- [x] Edit > Select area: drag, `28200.000 Mts^2` (h4).
- [x] Edit > Erase (point selected, area selected): no change. Cut on an area with a point: no change (ed2). Copy,
  Paste, click: no new point (ed1). UnSelect: ran, nothing to see.
- [ ] Edit > Select Element: no elements can be made, not run.
- [x] Topo.Profile (after Select area): window `Drawing Aspect` (`s25.png` h5), OK gives `Topograpic profile
  preview:` with a height line and `Total Area:`; no interpolation needed (`s27.png`).
- [x] Layers: Settings > Catalog and the `Layer` button show nothing (`s30.png` j2, `s32.png` k3). Define Group
  from the menu again did nothing (`s49.png` o1). Lines/groups closed: two sessions, no line, nothing saved.
- [x] Import Ascii Array: `Import options`, Format `NOT AVAILABLE FILETYPE`; closing it: `Not Implemented yet`
  (`m1.png`). No points-list import exists, so `points.asc` was not tried elsewhere.
- [x] Import Binary Array: `rows.bin` = 20 cols x 15 rows, signed 32-bit **big-endian**, 1200 bytes, row r all r*10,
  Cols 20 Rows 15. Export afterwards: row 0 zeros; rows 1-7 = ten of each of 0,20 / 30,40 / ... / 130,140; rows 8-14
  all 8224 (0x2020). So the import is wrong (`m2.png`, imported2.bin). The ascii export of it showed 8224 too.
- [~] Import Colour Ilbm: Format `ILBM bitmap`; chose main-colour-ilbm.iff, closed: nothing visible (`s43.png` n1).
- [x] Import Ilbm Map: Format `ILBM Contour Map`, Scanned RES (1 dpi), Units; after closing, the picture is drawn
  small in the map's top left, Scale 1:.0254, rulers change (`s43.png` n2).
- [~] Import Vista DEM: requester starts at `Vista:` ("Please insert volume Vista"), Cancel; not completed (n3).
- [x] Export Binary after reload and Interpolation: 4800 bytes, correct (first-job.bin, peak 143).
- [x] Export Vista DEM again: 2048 bytes, `Array Subscript out of Range`, program gone (`e6.png` v2). Seen twice.
- [x] Settings > Printer: `Printing Options`: 100/200/300/400 DPI, Width (mm) 125, Height (mm) 70, As Above /
  Best Suited (preset), Unactive / Active (preset), OK, Cancel. No print-to-file choice (`s49.png` o2).
- [~] Project > Print: see format.md "PostScript". Stopped at the 5-call limit.
- [x] Settings > Statistics: `Not Implemented yet` (`e4.png` t3). Scale: `Scale Settings` window, scale bar, Pixels
  and Measure sliders with boxes (both 1); modal (`e5.png`). Item Colours: menu chosen only while another window
  was up: not tried.
- [x] Zoom `+` 200%, `-` back to 100%, scroll bars (`e1.png` q4, `e4.png` t1).
- [~] Tools > Add Marker: chosen while the Scale window was up: not tried.

## Known oddities
Ruler figures and point labels lose part of a digit: MagicWB's XEN font is missing and courier stands in.

## Second pass (29 Dec)
Markers, drill holes, Item Colours, Windows toggles, Colour chart, Sub Aerial key, Profile window, Works > Underground log, Program settings: results in `review.md` "Second pass" and in `../guide.md`.
