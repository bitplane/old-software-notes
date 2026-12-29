# Review notes: guide.md

## Followed in a freshly started program (29 Dec)
The first survey, steps 1-6, 7 (contour line by hand), 8 (ASCII points), 9 (save, exit, restart, open). Results matched: area 10000.00 SQ FT, perimeter 400.00, inverse N45 00'00"E 141.42ft. Corrected on the way: File > Open needs a click in File name; the point export needs Pick points; the full menu bar shows before a project is open.

## Tried in the finishing session
Object On (by layer list); closed set; Offset distance, MultiCopy, Break, Connect, Extend, Delete line segment, Set smooth (no visible result), Convert set to pline (no visible result), Renumber all, Edit object on a pline (opened), Spline (B Spline, message only), layer made invisible, List > Layers and File > Save As in P3Pad (RTF written), Earthwork Surface to datum, Quick profile, `earthwork` typed, point entry as N,E,Z.

## Surface and volume (29 Dec, fourth pass)
- Cause of the old failure proved: the surface was on layer 0 (`Layer 0 is used for collecting duplicate points.  Unable to link.`). Reproduced on survey-square; a separate isopach layer does not help.
- 25 points on layer GROUND: surface to datum 10 = 1,481.5 yd3, equals hand calculation. Quick profile drew the slope. `contour` on the same data: "This command requires another module!".
- Supplied samples could not be loaded: FDM_Sample (record 1392, point 1096) and USStandard1 (record 297, point 1017) "too big", limit 1000/1000; Max objects already 150000. So contour was not tried on a sample. USStandard2 has point numbers from 1000 up, not tried. No way round was attempted.

## Also tried
Modify > Elevation (worked: answer Yes to "Uneven elevation change"); Intersect snap (2150,2200 as calculated); typed traverse with @ (area, perimeter, inverse as calculated); Link, Point and Contour settings dialogs opened and read (not changed).

## Tried and failed
- Fillet between two segments of one polyline: Seg1 filled (1:1), the click on the second segment did not fill Seg2, three times. Guide row unchanged.
- Curve checked by hand: none done (the last circle script made no new project).
- `conventionset` typed: "This command is not available!" (name probably wrong).
- Explode on a circle: "Unable to explode objects."

## Seen only once: retry
Elevation question, Intersect snap, `@300,0` behaviour, layer 0 message, the record/point limit on a new drawing (only seen on opening); finishing-session items (Object On, Offset distance, MultiCopy, Break, Connect, Extend, Delete segment); Raw Data Editor assertion.

## Opened or read only, or not run
Clip, Offset point, Station, Trace boundary, Breakline, Interpolated set, other Draw > Arc/Pline items, Block, Unit block, Hatch, all Draft, multilayer DTM, DTM edge, Remove links, 3D Visualizer, surface to surface/stockpile/depression/isopach, Identify station/angle, Stakeout, Staked, User report, Convention and other Settings, all Roads, the Cogo menu dialogs, View/Window except zoom all, Geodimeter, Help, most importers/exporters. No new-format reader work: tmread.py was not extended for DTM links or lines with elevation.

## From the help or the program's texts only
Everything marked *(help)* in the guide, the Cogo command list, Roads purposes, plan sheets/hydrology/pipes/tunnels, aliases (alias.ini).
