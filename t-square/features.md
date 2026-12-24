# T-Square 2.3 SS: feature table

- Film is how good it looks, from 1 (skip) to 5 (a highlight). This is my judgement.
- Seconds are at hand speed, measured in the practice piece. "~" is worked out from the number of clicks.
- Works: yes = did its job each time; care = works, with the trap named; no = it didn't work here.
- Most were tried once or twice. It isn't a long test.

## Tried

| Feature | Menu | Seconds | Film | Works | Remark |
|---|---|---|---|---|---|
| Line, chain of lines | LINES | 5 | 3 | yes | |
| Rectangle | LINES | 4 | 3 | yes | |
| Tangent to one or two circles | LINES | 8 | 5 | care | cuts the circles into arcs |
| Parallel line | LINES | ~5 | 4 | yes | |
| Curve | LINES | ~8 | 4 | care | becomes short lines |
| Move an end, shift, bisect, disect, erase, change | LINES | ~5 | 3 | yes | X marks stay until the sheet is redrawn |
| Circle, part of a circle | CIRCLES | 5 | 4 | yes | |
| Circle move, disect, change, erase | CIRCLES | ~5 | 3 | yes | |
| Arc through three points | ARCS | ~6 | 4 | yes | |
| Fillets: two lines, line and arc, two arcs | ARCS | ~7 | 5 | care | two arcs need close clicks |
| Nodes where things cross, highlight | NODES | ~4 | 2 | yes | then F4 snaps to them |
| Text, three fonts | TEXT | 6 | 3 | care | under 6 mm it can't be read on a whole A3 |
| Text from a file | TEXT | ~8 | 3 | yes | |
| Label, balloon | TEXT | 8 | 5 | yes | |
| Text move, change, alter, erase | TEXT | ~5 | 2 | yes | |
| Dimension | DIMS | 8 | 4 | care | the third point decides the direction |
| Dimensions from a line, in a chain | DIMS | ~12 | 4 | yes | |
| Nine kinds of dimension arrow | DIMS | ~4 | 2 | yes | |
| Hatch, with islands | AREAS | 5 | 5 | care | the outline must be closed |
| Hatch erase, change | AREAS | ~5 | 3 | yes | |
| Zoom window, all, whole sheet | DISPLAY | 5 | 4 | yes | mouse clicks only |
| Redraw Sheet, Clear Sheet, Status | DISPLAY | 2 | 1 | yes | |
| Save an own symbol, draw it | SYM's | ~20, ~6 | 5 | care | scale starts at 15 by 10 |
| Symbol turned, scaled, mirrored | SYM's | ~8 | 4 | yes | |
| Symbol erase, move, change, explode, list, query | SYM's, SYM's 2 | ~5 | 3 | yes | |
| Copy, move, erase by box | BOX_EDIT | ~8 | 4 | yes | can turn, scale and mirror on the way |
| Copies in a row or round a centre | BOX_EDIT | 14 to 19 | 5 | yes | with the settings. Put them back afterwards |
| Change type, pen, level by box | BOX_CHANGE | ~12 | 4 | yes | then redraw |
| Levels on and off, show one, erase one | LEVELS | ~6 | 4 | care | Reset ALL also changes the folder |
| DXF, HPGL export | OUTPUT | ~8 | 2 | yes | |
| Sheet, scale, cursor step, grid, origin | OPTIONS | ~4 | 2 | yes | |
| Save, open, list, change folder, rename | FILE | ~8 | 2 | yes | |
| DXF import | FILE | ~12 | 3 | care | type a scale of 1, 30 mm shifted, no pens |
| Database left | UTIL | 2 | 1 | yes | |
| Typed positions, also from the last point | keys | | 3 | yes | |
| Help for any menu item | right click | 3 | 3 | yes | covers the drawing |

## Only the question seen, not finished

Plotter pen speeds, pens for the whole plot, sheet sizes, backup delay, vanishing and eye points, printer port, change drive, delete a drawing, delete a symbol, symbol names and text sizes in BOX_CHANGE. Repaint, Recover last, Save Config, Erase Node and RAM Free were looked at only in the help or not at all.

## Didn't work here

- Printing, to a port and to a file: "Cannot reopen vector buffer file".
- Plot Drawing came back at once. There was no plotter.
- Zoom with the number keys.

## In the menus, but only for the full version

| Menu | Items |
|---|---|
| LINES 2 | Thick Line |
| TEXT | Create Font |
| AREAS | Hatch 2, Area Calc and its Options |
| TRIM | all 4 |
| DISPLAY | Save Window, Get Window, Show Windows |
| SYM's 2 | Insert, Drag Symbol |
| RAM_SYM's | all 8 |
| DRAG | all 4 |

With the four changing commands for thick lines, in the second half of the LINES 2 menu, that makes 30.

## Doesn't have, as far as I found

Undo (only F6 for the last line), ellipses, smooth curves as objects, polylines, filled areas, 3D, pictures, dimensions for a radius or an angle. A radius or diameter has to be written as a label.
