# Review notes: guide.md (written 29 Dec)

## Followed exactly in a freshly started program
The first job with the 9-point list (typed from the guide's block): import, ^A, terrain model, contours (100 / 108 / 1.000), polygon, volume at level 100
(Corte 6400.0, Relleno 0.0), Guardar Resultados (529-byte text, rows 352.0 to 928.0). All matched. Quit with ^Q: no warning; restart: empty `Sin titulo 1`.

## Re-checked while writing (all matched unless said)
DXF sample block (2 points, 1 line, 1 circle, 2 layers); resection example; Helmert 2-point example; closed traverse example; open traverse table (dialog viewed only);
longitudinal profile (56.57, 100.00 / 108.00); cross sections at increment 20 (four drawn; the 102.83 values were not re-read, they come from the explore stage);
coordinate system (N 40, E 40, Z 8); layer `S` locks selection, unticking restores it; `GrabPointer=N` removes Wine's click-swallowing window.
Corrected: parallel needs a start and end point after the distance (earlier "no visible line" was that). Intersection works by clicking the two lines
(seen as a small marker under ^A, coordinates not read: retry).

## Drawing and editing tools, tried on points9 (seen on screen)
Worked, and in the guide: perpendicular (L = D 9.26), offset copy (10 m, L 56.57), tangent arc (R 7.10, L 11.15), closed curve, intersection (N 23.333 E 23.333 Z 102.667),
aligned text (45 degrees), crop inside, vertical hatching, **alignment (finish: click the first point again)**, proved by Seleccion Global > Todos los Alineamientos.

## Seen once only
Perpendicular's last click after `D :` + Return (without it nothing was drawn; the point-number messages came up at that click); crop inside; alignment; aligned text.
Coordinate-list dialog choices other than the default; DWG R12 and 2000 import; symbol manager contents; rotate, move, duplicate, paste special at 50 %;
circle through 3 points; point style and colour applied; Capa... move.

## From the program's menus, dialogs and strings only (not tried)
SHAPE, data collector, images, open .PYT/.PPD; open traverse calculation; Helmert N points and global coordinates; 2d and 3d intersections; centres, grid,
least-squares fit, adjust height; remove boundary triangles; 3D view; terraces and slopes; inclined area; road and terrace design; obstacles; spirals;
adjust alignment/curve/polygon; total station entries; unite, group, explode; search engine; rich text; annotation entries; preferences; Por Defecto entries;
profile window menus; macro editor.

## Open
- Open curve: not finished by Return, double-click, right-click, keypad Enter, Escape or a tool change. **Not tried: clicking the first point again**, which ends an alignment.
- Cut, divide, extend (row 8, columns 1-3): nothing changed by click, click + Return, click on a point of the line, drag across, or another line selected first
  (the Herramientas entries are live with a line selected; choosing them from the menu was not tried). No message.
- Trim/extend/align (row 8, column 4), arc tangent to 2 lines/arcs, crop outside, eraser, lasso, placing a symbol: not tried.
- Layer column P: no tooltip, no visible change when ticked. Demo's limit on new points and lines: number unknown.
- Grey "N Puntos..." stayed grey in a drawing with 2 points.

## Reader
The demo writes no drawing format, so there is no reader to run (notes/format.md).
