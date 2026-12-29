# CoCreate ME10 11.00: what the guide rests on

## Tried in the program
Start in evaluation mode; screen; typed commands and the side-menu mouse route; catching (ALL, VERTEX, CENTER, OFF, GRID), grid and rulers; CS_REF_PT; measuring; selection (pick, box, ALL, kind, SUBTRACT); lines, circles, arcs, points, fillet, chamfer, offset (closed and open), splines, one each of ellipse, parabola, hyperbola; construction geometry; move, copy, rotate, mirror, scale, similar, affine, stretch, trim, split, merge, contour, clean duplicates, delete, undo/redo; hatch automatic, manual, angle and distance; dimensions as listed in testdata; text, leader, reference line; parts, sharing, unsharing, parts list, part scale, symbol part; layers and info texts; colours, line types, units; STORE in every format, LOAD of MI (plain, compressed, 2.50-2.70), DXF, DWG, IGES; toolbar Save, File > Save; PLOT to file; BITMAP_TO_FILE; macros (DEFINE, PARAMETER, LOCAL, LET, WHILE, READ, INPUT, SAVE_MACRO, TRACE); About; the Print dialog; the worked example and the macro script of the guide.

## Only from the help, the program's texts or the menus
- All of `commands.md` except entries marked **+** (the + list is by hand: check a few).
- Menus whose entries were only read off the screen: most of Setup, Tools, Insert/OLE, Pixmap, Font Editor, Symbols, Parametric, Hidden, Rev Check, Infos submenus, Dimension Style/Modify.
- Settings files' roles (names from the program folder), Setup > Keys, SAVE/EDIT_ENVIRONMENT, PLOT options, LOAD options, catch modes ELEM, INTERSECTION, RANGE, PERMANENT.
- The expired-evaluation messages are strings in the program; never seen.
- Which typed command each ellipse/parabola menu entry runs is matched by name, not checked.

## Not tried
Isometric to the end (two tries stuck at the selection); Trim Cut Middle and Chain; Overdraw beyond its first prompt; Equidistant hatch; Gather, Create Subpart, Detail; Import/Export through the menus; Edit Environment dialogs other than Geometry and Grid; EDIT_MACRO; printing on a real printer; Classic and Mixed user interfaces.

## Seen only once: retry
- Print OK and Help > Contents: segmentation violation (the box has no printer queue and no browser).
- The diameter dimensions of `plate.dxf` come back magenta.
- A dimension not appearing after `format.a4` was loaded into an empty drawing.
- ME10 deaf after closing Notepad (seen twice, by two sessions).
- First DXF/DWG export of the spline drawing held nothing: probably the next command was typed while the translator still ran (guess).

## For a reviewer
Run section 21 of the guide by mouse where it can be done; try Save As on a real Windows; check the guide's Geometry and Dimension tables against the menus (third-level submenus under Dimension > Linear > Single and Circular > Radius were not captured).
