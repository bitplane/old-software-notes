# CadStd Lite: feature table

- Everything is from version 3.7.9 unless it says so.
- Film is how good it looks, from 1 (skip) to 5 (a highlight). That is our opinion.
- Reliable: yes = worked each time. Care = works, with the trap named.
- We tried most features two or three times, some only once.
- The program answers at once, except for a "busy" window of a second or so when it reads or writes DXF, DAE and simplifies.
- Keys: `Alt+D L` means Alt with D, then L.

## Tried

| Feature | Where | Film | Reliable | Remark |
|---|---|---|---|---|
| Line | Draw, `Alt+D L` | 3 | yes | goes on point after point |
| Polyline | Draw, `Alt+D P` | 3 | yes | one object |
| Rectangle | Draw, `Alt+D R` | 3 | yes | |
| Circle | Draw, `Alt+D C` | 4 | yes | follows the pointer |
| Arcs, three ways | Draw, `Alt+D 1`, `2`, `3` | 3 | yes | |
| Ellipse | Draw, `Alt+D E` | 4 | yes | can be turned. Kept as a polyline |
| B-spline | Draw, `Alt+D B` | 4 | yes | misses its middle points |
| Arrow with corners | Draw, `Alt+D A` | 3 | yes | head comes first |
| Text, 5 sizes, any angle | Draw, `Alt+D T` | 3 | care | with a typed angle it shows after a redraw |
| Degree, plus-minus, diameter sign | Text window | 2 | yes | |
| Slanted text, slashed zero | Settings > Text | 2 | yes | for the whole drawing |
| Horizontal, vertical, diagonal dimension | Draw, `Alt+D D H`, `V`, `D` | 5 | yes | the figure appears by itself |
| Dimension look: text, accuracy, arrows | Settings > Dimension | 3 | yes | for the whole drawing |
| 11 line types | top row, Settings > Line Type | 3 | yes | widths show when zoomed in |
| 16 layers with fixed colours | colour squares | 4 | yes | |
| Show and hide layers | right click on a colour square, or the top row button | 4 | care | stays for the next new drawing |
| Typed places, absolute | X and Y boxes | 2 | yes | |
| Typed places, from the last point | X and Y without Abs | 2 | yes | |
| Distance and angle | Dist and Ang boxes | 3 | yes | |
| Snap to crossing, centre, end, middle | snap buttons | 4 | yes | |
| Snap square to a line, touching a circle | snap buttons 7 and 6 | 5 | yes | second point only |
| Line touching two circles | snap button 2 | 5 | yes | places the whole line, like a belt on two wheels |
| Snap to grid, angle, none | top row | 2 | yes | the angle choices are 15 to 90 degrees |
| Copy, move | Edit, `Alt+E C`, `M` | 4 | care | old selections come along |
| Rotate | Edit | 4 | yes | |
| Mirror, with or without copy | Edit | 5 | yes | about a level or upright line only |
| Scale | Edit | 3 | yes | |
| Copies round a centre | Edit > Array 1 (Polar) | 5 | care | Enter doesn't press OK |
| Copies in rows and columns | Edit > Array 2 (Rect) | 5 | care | the same |
| Move a corner, change a radius | Edit > Change > Entity | 4 | yes | |
| Change text, text size, line type, layer | Edit > Change | 3 | yes | |
| Stretch | Select > Vertex Win, then Move | 5 | yes | |
| Join lines | Edit | 1 | yes | |
| Simplify | Edit | 2 | yes | |
| Delete | Edit | 2 | yes | |
| Undo and redo | `Alt+U`, `Alt+R` | 2 | care | four steps |
| Select and unselect, seven ways each | Select, Unselect | 2 | yes | |
| Zoom window, in, out, home, centre, mouse wheel | Window | 3 | yes | |
| Icons off, white background | Settings > Display | 2 | yes | |
| Query | Window | 2 | yes | lengths add up |
| Drawing Scale Expert | Startup Wizard | 3 | yes | |
| Paper size, direction, scale, start | Settings > Paper | 2 | yes | |
| Eight kinds of units | Settings > Paper | 1 | yes | |
| Grid size and look | Settings > Grid | 2 | yes | on or off here. Pro also has slanted (isometric) grids [read only] |
| Include another drawing | Draw > Include File | 4 | yes | place and angle, again and again. Good as a library of parts |
| Save, open, save settings | File | 2 | yes | |
| Export in six formats | File > Export | 3 | yes | three with a line of text in them |
| Read DXF | File > Open | 2 | care | dimensions, arrows and splines come back as lines |

## Looked at, not used

| Feature | Remark |
|---|---|
| Print | window opened. Fit to page, keep scale, or several sheets; can write PDF |
| Copy Clipboard | Raster, Vector, Whole Window |
| Gedcom Import Helper | makes family tree charts from a family history file. Not our subject |
| Check for Updates, Purchase, web links | the program had no network here |
| Help | a set of pages. Needs an HTML viewer |

## Greyed out in Lite

Angular dimension, radial dimension, chamfer, fillet, gap, intercept, offset, project, replace text, trim.

## Not in the program

Hatching, filled shapes, a symbol library, 3D, colours for single objects, groups.
