# AllyCAD 3.60 Freeware: review notes for guide.md

## Followed in the program while writing
Login, Drawing Settings > Cartesian, RECT and CIR typed, #zoom "A", Grab All + Line by mouse, hdim by mouse (free), Save (Description box), reopen in a new instance, Zoom All. Also: Select Normal leaves node mode (typed selectnodes 0), the WHILE example, [%]/[@] coordinates, JOINLINE, [&*] (did not snap), Export Macro's file box.
Tried in earlier stages: see explored.md (snaps, layers, locked layer, Select Nodes, Screen popup, menus opened, mouse editing, hatch, symbols, Modify/Geometry/dimension commands typed, save/export/import formats, 150 KB limit).

## Command table (guide.md)
Rebuilt: 365 rows, broken/merged rows fixed against ref.txt (manual ch. 17), 58 commands that had no row added, descriptions reworded. Rows marked **Run:** were tried in macros (work folder drawings/x/m1..m4.mac, dumps d1..d4.txt). Previous text: work folder scripts/p/guide.before.

## Only from the manual or the program's own texts
Printing and plotting (beyond the Print box appearing), jumps C X O U P, cursor locks, macro language, unmarked rows of the command table, layer magnification and delete, AllyCAD DOS format, Turn work order, menu tables' help text (CAD.men).

## Plotting: not achieved
PSFILE was tried as a Wine printer and nothing reached its file. It has been removed: it is no longer the default printer, and port, drivers and keys are out of the prefix (scripts/p/unprinter.py).

## Menu items
All 142 entries of items.tsv have been run by typed command (shots/it/NNN.png, scripts/p/loop*.log); ToolKit, Turn and Windows/Help tables in guide.md rewritten from that and CAD.chm.
Keyboard menu route: ToolKit > Architectural > Setup gave something else: look; Turn > Define Path > Manual Tracking gave something else: look (shots/menu_route.png, not looked at).
Weak: typed Turn, ARCH*, MECH* names gave "Unable to find function", so those tools are unverified from the menu except as above. 49/50 and 101-103 ran into the previous prompt (described from help only); 74 showed nothing. SG and Windows/Help cells are from OCR, not looked at.

## DXF and DWG (checked)
File > Open wizard with our T42_IMPORT.DXF, Save As DXF 12 and DWG 2000-2002, both reopened (testdata T42, T43). Guide's export and import sections rewritten from those screens.

## Seen once; worth retrying
- DXF import: File > Open imports DXF fine (wizard). Only the typed READACAD of a hand-written entities-only file left an empty view.
- Typed FILLET twice put the arc on the wrong side of the second line.
- STORE/STOREVIS ask for a reference point; BALLOON waits for leader points (space bar ends); CURVE 3 stopped at the third of four points; INSERT angle 0 recorded as 270.
- Screen popup blocking typed commands; [&*x,y] not snapping to circle centres.

## Retried, not reproduced (not in the guide)
- Export Macro after a macro starting DELALL "YES": LINE and CIR were written correctly.
- Page fault from EXEC then hdim just after a restart: hdim asked R/C/F as normal.

## A reviewer should retry
A dimension with Running and with Chained; Vertical/Radial by mouse; DXF export with a surveyor drawing (Negate, 180° twist); Edit > Select Normal from the menu.
