# CAD/DRAW 1.11a: feature table

- Seconds: a plain number was measured at the speed of a hand, ~ is an estimate from its steps.
- Film is how good it looks, from 1 (skip) to 5 (a highlight).
- Works: yes, care = with the trap named, fails = didn't work here, untried = seen in a menu only.

| Feature | Menu | Seconds | Film | Works | Remark |
|---|---|---|---|---|---|
| Triangle, quadrangle, rectangle, parallelogram | Draw | 4 | 3 | yes | filled at once |
| Trapezium | Draw | 5 | 2 | yes | it moved our fourth corner to make two sides parallel |
| Regular polygon | Draw > Polyeder | ~6 | 3 | yes | asks for the number of corners first. By its side: untried |
| Circle, 8 kinds | Draw > Circle | 3 to 8 | 4 | yes | rings and parts of rings too |
| Ellipse, 7 kinds | Draw > Ellipse | 4 to 9 | 4 | yes | turned, slanted, rings |
| Parabola, zigzag, spline, chain of arcs | Draw | 4 to 10 | 3 | yes | |
| Bézier chain | Draw | 10 | 4 | yes | |
| Outline with corners and curves | Design > Outline | 16 for 10 corners | 5 | yes | fills |
| Holes in an outline | New contour | ~10 | 5 | yes | see-through at once |
| Join and part outlines | Design > Link, Separate | ~4 | 4 | yes | Link turns two fills into one with a hole |
| Freehand | Design | ~4 | 2 | yes | becomes a polyline |
| Pull a corner | Selection > Move point | ~4 | 4 | yes | the fill follows |
| Edit an outline | Design > Modify | | 3 | untried | window seen |
| Colour | click Mode | 8 | 4 | care | percent. RGB or CMY, or by name |
| Patterns for fills, 6 | click Mode | ~8 | 3 | yes | see-through or not |
| Line styles and widths | click Line | ~5 | 2 | care | real widths only show with Display modes |
| Stacking | Shape > Foreground, Background | ~3 | 5 | yes | |
| Change properties | Shape > Object info | ~8 | 5 | yes | recolours everything selected |
| Select by kind, colour or layer | Selection > Conditional | ~6 | 4 | yes | tried with all triangles |
| Move, turn, scale, shear | Shape | ~4 | 4 | yes | F7 for a copy |
| Mirror | Shape > Reflect > Line | 7.5 | 5 | yes | half a part becomes a whole one |
| Round, chamfer, trim, tangent | Construction | ~8 | 4 | care | stepping through the answers looks good |
| Circle in a triangle | Construction > Circle | ~6 | 3 | yes | |
| Copies round a centre, along a line | Construction > Multiple copy | ~8 | 5 | yes | |
| Even marks | Construction > Division | ~6 | 2 | yes | also logarithmic and golden section, seen in its window |
| Crossing points, parallel and upright lines | Construction | ~5 | 2 | yes | not in our drawings |
| Hatch | Special > Hatch objects | 4.5 | 5 | yes | one click |
| Hatch around a hole | Difference, with PS and SS | ~10 | 4 | care | two kinds of selection |
| Dimension, 5 kinds | Special > Dimension | 6 | 4 | yes | |
| Added text, tolerance | Special > Additional texts | ~8 | 2 | yes | |
| Arrow | Special > Dimension line | ~4 | 3 | yes | |
| Measure | Special > Measure | ~4 | 2 | yes | distance, radius, angle, position. Area untried |
| Text line | Design > Line editor | ~8 | 3 | care | becomes loose lines |
| Several lines of text | Design > Text editor | | 1 | untried | window seen |
| Layers | click the layer | ~10 | 3 | yes | 256, with names, hiding and one colour. Freezing untried |
| Symbols | Library | ~15 | 3 | care | placed as plain copies |
| Change a library | Library > Edit, Scale, Delete | | 1 | untried | |
| Scale | View > Scale | 7 | 3 | care | warns about the grid, lost on opening |
| Sheet, units, origin | View | ~6 | 2 | care | not in the drawing file |
| Isometric grid | View > Adjust grid | 5 | 3 | yes | only drawn along, the grid itself wasn't shown |
| Zoom | View | 3 | 2 | yes | |
| Merge, Save objects | File | ~8 | 2 | yes | |
| Details of a drawing | Edit > Drawing details | ~8 | 1 | yes | title, topic, comment |
| Shortcuts, own icon pages, settings | Edit | | 1 | untried | |
| Print | File | | 1 | fails | no printer driver here |
| DXF to MPG | File > Convert drawing | | 1 | fails | "Error opening file" |
| Help | Help | 2 | 1 | yes | |
