# ProCAD+ 1.08 evaluation: what stands behind the guide

## Followed in the freshly started program, from the guide
First drawing, steps 1 to 8: rectangle, circle, line, dimension (60), hatch, F3 refusal, Quit; then started again. All came out as written after two changes to the text (the Dimension box opens first; the dimension-text box is at the top right). The circle needed slower typing: the emulator dropped characters. In step 6 the status bar still showed the circle icon in the picture although the circle got selected and hatched; worth a look.
Also checked after the restart: DXF R12 import and its scale box, the blank-drawing refusal (exact words), F5 and Ctrl+I counts, Shift+Menu opening Zoom, Adjust on the Rectangle icon.

## Tried earlier (see explored.md)
Samples BandStand, Chainset, Kingpin, SmallBlock, KeyStrip; typed coordinates; Reflect, Pivot, F7 copy, Shift+F7 move, Shift+F8 delete, F8 undo, Ctrl+F7 break, F4 group, Parallel, Area fill; refusals of CAD, Draw, PDF, DXF; Print without a driver; main, Misc, Save, File, Style, icon bar and Zoom menus; Layers box; DXF AC1015 and Draw import (first stage).

## Only from the maker's manual or the program's texts
Everything marked (manual) in the guide. Also unmarked but not run: the Ctrl key table (from `Docs/Keys` and the manual), Shift+F4 ungroup, F9 redo, Ctrl+W/D/R, the list of Select menu entries (seen in the menu in stage one, not run). Tool box option names were read from the boxes (stage one), their behaviour was not run.

## Second pass (29 Dec): editing tools, on a fresh drawing with typed round coordinates
- Worked: Line with Two point; Fillet (separate lines, rectangle sides, crossing lines; breaks originals) - the earlier "failure" was not reproduced, likely the tiny arc went unseen; Cut out by menu ("1 break created."); Extend (60 to 70mm); Magnify (the 1.0 field trap: 1.02); Pen change of a selected circle; Style type menu.
- Seen once: Ctrl+K did nothing; selection differed after F8; toggle-size limited by zoom.

## Third pass (29 Dec): snaps, dimensions, tools, text
- Snaps with the mouse, checked with Item Info: End, Mid, Centre, Quadrant, Tangent, Perpendicular, Intercept, Grid point all exact. A miss places the point where clicked. Perpendicular missed once 14mm along the line from the foot (the point stayed, or took the diagonal line near by: end 146.19,98.78, not settled which).
- All 13 dimension types placed. Chamfer (Trim off), Multi-copy Linear, Polygon, Elliptical arc (default mode), text changed with Ctrl+E, menu on a layer, File Manager opened (empty).
- "ProCAD+ may have gone wrong" a second time: Ctrl+F8 on the only drawing with the File Manager open, then a double-click in a Filer window.

## Still to do
Symbols (make from a group, place, load from SymLib through the File Manager); layers used (Create from the layer menu, items on it, hidden, locked); preferences that change something visible; views; samples Drg1, Drg2, Spiral, Plural; Dawlish and its exact message; DWG, IGES, CSV, text, picture imports; !Plotter+; chamfer with Trim on, other multi-copy, polygon and elliptical arc modes; dimension Direction and the other box settings.

## Also seen only once, or failed
- Insert did not end a line in RPCEmu. Escape once left a several-point line on the screen, still blue.
- Chamfer with Trim off left the corner of a rectangle in place (one corner).
- Dawlish did not open by double-click (two tries, first stage).
- "ProCAD+ may have gone wrong" ("Illegal window handle") after closing a sample and clicking the icon bar icon.
- Ctrl+C and Ctrl+V did nothing (one session).
- Reflect's copy was counted as GROUP by Item Info.
- DXF and Draw import results other than R12: one run each.

## A reviewer should retry
Ctrl+C/Ctrl+V/Ctrl+K, Dawlish, the newer DXF (LWPOLYLINE open, SPLINE missing), and save refusals for Binary DXF, Text, Gerber and drill files (assumed, not tried).

## Test data and reader
`../testdata/` holds only import files and pictures (the program writes nothing). There is no format reader, so none was run.
