# TurboCAD 4 trial: feature table

- Seconds: a plain number was measured at the speed of a hand, ~ is an estimate from its steps.
- Film is how good it looks, from 1 (skip) to 5 (a highlight).
- "script" means that we only did it through the program's own Basic, not by its menu or mouse.
- Works: yes, care = with the trap named, fails = didn't work here, untried = seen in a menu or the help only.

| Feature | Where | Seconds | Film | Works | Remark |
|---|---|---|---|---|---|
| Typed positions | X and Y, bottom right | 3 | 3 | care | can stay locked |
| Snaps to ends, middles, crossings | Modes > Snaps | | 3 | untried | |
| Line, multiline, polygon, box, turned box | Insert > Line | 8 | 3 | yes | Finish or Close by right-click. Multiline, regular polygon, turned box: script |
| Tangent, parallel, perpendicular lines | Insert > Line | | 3 | untried | |
| Double line, same kinds | Insert > Double Line | 9.7 | 4 | yes | set the width first. Polygons: script |
| Walls that join | Modify > T-Meet, Meet 2 Lines | 5.9 | 5 | yes | |
| Walls that cross | Modify > Intersect 2 Double Lines | | 4 | untried | |
| Circle, ellipse, arcs | Insert | 9.8 | 3 | yes | circle by centre and point. Ellipses and arcs: script. The tangent ones: untried |
| Spline, Bézier, sketch | Insert > Curve | ~10 | 4 | yes | a spline passes near its points |
| Construction lines | Insert > Construction | ~5 | 2 | yes | script. On their own layer |
| Points, 5 kinds | Insert > Point | ~4 | 1 | yes | script |
| Rounded corner | Modify > Fillet | ~7 | 3 | yes | |
| Chamfer, trim, split, line length | Modify | | 3 | untried | |
| Move, turn, stretch, mirror | Select tool, or numbers at the bottom left | ~6 | 4 | yes | stretch by numbers. Move, turn, mirror: script |
| Copies round a centre | Edit > Copy Entities > Radial | 15.1 | 5 | care | centre first, then the angle |
| Copies in a row, a grid, fitted | Edit > Copy Entities | | 4 | untried | |
| Solid fill, hatch | properties of a shape | ~8 | 4 | yes | scale, angle, crossed, start |
| Fill with holes | Format > Create Hatch | ~8 | 5 | care | grey unless the Select tool has something |
| Hatch over clicked points | Insert > Path Hatching | ~10 | 3 | yes | |
| Colour, width, dashes | row under the buttons | ~3 | 4 | yes | mostly script. Width in the world or on paper |
| Layers | Options > Layers | ~10 | 2 | yes | script. Hidden, locked, frozen, own colour and style |
| Text | Insert > Text | ~6 | 3 | care | height in the current unit |
| Text that stretches, leans, or stays put | its properties | ~8 | 3 | yes | three kinds |
| Dimensions, 11 kinds | Insert > Dimension | 11.2 | 4 | yes | |
| Dimension that follows | stretch its line | ~5 | 5 | yes | |
| Angle | Insert > Dimension > Angular | 8.5 | 3 | care | click beyond the corner |
| Tolerance, added units | its properties | ~12 | 2 | yes | |
| Area | Tools > Measurement > Area | ~12 | 5 | yes | paints it magenta |
| Distance, angle, position | Tools > Measurement | | 3 | untried | |
| Named view, frame | View > Create View, Insert > Viewport | ~20 | 5 | care | click the view's corners |
| Groups in groups | Format > Create Group | ~3 | 2 | yes | script |
| Blocks, in blocks, sheared | Format > Create Block | ~8 | 3 | yes | script |
| Symbol library | palette at the left | ~4 | 4 | care | arrives loose. Adding a folder: garbled in Wine |
| Another drawing | Insert > File | ~8 | 2 | yes | |
| Front and back | Format | ~3 | 2 | yes | Send to Back: untried |
| Note on a thing | its properties | ~6 | 1 | yes | script |
| Units and scale | Options > Units and Scale | 10.5 | 2 | care | sizes don't convert |
| Page wizard | File > Page Setup Wizard | ~25 | 2 | care | brings the maker's patterns |
| Scripts | Tools > Run Scripts | ~5 | 1 | yes | |
| Picture, object | Insert | | | fails | in Wine |
| Printing | File > Print | | | untried | no printer |
| DXF, DWG | by script | | 1 | care | wrong size on reopening, if there's a frame |
