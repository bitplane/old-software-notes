# FLASH! CAD 1.8: review notes (guide written and tried 30-31 Dec 2026)

## Tried against the running program (keyboard, DOSBox-X)
- The guide's first drawing, step by step: worked, reads 1'-8''. Saved as PLATE001, QUIT, restarted, screen cleared, LOAD NEW: all there.
- F1 / white frame / `6`; MOVE SNG; EDIT TEXT (overwrite); EXPLODE CC (only groups wholly inside); COPY BETWEEN TABLES (CC); `/`.
- EXTENDTRIM EXTRM, twice: the end away from the pick moves (the guide first had it the other way).
- `*` midpoint, `7` ortho (level line), LOAD MERGE, plot to file (HP-GL .PLT), LOAD DXF of its own two exports.
- Earlier rounds (explored.md): the drawing tools, erase/copy/move in construction, fillet, bevel, levels, DXF export, 3D block and view.

## Stays open
- EXPLODE PICK: two clicks on a group gave no highlight and nothing moved. EXPLODE MULTIPLE not tried.
- Snap `4`: no change seen in keyboard steps (two tries); perhaps a mouse thing.
- LOAD HPGL: refused its own PLOT0001.PLT twice (with `.PLT` typed: "Either the path or file name of font is incorrect!"; without:
  nothing loaded). Another extension, such as .HPG, is worth a try.
- GRPS/CONST seemed to keep CONST/GROUP chosen from the last use, so choosing again unchose it: seen once, not in the guide.

## Only from the manual (marked in the guide)
ARC/CIRCLE, W/CROSSING, COOKIE CUT, PROJECTION, HATCHMULTI, A SEQUENCE, WINDOW CC, MOVE POINT, STRETCH, POINTS&GRP, CHANGCOLOR,
FILLETCIRC, TANG1/2, OFFSETS SECT., EXTENDTRIM PARAL/DIST/ANGLE/TRIAN, MLT picking, linear/radial group copy, ERASE CC/GLOBAL,
REPLACEGRP, PATTERNS, AREA-PERIM, INFO GROUP, IMPORT TXT, LOAD FONTS, CONTROL, PARAMETERS, changing units, 3D EDITING,
3D UTILITY and animation, Alt+F2/F3, F5, F8, F12, LASERPRINT, plotting to a port, DGL, DGI.

## Seen once
MOVE CC then UNDO erasing the moved lines; OFSET giving slanted lines; MERGE; plot to file; COPY BETWEEN TABLES.

## For a reviewer to retry
EXPLODE PICK, LOAD HPGL, AREA-PERIM, hidden-line removal and an animation with two view points, LASERPRINT to a captured LPT1.
